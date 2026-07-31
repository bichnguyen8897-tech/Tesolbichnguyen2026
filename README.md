# Bich Nguyen — TESOL Teaching Portfolio

A static, accessible, mobile-friendly teaching portfolio website, built to be
hosted on GitHub Pages (or any static web host).

## What's in this folder

```
site/
├── index.html              Home page
├── about.html               CV / résumé (accessible HTML version)
├── philosophy.html          Teaching philosophy
├── syllabi.html              5 course syllabi
├── lesson-plans.html         6 lesson plans
├── materials.html            Curriculum & materials development
├── assessment.html           4 assessment projects
├── feedback.html             Anonymous student feedback + video placeholder
├── research.html             Literature review + 2 papers
├── css/
│   └── style.css             All site styling (one shared stylesheet)
├── images/
│   └── bich-nguyen-headshot.jpg
├── downloads/                 23 PDFs — full versions of every document
│   summarized on the site (résumé, philosophy, syllabi, lesson plans,
│   assessments, curriculum materials, literature review, papers)
├── build.py, gen_*.py         OPTIONAL build scripts used to generate the
│   HTML pages from shared header/footer templates. You do NOT need these
│   to host or edit the site — they're just here in case you want to make
│   sitewide changes (like updating the nav or footer) later without
│   editing 9 files by hand. See "Editing the site" below.
├── ACCESSIBILITY-CHECKLIST.md
└── UPLOAD-INSTRUCTIONS.md
```

Every `.html` file is self-contained and links only to `css/style.css`,
`images/`, `downloads/`, and the other `.html` pages — there are no external
dependencies except two Google Fonts (`Fraunces` and `Source Sans 3`), loaded
via a CDN `<link>` in each page's `<head>`. If you ever need this to work
completely offline, download those font files and swap the `<link>` for a
local `@font-face` rule in `style.css` — the CSS already lists sensible
system-font fallbacks so the site remains fully readable even if the fonts
fail to load.

## Privacy choices already made

- **No student names, faces, or individually identifiable student work
  anywhere on the site.** Lesson plans describe class demographics only in
  general terms (e.g., "12 students from Latin American, Asian, and African
  countries"), exactly as in your original documents.
- The **Student Feedback** page uses only anonymous, unattributed quotes and
  aggregate rating averages from your program's own evaluation reports —
  nothing that identifies an individual student.
- Your **phone number and email** appear in the footer of every page, per
  your instruction. If you change your mind later, just remove the phone
  line from the footer template in `build.py` (see "Editing the site").
- The **teaching video** and **course calendar** sections are placeholders
  (clearly marked "Coming soon") since those files weren't part of your
  upload. See `UPLOAD-INSTRUCTIONS.md` for how to add them later.

## Editing the site

**For a small text change** (fixing a typo, updating a job title): open the
relevant `.html` file directly in any text editor and edit the text. No
build step required — HTML files are the final output.

**For a sitewide change** (updating the navigation menu, footer contact
info, or site title across all 9 pages): it's easier to edit the shared
template once and regenerate every page, rather than editing 9 files by
hand:

1. Make sure Python 3 is installed.
2. Edit `build.py` — the `NAV` list, `SITE_NAME`, `EMAIL`, `PHONE`, or the
   footer HTML inside the `page()` function.
3. From inside the `site/` folder, run:
   ```
   python3 gen_index.py
   python3 gen_about.py
   python3 gen_philosophy.py
   python3 gen_syllabi.py
   python3 gen_lessons.py
   python3 gen_materials.py
   python3 gen_assessment.py
   python3 gen_feedback.py
   python3 gen_research.py
   ```
   (or just re-run whichever `gen_*.py` files correspond to pages you
   touched — each one only rewrites its own page).
4. Open the changed `.html` files in a browser to check the result before
   uploading.

If you don't have Python available or don't want to use it, that's fine —
just edit the `.html` files directly. The `build.py`/`gen_*.py` scripts are
a convenience, not a requirement.

## Adding or removing a document

1. Convert your document to PDF (Word: File → Save As → PDF; Google Docs:
   File → Download → PDF).
2. Drop the PDF into `downloads/`.
3. In the relevant `.html` page, copy an existing `<article class="resource">`
   block, update the heading, description, and the `href` in the
   `<a class="download">` link to match your new filename.
4. Update the file size shown in the link text (right-click the file →
   Properties/Get Info to check size).

## Before you publish

Read through `ACCESSIBILITY-CHECKLIST.md` and `UPLOAD-INSTRUCTIONS.md`, and
skim every page once yourself to confirm you're comfortable with what's
public. In particular, double check:

- The **Student Feedback** page — the quotes selected there are a sample; if
  you'd rather use different ones (or none), edit `gen_feedback.py` (or
  `feedback.html` directly) before you publish.
- The **contact information** in the footer of every page.
- The **headshot** — confirm you're comfortable with this specific photo
  being public.
