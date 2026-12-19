// Edit this file to set up the shop. No other file needs changing for day-to-day use.
window.SHOP = {
  brand: "YOUR BRAND",                       // publication brand, not your name as an advocate (see docs/bar-council-check.md)
  tagline: "Practical drafting resources for Pakistani law students and legal professionals",
  whatsapp: "923000000000",                  // international format, no + or spaces
  email: "orders@example.com",
  payment: [
    { method: "Bank transfer (IBAN)", details: "Account title: YOUR NAME · IBAN: PK00XXXX0000000000000000 · Bank: YOUR BANK" },
    { method: "JazzCash / Easypaisa", details: "Mobile account: 0300-0000000 · Title: YOUR NAME" }
  ],
  products: [
    {
      id: "brief-kit",
      title: "Brief Drafting Kit",
      price: 2500,
      format: "Word (.docx) + PDF",
      summary: "Editable templates for written arguments, a citation style guide (PLD, SCMR, CLC, YLR) and pre-filing checklists.",
      includes: ["Written arguments template", "Citation style guide", "Pre-filing checklist", "Issue-by-issue drafting worksheet"]
    },
    {
      id: "brief-checker",
      title: "Brief Checker (offline app)",
      price: 2000,
      format: "Single HTML file: opens in any browser, works offline",
      summary: "Checks your written arguments before filing: citation format (PLD, SCMR, CLC, YLR, MLD, PCr.LJ), structure, dates and the pre-filing checklist. Your files never leave your computer.",
      includes: ["Citation format checks with suggested corrections", "Structure check against the written-arguments template", "Automatic pre-filing checklist", "Printable report"]
    },
    {
      id: "limitation-guide",
      title: "Limitation Periods Quick Reference",
      price: 1500,
      format: "PDF",
      summary: "A desk reference to common limitation periods under the Limitation Act 1908, arranged by type of proceeding.",
      includes: ["Tables by Article", "Worked computation examples", "Exclusion and condonation notes"]
    },
    {
      id: "student-pack",
      title: "Law Student Moot & Research Pack",
      price: 1200,
      format: "Word (.docx) + PDF",
      summary: "Templates and guides for memorials, case notes and research memos, written for LLB students.",
      includes: ["Memorial template", "Case-note template", "Research memo structure", "Citation guide"]
    }
  ]
};
