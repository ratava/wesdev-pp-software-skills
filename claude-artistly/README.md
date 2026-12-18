# Artistly Picture Book — Claude build

A sister skill to [VideoExpress Scripting](../README.md), packaged as a **Claude plugin**. It turns a story script into an illustrated children's picture book with pictures made in [Artistly](https://artistly.ai) (by PaulPonna.com), formatted for Amazon KDP as a paperback, hardcover and Kindle eBook.

## How it works

1. **Intake:** your story script (or help writing one), the formats (paperback, hardcover, Kindle eBook), trim size and page count, checked against KDP's limits, and the art style: one of the 67 VideoExpress Scripting style sheets, or artwork you supply.
2. **Page plan:** each page's text, layout and a composition that leaves room for the text.
3. **Bible:** locked character, outfit and location descriptions, and a checked reference sheet for each main character.
4. **Book pack:** a paste-ready Artistly prompt for every page and both covers, with its Artistly settings (AI Image Designer v6, or Consistent Characters for pages with the main characters).
5. **Review:** every picture checked against the bible at full size, failures fixed across all pages, and a review copy for sign-off.
6. **Build:** `scripts/book-builder.html` runs in any web browser with nothing to install. You choose the book folder and it makes the KDP interior PDF, the paperback wrap cover, the hardcover cover, the review copy, the eBook cover and a fixed-layout Kindle EPUB with alt text. `build_book.py` makes the same print files with Python, if you prefer.

Story text is set in a real font by the builder, never drawn by Artistly. You need Artistly (a separate purchase from PaulPonna.com) and a free Amazon KDP account.

## Installing

Add the marketplace `ratava/wesdev-pp-software-skills` in Claude Desktop (Customize → Personal plugins → **+** → Browse plugins → Add Marketplace) and install **Artistly Picture Book**, or **wesdev-pp-software-skills** for all three skills in one plugin (install one or the other, not both). For Claude web, mobile or the Free plan, zip the `skills/artistly-picture-book` folder (so the zip contains the folder itself) and upload it under **Customize → Skills**.

## Contents

```
claude-artistly/                     plugin root
├── .claude-plugin/plugin.json       plugin manifest
└── skills/
    └── artistly-picture-book/       the skill
        ├── SKILL.md
        ├── references/              Artistly, KDP and page-plan guides, plus style sheets and prompt rules shared with VideoExpress Scripting
        └── scripts/                 book-builder.html (browser), build_book.py (Python), book.example.json
```
