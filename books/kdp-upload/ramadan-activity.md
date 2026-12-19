# KDP upload sheet: My Ramadan & Eid Activity Book (paperback)

Files (rebuild with `python3 books/ramadan_activity.py` after changing `AUTHOR` in `books/lib.py`):
- Interior: `books/out/ramadan-activity-interior.pdf`: 37 pages, 8.5 × 11 in, no bleed, all fonts embedded
- Cover: `books/out/ramadan-activity-cover.pdf`: 17.333 × 11.25 in full wrap, spine 0.083 in (37 pages, white paper; no spine text, as KDP requires for thin books)

**Timing:** Ramadan 2027 is expected to start on about 8–9 February. Publish by **late December** so the book is live and indexed before January searches rise.

## Page 1: Paperback details
| Field | Enter |
|---|---|
| Language | English |
| Book title | My Ramadan & Eid Activity Book |
| Subtitle | Colouring, Mazes, Word Search, Dot-to-Dot and a 30-Day Good Deeds Tracker for Muslim Kids Ages 5–9 |
| Series | leave blank |
| Author | your name or pen name, exactly as on the cover |
| Description | see below |
| Publishing rights | I own the copyright and I hold the necessary publishing rights |
| Primary audience | Sexually explicit: **No**. Reading age: **5 to 9** |
| Primary marketplace | Amazon.com |
| Categories | Children's Books › Religions › Islam; Children's Books › Activities, Crafts & Games › Activity Books; Children's Books › Holidays & Celebrations › Other Holidays (if offered) |
| Keywords (7 boxes) | ramadan activity book for kids · eid gifts for kids · muslim kids books · ramadan colouring book · islamic activity book · ramadan good deeds tracker · eid activity book |
| Release | Release my book for sale now |

**Description:**
> A month of fun, kindness and colour for Muslim kids.
>
> Inside this Ramadan and Eid activity book, children will:
> • track 30 days of good deeds and set their Ramadan goals
> • colour a mosque, lanterns, star patterns and Eid gifts
> • solve five mazes, from easy to super tricky
> • find words in five Ramadan and Eid word searches (answers included)
> • join the dots to reveal a mosque and a star
> • watch the moon each night, fill a kindness jar, and plan their iftar plate and Eid day
> • make a cut-out Eid card to give to someone they love
>
> 37 pages, 8.5 × 11 in. A perfect gift for Ramadan, Eid, or a Ramadan basket.

## Page 2: Paperback content
| Field | Enter |
|---|---|
| ISBN | Get a free KDP ISBN |
| Print options | Black & white interior, white paper · Trim 8.5 × 11 in · **No bleed** · Cover finish: **Glossy** |
| Manuscript | upload `ramadan-activity-interior.pdf` |
| Cover | "Upload a cover you already have" → `ramadan-activity-cover.pdf` |
| AI-generated content | **Yes**. Text: AI-generated (drafted with AI, then edited). Images: AI-generated (line art drawn by code written with AI). |
| Book Previewer | launch it and fix anything it flags |

## Page 3: Rights & pricing
| Field | Enter |
|---|---|
| Territories | All territories |
| Price | **$7.99** (US). Let KDP convert the other marketplaces, then round them, e.g. £6.99, €7.99. |
| Expanded distribution | Off |

Royalty: 60% of list price minus printing cost. KDP shows both when you enter the price. *My estimate, unverified:* about $2–2.80 a copy at $7.99, depending on KDP's current printing cost for 8.5 × 11 books.

## Points to check
1. **Cover size:** check it in KDP's cover calculator (8.5 × 11, white paper, 37 pages). If the spine differs, change `PAPER_IN_PER_PAGE` in `lib.py` and rebuild.
2. **Word lists:** these are kid-friendly English words, including SAMOSA, PAKORA and SEWAIYAN. Change any that don't suit your audience in `ramadan_activity.py` (WORDS_1 to WORDS_5) and rebuild; the answers page updates automatically.
3. **Eid card page:** the back of the Eid card page is left blank on purpose, so cutting out the card doesn't spoil another activity.
4. **After it is live:** ask 5–10 families to leave honest reviews. Don't offer anything in return, which is against Amazon's rules.
