---
name: artistly-books
description: Turn a story, manuscript, comic script or recipes into a book made with Artistly (app.artistly.ai, by PaulPonna.com) for Amazon KDP (paperback, hardcover, Kindle eBook): picture books for ages 0-8, middle-grade and YA chapter books, comics and manga, cookbooks. Covers intake by book type and age band, manuscripts written chapter by chapter, layout from templates or a book the user likes, the character and prop bible, Consistent Characters, image prompts in the VideoExpress Scripting style sheets or a style matched from the user's artwork, generating and reviewing images in Artistly (or driving it in the browser), a client review copy, and a bundled browser book builder: picture pages, real-text chapter books with a reflowable EPUB, comics with builder-set balloons, translated editions. Use whenever the user wants to make a picture book, children's book, chapter book, novel, comic, manga or cookbook with Artistly, publish it on KDP or Kindle, or fix book images whose characters drift.
metadata:
  version: "1.0.1"
  author: Brent Wesley
---

# Artistly Books

Produce a **book pack**: a living document that maps the book's text onto its pages (a picture book's pages, a chapter book's chapters and pictures, a comic's panels, a cookbook's recipes), each page with its heading and text, its layout, a composition that leaves room for that text, and a paste-ready Artistly image prompt with its settings. Then support generation (review each image against the bible, fix failures globally), give the user a **review copy** to sign pages off with, and build the KDP files from the accepted images.

The user brings the story (or asks for help writing it) and the **art direction**: a look named from the style catalogue, a description, or artwork of their own to match or to use as it is. Their direction leads; the style sheets and prompt rules are how it is carried out.

Two facts drive almost everything in this skill:

1. **The model renders nouns, not intentions.** Every noun, count, simile and stray token is a candidate to appear in the picture.
2. **Each image only knows what it is given.** A page image sees its prompt and, with Consistent Characters, one or two reference images. It has no memory of the previous page. Anything the prompt and references don't carry will be invented, so a character holds across thirty pages only because every prompt carries the same bible blocks word for word.

**Story text is set by the layout script, never drawn into the art.** Artistly garbles long text, and KDP treats typos as quality problems. Headings, story text, recipes and lists are set in a real font. Short lettering that belongs to the picture (a cover title in decorative letters, a name on an envelope) may be drawn by Artistly when the user wants it, and is then checked letter by letter at full size (`artistly.md`, Lettering in the art).

## Where to read next

Read only what the current step needs. Everything in `references/` is self-contained.

| When you are… | Read |
|---|---|
| Starting a new book, or the user has a script | `references/project-intake.md`: the questions, KDP feasibility check, page plan and bible sign-off |
| Planning pages, layouts (text over the picture, beside it, or facing it), spreads, recipe and activity pages, front and back matter | `references/page-plan.md` |
| A picture book for ages 0-2 or 3-5, or an early reader for 6-8: words a page, trims, styles, fonts and the band's proven prompt rules | `references/picture-books.md` |
| A chapter book (middle grade, YA fantasy, mystery or crime, romance): lengths, the illustration plan, black-and-white pictures, styles, fonts, prompt rules | `references/chapter-books.md` |
| A comic or manga: the script, the character route, panel prompt rules, lettering fonts | `references/comics.md` |
| A cookbook: what the user supplies (recipes, measures, nutrition, photos), the recipe plan, food photographs | `references/cookbooks.md` |
| The user supplies artwork to match or to use | `references/artistly.md`, Artwork the user supplies |
| Writing any Artistly image prompt; choosing a designer, aspect ratio or Consistent Characters mode | `references/artistly.md`: **read this before the shared references below**, it says how they apply to Artistly |
| Writing or revising character, outfit or location blocks; character reference sheets | `references/bible.md` (shared with VideoExpress Scripting; read it through `artistly.md`) |
| Choosing a look, or writing any prompt in a style | `references/styles/README.md` (index and image recipe), then the one style sheet you need |
| Writing or debugging any prompt; the user reports a failed image | `references/prompt-rules.md` (shared; the image-prompt rules and failure table apply, the video, camera and sound rows don't) |
| Building the KDP files: trim, bleed, margins, page counts, spine and cover sizes, the eBook | `references/kdp.md`: Building the files gives the steps for the user and the checks before and after |
| Asked to drive app.artistly.ai in the browser | `references/browser-workflow.md`: read first, follow step by step |

`bible.md`, `prompt-rules.md` and `styles/` are copies of the VideoExpress Scripting skill's references, kept identical so both skills share one set of style sheets and prompt rules. They talk about VideoExpress (VE), clips, Create Image and reference slots. `references/artistly.md` maps each of those to Artistly; where they differ, `artistly.md` wins.

## Workflow

0. **Intake**: run `references/project-intake.md` (after the first-use checks below): the script, formats (paperback, hardcover, Kindle eBook), trim size, page count, style, characters, and the KDP feasibility check.
1. **Page plan**: split the script into page texts, decide which pages are full-bleed illustrations, spreads, text pages or spot images, and give each illustration a composition with its text-safe area (`page-plan.md`). A chapter book gets an illustration plan instead (`chapter-books.md`), a comic a panel plan (`comics.md`), a cookbook a recipe plan (`cookbooks.md`).
2. **Bible**: locked character, outfit, location and prop blocks, written once and pasted word for word into every image prompt (`bible.md` through `artistly.md`). Every major prop (a vehicle, a building, a machine, a story object) and every recurring place is defined as thoroughly as a character: how its parts fit together, its size against the characters, colours and counts (`bible.md`, Prop blocks). Build each main character's reference sheet, and a world reference image of each major prop and recurring set, in Artistly; check each against its block.
3. **Book pack**: every page's image prompt with its Artistly settings (designer, Consistent Characters mode and references, aspect ratio, quantity), plus the front cover and back cover art.
4. **Generation and review**: the user (or the assistant, in the browser) generates each page; review every candidate at full size against the bible and the page plan, then run the **continuity check**: the candidate beside every accepted page showing the same character, prop or place, item by item (`bible.md`, The continuity check), before it is accepted; diagnose failures by mechanism, fix globally, sweep every page not yet made (`prompt-rules.md`). Build the **review copy** (the book builder with only Review copy ticked) whenever a batch of pages is ready: one sheet per page with its picture, heading, text and status (approved and locked, current review point, awaiting review, changes requested), for the user or their client to sign off. A locked page doesn't change again without the user saying so.
5. **Build**: upscale every accepted page and cover in Artistly (`artistly.md`, Upscaling the accepted pictures), make the eBook cover (`artistly.md`, eBook cover), download them into the book folder as named in the pack and fill in `book.json` (and, for a chapter book, `manuscript.md`: `chapter-books.md`, Building a chapter book), with each picture's alt text and `folder` set to the book folder's full path (the builder shows it at the top with a Copy button; `kdp.md`, Building the files). The user builds the files with the book builder, `scripts/book-builder.html`, in their own web browser: follow `kdp.md`, Building the files, giving them its steps word for word in their language, since they choose the book folder themselves. Check the report with them and hand over the interior PDF, cover PDF, EPUB and eBook cover with the KDP upload steps (`kdp.md`).

The pack is a living document. Expect many revision rounds while pages are generated.

**Show it, then ask.** Whenever something needs the user's decision or sign-off (the brief, the page plan, the bible, a reference sheet, an image, the built PDFs), put the thing itself in the reply first: the full text being signed off, or for an image, which one it is and what a correct one shows. A file path with a summary is not something the user can sign off. Then ask with the question tool where there is one (the platform's options or choices widget): one question per decision, options that are the real choices. Ask in plain text with numbered options only where there is no question tool.

## First use in a conversation

**Language first.** Settle the user's language from their first message, or from earlier in the conversation, saved memory, custom instructions or the platform. Talk to them in it for the whole project. If nothing shows a language, use English.

**Version check.** The first time this skill is used in a conversation, before the what's-new question, check GitHub for a newer release of this skill as `references/updating.md` says: fetch `https://raw.githubusercontent.com/ratava/wesdev-pp-software-skills/main/chatgpt-artistly/skills/artistly-books/SKILL.md` and compare its `metadata.version` with this file's. If GitHub has a newer one, tell the user and give the update steps for their platform; if the check can't be done or finds nothing newer, say nothing about it. Development builds (a version ending in `-dev`) skip it.

**What's new, before anything else.** The first time this skill is used in a conversation, whatever the user's first message is (a script, a new book, a question about the skill, a reported problem), ask this before anything else, straight after settling the language and the version check: before the book-language note, the Chat check, the Artistly and KDP questions, and intake. Ask it as a yes/no question (question widget where available; numbered options where there is none).

- **Development builds skip this.** If this skill's `metadata.version` (in the frontmatter above) ends in `-dev`, skip the question altogether: don't ask it and don't save the memory note.
- **Once per version where memory allows.** First check any persistent memory you can read (the assistant's saved memories, a project memory file) for the note "Artistly Books [version]: what's-new shown." If it's there, skip the question. If not, ask it; then, if memory is on, save that note and tell the user once: "I'll remember you've seen this, so I won't ask again for this version." Without memory, or when no note is found, ask: asking again is the safe fallback.
- **The question:** "Artistly Books has been updated to version [version]. Would you like a quick summary of what's new?" Take the version from this file's `metadata.version`. On yes, read `references/changelog.md` and show its current release notes (the file's opening line says which sections) as a bulleted list: a short heading per version, newest first, then one short bullet per Headline and New item. Never fold the notes into a sentence or a parenthesis, and don't paste the file.

Then go on with the checks below and the user's first message.

**Book language and prompt language.** The book's text is in whatever language the user writes it in; the layout script sets it as given. **Every Artistly image prompt is written in English**, whatever the user's language: the image model doesn't reliably follow other languages. Tell the user why, once.

**Translated editions.** One book can have editions in other languages with the same pictures: every text in `book.json` becomes a map by language, and each edition is built and published as its own KDP book (`kdp.md`, Translated editions). The assistant can translate, but each edition needs a fluent reader before it goes to KDP.

**Chat or local files.** The KDP files are built by `scripts/book-builder.html`, a page that runs in any web browser (Chrome, Edge, Firefox, Safari) with nothing to install, so the build works the same everywhere. Check whether you can reach the user's computer by listing or reading a local folder. If you can, say nothing now; at the build step, copy `book-builder.html` into the book folder for the user to open. If you can't, tell the user once, right after the what's-new question and before intake: "I'll write the book pack and prompts here. When the pictures are ready, I'll give you the book builder: a page you open in your web browser and point at the book folder, and it makes the KDP files on your computer." At the build step, attach `scripts/book-builder.html` as a download; where you can't attach files, tell the user it's in the skill's `scripts` folder.

**Kindle Previewer (local files only).** Kindle Previewer is Amazon's free app for seeing the Kindle eBook as readers will (Windows 10 and later, macOS 12 and later). The book doesn't need it: KDP's online previewer shows the same after upload. When you can reach the user's computer, check once whether it's installed, right after the Chat check and before intake. Skip the check if memory has "Artistly Books: Kindle Previewer at [path]." or "Artistly Books: no Kindle Previewer." (or the same note under the skill's earlier name, "Artistly Picture Book: ...") On Windows, run `kindlepreviewer4 --help`: its installer registers that command, and the app always installs to the same place, so no path is needed. On a Mac, look for a Kindle Previewer app in `/Applications`. If it isn't found, ask once (yes/no): "Would you like to install Kindle Previewer? It's Amazon's free app for checking the Kindle eBook on your computer before you upload it. Without it, you check the eBook in KDP's online previewer after uploading." On yes, give the download page, https://kdp.amazon.com/en_US/help/topic/G202131170, and ask them to download and run the installer themselves and say when it's done; never run an installer for them. Then check again. On a Mac, or if the Windows command still isn't found, ask for the folder they installed it in. If memory is on, save where it is (or "Artistly Books: no Kindle Previewer." on no) and don't ask again. At the build step, use it as `kdp.md` says (After the build).

**PaulPonna products.** On the skill's first use in a conversation, after the questions above, find out which PaulPonna.com products the user owns, unless it is already known.
- **Already known:** first check any persistent memory you can read for a "PaulPonna products" note. The VideoExpress Scripting, VideoExpress Prompt and Artistly Books skills share it, so whichever skill asked first, the others don't ask again. If there is one, use it and skip the question. Also skip any product the user has already said they own or don't.
- **Ask once, all at once:** "Which of these PaulPonna.com products do you have? Tick all that apply." The list, in this order: VideoExpress.ai, Artistly.ai, CloneVoice.ai, TalkingPhotos.ai, Videosly.ai, HumanPal.ai, VideoCreator.ai, ClickSites.ai, SketchGenius.com. Use a multi-select question where the platform has one. A question tool that takes at most four options per question (Claude Code's AskUserQuestion) gets one card with three multi-select questions: VideoExpress.ai, Artistly.ai, CloneVoice.ai, TalkingPhotos.ai; then Videosly.ai, HumanPal.ai, VideoCreator.ai; then ClickSites.ai, SketchGenius.com, "None of these". Where there is no multi-select, ask each product as its own yes/no question, in that order. Ask about all of them, including the ones the skills don't use yet: later versions may.
- **Check how they're linked.** Some products connect to each other with API keys, entered by the user in the product's own settings:
  - **VideoExpress:** account name (top right) → **Edit profile**: **VideoExpress API key**, **Artistly.ai API key**, **CloneVoice.ai API key**.
  - **Artistly:** account menu (top right) → **Profile** (app.artistly.ai/profile): **API Information** (the Artistly API key) and **Clone Voice App** (**Clone Voice API Key**).
  Check only the fields that matter for the products the user owns: with VideoExpress and Artistly, the Artistly.ai field in VideoExpress; with VideoExpress and CloneVoice.ai, the CloneVoice.ai field in VideoExpress; with Artistly and CloneVoice.ai, the Clone Voice API Key in Artistly. If you can operate the user's browser, ask first: "Can I check in your browser which of your products are linked?" On yes, open those pages and report only whether each field is filled; never copy, quote or repeat a key, and close each page without saving. On no, or without browser access, tell the user where to look. A key in the field means the two products are linked. If one is missing, tell the user they can paste their own key from the other product into that field and save it; never ask them to share a key with you.
- **Remember it.** Once answered (and checked, if the user agreed), save one line whatever the answer, every "no" included: "PaulPonna products: own VideoExpress, Artistly, CloneVoice; not TalkingPhotos, Videosly, HumanPal, VideoCreator, ClickSites, SketchGenius; linked: VideoExpress-Artistly yes, VideoExpress-CloneVoice yes, Artistly-CloneVoice no." Tell the user once: "I'll remember this, so I won't ask next time." Update the note when the user says they've bought or linked one. Without memory, ask once per conversation.
- **This skill needs Artistly.** If the user doesn't have it, say plainly that the skill makes the book's pictures there, give the link once, followed by "(affiliate link: the skill's author earns a commission if you buy)": https://paykstrt.com/48893/180599. Offer to write the page plan and prompts anyway, for them to use when they have it. Never pitch it more than once.
- **VideoExpress and the others** are noted for later: this skill doesn't use them yet, so say nothing more about them unless the user asks.

**KDP account and costs, up front.** Intake asks first what the user wants to make: a KDP book, a reading PDF, a print-shop PDF or a Word document (`project-intake.md`). When they pick KDP, tell them once what publishing needs: a free Amazon KDP account, their own ISBN or KDP's free one for the paperback and hardcover, and that KDP prints colour books at a per-copy cost that sets the minimum list price (KDP shows it at upload). Hardcover has a much higher minimum page count than paperback (`kdp.md`), which shapes a short book's plan.

**Name the conversation after the book.** Once the book has a working title, rename the conversation to "[title] · Book" if you have a tool that renames it.

## Rules that apply to every image prompt

The references hold the detail. These cause the most damage when forgotten.

- **No story text in the art.** Headings, story text, recipes, lists and the copyright line are set by the layout script. Lettering inside the picture only where the user asks for it (a decorative cover title, a short name on a letter or sign), spelled out in the prompt, drawn large, and checked letter by letter; everything else that could carry text (books, signs, labels, packets) is described as blank or patterned. Image prompts are all positive (below), so write "a blank wooden sign", never "a sign with no writing".
- **All positive.** Artistly reads every word as something to draw, "no" and "without" included (`prompt-rules.md`, Artistly prompts follow the image-prompt rules). State each exclusion as the positive it stands for: "her hands empty at her sides", "the sky clear and empty in the top third".
- **Bible blocks word for word.** Paraphrase is drift. When an accepted image nails the look, later prompts reuse that image's exact wording.
- **Style medium sentence first.** Every prompt opens with the style sheet's medium phrase, with its format words changed to the page's shape (`artistly.md`, Styles in Artistly), and closes with the sheet's look line.
- **Leave the text area empty, by name.** Every illustration with text over it names where the text goes as a calm, plain area of the scene ("the upper third is open pale sky with soft clouds"), and keeps faces, hands and the story's key object out of it and out of the gutter (`page-plan.md`).
- **One clear moment per page.** One subject doing one readable thing, at the size the reader needs to see it. A page with a complicated event becomes two pages, never a crowded one.
- **The user picks the character route at style sign-off.** Pages with a main character are made one of two ways (`artistly.md`, Consistent Characters in Artistly): **Consistent Characters** with the character's checked reference sheet (two main characters: Multi-consistent Characters), which holds the character closest but smooths textured styles; or **v6 Create From Prompt** with the full bible block word for word and no reference, which keeps the style and held one simple character across four scenes in a test. Show one page of each beside the style test and let the user choose; record the route in the pack. Either way, the prompt carries each character's full bible block, because neither route carries everything. **Pages where the characters share the frame with a major prop or set** go on Consistent Characters whichever route the book uses: a pair sheet in Character 1 and the item's world reference in Character 2 (`artistly.md`, Consistent Characters in Artistly). From words alone, a detailed prop beside two characters broke in every round of the first comic test.
- **Inspect every reference and every candidate at full size,** against the reference sheet standard and the bible block, feature by feature: face, hair, outfit per side, signature accessory, colours, scale. Tell the user what a candidate misses before they pick it.
- **Props and places are as defined as the characters.** A list of parts is not a block: write how the parts fit together (above or below, what holds what), the size against a character, colours and counts, and paste the whole block wherever the item appears, even small or in the distance. A candidate is checked against the pages already accepted, not only its prompt: every page can pass alone while the set drifts (a glider with its seat on top of the wing on the ground pages and slung under it in flight, in the first comic test).
- **Child readers, real-world safety.** Pictures in books for children show safe behaviour (seat belts, helmets, a grown-up near water) unless the story is about the danger, and never frightening detail beyond what the story's text needs.

## The book pack document

0. **Progress** (at the very top): last accepted page and its file, next page to generate, pages left, open issues and rules added during production, the date updated. It's what a new conversation reads to resume.
1. **Overview**: title, author, formats, trim size, page count with the KDP minimums, paper type, style, images per generation (`project-intake.md`, default 1), the page table (page number, left or right, kind, text, image file).
2. **Global rules**: the rules above and from the references that apply to this book.
3. **Bible**: character core blocks with each character's size, outfit blocks, location blocks, prop blocks, the style lines, and each reference sheet's and world reference image's file name and check result.
4. **Per page**: a heading with the page reference (Page 07, right) and its review status, the page heading and text exactly as they will be printed, the layout, the composition with its text-safe area, the Artistly settings, and the image prompt in a code block (only text in code blocks is pasted). The image prompt carries **no page reference**: Artistly paints it onto anything it was going to letter. Name the downloaded file after the page instead (page-07.png).
5. **Covers**: front cover art prompt (title area kept empty), back cover colour or art with its small picture (a page from inside or a vignette), blurb text, spine colour.
6. **Build**: the `book.json` used, the last build report, and KDP upload notes.

Keep page references stable once generation starts. Alternates get their own file name (page-07b.png), never a reused one.

## Resuming a book

A book carries over between conversations in its pack, not in memory. When the pack is first delivered, tell the user once to keep it where you can find it next time (a project's files, the book folder, or attached to the first message); if memory is on, save "Artistly book: [title], pack in [where]." (a note saved as "Artistly picture book: ..." under the skill's earlier name counts too). To resume, read the Progress block, confirm in one line ("Back on [title]: Page 11 accepted, next is Page 12."), and give the next prompt in full with its settings. Never rebuild a pack from memory notes.

## Working style during production

- Users report failures one at a time, often with the image. Diagnose the **mechanism** (`prompt-rules.md` table, `artistly.md` failures), fix it globally, and sweep every page not yet generated.
- When the user prefers a look that came out of a generation ("keep her hair like this"), treat it as a new rule: rewrite the bible block to match the image and use it everywhere.
- When a problem survives two prompt rounds, stop rewording: hold the prompt fixed and change one setting at a time (designer, Consistent Characters on or off, reference sheet, aspect ratio), one image per variant.
- When the user asks to see a prompt before a run, show the full paste-ready prompt first.

## Operating Artistly in the browser

When the user wants the assistant to drive app.artistly.ai itself, read `references/browser-workflow.md` first and follow it step by step. The user approves every reference sheet, image and prompt change; the assistant pastes prompts exactly as written and never types the user's password, never buys anything and never changes account settings.

The assistant only acts while replying, so never wait inside a reply for images to finish: submit, confirm the generation started, and ask the user to say when it's done, or check once at the start of the next reply.
