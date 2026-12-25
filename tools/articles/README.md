# Article pipeline (used by the AI agents)

Every guide is written as a Python module in `modules/a_<name>.py` with `SLUG`, `SRC` (list of (label, url) official sources) and `AR` / `NL` dicts (`title, crumb, desc, summary, body, faq, src_note`). `T(rows, head)` from `a_student_finance` renders a table. Look at `modules/a_tenant.py` as the reference.

Rules: official sources only; verify every figure; hedge anything not final; illustrative examples must be labelled
("أمثلة توضيحية وليست حالات أشخاص حقيقيين" / "illustratief, geen echte personen"); never invent people, reviews or quotes; always both languages.

## Three languages, always (rule)
Every guide is Arabic, Dutch and English. One guide = three parts in one module set:
- `modules/a_<name>.py`: `AR` and `NL` dicts
- `en/en_a_<name>.py`: `EN` dict, with the same keys, the same number of FAQ items, and `src_labels` with one English label per source (same order)

`python3 trilingual_check.py` checks this for every guide (and `site_guard` runs it). `en_build.py` refuses to build an English page that is incomplete. Gaps that are known and accepted are listed in `known_gaps.json`; a new guide may not add one.
Steps for a new guide: write the AR/NL module and the EN module in the same session, then run `run_batch.py` and `en_build.py`, then `trilingual_check.py`.

## Publish a NEW guide
1. Write `modules/a_x.py`. Then fix missing `+` before headings:
   `python3 -c "import re,sys;p=sys.argv[1];s=open(p).read();open(p,'w').write(re.sub(r'(\]\)\n)(\'<h2)',r'\1+\2',s))" modules/a_x.py`
2. Add an entry to `NEW.update({...})` in `scaffold.py` (template slug, category: benefits|work|money|housing|education|residence, listing: family|life|work|education, ar/nl short title + teaser, related slugs).
3. `cd tools/articles && python3 scaffold.py <slug> && python3 run_batch.py a_x` ("MISSING ...?v=" lines are false positives).
4. Add colloquial AR/NL search words to `ALIASES` in `.github/scripts/build_search_index.py`, then `python3 .github/scripts/build_search_index.py`.
5. `git add -A && python3 .github/scripts/site_guard.py` (must print 0 problems) → commit → `git pull --rebase` → push.

## UPDATE an existing guide
Edit its module, run `python3 run_batch.py a_x` (date = today, or set ARTICLE_DATE=YYYY-MM-DD), update `<lastmod>` in sitemap.xml, then steps 4–5.
- Every content run ends by giving the owner the new URLs: python3 tools/indexing_list.py (see tools/indexing_list.py).

## Share images
After adding or renaming a guide run `python3 tools/pages/make_og.py`: it renders `assets/og/<slug>.jpg` (AR) and `assets/og/nl-<slug>.jpg` (NL) and sets og:image / twitter:image and the Article image. Only changed titles are re-rendered.

## Dates and facts
- The visible «sources last checked» date comes from the date written in `src_note`; change it only after really re-reading the sources. «Page last edited» is the build date.
- Figures used in several places live in `data/facts.json`; `tools/check_facts.py` (run by site_guard) fails when a guide or tool disagrees.

## The published HTML is ahead of the modules

The 2027 updates (PR 119 and 24 December 2026) and the daily link and video jobs edited the HTML directly. Rebuilding an older guide from its module drops those edits: copy the newer lines into the module first, or edit the HTML in the three languages. `run_batch.py` and `en_build.py` refuse a build that would lose a published section or question (`refuse_loss` in `gen.py`); read `git diff` after every build.

## Guides as one text file (`texts/<name>.txt`)
New guides can be one plain-text file with Arabic, Dutch and English together; `text_guide.py` explains the markup and loads it.
The module files are then two short stubs:

```python
# modules/a_<name>.py
from text_guide import load
SLUG, SRC, AR, NL, _ = load('<name>')
# en/en_a_<name>.py
from text_guide import load
EN = load('<name>')[4]
```

Then: entry in `scaffold.py`, `python3 scaffold.py <slug>`, `python3 run_batch.py a_<name>`, `python3 en_build.py a_<name>`,
one line in `USE` of `tools/guide_tools.py` (then run it; a rebuild with `run_batch.py` or `en_build.py` drops the block, so run it after every build),
a card in `en/articles.html` and `en/categories/<cat>.html`, and colloquial words in `ALIASES` (`.github/scripts/build_search_index.py`).

## Special cases and the video script (CLAUDE.md 3b)
- `cases/<slug>.txt`: four lines per case (`ar:`, `nl:`, `en:` as `question = answer`, and `src:` with the official page), a blank line between cases. Read the page first, then write only what it says; all three languages say the same. `python3 tools/guide_cases.py` puts them before the FAQ; run it after every rebuild.
- `python3 tools/check_numbers.py` calculates every written sum again and compares the figures of the cases per language (site_guard runs it).
- `python3 tools/video_script.py <slug> [--short]` prints the script from the published Arabic guide: hooks, scenes, what is on screen, cases, sources, disclaimer. It copies, it never adds: something missing in the script is missing in the guide.
