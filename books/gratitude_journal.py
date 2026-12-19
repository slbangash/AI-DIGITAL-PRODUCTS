"""90-Day Gratitude & Reflection Journal: 6 x 9 in paperback, for Muslim readers.
Run: python3 gratitude_journal.py  -> out/gratitude-journal-interior.pdf, out/gratitude-journal-cover.pdf"""
from lib import render, page, blank, cover, svg, AUTHOR, esc

PROMPTS = [
    "What small thing made today easier than it could have been?",
    "Who has shown me patience recently, and how can I thank them?",
    "What is one blessing I usually forget to notice?",
    "What did I learn today, about the world or about myself?",
    "Which part of my body served me well today?",
    "What difficulty from the past am I now grateful for?",
    "What is something in my home I am thankful to have?",
    "Who taught me something important when I was young?",
    "What did I eat today, and who made it possible?",
    "What is one thing I can forgive today, even partly?",
    "When did I feel calm today? What was happening?",
    "What skill do I have that once seemed impossible?",
    "Who would I like to make a dua for today, and why?",
    "What worry turned out smaller than I feared?",
    "What made me smile or laugh today?",
    "What is one good habit I am building?",
    "Which person makes my life lighter just by being in it?",
    "What do I have now that I once prayed for?",
    "What part of nature did I notice today?",
    "What is one way I was helped without asking?",
    "What does a good day look like for me, honestly?",
    "What did I do today that my future self will thank me for?",
    "What is a memory that still makes me feel warm?",
    "What am I learning to let go of?",
    "Who depends on me, and how can I serve them better?",
    "What words do I need to hear today? Write them to yourself.",
    "What is something I own that I can share or give away?",
    "Where did I see mercy today, given or received?",
    "What am I proud of this week, however small?",
    "If today was my last ordinary day, what would I be grateful for?",
]

WEEKLY = [
    "The best moment of this week was…",
    "Something that was hard, and what it taught me…",
    "A person I want to thank, and what I will say…",
    "One thing I will do differently next week…",
]

CSS = """
body { font-family: Lora, serif; color: #222; }
h1 { font-weight: 600; font-size: 22pt; margin: 0 0 6px; }
h2 { font-weight: 600; font-size: 14pt; margin: 0 0 4px; }
.lbl { font-size: 9.5pt; font-weight: 600; text-transform: uppercase; letter-spacing: .08em; color: #555; margin: 14px 0 2px; }
.prompt { font-style: italic; font-size: 11pt; margin: 10px 0 2px; }
.ln { border-bottom: 1px solid #aaa; height: 28px; }
.num { display: inline-block; width: 16px; font-size: 10pt; color: #777; }
.row { display: flex; justify-content: space-between; align-items: flex-end; font-size: 10pt; }
.chk { display: inline-block; width: 11px; height: 11px; border: 1px solid #555; border-radius: 2px; margin: 0 3px 0 8px; vertical-align: -1px; }
.mood span { display: inline-block; width: 22px; height: 22px; border: 1px solid #777; border-radius: 50%; margin-left: 6px; text-align: center; font-size: 9pt; line-height: 21px; }
.orn { text-align: center; color: #9a7b3c; letter-spacing: .4em; font-size: 10pt; }
p { font-size: 10.5pt; line-height: 1.55; }
"""


def lines(n, numbered=False):
    return "".join(f'<div class="ln">{f"<span class=num>{i + 1}.</span>" if numbered else ""}</div>' for i in range(n))


def day_page(d):
    prompt = PROMPTS[(d - 1) % len(PROMPTS)]
    prayers = "".join(f'<span class="chk"></span>{p}' for p in ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"])
    return page(f"""
      <div class="row"><h2>Day {d}</h2><span>Date: ____________________</span></div>
      <div class="lbl">Today I am grateful for</div>{lines(3, True)}
      <div class="prompt">{esc(prompt)}</div>{lines(6)}
      <div class="lbl">One kindness: done or planned</div>{lines(1)}
      <div class="lbl">Today's dua</div>{lines(3)}
      <div class="lbl">Salah</div><div style="font-size:9.5pt">{prayers}</div>
      <div class="row mood" style="margin-top:12px"><span style="border:0;width:auto">How I feel</span>
        <div>{"".join(f"<span>{i}</span>" for i in range(1, 6))}</div></div>
    """)


def week_page(w):
    body = "".join(f'<div class="prompt">{esc(q)}</div>{lines(4)}' for q in WEEKLY)
    return page(f'<div class="orn">✦ ✦ ✦</div><h1 style="text-align:center">Week {w} Reflection</h1>{body}'
                f'<div class="lbl">Rate this week</div><div class="row mood"><span style="border:0;width:auto">1 = hard · 5 = wonderful</span><div>{"".join(f"<span>{i}</span>" for i in range(1, 6))}</div></div>')


def build():
    pages = [
        page(f'<div class="center" style="height:100%"><div class="orn">✦ ✦ ✦</div><h1 style="font-size:28pt;margin-top:20px">90 Days of<br>Gratitude</h1>'
             f'<div style="font-style:italic;font-size:13pt;margin-top:8px">A Reflection Journal for the Muslim Heart</div>'
             f'<div style="margin-top:60px;font-size:11pt">This journal belongs to</div><div class="ln" style="width:3.2in;margin-top:20px"></div></div>', "nonum"),
        page(f'<div style="position:absolute;bottom:0;font-size:8.5pt;line-height:1.5">© {AUTHOR}. All rights reserved.<br>'
             'No part of this journal may be reproduced without permission, except for personal use.<br>'
             'This journal is for personal reflection. It is not a substitute for professional or religious guidance.</div>', "nonum"),
        page("""<h1>How to use this journal</h1>
          <p>Gratitude is noticing. This journal gives you ninety days of small pages, one for each day, so that noticing becomes a habit.</p>
          <p><b>Each day</b> (five minutes is enough): write three things you are grateful for, answer the day's question, note one kindness,
          and write a dua in your own words, for yourself or for someone else. Tick the prayers you offered, and circle how you feel.</p>
          <p><b>Every seventh day</b> there is a reflection page. Read back over the week before you write.</p>
          <p><b>If you miss a day,</b> do not go back and fill it in from guilt. Simply continue. The journal is a companion, not a test.</p>
          <p>The questions repeat every thirty days. You will answer them differently the second and third time, and noticing that change is part of the journey.</p>
          <div class="orn" style="margin-top:30px">✦</div>"""),
        page("""<h1>Before you begin</h1>
          <div class="prompt">Why did I pick up this journal?</div>""" + lines(5) +
             """<div class="prompt">What I hope will be different after 90 days:</div>""" + lines(5) +
             """<div class="prompt">Three blessings I am sure of today:</div>""" + lines(3, True)),
    ]
    for d in range(1, 91):
        pages.append(day_page(d))
        if d % 7 == 0:
            pages.append(week_page(d // 7))
    pages.append(page("""<div class="orn">✦ ✦ ✦</div><h1 style="text-align:center">After 90 Days</h1>
        <div class="prompt">Read your first week again. What has changed?</div>""" + lines(6) +
        """<div class="prompt">The blessing I noticed most often:</div>""" + lines(3) +
        """<div class="prompt">What I want to keep doing:</div>""" + lines(4)))
    for _ in range(3):
        pages.append(page('<h2>Notes</h2>' + lines(22)))
    pdf = render(pages, "gratitude-journal-interior", size=(6, 9), margin=0.6, css=CSS, page_numbers=False)

    gold = "#d8b45f"
    orn = svg(300, 60, "".join(f'<circle cx="{150 + dx}" cy="30" r="{r}" fill="{gold}"/>' for dx, r in [(-60, 3), (-30, 4), (0, 6), (30, 4), (60, 3)])
              + f'<line x1="10" y1="30" x2="80" y2="30" stroke="{gold}" stroke-width="1.5"/><line x1="220" y1="30" x2="290" y2="30" stroke="{gold}" stroke-width="1.5"/>', 'width="2.6in"')
    frame = f'border:2px solid {gold};position:absolute;inset:.35in;outline:1px solid {gold};outline-offset:-8px'
    front = f"""<div style="{frame}"></div>
      <div style="position:absolute;left:0;right:0;top:2.3in;text-align:center;font-family:Lora,serif">
        <div style="display:flex;justify-content:center">{orn}</div>
        <div style="font-size:15pt;letter-spacing:.25em;color:{gold};margin-top:10px">90 DAYS OF</div>
        <div style="font-size:42pt;font-weight:600;line-height:1.05">Gratitude</div>
        <div style="font-style:italic;font-size:13pt;margin-top:12px">A Reflection Journal<br>for the Muslim Heart</div>
        <div style="display:flex;justify-content:center;margin-top:14px">{orn}</div></div>
      <div style="position:absolute;left:0;right:0;bottom:.75in;text-align:center;font-family:Lora,serif;font-size:11pt;letter-spacing:.15em">{AUTHOR}</div>"""
    back = f"""<div style="padding:.85in .7in;font-family:Lora,serif;font-size:11pt;line-height:1.55">
      <div style="font-size:16pt;font-weight:600;margin-bottom:12px">Five minutes a day. Ninety days. A more grateful heart.</div>
      <p>Each day has space for three blessings, a guided question, one act of kindness, your own dua, and a simple salah tracker.</p>
      <ul style="padding-left:18px"><li>90 daily pages with 30 rotating prompts</li><li>13 weekly reflection pages</li>
      <li>Before-and-after pages to see how far you have come</li><li>Calm, uncluttered design</li></ul>
      <p style="color:{gold}">A thoughtful gift for Ramadan, Eid, or any new beginning.</p></div>"""
    cov = cover("gratitude-journal-cover", pdf, (6, 9), front, back, bg="#1f3b4d", fg="#f6f0e2")
    return pdf, cov


if __name__ == "__main__":
    pdf, (c, n, spine, size) = build()
    print(pdf, n, "pages; cover", c, f"{size[0]:.3f}x{size[1]:.3f}in spine {spine:.3f}")
