# Lightweight Briefcases — v1.2.0

A **pocket quick-check for Singapore law students**. For each module it gives the key statute sections, the leading SG cases, the court structure, and the official contacts that law firms use. It works offline and opens in one tap.

> Nail the section here → read the case on LawNet / eLitigation → check the full provision on SSO.

Built by MohdR.

## What's in v1.2.0
**15 modules, 285 cards**, focused only on Singapore:

| Module | Main sources |
|---|---|
| SG Legal System & Courts | Constitution, SCJA, State Courts Act, Interpretation Act, LPA. Covers court hierarchy, claim limits and appeal routes |
| Contract Law | MA, UCTA, SOGA, CRTPA, FCA, CLA, ETA, EA + leading SGCA cases |
| Tort | Spandeck, Ngiam Kong Seng, CNPIA, CLA (death claims), POHA, Defamation Act, LA s 24A |
| Criminal Law | Penal Code 1871: fault, parties, general exceptions, homicide, hurt, property |
| Criminal Procedure | CPC 2010: statements, s 258, bail, disclosure, voir dire, review |
| Evidence | Evidence Act 1893: relevance, hearsay, similar fact, burden, privilege, Kadar |
| Constitutional & Admin | Arts 4, 5, 9, 12, 14, 15, 93, 149–153A + judicial review grounds |
| Company & Insolvency | Companies Act 1967 (ss 157, 216, 216A…) + IRDA 2018 (ss 125, 224, 225, 238–239) |
| Land & Property | Land Titles Act (s 46 indefeasibility, s 115 caveats), CLA s 6(d) |
| Equity & Trusts | CLA s 7, Trustees Act s 60, Lau Siew Kim, Chan Yuen Lan, Zage |
| Civil Procedure | Rules of Court 2021 (Ideals, O 5, O 9 rr 9/16/17), SCJA s 16 |
| Family Law | Women's Charter ss 46, 69, 94, 95, 112–114; Guardianship of Infants Act s 3 |
| Intellectual Property | TMA, Patents Act, Copyright Act 2021 (fair use, data analysis exception), passing off |
| Arbitration & Mediation | IAA s 6, s 24, Model Law Art 34, s 31; AA s 49; Mediation Act s 12 |
| Data, Cyber & Tech Law | PDPA (consent, s 24, s 26D, s 48J), CMA, Cybersecurity Act, POFMA, ETA |
| Resources & Contacts | SSO, LawNet, eLitigation, Courts, ACRA, SLA, IPOS, PDPC, SIAC, SMC, CJC, LAB, Pro Bono SG, PDO, LSRA |

**Interface:** a bottom tab bar (Home · Search · Saved · Courts · Contacts), ⭐ saved cards, recently viewed cards, one search across every module, and topic chips. It installs as an app (PWA) and works fully offline.

**Card types**
- **Section:** Act + section, plain-English summary, related cards, an "Open on SSO" deep link, and a "Find SG cases" search.
- **Concept / Key case:** a summary of the doctrine or leading SG case, plus its statutory hook.
- **Contact:** an official link, plus phone/email where we checked them.

## ⚠️ Accuracy status
- Summaries are **revision notes, not statutory text**. Every section card shows "Text check pending" until its wording is checked against SSO.
- Section numbers follow the **2020 Revised Edition**. A few cards say "verify" where numbering changed recently.
- Check case citations on LawNet or eLitigation before citing them in assignments.

## Data format
- `data/index.json` lists the modules.
- Each module has its own `data/<module>.json`.
- Card IDs are unique across all modules, so "See also" links can point to other modules.
- Editable sources are in `build/` (`kb_a.py`, `kb_b.py`); `python3 build/build.py` regenerates and validates the data.

```json
{ "id": "pc-300", "kind": "section", "act": "PC1871", "sec": "s 300", "prov": "pr300-",
  "topic": "homicide", "heading": "Murder", "gloss": "…", "see": ["pc-299"],
  "kw": ["murder"], "text": null, "verified": null }
```

## Run & deploy
```bash
python3 -m http.server 8080      # local
```
It is deployed on Cloudflare Workers through `wrangler.jsonc`, and every push to `main` goes live.

## Roadmap
- Load provision text checked against SSO, with `verified` dates.
- Add Employment, Banking & Finance, Revenue Law and Professional Responsibility modules.
- Add a revision mode: flashcards drawn from saved cards.

## Disclaimer
Study aid only, not legal advice. Statutory text © Government of Singapore. The authoritative source is [Singapore Statutes Online](https://sso.agc.gov.sg/).
