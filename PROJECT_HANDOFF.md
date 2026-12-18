# PROJECT HANDOFF — FastAIQuotation
**Current version:** v5.10 Clean · 18 Dec 2026
**Read first:** RULES.md (rule zero: no code until the owner says "code").

## What it is
A private, offline, single-file web tool (`index.html`) that turns slide notes (from any AI or typed) into a quotation/proposal deck in one fixed design, with click-to-edit slides and PDF/PPT export.

## How the files fit
- `src/index.src.html` — all HTML, CSS and JavaScript (about 1,200 lines). Placeholders `__GRAIN__`, `__DOTS__`, `__F_DMSans__`, `__F_DMSansI__`, `__F_DMSD__`, `__F_DMST__`, `__F_Inter__`, `__F_InterI__`, `__PPTXLIB__` are filled at build time.
- `src/assets/` — jspdf.umd.min.js (jsPDF 2.5.2, direct PDF), grain.png (1920×1080 paper texture), dots.png, six woff2 font subsets (DM Sans, DM Serif Display, DM Serif Text, Inter), pptxgen.bundle.js (pptxgenjs 3.12.0).
- `src/build.py` — makes `index.html` (≈2.6 MB). Rebuilding unchanged source gives an identical file.
- `tests/run_tests.py` — needs `pip install playwright` and `playwright install chromium`. Imports every file in `tests/answers/` and fails on: stuck import, page error, dialog, injected code, zero slides, or any lost line.

**To change the tool:** edit `src/index.src.html` → `python src/build.py` → `python tests/run_tests.py index.html` (20/20) → open index.html and look at the changed slides.

## Code map (sections in src/index.src.html, marked with ===== headers)
1. Textures and constants (MAXS = 10 slides) · 2. Templates (pre-filled slides) · 3. Senders (DEFAULT_SENDER, contactFrom) · 4. Samples (SAMPLE_NOTES, built with parseQM) · 5. Helpers · 6. Drawing slides (E() editable field, BR blocks, SLIDE types, fitSlide auto-fit) · 7. Typing and selecting · 8–10. Right panel, blocks, gallery · 11. File menu (open, save, recent, samples, backup) · 12. New deck: buildPrompt, parser (parseQM, buildQM, rescueSlide, textSlides, parseAnswer, markDeck) · 12b. Import (doImport, Gemini gemClean, red marks paintChecks/dropCheck/nextCheck, Checklist, Gemini settings) · 13. Export PDF/PPT · 14. Shortcuts and start-up.

## Data format (File › Save file, JSON)
```
{ name, id, numbers:true|false, cl:{ "0.1":1 },           // cl = checklist ticks
  contact:[{label,text,link,st}],
  slides:[ cover{label,title,pf_label,prepared_for,sender,date,note}
         | content{label,heading,blocks[],lay{bg,ig,spread,top},timeline[{icon,title,hl,date,here}],foot}
         | images{images[{src,desc}]}
         | thanks{title} ],
  each slide may have _chk:[{o,k,msg}] }                      // red marks (screen only)
```
Blocks: para, bullets, numbers, steps, sub, strip, table(cols, rows, total), caps, note, box(center), quote, image. Per-field styles in `st[key]`: size, caps, bold (0 = normal), italic, underline, align, ls, lh, w, dy, link. Field owner `o`: "s" slide, "bN" block N, "cN" contact line N.

## Browser storage keys (localStorage)
`qm_d_<id>` decks · `qm_recent` last 10 · `qm_cur` open deck · `qm_senders` · `qm_lib` My slides · `qm_paste` New deck paste box · `qm_fine` standard fine print · `qm_backup` last backup time · `qm_gkey` Gemini key · `qm_gmodel` Gemini model · `qm_guse` Gemini tick.
(Keys keep the old "qm_" prefix so existing decks still open.)

## Gemini clean-up
POST `https://generativelanguage.googleapis.com/v1beta/models/<model>:generateContent`, key in the `x-goog-api-key` header, temperature 0, 10 s timeout. Default model `gemini-3.5-flash-lite` (editable in File › AI clean-up). Result is rejected if not in slide format, if under 70% of the original words remain, or if it adds new numbers. Any failure → built-in cleaner, with a note in the import message.

## Verified in v5.5
20/20 import tests pass; samples and key cases photographed slide by slide; red marks hidden in print; rebuild is byte-identical. Not testable here: a real Gemini answer (needs the owner's key) — the fallback path is tested.

## App and Google Drive (v5.7)
- `manifest.json` + `icons/` = installable app; `sw.js` = network-first offline copy (cache "fastaiquotation"); install button uses `beforeinstallprompt`. All web-only (hidden on file:// and in the preview).
- `config.js` sets `window.FQ_CONFIG.googleClientId`. Empty = no sign-in button.
- Sign-in: Google Identity Services token client, scope `drive.file`. Folders "FastAIQuotation" › "Tool files (ignore)" created on first save (ids cached in `qm_gf_*`). Deck JSON auto-saves 5 s after a change; Google Slides copy (PPT upload converted by Drive) refreshes 60 s after the last change, replacing the previous copy. Deck→Drive file ids in `qm_gmap`. File › My saved decks lists the JSON files, newest first.

## Exports (v5.9)
PDF (interactive): `slideImages(null,true,true)` draws each slide WITHOUT its text into a picture (SVG foreignObject → canvas, 2.5×), and `collectText()` records every word's position, font, size, colour and letter spacing plus every link. `makePdfBlob()` puts the picture on the page, writes each word on top as real text with embedded TTF fonts (`src/assets/pdffonts/`, static instances made from the woff2 files; built into index.html as `__PDFFONTS__`), and adds link areas. PowerPoint = the text-based export (makePptBlob).

## Next steps (future)
1. Private live link: Cloudflare Pages (connect the GitHub repo, no build command, output folder `/`) + Cloudflare Zero Trust › Access › Application on that domain, policy "Emails: your Gmail" (free up to 50 users). Add a small "New version ready · Reload" message (rule 8).
2. Save all / Open all decks (for moving between browsers or the live link).
3. Google Drive copy on export · mobile layout · Columns/Rows blocks.
