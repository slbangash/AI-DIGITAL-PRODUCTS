// Browser test for the Brief Checker.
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

  assert.deepStrictEqual(errors, []);
  console.log("All Brief Checker tests passed.");
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
