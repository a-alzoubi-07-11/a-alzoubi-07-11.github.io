# Daily news agents: playbook for the news ticker

This file tells the daily AI run how to update `assets/news-ticker.json`. The file
drives the "موجز هولندا للمهاجرين" ticker on the home page. Follow it exactly.

## Goal

Every day, check the sources below for news that matters to Arabic-speaking
newcomers in the Netherlands. Add what is new and keep what is still current. When
nothing new is found, keep the existing items and only refresh the check timestamps.

## Sources

There are two kinds of sources:

- **official** (government bodies): statuses `confirmed`, `announced` or `proposed`.
- **media** (fast news outlets that usually report first): status is always `reported`.
  The ticker then shows "حسب وسائل الإعلام / Volgens media".

| Code | Tier | Source | Where to look first |
|---|---|---|---|
| BZK | official | Ministerie van Binnenlandse Zaken en Koninkrijksrelaties | https://www.rijksoverheid.nl/ministeries/ministerie-van-binnenlandse-zaken-en-koninkrijksrelaties ("Nieuws" block + "Meer nieuws", which filters rijksoverheid.nl/actueel/nieuws by ministry) |
| SZW | official | Ministerie van Sociale Zaken en Werkgelegenheid | https://www.rijksoverheid.nl/ministeries/ministerie-van-sociale-zaken-en-werkgelegenheid (same pattern) |
| OCW | official | Ministerie van Onderwijs, Cultuur en Wetenschap (mbo, study finance) | https://www.rijksoverheid.nl/actueel/nieuws (same pattern); all article URLs with their date are also in https://www.rijksoverheid.nl/sitemap.xml |
| RIJK | official | All other ministries on rijksoverheid.nl, first of all Asiel en Migratie, Financiën and VWS | https://www.rijksoverheid.nl/actueel/nieuws (or the sitemap above) |
| IND | official | Immigratie- en Naturalisatiedienst | https://ind.nl/nl/nieuws |
| DUO | official | Dienst Uitvoering Onderwijs | https://duo.nl/particulier/ (items under `/particulier/home/actueel/...`); search `site:duo.nl nieuws`. Often "no-change" |
| UWV | official | Uitvoeringsinstituut Werknemersverzekeringen | https://www.uwv.nl/nl/actueel |
| SVB | official | Sociale Verzekeringsbank (kinderbijslag, AOW) | https://www.svb.nl/nl/pers-en-nieuws/nieuws. When it refuses: the same decisions and amounts are published by SZW (rijksoverheid.nl) and in the Staatscourant (STAB); mark SVB `error` and check those two |
| TOESLAGEN | official | Dienst Toeslagen / Belastingdienst | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/productenoverzicht-nieuws.json (title, path and date of every item; this is the data behind https://www.belastingdienst.nl/wps/wcm/connect/nl/productenoverzicht/?product=nws) |
| TK | official | Tweede Kamer (votes, adopted motions and bills) | https://www.tweedekamer.nl/nieuws/kamernieuws |
| STAB | official | Officiële bekendmakingen (Staatsblad/Staatscourant: when a law or rule is formally published) | https://zoek.officielebekendmakingen.nl/stb-2026-483.html (numbered pages; robots.txt closes `/resultaten`, so the script tries the next numbers) |
| RECHT | official | De Rechtspraak (rulings that touch residents: asylum, rent, work, benefits) | https://www.rechtspraak.nl/sitemap-news.xml (all court news of the last days, with title and date) |
| RVS | official | Raad van State (highest administrative court) | https://www.raadvanstate.nl/actueel/nieuws/ (at most one page per 30 seconds, its robots.txt asks for that). The list with titles always answered; item pages sometimes show a bot check. Then do not add the item; look for the same news at RIJK or RECHT |
| NOS | media | NOS | RSS https://feeds.nos.nl/nosnieuwspolitiek and https://feeds.nos.nl/nosnieuwsbinnenland |
| EENVANDAAG | media | EenVandaag (public broadcaster AVROTROS) | https://eenvandaag.avrotros.nl/ |
| DUTCHNEWS | media | DutchNews.nl (own newsroom, in English) | https://www.dutchnews.nl/ (use the home page; robots.txt closes `/feed/`) |

**Replaced sources (owner's decision, 26 December 2026):** when a source refuses to be read, do not
work around it; use another independent, reliable one and add it here and to `SOURCES` in the
validator. NU.nl and RTL refuse automated reading and were replaced by EenVandaag and DutchNews.
Not used: COA (refuses; asylum reception news comes from RIJK), BNR (its robots.txt forbids text
mining), Autoriteit Persoonsgegevens (its robots.txt closes the news list), Binnenlands Bestuur
(asks written permission per article), NL Times (we could not confirm who is responsible for it).

## How the check runs (one agent, few tokens)

Owner's decision, 26 December 2026: no subagents and no tokens spent on reading lists.

1. `python3 tools/news_scan.py` reads every list in the table in a few seconds, without AI, and
   prints only the headlines that are new since the last check. This replaces opening the lists.
2. Read the headlines and pick only those that pass the selection rules. Most days that is zero to
   three. Open only those pages (curl or a fetch tool) and read the facts there.
3. Nothing relevant? Leave the items as they are and go straight to "Validate, then publish".
4. A source marked `ERROR` refuses or changed its page. Do not work around a refusal. For SVB look at
   RIJK and STAB in the same output. If a list that used to work finds no headlines, fix its
   address or pattern in `SOURCES` of `tools/news_scan.py` and say so in the report.

`RIJK` in the output covers BZK, SZW and OCW too: use the ministry's own code in the item. Votes of
the Tweede Kamer load only in a browser: open them only when a headline mentions a vote that matters.

## Selection rules (editor step)

1. **Known sources only.** The URL must be on the host of the item's source code (the
   validator enforces this). Never use blogs, social media posts or other outlets.
   **Media items:** only about rules, money, deadlines or procedures that affect
   residents (not party politics or gossip); the summary starts with "وفق NOS:" /
   "Volgens NOS:" (or EenVandaag / DutchNews) and says what is not official yet. Look first for
   the official page behind the story (NOS often links to it) and use that instead. If there is
   none, a second independent newsroom must report the same facts; an article that quotes the
   first one does not count. As soon as an official source publishes the same news, replace the
   media item with the official one.
2. **Recent.** Published within the last 60 days. The validator removes older items.
3. **Relevant for newcomers.** Prefer residence, asylum, family reunification,
   naturalisation, civic integration, study finance, work, wages, benefits, allowances,
   housing and rent, healthcare costs, energy support, and deadlines. Skip appointments of
   officials, items only for the Caribbean Netherlands, internal reports, and business
   newsletters with no effect on individuals.
4. **At most 2 per source, 3 media items, 10 in total.** The newest relevant items win.
5. **Never invent.** Every date, amount and deadline in a summary must appear on the
   source page you opened. If you cannot open the page, do not add the item.
6. **Status (official sources):** `confirmed` = a decision or law that is in force or adopted with a fixed
   date; `announced` = officially announced plan or scheme with dates; `proposed` = a bill
   in consultation or a plan that is not yet adopted. When unsure, use the weaker status.
7. **Keep existing items** that still pass the rules. Do not rewrite them unless the
   source page changed. An item keeps its original `firstSeen`.

## Item format

```json
{
  "source": "SZW",
  "publishedAt": "2026-09-29",
  "firstSeen": "2026-10-04",
  "category": {"ar": "طاقة ودخل", "nl": "Energie", "en": "..."},
  "status": "announced",
  "title": {"ar": "...", "nl": "...", "en": "..."},
  "summary": {"ar": "...", "nl": "...", "en": "..."},
  "url": "https://www.rijksoverheid.nl/actueel/nieuws/..."
}
```

- Add "en" (plain English, same facts) to title, summary, category and sourceName. An item without
  "en" is not shown on the English site.
- Title is at most 140 characters, summary at most 220, category at most 30.
- Arabic must be plain Modern Standard Arabic. Keep Dutch official terms in Latin script
  where readers need them (for example Huurcommissie, Noodfonds Energie, WIA).
- The Dutch text is a faithful short rewrite of the source, not a copy of a paragraph.
- `sourceName` and `id` are filled in by the validator.

`checkedSources` is filled in by `tools/news_scan.py --save`.

## Validate, then publish

```bash
python3 tools/news_scan.py --save                         # remembers the headlines, stamps checkedSources
python3 .github/scripts/news_ticker_validate.py --write   # cleans, caps, stamps updatedAt/validUntil (+48h)
python3 .github/scripts/news_ticker_validate.py           # must exit 0
python3 .github/scripts/site_guard.py                     # must exit 0 (protects the whole site)
git add assets/news-ticker.json docs/news-agents/
git commit -m "News ticker: daily official check YYYY-MM-DD (new: N)"
git push origin main
```

Commit even when no item changed: the new `updatedAt` shows readers that the check ran.
Do not touch any other file. If a push is rejected, pull with rebase and push again.
