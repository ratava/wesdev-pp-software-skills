# Project intake

Read when starting a new book. Run the steps in order. Ask one decision per question, with the question tool where there is one; suggest an answer for each (marked as the suggestion) so the user can accept and move on.

## Step 1: How do you want to start?

When the skill starts with no message of its own, or the message doesn't say, ask "How do you want to start?" with these options:
- **I have a script**: the user pastes or attaches it.
- **I have an idea** or **Help me with my script**: work on the script with them first (age group, length, the story in a few lines, the message or lesson, any recipes or activities), show it in full for sign-off, then continue as with a script. Keep their voice; suggest, don't rewrite, unless they ask.
- **Continue a book**: find the pack (SKILL.md, Resuming a book).

## Step 2: Read the script, then the decisions

Read the whole script before asking anything. Then work through this checklist, skipping what the script or the user has already settled. Suggest an answer for each from the script.

1. **Reader age**: board-book toddlers, 3–5, 5–8. Sets words per page, how frightening anything may look, and the text size.
2. **Formats**: paperback, hardcover, Kindle eBook. Suggest paperback and eBook. Before the user picks hardcover, tell them its 75-page minimum and that it has no square size (`kdp.md`).
3. **Trim size**: suggest 8.5 x 8.5 for paperback and eBook only; 7 x 10 when the same book is also a hardcover (the one picture-book size KDP offers as both); 8.25 x 6 if they want landscape. The full list is in `kdp.md`.
4. **Page count**: from the script's length; suggest 32 for a typical story. Show how the script maps onto it (Step 3).
5. **Art direction**: ask first whether they have artwork or a look in mind (an example page, a character drawing, a book they love, a described look). With artwork, follow `artistly.md`, Artwork the user supplies (match it, or use it as it is). Otherwise suggest two or three picture-book styles from `artistly.md` (Styles in Artistly) that fit the story, each with its demo link from `styles/README.md`, and offer the full list. Then run the style test (Step 4).
5a. **Page layout**: text over the picture, beside it (split pages), or facing it (`page-plan.md`, Page layouts); headings on each page or not; recipe or activity pages. If the user has an example book or review copy, match its layout.
5b. **Cover title**: set in a font by the layout script, or lettered into the cover art (decorative, checked letter by letter).
6. **Characters**: every recurring character, with name, look, outfit and **size** (by everyday comparison: "about as tall as a kitchen chair"). Which are main characters (on many pages, Consistent Characters references) and which appear once or twice (words only).
7. **Locations**: each recurring place.
8. **Text look**: font (the script uses a font file the user has: suggest a clear rounded or book serif face installed on their computer, and ask for its file if in Code), text size (suggest 20 pt for 3–5, 16 pt for 5–8), and whether night pages get a light text colour or a band.
9. **Author name, title, blurb, ISBN**: author name and title exactly as printed; blurb now or later; ISBN their own or KDP's free one (needed only at upload).

## Step 3: Feasibility check

Before the plan, tell the user plainly about anything that limits the book:
- **Resolution**: Artistly's images are upscaled to print size by the layout script, so they print a little softer than native print art; painterly styles hide it best, spreads show it most (`artistly.md`, Resolution).
- **Hardcover minimum**: 75 pages, so a 32-page book can't be a KDP hardcover.
- **Three or more main characters on one page**: Consistent Characters holds two (`artistly.md`).
- **Things AI pictures do badly**: exact counts of many objects, hands holding small things in precise ways, the same complicated object (a patterned quilt, a detailed machine) identical on every page, text in the picture. Suggest a simpler version of any beat that depends on one.
- **Artistly keeps images for a year**: every accepted page is downloaded into the book folder at once.

## Step 4: Style test

Before the bible is final: one test image of the main character in a typical scene from the book, in the chosen style, four candidates (v6 Create From Prompt with the full style recipe; and the style's Artistly match in AI Art Illustrator if the sheet has one, four more). The user picks the look. Then build the main character's reference sheet in that look (`bible.md` through `artistly.md`), check it against the reference sheet standard, and run one Consistent Characters page from it to see how closely it holds. Show that page beside the style test: Consistent Characters smooths textured styles (`artistly.md`, Consistent Characters in Artistly), so also make one v6 Create From Prompt page of the character from the bible block alone, and show both beside the style test. The user picks the route for the book's character pages and signs off the finish they will really have.

## The review loop

Pages are signed off in batches, often by a client as well as the user. After each batch, build the review copy (the user runs the book builder with only Review copy ticked, following `kdp.md`, Building the files) and hand it over: each sheet shows the page's picture, heading and text, and its status from `book.json` (`approved` shows as APPROVED / LOCKED, `current` as CURRENT REVIEW POINT, `awaiting` as AWAITING FINAL REVIEW, `changes` as CHANGES REQUESTED; a `note` adds a line). Update the statuses from the feedback, regenerate only what's asked, and never change a locked page without the user saying so.

## Step 5: Sign-off

Show, in full, for sign-off one at a time:
1. **The brief**: title, author, reader age, formats, trim, page count, style, text look.
2. **The page plan** (`page-plan.md`): the full page table.
3. **The bible**: every character, outfit and location block in English, each described in the user's language if that isn't English; each main character's reference sheet with its check result.

Then write the book pack (SKILL.md, The book pack document) and start production in the same reply: the first page's prompt, paste-ready, with its Artistly settings. If the assistant operates Artistly, ask whether to open it in the browser now.

## Starting production: the book folder

In Code, make a folder for the book (ask where; suggest one beside the script) holding:
- `book-pack.md`: the pack.
- `images/`: accepted images named exactly as the pack says (`page-07.png`, `spread-12-13.png`, `cover-front.png`, `cover-back.png`, `ref-mia.png`).
- `book.json`: the layout script's input, written by the assistant from the pack (`kdp.md`, and the example in `scripts/book.example.json`).
- `build/`: the script's output.

In Chat, keep the same names for the files the user uploads and downloads.
