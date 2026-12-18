# Artistly Picture Book — ChatGPT build

A sister skill to [VideoExpress Scripting](../README.md), packaged as a plugin for ChatGPT, and the build for Grok, Gemini and DeepSeek as well. It turns a story script into an illustrated children's picture book with pictures made in [Artistly](https://artistly.ai) (by PaulPonna.com), formatted for Amazon KDP as a paperback, hardcover and Kindle eBook.

## How it works

1. **Intake:** your story script (or help writing one), the formats (paperback, hardcover, Kindle eBook), trim size and page count, checked against KDP's limits, and the art style: one of the 67 VideoExpress Scripting style sheets, or artwork you supply.
2. **Page plan:** each page's text, layout and a composition that leaves room for the text.
3. **Bible:** locked character, outfit and location descriptions, and a checked reference sheet for each main character.
4. **Book pack:** a paste-ready Artistly prompt for every page and both covers, with its Artistly settings (AI Image Designer v6, or Consistent Characters for pages with the main characters).
5. **Review:** every picture checked against the bible at full size, failures fixed across all pages, and a review copy for sign-off.
6. **Build:** `scripts/book-builder.html` runs in any web browser with nothing to install. You choose the book folder and it makes the KDP interior PDF, the paperback wrap cover, the hardcover cover, the review copy, the eBook cover and a fixed-layout Kindle EPUB with alt text. `build_book.py` makes the same print files with Python, if you prefer.

Story text is set in a real font by the builder, never drawn by Artistly. You need Artistly (a separate purchase from PaulPonna.com) and a free Amazon KDP account.

## Installing

**ChatGPT.** Open Settings → Plugins → Add → Add a Marketplace, enter `ratava/wesdev-pp-software-skills`, then install **Artistly Picture Book**. Without plugins, zip the `skills/artistly-picture-book` folder and upload it through ChatGPT's skills settings.

**Grok (xAI).** Free trial and paid plans only. Ask Grok to install it from GitHub, giving it this folder, not the repo root:

```
Install this skill into my skill library from GitHub. The link is one skill folder (SKILL.md plus its references and scripts folders); install only this folder:
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt-artistly/skills/artistly-picture-book
```

**Gemini.** In the Gemini app, upload the `artistly-picture-book` folder under Customize → Skills → Create → Upload. In Gemini CLI: `gemini skills install https://github.com/ratava/wesdev-pp-software-skills.git --path chatgpt-artistly/skills/artistly-picture-book`.

**DeepSeek Harness.** Plugins → add `github:ratava/wesdev-pp-software-skills`: the plugin serves all three skills. Or copy the folder into `~/.agents/skills/`.

## Contents

```
chatgpt-artistly/                    plugin root
├── plugin.json                      plugin manifest
├── .codex-plugin/plugin.json        compatibility manifest
└── skills/
    └── artistly-picture-book/       the skill
        ├── SKILL.md
        ├── agents/openai.yaml       app metadata
        ├── references/              Artistly, KDP and page-plan guides, plus style sheets and prompt rules shared with VideoExpress Scripting
        └── scripts/                 book-builder.html (browser), build_book.py (Python), book.example.json
```
