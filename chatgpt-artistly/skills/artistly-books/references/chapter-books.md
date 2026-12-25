# Chapter books: middle grade and YA (ages 9 to 17)

Read after intake picks a middle-grade book, YA fantasy, mystery or crime, or another novel for teenagers (romance, adventure). A chapter book is mostly text with a few pictures: chapter header art, spots, a map, the cover. It is built by the book builder's **prose engine**: real text in embedded fonts in the print PDF, and a reflowable Kindle EPUB (Building a chapter book, below). Four test books were made this way in December 2026: a middle-grade novella (ages 9-12), a YA fantasy, a YA mystery and a YA romance in Hindi, all approved.

## Lengths and reading level

| | Middle grade (9-12) | YA (13-17) |
|---|---|---|
| **Book** | 20,000 to 50,000 words | 50,000 to 100,000 words |
| **Chapter** | 1,500 to 3,000 words | 2,000 to 4,000 words |
| **Sentences** | Mostly short and plain, dialogue-led, a new idea per paragraph | The full adult range |
| **Vocabulary** | What a confident 10-year-old reads alone; a hard word explained by its sentence | Unrestricted, but clear |
| **Pictures** | A header per chapter, a spot or two, a map | A header per chapter, a map, part dividers |

These are publishing norms, not KDP rules; a novella (the test books ran 2,900 to 4,500 words) is fine too. When the user writes with Claude (`project-intake.md`, Manuscript), keep each chapter at the band's level and length, and show it in full before the next.

**Page count from the words**: about 340 words a page at the templates' 11.5 to 12 pt body on 5.5 x 8.5. Two YA test books of about 4,400 words came to 36 and 28 pages, against a brief that guessed 45 to 55. Estimate from the words, then build the sample to check. KDP's paperback minimum is 24 pages; the builder adds blank pages at the end to reach it (`min_pages`, 24 by default).

## The illustration plan

Planned per chapter, with the whole manuscript in view (where the chapter is set, which props are there, the time of day), and signed off at intake in place of a page plan (`project-intake.md`, Sign-off). For each picture: its id, the chapter, its slot, the beat it shows (a moment from the text, never a new one), the characters, props and place it shows, and its shape.

| Slot | What | Artistly shape | Proven |
|---|---|---|---|
| **Chapter header** (`header`) | Across the top of the chapter's first page, above its title | 21:9 | Three test books |
| **Spot** (`spot`) | A small picture between paragraphs, after its anchor | 1:1 | Middle grade and YA fantasy |
| **Full page** (`full`) | A plate on its own page, bleeding to the edge unless told not to | The page's shape (2:3 on 5.5 x 8.5) | **Untested** in a book |
| **Map** (`map`) | After the contents, turned a quarter when that prints it larger; place names set by the builder | 3:2 | YA fantasy |

- **Pictures show the text**: a header shows the chapter's opening or its turning moment, and the spot sits after the paragraph it illustrates (the builder moves it to the next place it fits, never leaves a hole).
- **Maps are made without names**: the builder sets the place names in real text over the picture (`labels`). Make the map unlettered ("a hand-drawn map ... with no names"); v6 left both takes in the YA fantasy test unlettered as asked.
- **The cover** is a colour picture even when the interior is black and white.

## Black-and-white interiors

KDP prints most chapter books in black ink on cream or white paper. The builder turns every picture to grey and lifts near-white paper to pure white (`picture_paper_white`, on by default), so the picture's paper matches the page.
- **Check the paper tone, not only the grey.** In the middle-grade book, "white rice paper" came back light grey (229 to 233 of 255) and lifted cleanly; in the mystery book, charcoal on toned paper came back at 180 to 185, too dark to lift, and printed as grey plates with soft edges (accepted). Look at each accepted picture in grey before upscaling.
- **Night scenes must still read in grey**: the mystery book's night headers passed with a mean of about 83 and under a fifth of the picture near black.
- **Fine lines survive**: ink lines held at 5.5 in wide at 300 DPI.
- **A mostly white map** shows a faint box where its paper is just below the lift; check it in the print preview.
- An eBook can keep its pictures in colour (`prose.ebook.colour_pictures`); the Hindi romance did.

## Styles to offer

Offer these first (`project-intake.md`, Art direction), each with its demo link from `styles/README.md`, and the full catalogue: https://docs.wesdev.com.au/videoexpress/styles/. Interior styles hold up in one ink; the cover is in colour.

| Book | Interior shortlist | Cover | Tested |
|---|---|---|---|
| Middle grade | Ink and Wash, Engraving, Charcoal and Chalk, Linocut, Marker Doodle, Greyscale Airbrush | The interior style in colour, or Fantasy Painting for fantasy | Ink and Wash made the whole book; its cover was v6 in colour. |
| YA fantasy | Engraving, Ink and Wash, Charcoal and Chalk, Linocut, Suibokuga | Fantasy Painting | Engraving inside and Fantasy Painting on the cover made the whole book. |
| Mystery or crime | Charcoal and Chalk, Ink and Wash, Greyscale Airbrush, Engraving, Vintage Horror | Comic Book (noir), or the interior style in colour | Charcoal and Chalk made the whole book; Comic Book (noir) passed a cover test but failed to keep the title area empty (below). |
| Romance | Anime: Shōjo, Pencil and Watercolour Picture Book, Gouache Picture Book, Watercolor, Ink and Wash | The interior style | Anime: Shōjo made the whole book, in colour (an eBook). |

Linocut, Marker Doodle, Greyscale Airbrush, Suibokuga and Vintage Horror are **untested** at header and spot sizes and in black-and-white print; test before offering them as sure choices.

## Fonts

All Google Fonts under the Open Font License; static or variable files both work.

| Book | Body | Display (titles, chapter numbers, cover) | Tested |
|---|---|---|---|
| Middle grade | EB Garamond | Cinzel Decorative Bold on the cover | Middle-grade book (the author preferred Cinzel Decorative to EB Garamond Bold for the title) |
| YA fantasy | EB Garamond | Cinzel | YA fantasy book, Fantasy Epic template |
| Mystery or crime | Spectral | Barlow Condensed | YA mystery book |
| Hindi (Devanagari) | Noto Sans Devanagari | Noto Sans Devanagari Bold | Hindi romance (shaped by the builder) |
| Any band, easier reading | Atkinson Hyperlegible, Lexend | | **Untested** in a chapter book |

Literata, Crimson Pro and Libre Baskerville are good reading faces too (**untested** here). A book's text in italic needs a real italic; a script with none (Devanagari) sets its italic passages as plain text or in quotes.

## Prompt rules from the test books

These add to `artistly.md` and `prompt-rules.md`; each was seen in a test book (design ids in its results).

- **Counts as shapes, one by one.** "A ruined castle with five broken towers" drew seven or more, 2 of 2; a block naming each tower left to right by its shape (slender round leaning, square, great round broken, square, slender round leaning) drew five in order, 6 of 6. "Three teeth" on a key drew two; "an iron plate whose outer edge is cut into three short square teeth side by side, with two small square gaps between them" drew three. Keep the continuity check on the weakest part (a "broken off" tower top came out whole in 4 of 8).
- **A prop's resting state wins over a changed state in the action.** A door block describing it shut stayed shut 2 of 2 when the scene said "swung wide open". Write a second block for the changed state (**untested**).
- **In-between states aren't drawn**: a door "ajar, a hand's width" came out shut or wide open, 4 of 4. Plan doors shut or wide open. Light as a shape on the floor (a fan of light from a doorway) came out as a soft pool, 2 of 2: keep such a clue in the text or give it a close spot (**untested**).
- **A simile in a block draws the simile**: a crack that "zigzags like a lightning bolt" drew a lightning-bolt symbol; "runs in sharp zigzags" drew a crack.
- **A word spreads to the neighbours**: one "boarded-up" house boarded up the whole row; name the neighbours' windows as "ordinary dark glass panes".
- **A building named by its role gets redesigned and lettered** (a cinema drew a frieze of pseudo-letters and a lettered marquee). A structural block that describes its sign band as "one smooth plain cream band, bare and empty" gave no letters in 3 of 3.
- **Tiny and fine things vanish**: a nose stud was never drawn in 8 of 8; a small object carried by a flock of birds was dropped 2 of 2; a small hand action (sewing) was lost in a wide header. Give a detail a showable size, frame closer, or leave it to the text.
- **A small figure on a wall drops behind it** (2 of 2). Accept it or frame closer.
- **The engraving style** writes an engraver's credit line under the plate (check the margin below every take) and doesn't show dusk or night (it drew daylight grey); set night chapters' pictures in a style that shows it.
- **Charcoal leaves unfinished paper at the edges** whatever the prompt says; decide at the style test whether that suits the book.
- **Reference sheet wording decides details**: "facing the viewer with the hood up" gave a hood-up front view only. Write the sheet the way the character appears in the book.
- **Covers**: v6 left the upper third empty in 0 of 4 mystery covers; Perfect Text in Image Designer held it in 2 of 2, and broke a layout v6 kept repeating. Make chapter-book covers in Perfect Text when the title area must stay clear, without lettering when the builder sets the title.

## Building a chapter book

A chapter book is built by the same book builder as every other book (`kdp.md`, Building the files: the user's steps are the same), from two files in the book folder: `manuscript.md` with the text, and `book.json` with a `prose` section. With `prose` in `book.json`, the builder makes the print interior from the manuscript, the paperback and hardcover covers at the real page count, the eBook cover and a reflowable EPUB, and leaves out the picture-page outputs.

### The manuscript

`manuscript.md` is plain text with a few marks. Write it from the signed-off chapters, quoting the user's text exactly.

```
# The Five Towers

## Part One: The Crossing

What the ravens take, they keep. What they keep, they keep for someone.

## Chapter One: The Raven Tithe

[[picture: ch01-header]]

The ravens came to Hollin on the shortest day of the year...

***

Maren Tull was on the harbour wall when it happened...
```

- `# Title` once, at the top: the book's title (if it differs from `book.json`'s title, the report says so and the manuscript's is used inside the book).
- `## Chapter One: The Raven Tithe` starts a chapter: the label, a colon, the title. A title alone (`## Prologue`) works too, and so does a numeral label (`## 1: Eleven O'Clock`), though the contents then show the colon. A manuscript with no `##` headings uses `#` for its chapters.
- `## Part One: The Crossing` starts a part: a divider page before its first chapter. Paragraphs straight after it (an epigraph) go on the divider.
- Paragraphs are separated by a blank line. `***` (or `* * *`) is a scene break.
- `[[picture: id]]` on a line of its own anchors a picture: the id is its entry in `prose.pictures`. A header picture goes straight after its chapter heading.
- `*italic*`, `**bold**`, `***bold italic***`; `\*` for a real asterisk. Straight quotes become curly ones, `...` an ellipsis, `--` an em dash and a spaced hyphen an en dash, so the manuscript can be typed plainly.

### The prose section of book.json

```json
"paper": "cream",
"prose": {
  "manuscript": "manuscript.md",
  "template": "Fantasy Epic",
  "fonts": { "r": "google:EB Garamond", "display": "google:Cinzel" },
  "front_matter": { "dedication": "For everyone who has carried something home.",
                    "copyright_lines": ["The Five Towers", "Text copyright 2026 Alex Marlow.", "Illustrations created with AI (Artistly).", "All rights reserved."] },
  "about_author": "Alex Marlow writes...",
  "pictures": {
    "map": { "file": "images/map.png", "slot": "map", "alt": "A hand-drawn map of a crescent-shaped island...",
             "labels": [ { "text": "The Grey Spine", "x": 0.72, "y": 0.22, "size": 9, "track": 0.08 },
                         { "text": "The Blackwater", "x": 0.355, "y": 0.34, "size": 7, "font": "i" } ] },
    "ch01-header": { "file": "images/ch01-header.png", "slot": "header", "alt": "Ravens stream over a harbour town...", "status": "approved" },
    "ch01-glass": { "file": "images/ch01-glass.png", "slot": "spot", "alt": "A cracked lighthouse lens..." }
  },
  "print": { "drop_cap_lines": 0 },
  "ebook": { "colour_pictures": false }
}
```

- **`fonts`**: the body faces `r`, `i`, `b`, `bi` and a `display` face, each a file in `fonts/` or a Google Font (`google:EB Garamond` or a fonts.google.com link; a family named for `r` also gives its italic and bold). Static or variable TrueType files; a variable font is cut to the weights the book uses (`weights` changes them). The book needs a real italic when its text uses italic; a script without one (Devanagari) sets italic passages as plain text.
- **`front_matter`**: the dedication and the copyright page's lines. The title page, contents (with page numbers, for a book of two or more chapters), dedication, a map and the parts come from the template and the manuscript. **`about_author`** adds an About the Author page at the end.
- **Front and back matter lists** (`front_matter.pages`, `back_matter.pages`): for more than a dedication and an About the Author page, two ordered lists, written by the builder's Pages step (`kdp.md`) or by hand. Each entry is `{ "kind", "heading", "text", "start" }`: `kind` is `half_title`, `title`, `copyright`, `dedication`, `epigraph`, `contents`, `maps`, `foreword`, `preface`, `introduction`, `acknowledgements`, `also_by` (front), or `afterword`, `appendix`, `glossary`, `notes`, `about`, `acknowledgements`, `also_by` (back); `heading` defaults to the kind's word in the book's language (`strings`); `text` uses the word editor's marks (a blank line between paragraphs, `*italic*`, `**bold**`, `## ` a subheading, `- ` or `1. ` a list item); `start` is `recto` (a right-hand page) or `any`. The title page takes a `subtitle` and `byline`, the copyright page its `text` (one line per line). Title and copyright pages are always built, in their places, and the half title and contents follow the template unless switched off; a dedication and epigraph start on a right-hand page by default. Foreword, preface, introduction, acknowledgements, afterword, appendix, glossary, notes and about the author go into the contents; headed pages start their running heads and page numbers on their second page, and appear in the eBook's navigation with their EPUB type where the kind has one. With either list present the older keys are not used; a book without the lists builds as before. Tested on the middle-grade test book in December 2026 (every kind except preface, introduction, appendix and notes).
  ```json
  "front_matter": { "pages": [ { "kind": "title", "subtitle": "A Bridge Story" }, { "kind": "copyright", "text": "Text copyright 2026 Sample Book.\nAll rights reserved." },
                               { "kind": "dedication", "text": "For everyone who has ever minded something old and loved." }, { "kind": "contents" },
                               { "kind": "foreword", "text": "This book began on a bridge..." } ] },
  "back_matter": { "pages": [ { "kind": "glossary", "text": "**Bow**: the ring of a key you hold." }, { "kind": "about", "text": "Sample Book writes..." },
                              { "kind": "also_by", "start": "any", "text": "- Wren and the Second Key" } ] }
  ```
- **`pictures`**: each picture's `file`, `slot` (`header`, `spot`, `full`, `map`; the slots in The illustration plan, above), `alt` (the eBook's description) and review `status` (`approved`, `current`, `changes`, `awaiting`). A spot's `width` is a fraction of the text width (the template's `spot_width` otherwise). A `full` picture bleeds unless `"bleed": false`. A map's `labels` are its place names in real text: `text` (`\n` for a second line), `x` and `y` (the label's centre, fractions of the map from its top left), `size` (pt in print), `rotate` (degrees), `font` (a role, or `r`, `i`, `b`, `display`), `track`, `color` and `halo` (a white outline behind the letters, 0.8 pt by default). Read the positions off the map at full size, build, and look: in the YA fantasy two labels had to move after the first build (one across the river, one touching the coast).
- **`print`**: any template setting changed for this book (below); only what differs from the template.
- **`ebook`**: `colour_pictures` keeps the eBook's pictures in colour (a black-and-white print book's eBook is grey otherwise), `picture_px` and `map_px` their size, `quality` the JPEG quality.
- **Black and white or colour** comes from `paper`: `white` or `cream` makes a black-and-white interior with grey pictures (the paper lifted to white, `picture_paper_white`); `prose.print.interior` `"colour"` overrides it.
- **`strings`**: the words the builder puts in the book itself ("by", "Contents", "About the Author", the eBook's Cover and Copyright titles) follow `language`; English and Hindi are built in, and `prose.strings` sets them for any other language (`{ "contents": "Table des matières", "about": "À propos de l'auteur", ... }`). The report names a language with no table.
- **Covers**: as for every book (`cover` in `book.json`, layers from the cover text editor, `kdp.md`); the spine width follows the real page count.

### Templates

A template is a named set of layout settings: trim and margins, body size and leading, indent, justification and hyphenation, how chapters open (on a right-hand page, how far down, drop cap or small capitals, the chapter number and title and their faces), running heads and page numbers, scene breaks and ornaments, title page, parts and map. The builder has two:

| Template | What it gives | Tested |
|---|---|---|
| **Classic Middle Grade** (the default) | 12/16.5 pt body, chapters on a right-hand page sunk 42% down the page, a three-line drop cap, a spaced chapter number over a bold title, running heads in italic (the book's title on the left, the chapter's on the right), spots at 55% of the text width | Middle-grade book; with changes, the YA mystery and the Hindi romance |
| **Fantasy Epic** | 11.5/15.5 pt body, a display face (such as Cinzel) for chapter numbers, titles, drop caps, heads and parts, a fleuron with hairlines under each title, a small-capitals opening line, fleurons for scene breaks, a half title, a map, part dividers | YA fantasy |

Any setting can be changed for one book in `prose.print`. The YA mystery's look was Classic Middle Grade with: body 11.5/15.5 pt, indent 14 pt; the chapter number at 40 pt and the running heads, page numbers and title in a condensed display face (Barlow Condensed) with tracking; chapter titles in Spectral SemiBold at 17 pt; no drop cap but a small-capitals opening line; a ◆ ornament for scene breaks. The Hindi romance turned off the drop cap, the chapter number's letter spacing and hyphenation, which break Devanagari. Two things the builder doesn't do yet: chapter openings ranged left (they're always centred), and vertical justification (some pages end a line short).

**Saved templates.** The builder's Book text step sets all of this by eye, with a preview of real pages, and saves a look as a template of the user's own, in the browser and as `templates/<name>.json` in the book folder, to apply to their next book (`kdp.md`, Book text step). In Code, write `prose.template` and `prose.print` yourself; offer the step when the user wants to adjust the look by eye or reuse it.

**Copying a book's look** (`project-intake.md`, Layout): write the settings it shows into `prose.print` over the nearer template, with open-licence fonts standing in for the publisher's. **Untested.**

### What the build makes

- **Print interior** (`interior.pdf`): real text in the book's fonts, embedded as subsets, so it stays sharp at any size and can be searched; lines broken a paragraph at a time with hyphenation, widows and orphans kept off page ends, every run of text shaped (Devanagari conjuncts and marks; right-to-left lines for Hebrew and Arabic), pictures placed after their anchors, and the inside margin at least KDP's gutter for the page count. The paperback and hardcover covers fit the real page count.
- **Reflowable EPUB** (`<title>-kindle.epub`): chapters as pages of text the reader can resize, the template's look in its CSS, the fonts embedded as subsets that keep their shaping, pictures with their alt text, the contents, a map and the cover. Kindle Previewer took all four test books' EPUBs with Enhanced Typesetting supported.
- **Review copy** (`review.pdf`): the front cover and each picture beside the passage it sits in, with its status, for the user or client to sign off the pictures.
- **Reading PDF, print-shop PDF and Word file**, as for any book (`kdp.md`, Outputs besides KDP); the Word file is flowing text with chapter titles as headings, not page for page.
- **The report** lists widows, orphans, loose lines, pictures that moved from their anchor, letters a font lacks, the page count and every setting `prose.print` changed from the template.

Look through the interior PDF with the user before upload: chapter openings, pictures near their passages, the map's labels, the last page.

## KDP

- **Trims**: 5.5 x 8.5 (both test books), 5 x 8, 5.25 x 8 or 6 x 9. Black and white interior on cream or white paper; the cover in colour.
- **Spine**: a plain colour below 79 pages; title and author on the spine from 79 pages (`kdp.md`, The paperback cover PDF).
- **Languages**: Hindi and the other Indian languages are Kindle eBook only (`kdp.md`, Languages); the Hindi romance was built as an eBook alone.
- **The eBook** is reflowable: KDP's Enhanced Typesetting works on it (Kindle Previewer said "Enhanced Typesetting: Supported" for all four test books), and readers choose their own text size.
