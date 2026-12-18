# RULES — FastAIQuotation (read this first, every time)
Version: v5.10 Clean · 18 Dec 2026

> **Rule zero: never write code, change files or build anything until the owner says "code".**
> "Give me the code / the package" is NOT "code". Repeat the request back and wait.

---

## BEFORE SENDING ANY VERSION — must pass all 10
1. No code was written before the owner said **"code"**; the request was repeated back first.
2. Opened on a **web address** and inside a **frame** (like the Claude preview): slides show, no errors.
3. Window made narrow (1000 px): nothing cut off or overlapping.
4. Every menu and window opened once: nothing empty, broken or showing old words.
5. Every download tried (PDF, PowerPoint, Deck file); the PDF looked at page by page, its text selectable, every link clicked.
6. Numbers line up; totals sit under the numbers above.
7. Google Slides layout, one black button (the next step), everyday words.
8. Common tasks in 3 clicks or fewer.
9. No duplicate information, no clutter.
10. Nothing approved was redesigned or removed.
`python tests/run_tests.py` passes 20/20.

## Part 0 — UI/UX basics (read before building ANY screen)
Sources: Nielsen's 10 usability heuristics (nngroup.com), Laws of UX (lawsofux.com), Shneiderman's 8 golden rules, design-system button guidelines (Apple, Visa, eBay, Elastic), NN/g on empty states.

### A. The 10 usability heuristics (Nielsen)
1. Show what's happening — quick feedback for every action ("Saved", "Copied ✓", loading).
2. Speak the user's language — everyday words, no internal jargon.
3. Easy way out — × and Esc on every window, Undo/Redo.
4. Be consistent — same thing, same word, same place, same look; follow the conventions of tools people already use.
5. Prevent errors — design so the mistake can't happen; confirm only risky actions.
6. Show, don't make people remember — options visible, not hidden.
7. Shortcuts for regular users — Ctrl+Z, Ctrl+S, Ctrl+V, Ctrl+Enter.
8. Keep it clean — every extra element competes with the important ones.
9. Clear error messages — what went wrong + how to fix it, in plain words.
10. Help when needed — short, task-based, concrete steps.

### B. Laws of UX
11. Jakob's law — work like the tools people already know (Google Slides layout). Don't reinvent.
12. Proximity — actions of the same type sit together; different types sit apart.
13. Similarity — things that do the same job look the same.
14. Common region — a group lives inside one box or panel.
15. Hick's law — fewer choices = faster decisions; short menus.
16. Fitts's law — important buttons big and easy to reach.
17. One highlighted (primary) button per screen or window; everything else plain.
18. Never make Delete the highlighted button; keep it last in its group.
19. Button words: short (under four words), start with a verb.
20. Small chunks — 3–5 items per group.

### C. Layout and reading order
21. Read left to right, top to bottom: logo, file name, then menus at the top left.
22. Main action at the top right (like Share in Google Slides).
23. Menu strip order like Google: File · Edit · Insert · Slide · Download · Help.
24. Main work in the centre; slide list left; slide settings right.
25. Keep the same element in the same place on every screen.
26. Align everything to a grid; numbers line up in one column; totals line up with the numbers above.
27. Labels line up with the labels above them.
28. Consistent spacing: same gaps between the same kinds of things.
29. Nothing ever cut off or outside the window at any width; overflow folds into a menu.
30. No horizontal scrolling of the app.

### D. States (never show something broken)
31. Every screen has five states designed: normal, empty, loading, error, partly filled.
32. Never a blank screen — always content, a hint, or a clear message.
33. Empty states say what goes there and how to add it.
34. Loading: show a skeleton or spinner within 0.5 s, with a specific message ("Building slides…").
35. Errors: next to where they happened, with a way to fix them.
36. Never show a raw error, code, "undefined", "null", "NaN" or a placeholder like __NAME__.
37. A button that can't work right now is hidden or disabled with a reason — never a dead button.
38. A feature that isn't set up yet (e.g. sign-in without Client ID) is hidden, not broken.
39. Failed saves are retried and said plainly; work is never silently lost.
40. Long waits are capped; then fall back and say so.

### E. Feedback and interaction
41. Every click gets a visible response within 0.1 s (hover, pressed, change).
42. Confirm success briefly ("Copied ✓"), then get out of the way.
43. Messages: one short line; no paragraphs in toasts.
44. Ask for confirmation only for actions that can't be undone.
45. Support Undo instead of asking "Are you sure?" where possible.
46. Double-clicks never do the action twice.
47. Keyboard: Tab order follows the screen, visible focus, Enter = main action, Esc = close.
48. Shortcuts never fire while typing in a text field.
49. Menus open on click, close on outside click or Esc; hover moves between open menus.
50. Popups: × at top right, one highlighted button, Esc closes.

### F. Text and words
51. Everyday words: Download, Open, Make a copy, Your details — not Export JSON, Import, Senders.
52. Same word for the same thing everywhere.
53. Sentence case for UI text.
54. Numbers formatted the same everywhere (₹50,000; 18 Dec 2026).
55. Tooltips explain icon-only buttons.

### G. Colour and emphasis
56. Black = the one main action. Grey/outline = everything else.
57. Red = only problems. Yellow = only on slides (things to remember).
58. Don't highlight anything that doesn't need attention.
59. Text contrast always readable; never light grey on white for important text.
60. Animations 0.5 s or longer, ease-in-out, and off when the computer asks for reduced motion.

### H. Data safety and trust
61. Auto-save everything; nothing lost on refresh or crash.
62. Say plainly where data is stored.
63. Moving data between places takes at most 2 clicks (Copy deck → Paste deck).
64. Never delete user data without a clear, undoable step.
65. Optional features (Google, Gemini) never block the basic tool.

### I. Before handing over (checklist)
66. Try it at a small window width: nothing cut off.
67. Open every menu and window once: nothing empty or broken.
68. Read every word as a first-time user: is it clear in 10 seconds?
69. Count clicks for the 3 most common tasks: 3 or fewer.
70. Compare with Google Slides: would a Slides user know where everything is?

## Part A — Master rulebook (applies to every app, feature and update)
1. **STRICT "CODE" GATE:** never write code, make changes or compile until the owner finishes all feedback and explicitly says "code". Until then: collect information, discuss, answer yes/no, confirm what will be done.
2. **UNDERSTAND FIRST, "GO" SECOND:** repeat the request back in plain words. If unclear, ask short questions and wait.
3. **SIMPLE, NO UNREQUESTED EXTRAS:** the easiest option that works. No features nobody asked for.
4. **EDGE CASES ON THE FIRST PASS:** empty/invalid input, slow/offline, storage limits/failures, double-clicks, boundary values, state resets.
5. **CORE DESIGN:** readable in 10 seconds; no blank, dead, frozen or crash screens (catch errors with a friendly message and a recovery action; no empty boxes, "-" or "0" placeholders); nothing ever goes outside its box or screen.
6. **NO REPEATED INFORMATION** on the same screen.
7. **ANIMATION & ACCESSIBILITY:** every animation/transition ease-in-out and at least 0.5 s; respect prefers-reduced-motion; no hover flicker; tap targets ≥ 44 px on mobile; high contrast.
8. **CONSISTENT FLOW, ZERO PAID APIs, SAFE UPDATES:** same flow on all screens; zero paid APIs; local storage handled without silent data loss; never auto-reload while the user types — show a small update message instead.
9. **PROTECT EXISTING WORK, VERSIONED UPDATES:** v1, v2…; never change or break approved parts unless asked.
10. **SECURITY:** never expose, hardcode or commit API keys, tokens, webhooks or private endpoints. Protect inputs against XSS/spam (honeypot, cooldown, length caps, safe text).
11. **DELIVERY:** complete ready-to-upload files, never snippets; README, RULES, DESIGN, PROJECT_HANDOFF updated with every package; click-by-click upload steps; GitHub description and live URL (or the step needed); final rules check before handing over.
12. **ANTI-HALLUCINATION:** state the goal and "done" criteria first; never invent facts, URLs, file names or APIs; label assumptions; flag conflicts with these rules and ask.
13. **SIGN-IN NOTICE & LOGOUT** (apps with accounts): one clean sign-in message at the top when signed out; a Logout button at the bottom when signed in.
14. **KEYBOARD:** Tab, visible focus, Enter/Space, Esc closes windows, shortcuts that never fire while typing.
15. **FAMILIAR UI:** standard patterns people already know; no experimental controls.
16. **PRIVACY & SAFE ACTIONS:** no trackers, no sensitive data in logs, say plainly where data is stored; destructive actions clear/reversible; safe links only (https, mailto, tel; rel="noopener").
17. **SEO & FAQ** (public apps only).
18. **FEEDBACK TRIAGE:** classify each item (Bug / Feature), split Immediate vs Future, table Type | Issue | Impact | Action, propose RULES.md additions — still no code until "code".
19. **LIGHT ENCOURAGEMENT** (only where asked).
20. **SMART VIEWPORT FIT:** fits the screen without wasted space or overflow.

**Settled exceptions for FastAIQuotation:** zip only when the owner says "good to go" (test link after every change); no SEO/FAQ, feedback section or encouragement (private tool, page set to noindex); desktop only (laptop, Chrome) until the owner asks for mobile; sign-in rule applies only to the Gemini key (notice in the New deck window, **Remove key** at the bottom of its window).

---

## Part B — How we work on this tool
1. Read RULES.md, then PROJECT_HANDOFF.md, before anything else.
2. No code until "code". Repeat back first; ask short questions.
3. Feedback → triage table (Type | Issue | Impact | Action), Immediate vs Future, plus rule additions.
4. **Never redesign.** Copy the owner's design exactly; ask before changing any visual.
5. **Never add content** the owner didn't give; ask instead.
6. After every change: give only the test link. No zip until "good to go".
7. Test before sending: run `python tests/run_tests.py` (must pass 20/20) and look at every slide that changed. For small changes, test only what changed.
8. Delete nothing that works unless the owner asks. When removing, list exactly what is removed first.
9. Desktop (laptop, Chrome) only for now.
10. Keep token use and time low: simple, fast, no extra experiments.

## Part C — Design system (locked)
- Slide 720 × 405. Left column x 56.2 (w 210): small heading (DM Sans 9, caps, +0.99) and large heading (DM Serif Text 30). Right column x 360 (w 310).
- Cover/Thanks titles DM Serif Display 45. Sub-headings DM Serif Text 18.75. Body DM Sans 9.75. Notes/tables Inter 9.
- Paper texture on every slide; dots on Cover and Thanks only.
- **Yellow (#FFF9E6) = something to remember.** One per slide, always at the bottom of the right side (the Total strip is the exception).
- **Light grey (#F4F8F9) = fine print.** Full-width strip, edge to edge, flush with the bottom.
- Timeline: thin line icons, dots centred under icons, "We are here" = yellow ring + tag, final step = target icon.
- Slide numbers "n / total" top right on inner slides; the right column always stays clear of them.
- Interface: white theme only (also in dark mode); black, grey, white. Red only for marks to check.
Full values: DESIGN.md.

## Part D — Writing rules (the client's first impression)
1. **Read every slide as the client**, with no context: what picture does it create, what would they ask?
2. **Sentence case everywhere**; only names capitalised. Large headings have no full stops.
3. **Spelling and grammar check** on every line: capitals, punctuation, spacing, consistent full stops. (Chrome's spell check underlines mistakes while editing.)
4. **Nothing repeated:** no word shared between small and large heading; no word repeated across large headings; each fact on one slide only (dates → timeline, money → price slide, terms → grey strip).
5. **One name per service**, identical on every slide.
6. **Simple but effective:** short lines, groups of 2–4 points, steps of equal length, no orphan words.
7. Prices, scope and timelines are **estimates** — say so.
8. No filler ("to be confirmed", "TBD"); no pressure wording.
9. **Prices are the owner's.** The AI never writes prices or budgets; Row prices stay blank (shown as ₹00,000) unless given.
10. Thanks slide: only "Thanks!" plus the contact lines from Senders.
11. Default deck 7 slides max: Cover · Approach · Directions · What we can offer · Estimated timeline · Estimated investment · Thanks. Merge rather than add. Non-quote decks skip the price slide.

## Part E — Pre-send checklist (also in the tool: Checklist button)
**Before you start — collect:** client/company name · deadline or event date · what they want (items, quantities, options) · budget, advance, payment terms (quotes) · what is not included (quotes) · logo, photos, references.
**Before you send — check:** no red marks left · each slide clear in 10 seconds · sentence case, spelling, grammar · no repeated word or fact · same service names everywhere · prices filled, total adds up (quotes) · one yellow highlight per slide at the bottom · nothing overflowing · name, date, contact lines correct.

## Part F — Tool behaviour (settled decisions)
1. Template editor like a simple Google Slides: pre-filled slides, blocks on the right, everything editable/removable. Max 10 slides.
2. Text tools: size, caps, B/I/U, align, position, spacing, line height, width, link, reset, delete. Shift+click selects several; Alt+↑/↓ moves.
3. Enter = new line; in lists Enter = new point, Shift+Enter = new line.
4. Tables auto-total the last column into the table total and any "Total" strip (updated in place while typing).
5. Auto layout by groups; content fits the slide; "Too much content" warning if it can't.
6. Auto-save everything like Google Keep (slides while typing, paste box, fine print); last 10 decks; undo/redo; My slides; find & replace; duplicate deck (resets checklist); sender profiles.
7. Empty fields show hints only on hover/selection.
8. Export PDF and PPT work in the downloaded file; the preview shows a message instead.
9. Fonts and the PowerPoint library are built in: fully offline.
10. Weekly backup reminder (File › Save file).
11. New deck is the main black button; exports are secondary.

## Part G — Import rules (v5.5, learned the hard way)
50. **Never stuck.** Import always produces slides. Order: JSON → slide notes → older notes → plain-text slides. The only stop is an empty paste box ("Paste something first.").
51. **Problems are marked, never blocking.** Red dashed outline on the exact text + a red note under the slide + "N to check" in the top bar. Marks clear when the text is edited or OK is clicked.
52. **Marks are screen-only.** Never in the PDF or PPT.
53. **Nothing dropped silently.** Lines the tool can't place become a red "Not used: …" note on their slide (e.g. extra Thanks lines, unknown labels on the cover, more than 10 slides).
54. **Standard fine print is always kept.** The AI's "Fine print:" only adds to it; Advance and Excluded go into the same strip.
55. **The owner prices.** A price or budget written by the AI anywhere except Row lines is marked red.
56. **Cover = company,** not a person. A person-looking name next to a company in the Event line is marked red.
57. **Built-in cleaner:** strips markdown (**, ###, >), emoji, code fences and chat lines ("Here's…", "Let me know…", "I hope this helps…"); understands label variants and small typos (Smal:, Larg:, Remeber:, Company:, Paragraph:, Bullet:); reads -, *, •, 1. bullets; guesses unknown slide types from their names.
58. **A problem in one slide never affects the others** or the current deck (each slide is built on its own; a failed slide becomes plain text with a red note).
59. **Gemini clean-up is optional.** Runs only with the owner's key, online, and the tick on. 10-second limit. Its answer is rejected (built-in cleaner used instead) if it isn't in the slide format, drops more than 30% of the words, or adds numbers that weren't in the notes.
60. **The Gemini key** is typed by the owner and saved only in that browser (localStorage `qm_gkey`). Never in the file, never on GitHub, never logged. Sent only in the request header to Google.
61. **Windows never move or hide what you typed.** The paste box stays at step 2. Busy states show a skeleton and a status line; waits are capped, then the tool falls back.
62. **Pasted text is always plain text.** Nothing pasted can run as code (escaped everywhere; only https, mailto, tel links).
63. Every import change must pass `tests/run_tests.py` (20 answers: clean, ChatGPT markdown, Gemini bullets, chatty Claude, label typos, missing parts, unknown labels, AI prices, repeats, 12 slides, old JSON, Hinglish/symbols, plain prose, half answer, symbols only, empty slides, unknown types, broken JSON, huge paste, code injection).

64. **Cover date** is today's date in short form, e.g. "18 Dec 2026".
65. **Senders work like email signatures:** name, email, portfolio and terms link are set once in File › Senders. The New deck window has a Sender dropdown (remembers the last choice); on Import it fills the cover name and the Thanks slide automatically.
66. **A new deck is named from its cover** (client - line), never a generic "Quote".

67. **Install app** button: black, bottom right, shown only when installing is possible (Chrome/Edge on the web link, not yet installed). Hidden in the downloaded file and the preview.
68. **App icon:** two white quote marks on a black Apple-style squircle. Nothing else.
69. The installed app works **offline** after the first visit; online it always loads the newest version. It never reloads by itself.
70. **Three offline exports:** PDF, PPT, JSON (deck file).
71. **Google sign-in is optional and per user:** each user saves into **their own** Google Drive (folder FastAIQuotation: Google Slides copy + "Tool files (ignore)"). Permission asked: only files the tool creates (drive.file). No owner credits, billing or accounts involved. Logout at the bottom of the File menu. Hidden until `config.js` has a Client ID.
72. **Never upload `src/index.src.html` as the main `index.html`.** The main index.html is ≈2.6 MB; the source is ≈125 KB. The source shows a red warning if opened.

73. **Google Slides layout:** logo + file name, then File · Edit · Insert · Slide · Download · Help at the top left; Checklist · Sign in · **New deck** (only black button) at the top right.
74. **This deck box** (bottom right, always visible): Copy deck · Paste deck; Install app below it (plain, not black). Ctrl+V anywhere opens a copied deck.
75. **Totals line up** with the table's columns: "Total" under the service names, the amount under the amounts.
76. Plain words: Download (not Export), Your details (not Senders), Make a copy, Create slides, Open recent, Smart clean-up.

77. **Never a blank screen.** Before sending ANY version, open it on a web address (http/https, not only file://) and inside a frame (like the Claude preview); it must show slides with no errors. Always done, even when feature testing is skipped. (v5.7–v5.8 went blank because a check only failed on web addresses.)
78. A bug report is not "code": explain the cause and wait for "code" before fixing.
79. No clutter, no duplicate information on any screen.

80. **Downloads go straight to the file** — no print window. PDF and "PowerPoint, exact look" are pictures of the slides (exact on any computer); "PowerPoint, editable" needs the DM fonts installed.
81. **The black button is the next step:** Download when the deck has slides, New deck when it's empty.
82. **This deck box:** Copy deck · Paste deck · Save file. "Saved ✓" next to the file name.

83. **PDF is interactive:** real text with the DM/Inter fonts embedded, words copy with spaces, every link (email, portfolio, terms) clickable. Never a picture-only PDF.
84. **One PowerPoint (editable).** Fonts download in the ? menu (fonts/FastAIQuotation-fonts.zip, OFL).
85. **Layout like Google Slides/Figma:** logo; title with menus (File · Edit · Insert · Slide · Download) under it; Checklist · New deck · Download ▾ top right; **?** round button bottom right (How to use, Fonts, Send feedback, Install app, version).
86. **Menus:** icon left, shortcut right, thin lines between groups, no headings inside, › side menus on hover, full-row black highlight, unavailable items greyed; features not set up stay hidden (and must really be hidden — test it).
87. **Right panel like Figma:** sections with thin lines and normal-case headings; text controls grouped (Size/Line height, Letter spacing/Width, B·I·U·Aa, alignment, Position, Link).
88. Style names in the app must never clash with slide style names (".sub" broke the menu once).

## Part H — Lessons from earlier versions (don't repeat these mistakes)
- AI answers rarely follow a format exactly: never rely on one format; always have a fallback.
- AIs add filler ("Payment terms to be confirmed"), invent slides ("Four steps…") and put sentences in sub-headings: the prompt says no, and the tool marks it.
- Re-rendering while typing loses text: update totals in place.
- A red warning list looks like an error and blocks the user: mark on the slide instead.
- Copy buttons need visible feedback ("Copied ✓") and a fallback.
- Hidden popups must use `[hidden]{display:none!important}`; inputs must stay white in dark mode.
- The preview window blocks print and downloads: export works in the downloaded file.
- Coding before "code" wastes the owner's time. Always wait — even for a crash fix.
- v5.7–v5.8 opened blank on web addresses (a value was used before it was set). Testing only as a local file hid it. Always do the web-address open check (rule 77).

## Part I — Future (not now)
Private live link (Cloudflare Pages + Access, Gmail only) · Save all / Open all decks · Google Drive/Slides copy on export · mobile · Columns/Rows blocks.
