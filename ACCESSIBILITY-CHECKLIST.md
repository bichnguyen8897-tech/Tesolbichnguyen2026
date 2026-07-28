# Accessibility Checklist

What's already built in, and what to double-check yourself before and after
publishing. This targets WCAG 2.1 Level AA.

## Already implemented site-wide

- [x] **Semantic structure**: every page uses `<header>`, `<nav>`, `<main>`,
      and `<footer>` landmarks, with exactly one `<h1>` per page and a
      logical, non-skipped heading order (`h1` → `h2` → `h3`).
- [x] **Skip link**: a "Skip to main content" link is the first focusable
      element on every page, for keyboard and screen-reader users who want
      to bypass the navigation menu.
- [x] **Keyboard navigation**: every interactive element (nav links, the
      mobile menu button, download links) is a real `<a>` or `<button>`, so
      it's reachable and operable by keyboard alone (Tab / Shift+Tab /
      Enter). No custom click-only widgets.
- [x] **Visible focus indicator**: a high-contrast focus outline
      (`:focus-visible`) appears on every link and button — never removed,
      never invisible.
- [x] **Color contrast**: text/background combinations were checked against
      WCAG AA (4.5:1 for normal text, 3:1 for large text). Body text, links,
      and buttons all meet or exceed this; see the table below.
- [x] **Color is never the only signal**: the current page in the nav is
      marked with both a color change *and* `aria-current="page"`
      (announced by screen readers); links are underlined, not
      color-only.
- [x] **Alt text**: the headshot photo has a descriptive `alt` attribute.
      Purely decorative elements (the proficiency-scale rule, background
      shapes) carry no meaningful alt text burden because they're plain
      CSS, not `<img>` tags.
- [x] **Responsive / mobile-friendly**: layout uses fluid grids and relative
      units (`rem`, `%`, `fr`, `clamp()`), a `<meta name="viewport">` tag,
      and a tested breakpoint (~780px) that collapses navigation into a
      labeled toggle button with `aria-expanded`.
- [x] **Resizable text**: all font sizes are set in `rem`/`clamp()`, not
      fixed pixels, so the site respects a user's browser text-size or
      zoom settings without breaking layout.
- [x] **`prefers-reduced-motion` respected**: the one motion effect
      (smooth scroll) is disabled for users who've set this OS/browser
      preference.
- [x] **Descriptive link text**: links read sensibly out of context (e.g.,
      "Download syllabus (PDF, 136 KB)", not "click here").
- [x] **Data tables use real headers**: the grammar-test time/point table
      uses `<th scope="col">` and a `<caption>`, not a styled `<div>` grid,
      so screen readers can announce row/column relationships.
- [x] **Language declared**: `<html lang="en">` on every page.
- [x] **Descriptive page titles**: every page has a unique `<title>` in the
      form "Page Name · Bich Nguyen" and a matching meta description.
- [x] **Download links labeled with format and size**: so users (especially
      those on limited data plans or assistive tech) know what they're
      about to open before they click.

## Contrast ratios used (WCAG AA requires ≥4.5:1 for normal text)

| Combination | Ratio | Passes |
|---|---|---|
| Ink text (#1B2A22) on page background (#F5F6F0) | 13.8 : 1 | ✅ |
| Teal-dark links (#1F4D44) on white cards | 9.5 : 1 | ✅ |
| Teal links (#2F6F62) on white | 5.9 : 1 | ✅ |
| Gold accent text (#9C6B2B) on white | 4.6 : 1 | ✅ |
| White text on dark footer/section (#1B2A22) | 15.0 : 1 | ✅ |
| White button text on teal-dark button | 9.5 : 1 | ✅ |

## Please verify yourself before publishing

These depend on judgment calls or tools I can't fully replicate here — do a
final pass with real assistive technology if you can:

- [ ] **Run an automated scan.** Free tools: the [WAVE browser
      extension](https://wave.webaim.org/) or Chrome DevTools' built-in
      Lighthouse Accessibility audit. Run it on each page once the site is
      live (or open the HTML files locally in Chrome and run Lighthouse
      against `file://`).
- [ ] **Screen-reader spot check.** If you have access to VoiceOver (Mac,
      built in: Cmd+F5), NVDA (Windows, free), or a phone screen reader,
      tab through the homepage and one document page to confirm headings,
      links, and the download buttons are announced sensibly.
- [ ] **Zoom test.** In your browser, zoom to 200% and confirm nothing gets
      cut off or overlaps (Ctrl/Cmd + "+").
- [ ] **PDF accessibility.** The downloadable PDFs in `downloads/` were
      converted directly from your Word documents. If you want them to be
      fully screen-reader accessible (tagged headings, alt text, reading
      order), the most reliable way is to re-export them from Word with
      "Check Accessibility" run first (Word: Review → Check Accessibility),
      since automated DOCX→PDF conversion doesn't always preserve every
      accessibility tag perfectly.
- [ ] **Photo consent/comfort check.** You've confirmed you're comfortable
      publishing your headshot — just flagging it again since it's the one
      piece of biometric-adjacent content on the site.
- [ ] **Re-check after any edit.** If you add new content (e.g., the
      teaching video), give it the same treatment: real alt text or
      captions for any new image/video, correct heading level, and a
      keyboard-reachable control.

## If you add the teaching video later

- Prefer an embed with a **transcript or captions** available (YouTube's
  auto-captions are a reasonable starting point — review and correct them
  since auto-captions have errors).
- Make sure the video player itself is keyboard-operable (most standard
  embeds like YouTube/Vimeo already are).
- Give the embed's surrounding `<iframe>` a descriptive `title` attribute
  (e.g., `title="Classroom teaching sample, Foundation Grammar course"`).
