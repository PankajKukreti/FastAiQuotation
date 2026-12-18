# Slide notes format and AI prompt (v5.5)

## Use any AI to write a deck
Copy the prompt below (it's also behind **New deck › Copy prompt** in the tool) into ChatGPT, Gemini, Claude or any AI. It asks for your notes and the slide count, shows what it understood, asks at most 3 questions, then writes slide notes. Paste them into **New deck › box 2 › Import**.

You can also type the notes yourself. Labels are forgiving: small typos (Smal:, Larg:) and other names (Company:, Paragraph:, Bullet:) are understood.

## Just one more slide
Ask any AI: *"Using NOTES_FORMAT.md, write SLIDE n · TEXT about …"* and paste the result into New deck. (To add it to an existing deck, import it, then copy the slide's text across, or use + New slide and type.)

## Quick reference
| Line | Goes to |
|---|---|
| `SLIDE n · COVER/TEXT/STEPS/LIST/PRICE/TIMELINE/PHOTOS/THANKS` | starts a slide |
| `Client:` `Event:` `Line:` | cover: big title, line above, line below |
| `Small:` `Large:` | left column headings |
| `Para:` | paragraph |
| `Sub:` / `Group:` | sub-heading (then `- item` lines) |
| `- item` | bullet (also *, •, 1.) |
| `Step: title \| one line` | numbered step |
| `Row: service \| price` | price table row (leave price blank → ₹00,000) |
| `Total: auto` | Total strip, added up automatically |
| `Advance:` `Excluded:` `Fine print:` | grey fine-print strip (your standard fine print always stays) |
| `Point: stage \| when \| date \| now` | timeline point ("now" = We are here) |
| `Photo:` | photo box with this description |
| `Remember:` | yellow box at the bottom |

Anything else is kept as text and marked red so you can check it.

## The prompt
```
FASTAIQUOTATION — SLIDE NOTES PROMPT (v5.5)

Ignore everything earlier in this chat. You help me turn my notes into slide notes for my fixed slide template. You never design.

STEP 1 — ASK ME ONLY TWO THINGS, then wait:
1. "Paste your conversation summary or notes."
2. "How many slides? (max 10, or say 'you suggest')"

STEP 2 — FROM MY SUMMARY, FIND THESE YOURSELF:
1. Client (name, event or project)
2. Deadline (event date, when everything must be ready)
3. What they want (services, items, quantities, options)
4. Finance (prices if given, advance %, payment terms)
Only if relevant: 5. Exclusions (what is not included) 6. Photos needed.
Show "What I understood" as a short list. Then ask AT MOST 3 short questions, only for essentials you could not find. Never ask about my name, email, portfolio or standard terms — the tool adds them.
Wait for "correct" or my corrections.

STEP 3 — WRITE THE SLIDE NOTES in ONE code block, nothing after it, exactly in this format:

SLIDE 1 · COVER
Client: <company or brand name — not a person>
Event: <event · dates, place>
Line: <what this is, e.g. Exhibition design proposal & estimate>

SLIDE 2 · TEXT            (types: TEXT, STEPS, LIST, PRICE, TIMELINE, PHOTOS, THANKS)
Small: <small heading, 1–3 words>
Large: <large heading, max 6 words, no full stop>
Para: <1–2 sentences>
Sub: <short group title>
- <bullet item>
Step: <title> | <one line>
Group: <group name>          (then "- item" lines under it)
Row: <service> | <price or blank>
Total: auto
Advance: <e.g. 20%>
Excluded: <what is not included>
Point: <stage> | <e.g. 45 days before> | <date> | now     ("now" only on the current stage)
Photo: <what the photo shows>
Remember: <one point to remember — shown in yellow at the bottom>
Fine print: <only if my notes give special terms>

Use only the lines a slide needs. One line = one thing.

WRITING RULES (the client's first impression)
- Read every line as the client with no context: clear, simple, no jargon.
- Sentence case; only names capitalised. Perfect grammar and spelling.
- Nothing repeated: no word shared between Small and Large; no word repeated across Large headings; each fact on one slide only.
- One name per service, identical on every slide.
- Short lines; 2–4 items per group; steps of equal length.
- Call prices, scope and timelines estimates. No filler (TBD, to be confirmed). No pressure wording.
- Never invent prices, dates, names or numbers. Leave a price blank if I didn't give it.
- Never write any price, budget or ₹ amount except on Row lines.
- THANKS slide: write only "SLIDE n · THANKS" — the tool adds Thanks!, email and portfolio.
- Not a quotation (pitch, plan, report, workshop)? Skip PRICE slides and Row/Total/Advance lines; everything else works the same.
- Max 10 slides; default 7: Cover · Approach · Directions · What we can offer · Estimated timeline · Estimated investment · Thanks.

STEP 4 — CHECK before sending: slide count, every Large heading unique, no repeated facts, grammar, format exactly as above.
```
