# FastAIQuotation · v5.6 Sender · 18 Dec 2026

**Turn a client conversation into a polished quotation deck in minutes.**
Paste slide notes from any AI (ChatGPT, Gemini, Claude) or type them yourself. FastAIQuotation builds the slides in one fixed, premium design, adds up the totals, marks problems in red right on the slides, and exports PDF or PowerPoint. It works offline, never gets stuck, and keeps everything private in your browser.

Useful for freelancers, small studios, agencies, event and print vendors, and consultants. It also works for any deck that is not a quote (pitch, plan, report, workshop): just skip the price slide.

Optional: connect your own free Google Gemini key for smarter clean-up. Without it, everything still works offline.

---

## Open the tool (no installation)
1. Download `index.html` (or the whole folder).
2. Double-click `index.html`. It opens in Chrome or Edge. That's it: fonts, textures and the PowerPoint maker are built in.
3. The first time, a sample deck opens. Use **File › Samples** to see the second sample.

## Make a deck (daily use)
1. Click **Checklist** (top) and collect what's in "Before you start".
2. Click **New deck** › **Copy prompt** › paste it into any AI › answer its 2–3 questions.
3. Copy the AI's slide notes › paste them in box 2 › **Import** (or Ctrl+Enter).
4. A short loading screen shows. Then your slides open. Anything to check is marked **red** on the slide, with a note under it. The top bar shows **"N to check"**: click it to jump to each one.
5. Fix the text (the mark disappears) or click **OK** to keep it as it is.
6. Open **Checklist** › tick "Before you send".
7. **Export PDF** (Chrome print window: Destination "Save as PDF", Margins "None", tick "Background graphics") or **Export PPT**.

Red marks and spelling underlines show on screen only. They never appear in the PDF or PPT.

## First-time setup (once)
- **File › Senders…**: your name, email, portfolio and terms link (used on the cover and the Thanks slide). Add more people like email signatures, then pick one from the **Sender** dropdown in New deck.
- **New deck › "Your standard fine print"**: your payment terms, revisions, file formats and validity.
- **Thanks slide**: click the terms line and type your own terms link.

## Optional: Gemini clean-up (free key)
1. Go to **aistudio.google.com** › sign in with your Google account › **Get API key** › **Create API key** › copy it.
2. In FastAIQuotation: **File › AI clean-up (Gemini)…** › paste the key › **Save**.
3. In New deck, tick **Clean with Gemini**. If Gemini is offline, slow (more than 10 seconds) or returns something odd, the built-in cleaner is used automatically.
- The key is saved only in this browser on this laptop. It is never in the file or on GitHub.
- Free plan: Google may review text sent to it. Untick "Clean with Gemini" for confidential clients.
- **Remove key** is at the bottom of the same window.
- If Google renames its models, type the new model name in the "Model" box (see Google AI Studio for current names).

## Where your data is stored
Only in this browser on this laptop (localStorage), and in files you save with **File › Save file**. Nothing is sent anywhere unless you use the Gemini clean-up. Back up with **File › Save file** (a reminder shows weekly).

---

## Put it on GitHub (about 5 minutes, no coding)
1. Unzip the package: right-click › **Extract All**.
2. On **github.com** click **+** (top right) › **New repository**.
3. Name: `fastaiquotation`. Description: paste the short description below. Choose **Private**. Leave "Add a README" unticked. Click **Create repository**.
4. Click **uploading an existing file**.
5. Open the extracted `fastaiquotation` folder, select everything inside it (Ctrl+A) and drag it into the page. Folders upload too.
6. When all files are listed, type `v5.5 first upload` under "Commit changes" › **Commit changes**.
7. On the repo page click ⚙️ next to **About** › paste the description › add the topics › **Save changes**.

**Later updates:** upload the changed files the same way (same names replace the old ones) with a message like `v5.6 …`. There is no `docs/assets` folder in this project, so there are no old build files to delete.

**Short description (GitHub About):**
> Turn a client conversation into a polished quotation deck in minutes. Paste notes from any AI (or type them), get slides in your fixed design, export PDF or PowerPoint. Works offline, never gets stuck, private on your laptop.

**Topics:** `quotation` `proposal` `slides` `pdf` `pptx` `offline` `freelancer` `designer` `ai-tools` `html`

**Live URL:** none yet. On the free plan GitHub Pages makes a site public, so keep the repo private. Next step for a private live link: Cloudflare Pages + Cloudflare Access (only your Gmail can open it). See PROJECT_HANDOFF.md.

---

## Continue in another AI tool (Google AI Studio, Cursor, ChatGPT…)
Give it this repo (or the zip) and say:
> Read RULES.md first, then PROJECT_HANDOFF.md. Edit only files in `src/`, then run `python src/build.py` to rebuild index.html. Run `python tests/run_tests.py` before giving me anything. Never start coding until I say "code".

## Folder
| Path | What it is |
|---|---|
| `index.html` | The ready tool (one file, works offline) |
| `src/index.src.html` | The tool's editable code (without the big embedded files) |
| `src/assets/` | Paper texture, dots, fonts, PowerPoint library |
| `src/build.py` | Rebuilds `index.html` from `src/` |
| `samples/` | Two made-up sample notes |
| `tests/answers/` | 20 practice and broken AI answers |
| `tests/run_tests.py` | Imports each answer and checks nothing breaks or gets lost |
| `RULES.md` | All rules: how we work, design, writing, checks, lessons learned |
| `DESIGN.md` | Exact design values |
| `NOTES_FORMAT.md` | The slide-notes format and the AI prompt |
| `PROJECT_HANDOFF.md` | How it works inside, data format, what's next |
| `CHANGELOG.md` | Version history |
