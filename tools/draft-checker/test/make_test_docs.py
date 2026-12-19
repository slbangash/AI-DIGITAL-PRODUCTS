from docx import Document
def build(path, paras, table=None, footnote_free=True):
    d=Document()
    for t,style in paras:
        d.add_paragraph(t, style=style) if style else d.add_paragraph(t)
    if table:
        tb=d.add_table(rows=len(table), cols=len(table[0]))
        for r,row in enumerate(table):
            for c,v in enumerate(row): tb.cell(r,c).text=v
    d.save(path)
clean=[("IN THE HIGH COURT OF SINDH, KARACHI",None),("Constitutional Petition No. D-1234 of 2026",None),
("XYZ (Private) Limited ...Petitioner",None),("Versus",None),("Federation of Pakistan ...Respondent",None),
("WRITTEN ARGUMENTS ON BEHALF OF THE PETITIONER",None),("Respectfully Sheweth:",None),
("A. Introduction","Heading 1"),("1. These written arguments are submitted against the order dated 15.03.2026 (Annex-A, p. 3).",None),
("B. Brief Facts","Heading 1"),("2. The Petitioner imported goods on 02.01.2026 and paid all duties levied on them in full (Annex-B, p. 7).",None),
("3. Limitation: the petition was filed within time, the order having been received on 16.03.2026 (Annex-A, p. 2).",None),
("C. Issues for Determination","Heading 1"),("4. The following questions arise for determination:",None),("(i) Whether the impugned order is without lawful authority?",None),
("D. Arguments","Heading 1"),("Issue (i): Whether the impugned order is without lawful authority?","Heading 2"),
("5. Authority. Mustafa Impex, Karachi v. Government of Pakistan (PLD 2016 SC 808), at para 12. See also ABC v. DEF, 2018 CLC 664 [Sindh], at para 9.",None),
("6. Answer to the other side. The learned counsel for the Respondent relies on GHI v. JKL, 2023 YLR 1261 [Lahore], at p. 1265, which is distinguishable.",None),
("E. Conclusion and Prayer","Heading 1"),("7. It is respectfully prayed that this Honourable Court may be pleased to set aside the impugned order.",None),
("Karachi, 18.12.2026",None),("Counsel for the Petitioner, Advocate High Court, Enrolment No. 12345",None),
("Annex: List of Authorities","Heading 1")]
table=[["No.","Authority","Citation","Para","Issue"],["1","Mustafa Impex v. Government of Pakistan","PLD 2016 SC 808","para 12","(i)"],
["2","ABC v. DEF","2018 CLC 664 [Sindh]","para 9","(i)"],["3","GHI v. JKL","2023 YLR 1261 [Lahore]","p. 1265","(i)"]]
build("clean.docx",clean,table)
bad=[(t.replace("PLD 2016 SC 808","2016 PLD SC 808").replace("2018 CLC 664 [Sindh]","CLC 2018 664").replace("15.03.2026","15/03/2026"),s) for t,s in clean]
build("bad.docx",bad,table)
