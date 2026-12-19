# Legal Draft Checker

A single HTML file that checks legal documents before they are filed or sent. It detects the type of document automatically; the user can also choose the type or change it on the report.

**Privacy:** everything runs in the buyer's browser. Documents are never uploaded, and the file works offline. It needs a current browser (Chrome, Edge, Firefox or Safari from 2023 on). It reads Word (.docx) and plain-text files, or pasted text.

## Document types and what each is checked against

| Type | Source of the rules | Main checks |
|---|---|---|
| Written arguments | Brief Drafting Kit (`products/brief-drafting-kit/src`) | Heading, six template sections in order, issues as questions answered under their own headings, record references, annexures, List of Authorities, binding authorities first, prayer, signature, 29-item pre-filing checklist |
| Plaint | Order VII Rules 1 and 2, Order VI Rule 15 and Section 80, CPC | Court; parties' names, descriptions and residences; cause of action and when it arose; jurisdiction; relief; valuation for jurisdiction and court fee; precise amount in money suits; verification by numbered paragraphs with date and place; Section 80 statement in suits against the Government |
| Legal notice | General practice; Section 80 CPC; Section 8 Defamation Ordinance 2002 | Heading, date, mode of delivery, addressee, client, numbered facts, demand, time limit, consequence, signature. Notices to the Government: addressee, contents and the two-month wait. Defamation notices: at least fourteen days, matter specified, intention to sue |
| Affidavit | General practice | Deponent's name, parentage, CNIC (xxxxx-xxxxxxx-x) and address; words of oath; numbered first-person paragraphs; "true and correct … nothing concealed"; place and date; DEPONENT line; attestation |
| Letter | General practice | Date, reference, addressee, subject, salutation and matching closing, signature, enclosures listed, "Without prejudice" on settlement correspondence |
| Other document | — | Shared checks only |

**Shared checks (every type):** citations in PLD, SCMR, CLC, YLR, MLD and PCr.LJ (plus PLJ, CLD, PTD and PLC), with corrections suggested; dates in dd.mm.yyyy; template placeholders left in; CPC, Cr.P.C., PPC and QSO used before they are defined; "Vs." in case names; unreported judgments without court and date.

The statutory wording of Order VII Rule 1, Order VI Rule 15 and Section 80 CPC, and Section 8 of the Defamation Ordinance 2002, was checked against the statute text on 19.12.2026. Recheck them for amendments before each release.

It checks form only. It does not check whether the facts are true, whether an authority is correct or still good law, or whether a provision applies to the case.

## Web app

The same `index.html` runs as an installable web app when it is served from a website. It adds a manifest, icons and offline support (`manifest.webmanifest`, `sw.js`, `icons/`), and an **Install app** button. On iPhone it shows how to add it to the Home Screen. Opened as a downloaded file, it stays a plain page, so the file you sell still works on its own.

**Hosting (free, GitHub Pages):** `.github/workflows/pages.yml` tests the checker and publishes the shop at the site root and this app at `/checker/` on every push to `main`. One-time setup: in the repository on GitHub, go to **Settings > Pages > Build and deployment > Source** and choose **GitHub Actions**. The address will be `https://slbangash.github.io/AI-DIGITAL-PRODUCTS/checker/` (or your own domain, set on the same page).

To build the site locally: `scripts/build-site.sh` (output in `_site/`). When you change `index.html`, bump `VERSION` in `sw.js` so installed copies update.

## Selling it

1. Set `BRAND` near the top of the script in `index.html`.
2. Deliver `index.html` to buyers by email, the same way as the kit. It is listed in `site/config.js` and `shopify/products.csv` (as a draft) at PKR 2,000. Change the price as you see fit.
3. Free demo: host the same file (for example on GitHub Pages). **Try a sample** shows a full report for the selected document type.

## Tests

```
cd tools/draft-checker/test
python3 make_test_docs.py   # builds clean.docx and bad.docx (needs python-docx)
node run.js                 # needs Playwright
```

The tests check that every sample is detected as the right type, that its planted mistakes are found, and that a correctly drafted document of each type raises no "Must fix" or "Should fix" findings.
