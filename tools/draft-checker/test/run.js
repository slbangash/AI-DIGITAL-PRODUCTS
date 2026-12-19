// Browser test for the Legal Draft Checker.
// Usage: python3 make_test_docs.py && node run.js   (needs python-docx and Playwright)
const path = require("path");
const assert = require("assert");
const { chromium } = require("playwright");

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto("file://" + path.resolve(__dirname, "../index.html"));

  const report = () => page.evaluate(() => ({
    verdict: document.getElementById("verdict").innerText,
    cites: [...document.querySelectorAll("#citations tbody tr")].map((tr) => tr.children[0].innerText + " => " + tr.children[1].innerText.split("\n")[0]),
    findings: [...document.querySelectorAll(".finding .t")].map((t) => t.innerText),
  }));
  const load = async (file) => {
    await page.click("#again");
    await page.setInputFiles("#file", path.join(__dirname, file));
    await page.waitForSelector("#report:not(.hidden)");
    return report();
  };

  // 1. Sample brief: every planted mistake is caught.
  await page.click("#sample");
  let r = await report();
  assert.match(r.verdict, /NOT READY/i);
  const f = r.findings.join("\n");
  for (const re of [/placeholder/, /not stated as a question/, /no reference to the record/, /not in the List of Authorities/, /S\.C\.M\.R\./, /Isl\./, /dd\.mm\.yyyy/, /enrolment/, /CPC/]) assert.match(f, re);

  // 2. A correctly drafted .docx passes with no findings.
  r = await load("clean.docx");
  assert.match(r.verdict, /READY FOR YOUR FINAL CHECK/i, r.verdict);
  assert.deepStrictEqual(r.findings, []);
  assert.ok(r.cites.every((c) => /OK$/.test(c)), r.cites.join("\n"));

  // 3. The same .docx with three errors: exactly those are reported.
  r = await load("bad.docx");
  assert.deepStrictEqual(r.findings.length, 3, r.findings.join("\n"));
  assert.ok(r.cites.some((c) => c.startsWith("2016 PLD SC 808 => MUST FIX")));
  assert.ok(r.cites.some((c) => c.startsWith("CLC 2018 664 => MUST FIX")));

  // 4. Each sample is detected as its own type and its planted mistakes are caught.
  const samples = await page.evaluate(() => Object.fromEntries(Object.entries(SAMPLES).map(([k, t]) => {
    const r = DraftChecker.analyse(DraftChecker.paragraphsFromText(t), "auto");
    return [k, { type: r.type, findings: r.findings.map((f) => f.title).join("\n") }];
  })));
  for (const [k, v] of Object.entries(samples)) assert.strictEqual(v.type, k, `sample ${k} detected as ${v.type}`);
  assert.match(samples.plaint.findings, /Order VII Rule 1\(i\)/);
  assert.match(samples.plaint.findings, /Section 80/);
  assert.match(samples.plaint.findings, /Order VI Rule 15\(3\)/);
  assert.match(samples.notice.findings, /fourteen days/);
  assert.match(samples.notice.findings, /Mode of delivery/);
  assert.match(samples.affidavit.findings, /CNIC/);
  assert.match(samples.affidavit.findings, /concealed/);
  assert.match(samples.letter.findings, /Yours faithfully/);
  assert.match(samples.letter.findings, /Without prejudice/);

  // 5. Correctly drafted documents of each type raise no "Must fix" or "Should fix" findings.
  const CLEAN = {
    plaint: `IN THE COURT OF THE SENIOR CIVIL JUDGE, LAHORE
Civil Suit No. ______ of 2026
Muhammad Aslam son of Abdul Rashid, resident of House No. 14, Model Town, Lahore ...Plaintiff
Versus
Province of Punjab through the Secretary, Communication and Works Department, Lahore ...Defendant
SUIT FOR RECOVERY OF RS. 4,250,000
1. The Plaintiff completed road works for the Defendant under a contract dated 10.01.2025.
2. The Defendant has not paid Rs. 4,250,000 due under the final bill dated 15.06.2026.
3. Notice under Section 80 of the Code of Civil Procedure, 1908 ("CPC") was delivered to the Secretary on 01.08.2026 and two months have expired.
4. The cause of action arose on 30.06.2026 when the Defendant refused payment, and continues.
5. This Honourable Court has territorial and pecuniary jurisdiction as the contract was executed and performed at Lahore.
6. The suit is valued at Rs. 4,250,000 for the purposes of jurisdiction and court fee, and the requisite court fee has been affixed.
PRAYER
It is respectfully prayed that a decree for Rs. 4,250,000 with costs may be passed in favour of the Plaintiff.
VERIFICATION
Verified on oath at Lahore on 18.12.2026 that paras 1 to 4 are true to my own knowledge and paras 5 and 6 are based on information received and believed to be true.
Plaintiff`,
    notice: `LEGAL NOTICE
Through Registered Post A.D. and Courier
Dated: 10.12.2026
To
Mr. Kamran Butt, Chief Editor, City Voice, Office No. 5, Blue Area, Islamabad
Under instructions from and on behalf of my client, Dr. Sana Malik daughter of Tariq Malik, resident of Sector F-7/2, Islamabad, I address you as under:
1. On 01.12.2026 your website published an article titled "Fake doctor exposed" alleging that my client holds a forged degree. It came to my client's notice on 02.12.2026.
2. The allegation is false and defamatory.
3. You are hereby called upon to remove the article and publish an unconditional apology within 14 (fourteen) days of receipt of this notice.
4. My client intends to bring an action for defamation against you if you fail to comply, at your risk as to costs and consequences.
Ayesha Rahman
Advocate High Court
Copy kept in office for record.`,
    affidavit: `AFFIDAVIT
I, Farhan Ali son of Liaquat Ali, CNIC No. 35202-1234567-1, resident of Gulberg III, Lahore, do hereby solemnly affirm and declare on oath as under:
1. That I am the petitioner in the above titled petition.
2. That I received the impugned order on 08.01.2026.
VERIFICATION
Verified on oath at Lahore on 18.12.2026 that the contents of this affidavit are true and correct to the best of my knowledge and belief and nothing has been concealed therefrom.
DEPONENT
Attested by Oath Commissioner`,
    letter: `Our Ref: RA/2026/118
18.12.2026
The Manager, Accounts
Zenith Textiles (Private) Limited, Lahore
WITHOUT PREJUDICE
Subject: Outstanding invoices for November 2026
Dear Sir,
We write on behalf of our client regarding invoices nos. 2231 to 2236. Copies are attached herewith.
Our client is willing to accept a settlement of Rs. 1,800,000 if paid by 31.12.2026.
Yours faithfully,
Rahman & Associates
Encl.: Invoices 2231 to 2236`,
  };
  const cleanRes = await page.evaluate((C) => Object.fromEntries(Object.entries(C).map(([k, t]) => {
    const r = DraftChecker.analyse(DraftChecker.paragraphsFromText(t), "auto");
    return [k, { type: r.type, bad: r.findings.filter((f) => f.sev !== "note").map((f) => f.title) }];
  })), CLEAN);
  for (const [k, v] of Object.entries(cleanRes)) {
    assert.strictEqual(v.type, k, `clean ${k} detected as ${v.type}`);
    assert.deepStrictEqual(v.bad, [], `clean ${k}: ${v.bad.join("; ")}`);
  }

  assert.deepStrictEqual(errors, []);
  console.log("All Legal Draft Checker tests passed.");
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
