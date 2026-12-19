# KDP upload sheet: My First Urdu Alphabet (paperback)

Files (rebuild with `python3 books/urdu_alphabet.py` after changing `AUTHOR` in `books/lib.py`):
- Interior: `books/out/urdu-alphabet-interior.pdf`: 81 pages, 8.5 × 11 in, no bleed, all fonts embedded
- Cover: `books/out/urdu-alphabet-cover.pdf`: 17.432 × 11.25 in full wrap, spine 0.182 in (81 pages, white paper)

## Page 1: Paperback details
| Field | Enter |
|---|---|
| Language | **English** (see note on Urdu below) |
| Book title | My First Urdu Alphabet |
| Subtitle | Trace, Write and Colour All 37 Letters: Urdu Haroof-e-Tahaji Workbook for Kids Ages 3–6 |
| Series | leave blank (or "Little Urdu Learners", Book 1, if you plan more) |
| Edition number | leave blank |
| Author | your name or pen name, exactly as on the cover |
| Description | see below |
| Publishing rights | I own the copyright and I hold the necessary publishing rights |
| Primary audience | Sexually explicit: **No**. Reading age: **3 to 6** |
| Primary marketplace | Amazon.com |
| Categories | Children's Books › Education & Reference › Language › Foreign Language; Children's Books › Activities, Crafts & Games › Coloring (KDP lets you pick up to 3) |
| Keywords (7 boxes) | urdu alphabet book for kids · urdu tracing workbook · learn urdu for children · haroof e tahaji · urdu handwriting practice · pakistani kids books · urdu colouring book |
| Release | Release my book for sale now |

**Description:**
> Help your child learn every letter of the Urdu alphabet, from alif to bari yay.
>
> Each of the 37 letters has its own page with:
> • a big outline letter to colour
> • dotted letters to trace, written right to left as Urdu is
> • a picture word that uses the letter, with its English meaning
> • a box to draw the word
>
> Letter pages are printed on one side only, so crayons and markers won't spoil the next letter. Includes a full alphabet chart and a certificate of completion.
>
> A gentle first step into Urdu for Pakistani and Urdu-speaking families at home and abroad.

## Page 2: Paperback content
| Field | Enter |
|---|---|
| ISBN | Get a free KDP ISBN |
| Publication date | leave blank |
| Print options | Black & white interior, white paper · Trim 8.5 × 11 in · **No bleed** · Cover finish: **Glossy** (brighter for kids' books) |
| Manuscript | upload `urdu-alphabet-interior.pdf` |
| Cover | "Upload a cover you already have" → `urdu-alphabet-cover.pdf` |
| AI-generated content | **Yes**. Text: AI-generated (drafted with AI, then edited). Images: AI-generated (the line art is drawn by code written with AI). Disclosure doesn't block publishing. |
| Book Previewer | launch it and fix anything it flags before approving |

## Page 3: Rights & pricing
| Field | Enter |
|---|---|
| Territories | All territories |
| Primary marketplace | Amazon.com |
| Price | **$7.99**. KDP shows the printing cost and your royalty when you type it in. |
| Expanded distribution | Off for now (lower royalty; turn on later if wanted) |

Rough royalty at $7.99 (unverified, KDP shows the real figure): 60% × $7.99 − printing cost of about $2 = **about $2.80 per copy**.

## Points to check
1. **Language.** Urdu is not on KDP's supported-languages list, and PDF uploads are only accepted for English and some European languages ([KDP: Book Supported Languages](https://kdp.amazon.com/en_US/help/topic/G200673300)). The written content of this book (title, instructions, meanings) is English, with Urdu letters as the subject, so select **English**. *Inference, not confirmed:* KDP's review may still query the Urdu text. If that happens, reply that it is an English-language workbook teaching the Urdu alphabet.
2. **Reading direction.** Leave it at left-to-right. The book binds and opens like an English book.
3. **Example words** (please check as a fluent reader): ث ثمر (fruit), ذ ذائقہ (taste; its draw box says "Draw a food you love the taste of"), ض ضعیف (old person), ظ ظروف (dishes), ژ ژالہ (hail), ی یاقوت (ruby). ڑ, ھ and ے use پہاڑ, بھالو and پتے because they don't begin words. ء (hamza) is not included as a letter.
4. **Cover size.** Check it in KDP's cover calculator (8.5 × 11, white paper, 81 pages). If the spine differs, change `PAPER_IN_PER_PAGE` in `lib.py` and rebuild.
5. **Proof copy.** Order one author copy if shipping to you is affordable, and check that the dotted letters print clearly.
