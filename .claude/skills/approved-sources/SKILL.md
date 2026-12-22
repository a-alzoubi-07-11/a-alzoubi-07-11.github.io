---
name: approved-sources
description: Rules for which websites the site's agents may read, monitor and analyse repeatedly. Use before fetching any external page for monitoring, news capture, freshness checks or analysis.
---

# Approved sources

The owner has approved the hosts in `docs/approved-sources.json`. For those hosts an agent may:

- read a page more than once, and keep checking it over time (monitoring);
- capture its content and analyse it (news, new decisions, changed rules, dates, figures);
- follow its links on the same host to find new items.

## Rules

1. Only hosts listed in `docs/approved-sources.json` (`categories`). Anything else needs the owner's explicit approval first, and then it is added to that file. The `not_approved_yet` list is not approved.
2. Never log in, submit forms, or send personal data (including BSN, name, address, email) to any site. Read public pages only.
3. Be polite: space requests (no bursts), and back off on HTTP 429 or 403. Stop for the day rather than retry in a loop.
4. Record what you took and when (URL, date checked, what changed), so the next check can compare.
5. Every figure or claim on the public site must still cite its official source on the page (site rule, CLAUDE.md section 3).
6. Media items from news outlets are never official. Label them as reported, not confirmed.
