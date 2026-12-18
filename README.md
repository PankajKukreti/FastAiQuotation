# FastAIQuotation · v5.10 Clean · 18 Dec 2026

**Turn a client conversation into a polished quotation deck in minutes.**
Paste slide notes from any AI (ChatGPT, Gemini, Claude) or type them yourself. FastAIQuotation builds the slides in one fixed, premium design, adds up the totals, marks problems in red right on the slides, and exports PDF or PowerPoint. It works offline, never gets stuck, and keeps everything private in your browser.

Useful for freelancers, small studios, agencies, event and print vendors, and consultants. It also works for any deck that is not a quote (pitch, plan, report, workshop): just skip the price slide.

Optional: connect your own free Google Gemini key for smarter clean-up. Without it, everything still works offline.

---

## Rules at a glance (full list in RULES.md)
Anyone changing this tool, person or AI, follows these. Read RULES.md Part 0 before building any screen.

**How we work**
1. Never write or change code until the owner says **"code"**. Repeat the request back first. A bug report is not "code".
2. Simplest option. No extras nobody asked for. Never remove or redesign what was approved.
3. Never invent facts, names or prices. Ask instead.

**Never broken**
4. **Never a blank screen.** Never a frozen screen, raw error, "undefined" or empty box.
5. Before sending any version: open it **on a web address** (not only as a file) and inside a frame, and check it shows slides with no errors. Takes 5 seconds; always done, even when feature testing is skipped.
6. A feature that isn't set up yet is hidden, never a dead button.
7. Nothing is ever cut off or outside the window, at any width.
8. Work is never lost: auto-save, clear messages if a save fails.

**Simple to use (UI/UX basics)**
9. Work like the tools people know (Google Slides layout). Don't reinvent.
10. Menus at the top left (File · Edit · Insert · Slide · Download · Help); one black main button at the top right.
11. Same kind of actions sit together; different kinds sit apart.
12. One highlighted button per screen. Red only for problems. Don't highlight anything that doesn't need attention.
13. **No clutter. No duplicate information.** The same thing never appears twice on one screen.
14. Everyday words: Download, Open, Make a copy, Your details.
15. Common tasks in 3 clicks or fewer. Moving a deck: Copy deck → Paste deck.
16. Every click gets quick feedback. Messages are one short line.
17. Esc closes, × on every window, Undo/Redo always available.
18. Numbers line up; totals sit under the numbers above them.
19. Animations 0.5 s or longer, ease-in-out.
20. Every screen is clear in 10 seconds.

## Open the tool (no installation)
1. Download `index.html` (or the whole folder).
2. Double-click `index.html`. It opens in Chrome or Edge. That's it: fonts, textures and the PowerPoint maker are built in.
3. The first time, a sample deck opens. Use **File › Samples** to see the second sample.

## Install it as an app (one click)
Open your GitHub link in Chrome or Edge. Click **?** (bottom right) › **Install app** › **Install**. FastAIQuotation gets its own window and a desktop/Start-menu icon, and opens even without internet (after the first visit). The button hides itself once installed.

## Saving your work
- **Always:** everything auto-saves in this browser.
- **Download** (black button, top right, or the Download menu):
  - **PDF (interactive)** — downloads straight away. Real text (select, copy, search), your fonts embedded, Email / Portfolio / Terms links clickable. Looks the same on every computer and phone.
  - **PowerPoint (.pptx)** — editable text. Install the free fonts once (**? › Fonts for PowerPoint › Download all fonts**), otherwise PowerPoint swaps the font.
  - **Deck file (.json)** — open it again later with File › Open deck file. Ctrl+S.
- **Move a deck** (e.g. from the preview to your website): **Edit › Copy deck** › on the other page **Ctrl+V** (or Edit › Paste deck).
- **Optional, permanent:** **Sign in with Google**. Each person's decks auto-save into **their own** Google Drive, folder **FastAIQuotation**: a Google Slides copy you can search and read anywhere, plus small tool files in "Tool files (ignore)". Reopen any deck from **File › My saved decks**. Log out at the bottom of the File menu.

## Make a deck (daily use)
1. Click **Checklist** (top) and collect what's in "Before you start".
2. Click **New deck** › **Copy prompt** › paste it into any AI › answer its 2–3 questions.
3. Copy the AI's slide notes › paste them in box 2 › **Create slides** (or Ctrl+Enter).
4. A short loading screen shows. Then your slides open. Anything to check is marked **red** on the slide, with a note under it. The top bar shows **"N to check"**: click it to jump to each one.
5. Fix the text (the mark disappears) or click **OK** to keep it as it is.
6. Open **Checklist** › tick "Before you send".
7. **Download › PDF** (downloads straight away) or **PowerPoint**.

Red marks and spelling underlines show on screen only. They never appear in the PDF or PPT.

## Switch on Google sign-in (owner, once, about 10 minutes)
Sign-in stays hidden until this is done. It costs nothing and links nobody's data to you: each user saves into their own Drive.
1. Make a free Gmail just for the tool (so your personal email isn't shown).
2. With it, open **console.cloud.google.com** › project dropdown › **New project** `FastAIQuotation` › **Create**.
3. **APIs & Services › Library** › **Google Drive API** › **Enable**.
4. **APIs & Services › OAuth consent screen** (or Google Auth Platform) › **Get started**: app name `FastAIQuotation`, support and contact email = the tool Gmail, Audience **External** › **Create**.
5. **Audience** › **Publish app** › **Confirm**.
6. **Clients** (or Credentials) › **Create client** › **Web application** › Authorized JavaScript origins: `https://pankajkukreti.github.io` › **Create**. Copy the **Client ID**.
7. On GitHub open **config.js** › ✏️ edit › paste the Client ID between the quotes after `googleClientId:` › **Commit changes**.
   (Optional) Put an email after `feedbackEmail:` to show **? › Send feedback**. Within 1–2 minutes the **Sign in with Google** button appears.
(Google renames these screens now and then; the labels may differ slightly.)

## First-time setup (once)
- **File › Your details…**: your name, email, portfolio and terms link (used on the cover and the Thanks slide). Add more people like email signatures, then pick one from the **Sender** dropdown in New deck.
- **New deck › "Your standard fine print"**: your payment terms, revisions, file formats and validity.
- **Thanks slide**: click the terms line and type your own terms link.

## Optional: Gemini clean-up (free key)
1. Go to **aistudio.google.com** › sign in with your Google account › **Get API key** › **Create API key** › copy it.
2. In FastAIQuotation: **File › Smart clean-up (Gemini)…** › paste the key › **Save**.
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
| `config.js` | The only file you edit by hand: Google Client ID, feedback email |
| `fonts/FastAIQuotation-fonts.zip` | Free fonts for PowerPoint (DM Sans, DM Serif, Inter; Open Font License) |
| `manifest.json`, `sw.js`, `icons/` | Install button, app icon, offline copy |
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
