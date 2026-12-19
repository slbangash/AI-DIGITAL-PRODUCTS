"""Competitive Exam Study Planner (CSS, PMS & more): printable PDF in A4 and US Letter, for Etsy/own shop.
Run: python3 study_planner.py -> out/study-planner-A4.pdf, out/study-planner-Letter.pdf"""
from lib import render, page, esc, AUTHOR

ACC = "#2f5d8a"
CSS = f"""
h1 {{ font-size: 22pt; font-weight: 600; color: {ACC}; margin: 0 0 4px; }}
.sub {{ font-size: 10pt; color: #555; margin: 0 0 10px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 9.5pt; }}
th {{ background: {ACC}; color: #fff; font-weight: 500; padding: 5px 4px; text-align: left; }}
td {{ border: 1px solid #b8c4d0; height: var(--rh, 26px); padding: 2px 4px; }}
.f {{ border-bottom: 1px solid #999; height: 26px; font-size: 10pt; color: #555; padding-top: 8px; }}
.two {{ display: flex; gap: 14px; }} .two > div {{ flex: 1; }}
.lbl {{ font-size: 10pt; font-weight: 600; color: {ACC}; margin: 10px 0 3px; text-transform: uppercase; letter-spacing: .05em; }}
.chk {{ display: inline-block; width: 11px; height: 11px; border: 1px solid #555; margin-right: 6px; }}
"""


def table(cols, rows, widths=None, rh=26):
    w = widths or [""] * len(cols)
    head = "".join(f'<th style="width:{x}">{esc(c)}</th>' for c, x in zip(cols, w))
    body = "".join("<tr>" + "<td></td>" * len(cols) + "</tr>" for _ in range(rows))
    return f'<table style="--rh:{rh}px"><tr>{head}</tr>{body}</table>'


def fields(names):
    return "".join(f'<div class="f">{esc(n)}</div>' for n in names)


def lines(n):
    return '<div class="f"></div>' * n


def pages(rows):
    P = []
    P.append(page(f"""<div class="center" style="height:100%">
        <div style="font-size:13pt;letter-spacing:.3em;color:{ACC}">COMPETITIVE EXAM</div>
        <div style="font-size:40pt;font-weight:700;line-height:1.05;margin:6px 0">Study Planner</div>
        <div style="font-size:14pt">CSS · PMS · PPSC · FPSC · and more</div>
        <div style="width:60%;margin-top:60px">{fields(["Name", "Exam", "Exam date", "Roll no."])}</div></div>""", "nonum"))
    P.append(page(f"""<h1>How to use this planner</h1>
        <p style="font-size:11pt;line-height:1.6">1. Fill in <b>My Exam</b> and list every paper on the <b>Subjects</b> page.<br>
        2. Break each subject into topics on a <b>Syllabus Tracker</b> page (print one per subject).<br>
        3. Plan each month on the <b>Monthly</b> page, then each week and day.<br>
        4. Log every past paper and mock test, and record your mistakes. Revising mistakes is the fastest way to raise marks.<br>
        5. Use the <b>Revision Schedule</b> to come back to each topic after 1 day, 1 week and 1 month.</p>
        <p style="font-size:11pt">Print only the pages you need, as many times as you need. For personal use only.</p>
        <p style="font-size:9pt;color:#777;margin-top:40px">© {AUTHOR}. Not affiliated with FPSC, PPSC or any examining body. Check the official syllabus and rules for your exam.</p>"""))
    P.append(page(f"""<h1>My Exam</h1>{fields(["Exam name", "Conducting body", "Application deadline", "Exam date(s)", "Exam centre", "Admit card collected? ☐"])}
        <div class="lbl">Why I am taking this exam</div>{lines(4)}
        <div class="lbl">My target</div>{lines(2)}
        <div class="lbl">Days to go: count down</div>
        <table style="--rh:30px"><tr>{"".join(f"<th>{n}</th>" for n in ["120", "90", "60", "30", "14", "7", "1"])}</tr><tr>{"<td></td>" * 7}</tr></table>"""))
    P.append(page(f'<h1>Subjects &amp; Papers</h1><p class="sub">List every compulsory and optional paper, with marks and your confidence today (1–5).</p>'
                  + table(["Subject / paper", "Compulsory / optional", "Marks", "Confidence", "Priority"], rows, ["40%", "20%", "12%", "14%", "14%"])))
    P.append(page(f'<h1>Syllabus Tracker</h1><div class="f">Subject:</div><p class="sub">Tick each stage as you finish it.</p>'
                  + table(["Topic", "Read", "Notes", "Rev 1", "Rev 2", "Past Qs"], rows, ["50%", "10%", "10%", "10%", "10%", "10%"])))
    cal = "".join("<tr>" + "<td></td>" * 7 + "</tr>" for _ in range(6))
    P.append(page(f"""<h1>Month: ________________</h1><table style="--rh:{rows * 5.5:.0f}px"><tr>{"".join(f"<th>{d}</th>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])}</tr>{cal}</table>
        <div class="lbl">Goals this month</div>{lines(3)}"""))
    days = "".join(f'<div style="border:1px solid #b8c4d0;padding:4px 6px;height:{rows * 9.4:.0f}px"><b style="color:{ACC}">{d}</b></div>' for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"])
    P.append(page(f"""<h1>Week of ________________</h1><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">{days}
        <div style="border:1px solid #b8c4d0;padding:4px 6px;height:{rows * 9.4:.0f}px"><b style="color:{ACC}">Sunday</b></div>
        <div style="border:1px solid #b8c4d0;padding:4px 6px;height:{rows * 9.4:.0f}px"><b style="color:{ACC}">Top 3 this week</b><br>☐<br><br>☐<br><br>☐</div></div>"""))
    hours = "".join(f'<tr><td style="width:14%;color:#555">{h}</td><td></td></tr>' for h in
                    ["6 am", "7 am", "8 am", "9 am", "10 am", "11 am", "12 pm", "1 pm", "2 pm", "3 pm", "4 pm", "5 pm", "6 pm", "7 pm", "8 pm", "9 pm", "10 pm", "11 pm"])
    P.append(page(f"""<h1>Daily Plan</h1><div class="two"><div class="f">Date:</div><div class="f">Hours studied:</div></div>
        <div class="two" style="margin-top:8px"><div><table style="--rh:{rows * 1.9:.0f}px"><tr><th>Time</th><th>Task</th></tr>{hours}</table></div>
        <div><div class="lbl">Must do today</div>{"".join('<div class="f"><span class="chk"></span></div>' for _ in range(8))}
        <div class="lbl">Newspaper / current affairs</div>{lines(9)}<div class="lbl">Vocabulary</div>{lines(8)}</div></div>"""))
    P.append(page(f'<h1>Past Paper Log</h1>' + table(["Paper", "Year", "Date tried", "Time taken", "Score / self-grade", "Weak area"], rows,
                                                     ["22%", "10%", "14%", "14%", "16%", "24%"])))
    P.append(page(f'<h1>Mock Test Scores</h1>' + table(["Test", "Date", "Subject", "Score", "Out of", "%", "Next step"], rows,
                                                       ["18%", "12%", "18%", "10%", "10%", "8%", "24%"])))
    P.append(page(f'<h1>Mistake Log</h1><p class="sub">Write the mistake, why it happened, and the correct answer. Re-read this every week.</p>'
                  + table(["Date", "Topic", "My mistake", "Why", "Correct answer"], rows, ["11%", "16%", "25%", "18%", "30%"])))
    P.append(page(f'<h1>Revision Schedule</h1><p class="sub">Revise each topic 1 day, 7 days and 30 days after first study.</p>'
                  + table(["Topic", "First studied", "+1 day", "+7 days", "+30 days"], rows, ["36%", "16%", "16%", "16%", "16%"])))
    P.append(page(f'<h1>Essay Practice</h1>' + table(["Date", "Essay topic", "Time", "Words", "Feedback / to improve"], rows, ["11%", "35%", "10%", "10%", "34%"])))
    P.append(page(f'<h1>Current Affairs Notes</h1><div class="f">Topic:</div><div class="two"><div><div class="lbl">Key facts &amp; dates</div>{lines(17)}</div>'
                  f'<div><div class="lbl">Arguments / analysis</div>{lines(17)}</div></div><div class="lbl">Possible exam question</div>{lines(3)}'
                  f'<div class="lbl">Sources</div>{lines(2)}'))
    habit = "".join(f'<tr><td style="width:26%"></td>{"<td></td>" * 31}</tr>' for _ in range(22))
    P.append(page(f"""<h1>Habit Tracker</h1><div class="f">Month:</div>
        <table style="--rh:{rows + 4}px;font-size:7pt"><tr><th>Habit</th>{"".join(f"<th style='padding:3px 0;text-align:center'>{i}</th>" for i in range(1, 32))}</tr>{habit}</table>
        <div class="lbl">Ideas</div><p style="font-size:10pt">Wake by 6 · 6 hours study · Newspaper read · 10 new words · One past question · Exercise · Salah on time · Phone off after 10</p>"""))
    P.append(page(f'<h1>Notes</h1>{lines(rows + 6)}'))
    return P


if __name__ == "__main__":
    for name, size, rows in [("A4", (8.27, 11.69), 24), ("Letter", (8.5, 11), 22)]:
        pdf = render(pages(rows), f"study-planner-{name}", size=size, margin=0.5, css=CSS)
        print(pdf)
