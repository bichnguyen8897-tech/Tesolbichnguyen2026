#!/usr/bin/env python3
"""Generates the static HTML pages for the portfolio from shared
header/footer templates. Run: python3 build.py
This script is a build convenience only -- it is NOT needed once the
HTML files exist, and does not need to ship with the final site
(though it's harmless to leave in the repo for future edits)."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

NAV = [
    ("index.html", "Home"),
    ("about.html", "CV / Résumé"),
    ("philosophy.html", "Teaching Philosophy"),
    ("syllabi.html", "Syllabi"),
    ("lesson-plans.html", "Lesson Plans"),
    ("materials.html", "Materials & Curriculum"),
    ("assessment.html", "Assessment"),
    ("feedback.html", "Student Feedback"),
    ("videos.html", "Teaching Videos"),
    ("research.html", "Academic Research"),
]

SITE_NAME = "Bich Nguyen"
SITE_SUB = "M.A. TESOL — Teaching Portfolio"
EMAIL = "bichnguyen8897@gmail.com"
PHONE = "(801) 494-3370"

def nav_html(current):
    items = []
    for href, label in NAV:
        current_attr = ' aria-current="page"' if href == current else ""
        items.append(f'<li><a href="{href}"{current_attr}>{label}</a></li>')
    return "\n        ".join(items)

def page(title, description, current, body, extra_head=""):
    nav = nav_html(current)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} · {SITE_NAME}</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,300;0,500;0,600;1,500&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
{extra_head}
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>

<header class="site-header">
  <div class="wrap">
    <a class="site-title" href="index.html"><small>{SITE_NAME}</small>{SITE_SUB}</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" id="nav-toggle-btn">
      Menu
    </button>
    <nav class="site-nav" id="primary-nav" aria-label="Primary">
      <ul>
        {nav}
      </ul>
    </nav>
  </div>
</header>

<main id="main">
{body}
</main>

<footer class="site-footer" id="contact">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <h2>Contact</h2>
        <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p>Phone: <a href="tel:+18014943370">{PHONE}</a></p>
      </div>
      <div>
        <h2>Portfolio</h2>
        <ul>
          <li><a href="about.html">CV / Résumé</a></li>
          <li><a href="philosophy.html">Teaching Philosophy</a></li>
          <li><a href="research.html">Academic Research</a></li>
        </ul>
      </div>
      <div>
        <h2>A note on privacy</h2>
        <p>I've kept student names, faces, and individual student work off
        this site. If you'd like to see a full document or discuss anything
        further, just <a href="mailto:{EMAIL}">reach out</a>.</p>
      </div>
    </div>
    <p class="footer-note">© 2026 {SITE_NAME}. Site content reflects the author's own original teaching materials, curricula, and research.</p>
  </div>
</footer>

<script>
  (function () {{
    var btn = document.getElementById('nav-toggle-btn');
    var nav = document.getElementById('primary-nav');
    if (!btn || !nav) return;
    btn.addEventListener('click', function () {{
      var isOpen = nav.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    }});
    // Reset nav state on resize back to desktop width so it doesn't stay hidden
    var mq = window.matchMedia('(min-width: 781px)');
    mq.addEventListener('change', function (e) {{
      if (e.matches) {{
        nav.classList.remove('is-open');
        btn.setAttribute('aria-expanded', 'false');
      }}
    }});
  }})();
</script>
</body>
</html>
"""

def write(fname, html):
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname)

PAGES = {}  # filled in by page_*.py content strings, see below

if __name__ == "__main__":
    print("Import this module's `page()` and `write()` from a content script.")
