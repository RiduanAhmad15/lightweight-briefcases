# Lightweight Briefcases — v0.1

A fast, offline **statute lens** for Singapore law students. It is not a case library. For each topic it shows the sections that matter, what they say in plain English, and where to go next.

> Nail the section here → read the case on LawNet / eLitigation → check the full provision on SSO.

## What's in v0.1
- **Module:** Contract Law (Tort, Criminal and Evidence are placeholders)
- **45 section cards** across 6 topics: sources & reception, formation & capacity, terms & exclusion, vitiating factors, discharge & time bars, remedies
- Each card has the Act and section, the heading, a one-line plain-English gloss, see-also links, a deep link to SSO and a currency stamp
- **One search bar** that matches keywords, Act short names (UCTA, SOGA, MA) or section numbers (`s 2(1)`)
- **Offline** use via a service worker, and it can be installed to the home screen (PWA)
- No accounts, no AI, no tracking, no build step

## Deliberately left out
Case text, ratios, commentary, citator, AI and accounts.

## ⚠️ Accuracy status
- Glosses are **summaries written for revision, not statutory text.**
- The `text` field is `null` for every section in v0.1, so cards show "Text check pending" and link to SSO.
- Section numbers follow the **2020 Revised Edition** (in operation 31 Dec 2021). Each entry should be checked against SSO before it is relied on.

## Data format (`data/<module>.json`)
```json
{
  "id": "ma-2-1",
  "act": "MA1967",          // SSO Act code, also used in the deep link
  "sec": "s 2(1)",
  "prov": "pr2-",           // SSO ProvIds anchor
  "topic": "vitiating",
  "heading": "Damages for misrepresentation",
  "gloss": "Plain-English one-liner…",
  "see": ["ma-2-2", "ma-3"],
  "kw": ["misrepresentation", "damages"],
  "text": null,             // v0.2: verified provision text from SSO
  "verified": null          // v0.2: date the text was checked, e.g. "2026-12-05"
}
```
To add a module, drop in `data/tort.json`, set `live: true` in `MODULES` in `index.html`, and add the file to `ASSETS` in `sw.js`.

## Run locally
```bash
python3 -m http.server 8080   # then open http://localhost:8080
```
Opening `index.html` directly won't work, because the data loads via `fetch`.

## Deploy
- **GitHub Pages:** Settings → Pages → Deploy from branch `main`, folder `/ (root)`
- **Cloudflare:** Workers & Pages → Create → connect this repo, no build command, output dir `/`

## Roadmap
- **v0.2:** paste verified provision text and `verified` dates for the Contract map, and add bookmarks
- **v0.3:** Tort module (Civil Law Act, Contributory negligence, Limitation, Occupiers' liability (common law), Defamation Act, Protection from Harassment Act)
- **v0.4:** Criminal (Penal Code general exceptions and key offences) and Evidence (Evidence Act relevance, hearsay, admissions)
- **Later:** a currency-refresh script that compares against the SSO amendment and legislative-history pages and flags changed sections

## Disclaimer
This is a study aid, not legal advice. Statutory text © Government of Singapore. The authoritative source is [Singapore Statutes Online](https://sso.agc.gov.sg/).

Built by MohdRiduan.
