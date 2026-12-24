# Artistly Books — ChatGPT build

A sister skill to [VideoExpress Scripting](../README.md), packaged as a plugin for ChatGPT, and the build for Grok, Gemini and DeepSeek as well. It turns a story, manuscript, comic script or recipes into a book with pictures made in [Artistly](https://artistly.ai) (by PaulPonna.com): picture books for ages 0 to 8, middle-grade and YA chapter books, comics and manga, and cookbooks, formatted for Amazon KDP as a paperback, hardcover and Kindle eBook.

## How it works

1. **Intake:** the book type and age band, your text (or help writing it, chapter by chapter for a novel), languages and translated editions, the formats, trim and page count checked against KDP's limits, the page layout (a template or a book you like, settled before any picture), fonts, and the art style: one of the 75 VideoExpress Scripting style sheets, or artwork you supply.
2. **Plan:** each page, chapter opening, comic page or recipe spread, with its layout and pictures composed to leave room for the words.
3. **Bible:** locked character, outfit, location and prop descriptions, and a checked reference sheet for each main character.
4. **Book pack:** a paste-ready Artistly prompt for every picture and the covers, with its Artistly settings (AI Image Designer v6, or Consistent Characters for pictures with the main characters).
5. **Review:** every picture checked against the bible at full size, failures fixed across the book, and a review copy for sign-off.
6. **Build:** `scripts/book-builder.html` runs in any web browser with nothing to install. You choose the book folder and work through its steps (cover text, pages, book text and templates, comic pages); it makes the KDP interior PDF (real text for chapter books, builder-lettered balloons for comics), the paperback wrap cover, the hardcover cover, the review copy, the eBook cover and the Kindle EPUB with alt text.

Story text and lettering are set in real fonts by the builder, never drawn by Artistly. You need Artistly (a separate purchase from PaulPonna.com) and a free Amazon KDP account.

## Installing

**ChatGPT.** Open Settings → Plugins → Add → Add a Marketplace, enter `ratava/wesdev-pp-software-skills`, then install **Artistly Books**. Without plugins, zip the `skills/artistly-books` folder and upload it through ChatGPT's skills settings.

**Grok (xAI).** Free trial and paid plans only. Ask Grok to install it from GitHub, giving it this folder, not the repo root:

```
Install this skill into my skill library from GitHub. The link is one skill folder (SKILL.md plus its references and scripts folders); install only this folder:
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt-artistly/skills/artistly-books
```

**Gemini.** In the Gemini app, upload the `artistly-books` folder under Customize → Skills → Create → Upload. In Gemini CLI: `gemini skills install https://github.com/ratava/wesdev-pp-software-skills.git --path chatgpt-artistly/skills/artistly-books`.

**DeepSeek Harness.** Plugins → add `github:ratava/wesdev-pp-software-skills`: the plugin serves all three skills. Or copy the folder into `~/.agents/skills/`.

## Contents

```
chatgpt-artistly/                    plugin root
├── plugin.json                      plugin manifest
├── .codex-plugin/plugin.json        compatibility manifest
└── skills/
    └── artistly-books/       the skill
        ├── SKILL.md
        ├── agents/openai.yaml       app metadata
        ├── references/              Artistly, KDP, page-plan and book-type guides, plus style sheets and prompt rules shared with VideoExpress Scripting
        └── scripts/                 book-builder.html (the book builder), book.example.json
```
