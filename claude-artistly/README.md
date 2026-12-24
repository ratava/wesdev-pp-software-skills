# Artistly Books — Claude build

A sister skill to [VideoExpress Scripting](../README.md), packaged as a **Claude plugin**. It turns a story, manuscript, comic script or recipes into a book with pictures made in [Artistly](https://artistly.ai) (by PaulPonna.com): picture books for ages 0 to 8, middle-grade and YA chapter books, comics and manga, and cookbooks, formatted for Amazon KDP as a paperback, hardcover and Kindle eBook.

## How it works

1. **Intake:** the book type and age band, your text (or help writing it, chapter by chapter for a novel), languages and translated editions, the formats, trim and page count checked against KDP's limits, the page layout (a template or a book you like, settled before any picture), fonts, and the art style: one of the 75 VideoExpress Scripting style sheets, or artwork you supply.
2. **Plan:** each page, chapter opening, comic page or recipe spread, with its layout and pictures composed to leave room for the words.
3. **Bible:** locked character, outfit, location and prop descriptions, and a checked reference sheet for each main character.
4. **Book pack:** a paste-ready Artistly prompt for every picture and the covers, with its Artistly settings (AI Image Designer v6, or Consistent Characters for pictures with the main characters).
5. **Review:** every picture checked against the bible at full size, failures fixed across the book, and a review copy for sign-off.
6. **Build:** `scripts/book-builder.html` runs in any web browser with nothing to install. You choose the book folder and work through its steps (cover text, pages, book text and templates, comic pages); it makes the KDP interior PDF (real text for chapter books, builder-lettered balloons for comics), the paperback wrap cover, the hardcover cover, the review copy, the eBook cover and the Kindle EPUB with alt text.

Story text and lettering are set in real fonts by the builder, never drawn by Artistly. You need Artistly (a separate purchase from PaulPonna.com) and a free Amazon KDP account.

## Installing

Add the marketplace `ratava/wesdev-pp-software-skills` in Claude Desktop (Customize → Personal plugins → **+** → Browse plugins → Add Marketplace) and install **Artistly Books**, or **wesdev-pp-software-skills** for all three skills in one plugin (install one or the other, not both). For Claude web, mobile or the Free plan, zip the `skills/artistly-books` folder (so the zip contains the folder itself) and upload it under **Customize → Skills**.

## Contents

```
claude-artistly/                     plugin root
├── .claude-plugin/plugin.json       plugin manifest
└── skills/
    └── artistly-books/       the skill
        ├── SKILL.md
        ├── references/              Artistly, KDP, page-plan and book-type guides, plus style sheets and prompt rules shared with VideoExpress Scripting
        └── scripts/                 book-builder.html (the book builder), book.example.json
```
