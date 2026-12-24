# Picture books and early readers (ages 0 to 8)

Read after intake picks a picture book for 0-2 or 3-5, or an early reader for 6-8. The page plan, page kinds, composition for text and covers are in `page-plan.md`; this file holds what differs by age band: words, trims, styles, fonts and the prompt rules the test books proved. Each band was made as a whole test book in December 2026 and approved.

Every picture book is built as **picture pages**: each page one picture with its text set by the builder, a fixed-layout Kindle EPUB (`kdp.md`).

## The three bands

| | First words (0-2) | Picture book (3-5) | Early reader (6-8) |
|---|---|---|---|
| **Words** | 0 to 10 a page: one word, or a short phrase | 20 to 80 a page | 65 to 80 a page under a picture on 6 x 9 (below) |
| **Pages** | 24 (KDP's paperback minimum); 16 to 20 for an eBook alone | 24 to 40, usually 32 | 24 to 48, in short chapters |
| **Trim** | 8.5 x 8.5 (square) | 8.5 x 8.5, 8 x 10, or 7 x 10 with a hardcover | 6 x 9 or 7 x 10 |
| **Layout** | Full-bleed picture, the word on a calm area | Full-bleed pages and spreads, text on a calm area | Split pages: the picture above, the text below; a few full pages |
| **Text size** | 48 pt or more | 20 pt | 16 pt |
| **Pictures** | One subject a baby can name, bold simple shapes, readable as a thumbnail | One clear moment a page | One a page or every other page; chapter title pages |

- **First words**: one object or animal per page, big, centred, on a plain ground, in strong flat colour. The word is the object's name. No scenes to read, no small detail.
- **Early readers**: short chapters (two to five), each opening on a text page with its chapter title; a contents page with the chapter names (`toc` labels give the eBook's contents). A last page of facts or a game suits the age (the test book's "Pond Facts").

## Words per page: fit them before they're written

A page holds fewer words than most briefs allow. In the 6-8 test book (6 x 9 in, a full-width 4:3 picture above 16 pt Andika at line spacing 1.0), a page held about 12 lines, roughly 80 words; the brief's 80 to 150 words overflowed on 12 of 14 pages. Size each page's words from the trim, the picture's shape and the text size before the text is written: build the sample (`project-intake.md`, Layout) with a stand-in picture on every page and the real text, and read the report for "text does not fit". Plan 65 to 80 words there, a smaller picture, or two pages per beat. The review copy doesn't warn about overflow; the KDP and eBook builds do, so build one of them for the sample.

Picture-book text at 20 pt Andika over a faded lower third fitted at line spacing 1.0; 1.3 overflowed on 13 of 16 pages (3-5 test book).

## Styles to offer

Offer these first (`project-intake.md`, Art direction), each with its demo link from `styles/README.md`, and the full catalogue: https://docs.wesdev.com.au/videoexpress/styles/.

| Band | Shortlist | Tested |
|---|---|---|
| 0-2 | Crayon Drawing, Modern 2D Cartoon, Gouache Picture Book, Paper Cut, Wool, Linocut | Crayon Drawing and Modern 2D Cartoon passed. Gouache, Paper Cut and Wool passed with a note: with "square picture-book page" in the prompt they drew a book or card round the scene, now fixed by leaving "page" out (`artistly.md`, Styles in Artistly); Paper Cut and Wool not yet retested with the fix. Linocut **untested** (it replaces Tissue-Paper Collage, which drew a stack of tissue under a card in 4 of 4). |
| 3-5 | Modern 2D Cartoon, Pencil and Watercolour Picture Book, Watercolor, Gouache Picture Book, Ghibli-style, 3D Animation | Modern 2D Cartoon made the whole test book. The rest are **untested** in a book. |
| 6-8 | Modern 2D Cartoon, Colour Comic, Marker Doodle, Pencil and Watercolour Picture Book, Gouache Picture Book, 3D Animation | Modern 2D Cartoon made the whole test book. The rest are **untested** in a book. |

A style that has made a whole book is offered first for that band.

## Fonts

Rounded, open faces with the single-storey "a" and "g" children learn to write: **Andika** (used in the 3-5 and 6-8 test books), **Atkinson Hyperlegible** and **Lexend** (both also dyslexia-friendly). Cover titles take a playful display face: **Chewy** with **Grandstander** for the name and tagline set well in two test books. All are Google Fonts under the Open Font License.

## Prompt rules from the test books

These add to `artistly.md` and `prompt-rules.md`; each was seen in a test book (design ids in its results).

- **Leave "page" out of the format words** and describe the edges as scene for full-bleed pages (`artistly.md`, Styles in Artistly). Tactile styles (paper, felt, tissue) are the ones that draw a book or a card round the picture.
- **Check AI Art Illustrator takes for the calm area and the object count**: its presets put a white-paper sky in, turned a ball into a balloon, and enlarged the subject into the text area (`artistly.md`).
- **3:4 holds a text area at the bottom; wide pictures don't.** "Everything in the upper two-thirds" with the lower third named as plain, even ground held on 11 of 11 pages at 3:4; at 3:2 and 4:3 feet landed in the text area every time (`artistly.md`, the spread remedies).
- **Name the light first**, straight after the medium sentence: "At sunset, in warm golden evening light, under a soft pink and orange sky:". With the light line last, pages of two characters at 2,500 to 2,900 characters came out in daylight; light first gave sunset 4 of 4.
- **One placement sentence per character, never "X and Y do Z".** "Theo and Gran crouch side by side, Theo on the left and Gran on the right" drew two Theos; separate sentences and "Theo, the only child in the picture" fixed it.
- **Give every small character a size and a place** ("small Bo crouches by Pip's feet"); without one, a small character grew to the main character's size. "Peeking out from behind her" drew an extra creature.
- **A signature accessory can jump to another character** (Gran wore Theo's backpack). Swap their sides or leave the accessory off that page.
- **Name colours by a hue that can't drift**: "yellow" came out mustard, "bright lemon-yellow" held for the whole book.
- **Exact counts aren't held** (lily pads came out 4 to 7 for "exactly five"; "one frog" gave two). Check counts only where the text names them, and warn at the plan.
- **A hidden character drawn from its full block comes out in plain view** (3 of 3 covers). For a reveal, describe only what shows (a grey shape, one yellow eye); this wording is **untested**.
- **Check every full-bleed v6 candidate's corners**: many v6 takes in the 6-8 book faded to white at the corners, fine on a split page on white paper, wrong on a full-bleed page.
- **Keep prompts under about 3,000 characters**: at 3,316 one page lost a house's window; with a block shortened to 2,983 it came back.
- **v6 repeats a layout for the same prompt**: a re-roll that must change the layout needs a changed prompt or ratio, not Re-generate.

## KDP

- Paperback in premium colour (`kdp.md`, Choosing the format and trim); a 32-page book can't be a hardcover.
- The eBook is the fixed-layout EPUB. The 3-5 and 6-8 test books passed the builder's self-check, EPUBCheck and Kindle Previewer with no errors.
- Pictures on a split page print at their own size: an early reader's 4:3 pictures at 6 x 9 printed at 221 to 232 DPI without upscaling (the eBook only needed them; upscale them for print).
