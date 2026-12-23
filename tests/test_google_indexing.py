import csv
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '.github/scripts'))
import google_indexing as g

URL = g.SITE + '/articles/example.html'
XML = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>' + URL + '</loc><lastmod>2026-11-01</lastmod></url></urlset>'


def response(code=200, verdict='PASS'):
    return Mock(status_code=code, json=Mock(return_value={'inspectionResult': {
        'indexStatusResult': {'verdict': verdict, 'coverageState': 'state'},
        'inspectionResultLink': 'https://search.google.com/search-console/inspect'}}))


class InspectionTests(unittest.TestCase):
    def test_http_failures_are_never_counted_as_indexed(self):
        session = Mock()
        session.post.side_effect = [response(), response(verdict='NEUTRAL'), response(403)]
        result = g.inspect_urls(session, [URL + str(i) for i in range(4)], g.SITE + '/')
        self.assertEqual(result['indexed'], 1)
        self.assertEqual(len(result['not_indexed']), 1)
        self.assertEqual(len(result['errors']), 2)
        self.assertEqual(result['status'], 'partial')
        self.assertEqual(session.post.call_count, 3)  # no repeated unauthorized calls

    def test_parallel_refusal_stops_later_batches(self):
        session = Mock()
        session.post.return_value = response(429)
        with patch.object(g.time, 'sleep'):
            result = g.inspect_urls(session, [URL + str(i) for i in range(10)], g.SITE + '/', workers=2)
        self.assertEqual(session.post.call_count, 6)  # first batch only, three attempts each
        self.assertEqual(result['total'], 10)
        self.assertEqual(len(result['errors']), 10)

    def test_empty_success_body_is_unknown(self):
        session = Mock()
        session.post.return_value = Mock(status_code=200, json=Mock(return_value={}))
        self.assertEqual(g.inspect_one(session, URL, g.SITE)['status'], 'unknown')

    def test_limit_does_not_hide_unchecked_pages(self):
        session = Mock()
        session.post.return_value = response()
        result = g.inspect_urls(session, [URL, URL + '2'], g.SITE, limit=1)
        self.assertEqual(result['indexed'], 1)
        self.assertEqual(result['total'], 2)
        self.assertEqual(len(result['errors']), 1)

    @patch.object(g.time, 'sleep')
    def test_temporary_errors_retry_without_logging_response_body(self, sleep):
        session = Mock()
        session.post.side_effect = [response(503), response()]
        self.assertEqual(g.inspect_one(session, URL, g.SITE)['status'], 'indexed')
        self.assertEqual(session.post.call_count, 2)
        self.assertIn('timeout', session.post.call_args.kwargs)

    @patch.object(g.time, 'sleep')
    def test_transport_error_hides_private_exception_text(self, sleep):
        session = Mock()
        session.post.side_effect = RuntimeError('private credential response')
        result = g.inspect_one(session, URL, g.SITE)
        self.assertEqual(result['status'], 'unknown')
        self.assertNotIn('private credential', json.dumps(result))


class SitemapTests(unittest.TestCase):
    def test_sitemap_is_parsed_and_other_hosts_are_rejected(self):
        self.assertEqual(g.sitemap_entries(XML), {URL: '2026-11-01'})
        with self.assertRaises(ValueError):
            g.sitemap_entries(XML.replace('gidsnederland.nl', 'other.example'))

    @patch.object(g, 'request_text', return_value=(200, g.SITEMAP, {}, XML))
    def test_accepted_submission_is_not_an_indexing_claim(self, live):
        session = Mock()
        session.put.return_value = Mock(status_code=204)
        result = g.submit_sitemap(session, g.SITE + '/', g.sitemap_entries(XML), {}, '2026-11-09T00:00:00+00:00')
        self.assertEqual(result['status'], 'submitted')
        self.assertNotIn('indexed', result['last_success'])
        self.assertIn('https%3A%2F%2Fgidsnederland.nl%2F', session.put.call_args.args[0])
        again = g.submit_sitemap(session, g.SITE + '/', g.sitemap_entries(XML), result['last_success'], '2026-11-10T00:00:00+00:00')
        self.assertEqual(again['status'], 'cooldown')
        self.assertEqual(session.put.call_count, 1)
        week = g.submit_sitemap(session, g.SITE + '/', g.sitemap_entries(XML), result['last_success'], '2026-11-16T00:00:00+00:00')
        self.assertEqual(week['status'], 'submitted')
        changed = g.submit_sitemap(session, g.SITE + '/', g.sitemap_entries(XML.replace('2026-11-01', '2026-11-02')), result['last_success'], '2026-11-10T00:00:00+00:00')
        self.assertEqual(changed['status'], 'waiting_for_deploy')

    @patch.object(g, 'request_text', return_value=(200, g.SITEMAP, {}, XML))
    def test_forbidden_submission_does_not_claim_success_or_reset_cooldown(self, live):
        session = Mock()
        session.put.return_value = Mock(status_code=403)
        result = g.submit_sitemap(session, g.SITE, g.sitemap_entries(XML), {})
        self.assertEqual(result['status'], 'error')
        self.assertNotIn('last_success', result)

    def test_noindex_and_wrong_canonical_are_preserved_as_diagnostics(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'articles').mkdir()
            (root / 'articles/example.html').write_text('<title>Example</title><meta name="robots" content="noindex, follow"><link rel="canonical" href="https://gidsnederland.nl/">')
            result = g.local_metadata(URL, root)
            self.assertTrue(result['excluded'])
            self.assertIn('canonical points to another URL', result['local_issues'])
            self.assertEqual(result['title'], 'Example')

    def test_report_keeps_every_pending_url_and_unknown(self):
        rows = [{'url': URL + str(i), 'title': 'Example', 'status': 'not_indexed', 'state': 'Discovered'} for i in range(47)]
        rows.append({'url': URL + 'unknown', 'status': 'unknown', 'error': 'HTTP 403'})
        report = {'checked_at': '2026-11-09T00:00:00+00:00', 'total': 48, 'indexed': 0,
                  'pending': 47, 'unknown': 1, 'excluded': 0, 'all_indexed': False, 'records': rows,
                  'submission': {'status': 'submitted'}, 'newly_indexed': [], 'lost_indexing': []}
        with tempfile.TemporaryDirectory() as directory, patch.dict('os.environ', {'GITHUB_STEP_SUMMARY': ''}), patch('builtins.print'):
            root = Path(directory)
            g.write_reports(report, {}, root)
            with (root / 'pending.csv').open() as handle:
                self.assertEqual(len(list(csv.DictReader(handle))), 48)
            self.assertIn(URL + '46', (root / 'REPORT.md').read_text())
            self.assertFalse(json.loads((root / 'report.json').read_text())['all_indexed'])


def pending(path, **extra):
    return {'url': g.SITE + '/' + path, 'status': 'not_indexed', 'state': 'Discovered', **extra}


class DailyBatchTests(unittest.TestCase):
    def test_batch_is_ten_healthy_pages_in_order(self):
        rows = [pending(f'en/articles/{i}.html') for i in range(12)]
        rows += [pending('articles/a.html'), pending('niveautest.html'), pending('nl/tools.html'), pending('articles/lost.html', last_crawl='x'),
                 pending('articles/blocked.html', live_issues=['HTTP 404']), {**pending('articles/ok.html'), 'status': 'indexed'}]
        urls = g.pick_daily(rows, {}, '2026-12-24', lost=[g.SITE + '/articles/lost.html'])
        self.assertEqual(len(urls), 10)
        self.assertEqual([u[len(g.SITE) + 1:] for u in urls[:4]], ['articles/lost.html', 'niveautest.html', 'articles/a.html', 'nl/tools.html'])
        self.assertNotIn(g.SITE + '/articles/blocked.html', urls)

    def test_page_rests_fourteen_days(self):
        rows = [pending('a.html')]
        self.assertEqual(g.pick_daily(rows, {rows[0]['url']: '2026-12-11T09:00:00Z'}, '2026-12-24'), [])
        self.assertEqual(len(g.pick_daily(rows, {rows[0]['url']: '2026-12-10T09:00:00Z'}, '2026-12-24')), 1)

    def test_one_batch_per_day_and_failed_batches_are_retried(self):
        with tempfile.TemporaryDirectory() as directory, patch('builtins.print'), patch.object(g.time, 'sleep'):
            root = Path(directory)
            rows = [pending(f'{i:02}.html') for i in range(15)]
            entries = {r['url']: '2026-12-01' for r in rows}
            # A request Google accepted at an unknown time has no date in the hand-kept list.
            (root / 'manual-requests.json').write_text(json.dumps({'accepted_requests': [{'url': rows[14]['url'], 'requested_at': None}, {'url': rows[14]['url'], 'requested_at': '2026-12-01'}]}))
            first = g.prepare_daily(rows, entries, [], '2026-12-24', root, root)
            self.assertEqual(g.prepare_daily(rows, entries, [], '2026-12-24', root, root), first)
            xml = (root / 'sitemap-daily.xml').read_text()
            self.assertEqual(len(g.sitemap_entries(xml)), 10)
            session = Mock()
            session.put.return_value = Mock(status_code=403)
            with patch.object(g, 'request_text', return_value=(200, g.DAILY_SITEMAP, {}, xml)):
                self.assertEqual(g.submit_daily(session, g.SITE + '/', root, root), 1)
            second = g.prepare_daily(rows, entries, [], '2026-12-25', root, root)
            self.assertEqual(second['urls'], first['urls'])  # refused by Google, so not counted
            session.put.return_value = Mock(status_code=204)
            missing = g.urllib.error.HTTPError(g.DAILY_SITEMAP, 404, 'Not found', {}, None)
            with patch.object(g, 'request_text', side_effect=[missing, (200, '', {}, (root / 'sitemap-daily.xml').read_text())]):
                self.assertEqual(g.submit_daily(session, g.SITE + '/', root, root), 0)
            self.assertIn('sitemap-daily.xml', session.put.call_args.args[0])
            third = g.prepare_daily(rows, entries, [], '2026-12-26', root, root)
            self.assertEqual(len(third['urls']), 5)
            self.assertFalse(set(third['urls']) & set(second['urls']))


if __name__ == '__main__':
    unittest.main()
