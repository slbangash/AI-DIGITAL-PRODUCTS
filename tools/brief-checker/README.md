# Brief Checker

A single HTML file that checks written arguments for Pakistani courts before filing. It applies the rules in the Brief Drafting Kit (`products/brief-drafting-kit/src`).

**Privacy:** everything runs in the buyer's browser. Documents are never uploaded, and the file works offline. It needs a current browser (Chrome, Edge, Firefox or Safari from 2023 on).

## What it checks

| Area | Checks |
|---|---|
| Citations | PLD, SCMR, CLC, YLR, MLD, PCr.LJ (plus PLJ, CLD, PTD, PLC): order of year and reporter, court named in PLD, court in brackets for other reporters, no bracket for SCMR, dotted forms (S.C.M.R.), court abbreviations, future years, pinpoint, case name, repeated full citations (use supra) |
| Structure | Heading (court, case number, parties, title); the six template sections in order; issues stated as questions and each answered under its own heading |
| Record | Facts paragraphs without a page or annex reference; annexures referred to out of sequence |
| Authorities | Cases cited in the text but missing from the List of Authorities; High Court cited before Supreme Court on the same issue |
| Style | Dates not in dd.mm.yyyy; CPC, Cr.P.C., PPC, QSO used before being defined; "Vs." in case names; template placeholders left in |
| Filing | Prayer, counsel signature and enrolment number; the 29-item pre-filing checklist, marked Pass, Fix or Check yourself |

It checks form only. It does not check whether an authority is correctly reported, still good law or relevant.

## Selling it

1. Set `BRAND` near the top of the script in `index.html` (and the visible brand line).
2. Deliver `index.html` to buyers by email, the same way as the kit. It is listed in `site/config.js` and `shopify/products.csv` (as a draft) at PKR 2,000. Change the price as you see fit.
3. Free demo: host the same file (for example on GitHub Pages). The **Try a sample brief** button shows the full report without the buyer's own document.

## Tests

```
cd tools/brief-checker/test
python3 make_test_docs.py   # builds clean.docx and bad.docx (needs python-docx)
node run.js                 # needs Playwright
```
