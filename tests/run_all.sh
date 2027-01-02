#!/bin/sh
# All checks: facts, site guard, search, letters, motivation letter, and (if a server runs on :8765) the checker scenarios.
set -e
cd "$(dirname "$0")/.."
python3 tools/check_facts.py
python3 .github/scripts/site_guard.py | tail -1
node tests/search.test.js
node tests/letters.test.js | tail -1
node tests/motivation.test.js | tail -1
node tests/knm.test.js
node tests/taal.test.js
node tests/overlay.test.js
node tests/vaktaal.test.js
node tests/zorgtoeslag.test.js
node tests/kindgebonden.test.js
node tests/toeslagen-check.test.js
node tests/werk-route.test.js
node tests/programmas.test.js
node tests/mbo.test.js
node tests/autoverzekering.test.js
node tests/aanvraag-versturen.test.js
node tests/brief-ontvangen.test.js
node tests/rijbewijs.test.js
node tests/mijn-agenda.test.js
node tests/guide-phones.test.js
python3 tests/test_jobs_sync.py | tail -1
python3 tests/test_vacancies.py | tail -1
python3 tests/test_video_numbers.py
python3 tests/test_news_scan.py
python3 tests/test_page_ld.py
python3 tests/test_more_links.py
node tests/jobs-contact-worker.test.js
node tests/admin-worker.test.js
if curl -s -o /dev/null http://localhost:8765/; then NODE_PATH=$(npm root -g) node tests/permres.e2e.js; NODE_PATH=$(npm root -g) node tests/consent.e2e.js; else echo "skip permres.e2e.js (start: python3 -m http.server 8765)"; fi
