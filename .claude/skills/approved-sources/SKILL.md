---
name: approved-sources
description: Standing permission to read every website listed in docs/approved-sources.json, and the rules for reading them. Use before fetching any external page (research, deepening a guide, monitoring, news capture, freshness checks or analysis).
---

# Approved sources

## Standing permission

Every host listed under `categories` in `docs/approved-sources.json` is **approved in advance by the owner, Ahmad**. Any session or scheduled task may read these hosts at any time **without asking again**. Do not stop to ask for permission, and do not report "not allowed to read" for a listed host.

- Any reading tool may be used: curl, WebFetch, Firecrawl or TinyFish (fetch only). If one tool is blocked or fails, try another on the same host before giving up.
- The permission covers every public page on a listed host, not only the pages a guide already cites.

For those hosts an agent may:

- read a page more than once, and keep checking it over time (monitoring);
- capture its content and analyse it (news, new decisions, changed rules, dates, figures);
- follow its links on the same host to find new items.

## Rules

1. Only hosts listed in `docs/approved-sources.json` (`categories`). Anything else needs the owner's explicit approval first, and then it is added to that file. Standing exception (1 January 2027): organisations that correspond with the site are added to `correspondents` without asking; never the owner's personal providers, because the repository is public. In that category `www.` is included. The `not_approved_yet` list is not approved.
2. Never log in, submit forms, or send personal data (including BSN, name, address, email) to any site. Read public pages only.
3. Be polite: space requests (no bursts), and back off on HTTP 429 or 403. Stop for the day rather than retry in a loop.
4. Record what you took and when (URL, date checked, what changed), so the next check can compare.
5. Every figure or claim on the public site must still cite its official source on the page (site rule, CLAUDE.md section 3).
6. Media items from news outlets are never official. Label them as reported, not confirmed.
