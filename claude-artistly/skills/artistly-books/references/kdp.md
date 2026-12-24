# KDP: trim, bleed, page counts, covers and the eBook

Read when choosing the book's format and trim size at intake, and before building the files. Figures were checked on KDP's own help pages in December 2026; KDP changes them from time to time, so the build report links each source and the user confirms the cover size against KDP's cover calculator before upload.

Sources: Set Trim Size, Bleed, and Margins (kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6) · Paperback Submission Guidelines (G201857950) · Create a Paperback Cover (G201953020) · Create a Hardcover Cover (GDTKFJPNQCBTMRV6) · Format Images (G202169030) · Prepare Comic and Kids' eBooks with Kindle Create (G201562880) · eBook cover criteria (G200645690) · Cover calculator: https://kdp.amazon.com/en_US/cover-calculator

## Choosing the format and trim

A picture book is full colour with art to the edges (bleed), so the paperback uses **premium colour** ink on white paper. Standard colour needs at least 72 pages, too many for most picture books.

| Trim (inches) | Paperback, premium colour | Hardcover | Notes |
|---|---|---|---|
| 8.5 x 8.5 | 24 to 590 pages | not offered | The classic square picture book. Paperback only. |
| 8.25 x 8.25 | 24 to 800 | not offered | Square, paperback only. |
| 8 x 10 | 24 to 828 | not offered | Portrait. |
| 8.5 x 11 | 24 to 590 | not offered | Large portrait. |
| 8.25 x 11 | not a paperback size in KDP's list | 75 to 550 | The large hardcover portrait. |
| 7 x 10 | 24 to 828 | 75 to 550 | The one picture-book size offered as both. |
| 8.25 x 6 | 24 to 800 | not offered | KDP's only landscape size. No 10 x 8 landscape. |

**Hardcover needs 75 pages or more** (KDP's calculator may say 76; take the higher), and offers no square size. A typical 32-page picture book can't be a KDP hardcover. Tell the user at intake and let them choose: paperback and eBook only, a longer book (a collection of stories, or a story with activity pages), or a hardcover in 7 x 10 or 8.25 x 11 that reaches 75 pages. Never pad a book with blank pages to reach a minimum: KDP's review can fail "excessive blank pages".

**Page count is always even.** KDP rounds up; the layout script adds one blank page at the end when the count is odd, and reports it.

## The interior PDF

- **Bleed**: KDP trims 0.125" from the top, bottom and outside edge. Every page of the PDF is trim width + 0.125" by trim height + 0.25". There is no bleed at the gutter (inside) edge. If any page bleeds, the whole file is set up with bleed.
- **Right and left pages**: page 1 is a right-hand page. Odd pages are right-hand (their outside edge is the right), even pages left-hand.
- **Margins** (where text and anything important may go):
  - Inside (gutter): 0.375" for 24 to 150 pages, 0.5" for 151 to 300, 0.625" for 301 to 500.
  - Outside, top and bottom: at least 0.375" from the trim with bleed (0.25" without). The script uses 0.5" from the trim for text by default, for comfort.
- **Single pages, never spreads**: a double-page spread is two separate PDF pages, the left half on an even page and the right half on the next odd page. The layout script splits spread images.
- **Images at 300 DPI** at their printed size (KDP flags under 200 DPI). Upscale every accepted picture in Artistly before the build (`artistly.md`, Upscaling the accepted pictures): a 1024 px page comes back at 4096 px, well over 300 DPI. The script resamples every image to 300 DPI and reports each one's resolution before resampling, so the user knows which pages will print softest.
- **Fonts embedded, layers flattened, no crop marks, comments or metadata**. The script renders each page as one flattened image, text included, so there are no fonts to embed and nothing to flatten. Comic pages and chapter books are the exceptions: their lettering and text are real text with the fonts embedded (Comic pages; `chapter-books.md`, Building a chapter book). Minimum text size 7 pt; picture-book text is usually 16 to 24 pt.
- **File size** under 650 MB. A 32-page square book is typically 40 to 120 MB.

## The paperback cover PDF

One PDF: back cover, spine, front cover, left to right, with 0.125" bleed on every outside edge.

**Right-to-left books** (manga, Japanese with `comic.direction: "rtl"`, Hebrew, Yiddish) are mirrored, as KDP asks: "For Right to Left content, the cover calculator and template generator will generate a layout with the front cover placed to the left of the spine and the back cover to the right of the spine. The barcode will be placed at the lower left-hand corner of your book's back cover" (Create a Paperback Cover, G201953020). The builder does this from the book's direction: front, spine, back from left to right, the back's text kept clear of a barcode area at its lower left (by the spine), and the reading PDF, review copy and eBook back page cut the right halves. At setup choose **Right to left** as the paperback's reading direction (Language & Reading direction, GQSHRFWZ5CEY7XAC): "For paperback, cover file layout also needs to match with the reading direction", and KDP rejects a cover that doesn't. KDP prints right to left only in Hebrew, Yiddish and Japanese, as paperback only (no right-to-left hardcover; Arabic has no print). Choose the right-to-left option in the cover calculator too and compare the template with the built cover.

- **Width** = 0.125 + trim width + spine width + trim width + 0.125.
- **Height** = 0.125 + trim height + 0.125.
- **Spine width** = page count x paper thickness: premium colour 0.002347" per page, standard colour or white 0.002252", cream 0.0025". A 32-page premium colour book has a 0.075" spine.
- **Spine text** only at 79 pages or more (KDP's Cover Creator needs 80), kept 0.0625" from each spine edge. Below that, the spine is a plain colour.
- **Safe area**: title, author and blurb at least 0.25" inside the trim on the front and back.
- **Barcode**: KDP places its barcode in a white box at the lower right of the back cover (lower left in a right-to-left book). The script keeps a clear area 2" wide by 1.2" high there, 0.25" from the trim (the size KDP gives for hardcover; confirm against the calculator's template for paperback).
- **Colour**: KDP's cover page says cover images "should be in CMYK" and strips colour profiles. The book builder writes RGB, which KDP accepts in practice.

Before upload, check the script's cover size against KDP's cover calculator (trim, page count, paper, ink). If they differ, the calculator wins: enter its width and height in `book.json` (`cover.override`).

## The hardcover cover PDF

KDP's hardcover help page gives the parts but not the full formula, and points to the cover calculator. So for a hardcover the script takes the dimensions from the calculator rather than computing them:
- In the cover calculator choose Hardcover, the trim, the page count and the paper, and download the template.
- Enter its total width, total height and spine width in `book.json` (`cover.hardcover`).

What the help page does give, and the script follows:
- **Wrap**: the art extends 0.51" past each cover edge (it folds round the boards).
- **Safe area**: text and important art 0.635" from the book edge.
- **Hinge**: a 0.4" gap between the spine and the front and back safe areas.
- **Barcode** (if the user supplies one): 2" x 1.2", at least 0.76" from the bottom and 0.25" from the hinge. Otherwise KDP adds its own at the lower right of the back.

## Building the files

The book builder, `scripts/book-builder.html`, makes every KDP file in the user's own web browser (Chrome, Edge, Firefox or Safari, on Windows, Mac or a Chromebook): nothing to install, nothing uploaded. The user chooses the book folder with the page's **Choose folder** button; the assistant can't do that step for them, so the instructions below have to be clear and complete.

**Before the build** (the assistant):
- Check the book folder has everything, named exactly as in `book.json`: `book.json` at the top of the folder, every picture it names (usually in `images/`), and the font files (usually in `fonts/`). In `book.json`, give paths relative to the book folder (`images/page-03.png`, `fonts/Andika-Regular.ttf`).
- **Google Fonts: in Code, download them yourself.** Put each font's static `.ttf` files (regular, and bold and italic where the book uses them) and its `OFL.txt` from Google's repository (github.com/google/fonts) into `fonts/`, and name the files in `book.json`. The book then builds anywhere, with no internet. A font setting may instead name the family (`google:Rubik Broken Fax`, or a fonts.google.com link), and the builder downloads it on the first build, but only when the page can go online: opened from disk in the user's own browser it can; served by a local page viewer or server that blocks outside connections, it can't, and it stops with "couldn't reach Google Fonts on GitHub" (a test book in December 2026). In Chat, `google:` names are the easy route: the user opens the builder from disk and it fetches them.
- Check every picture page has its `alt` description and the pack's statuses are current.
- **Always set `folder`** in every `book.json` you write, to the book folder's full path (`C:\Users\Jane\Documents\Books\Mia and the Lost Kite`): in Code, the folder you wrote the files into; in Chat, ask the user where they keep the book folder before writing `book.json`. The builder shows the path on its first step, Book folder, with a Copy button, so the user pastes it into the folder window instead of hunting for it. Opened from disk, the builder can also work out its own folder; served over http (a local page viewer or server) it can't, and without `folder` it shows no path at all (a test book in December 2026 handed over a builder with no path this way). Check it's there, and right, before handing over the builder.
- In Code, copy `book-builder.html` into the book folder. In Chat, write `book.json` for the user to save into their book folder, and attach `book-builder.html` as a download (where you can't attach files, tell them it's in the skill's `scripts` folder).

**Cover text editor (in the builder).** The builder's page works in steps, named in a bar at the top: **Book folder**, **Pages** (a book with a page list; not a chapter book), **Cover text**, **Book text**, **Comic pages** (only for a book with comic pages), **Build** and **Save the files**, with **Back** and **Next** at the bottom. Once the folder is chosen, the **Cover text** step shows the front, back and eBook covers, drawn by the same code as the build. The user places the title, author and blurb by dragging boxes, and gets:
- **Text controls:** font, size, colour and alignment; balanced lines (a title that runs onto two or more lines breaks into lines of even length); letter spacing and line height; the font's kerning and pair kerning; outline, glow, drop shadow and gradient fill; curved text.
- **Picture controls:** brightness, contrast, saturation, warmth, a vignette and a soft wash behind the text.
- **Guides:** the trim, the safe area and the barcode area are drawn on the preview.
- **Washes:** any number per cover, each a soft patch of colour behind text, dragged into place with handles for width, height or both. **Fit to text** links a wash to a text box: it takes the lettering's size plus the padding set (across, up and down) and follows the text when it moves or changes; dragging a linked wash moves its text. Washes can be duplicated (Ctrl+D) and copied to another cover.
- **Re-read pictures and fonts:** after changing a picture or adding a font file to the folder, press it and choose the book folder again: pictures and fonts are read afresh, and the text already placed stays, even unsaved.
- **Weight:** for a variable font (one file with every weight, such as `Grandstander-VariableFont_wght.ttf`), choose Light to Black per text box. A font with a file per weight is chosen by its file.
- **Browse Google Fonts:** a link beside each Google font box opens fonts.google.com in a new tab, to find a family's name.
- **Copying:** **Duplicate text** (Ctrl+D) copies a box with all its settings, and **Copy to** puts it on another cover, for example the front cover's title onto the eBook cover. The covers differ in shape, so check its size and place there.
- **Saving:** **Save book.json** writes the result into `book.json`, which the user saves into the book folder in place of the old one. Build uses the edits at once, even before saving.

What it writes into `book.json`:
- **Layers:** `cover.front_layers`, `back_layers` and `ebook_layers`, a list of text layers each. A layer's position, width and size are fractions of the trim (the whole 1600 x 2560 picture for the eBook cover). Its text can be `{title}`, `{author}` or `{blurb}`, so translated editions use their own words.
- **Effects:** `cover.front_fx`, `back_fx` and `ebook_fx`.
- **Back picture position:** `cover.back_thumb_rect`.

When a cover has layers, they replace the title, author and blurb settings for that cover. A cover without layers builds as before.

**Pages step (in the builder).** Every page of a picture book, cookbook or comic as a thumbnail drawn by the build's own code, in facing pairs as printed, with its page number, kind and heading, grouped into front matter, sections and back matter. The user moves a page by dragging it or with **Move up** and **Move down** (Alt+arrow keys), and a whole section by its title or with **Move section up** and **Move section down**; the front and back matter stay in place. A numbered page and the unnumbered pages after it (a recipe over two pages) move together, unless **Move pages one by one** is ticked. **Insert blank page**, **Delete page** (the entry only: the picture stays in the folder), **Undo** for every change, **Save book.json**. Every edition shares one page order, so the Working language choice only changes the words shown.
- **Sections:** marked by `"section": true` on the page that opens one. With no marks the builder guesses: in a book with numbered headings (a cookbook's "1. Vegetable Samosa"), a page with an unnumbered contents entry followed by numbered ones opens a section; otherwise each contents entry (`toc`) does. **Starts a section** marks the selected page; the first mark keeps the guessed sections as marks too.
- **After every change:** the numbers at the start of headings and contents entries ("3. Naan") follow the new order. The step warns when a spread would start on a right-hand page, when a pair that faced across a spread would now turn over, when the count is odd (the build adds a blank page at the end) or under KDP's minimum. The Contents and Index pages are written text: the step names them, and the assistant updates their numbers (with the user's go-ahead) after a move.
- **What it writes:** the page list in its new order (`pages`), the renumbered `heading` and `toc` values, and any `section` marks.

**Book text step (in the builder).** How the words look across the whole book, set by eye, with a preview of real pages drawn by the build's own code (a page list with **Previous** and **Next**, and **Show the facing page**). A blue dot marks each changed setting, with **Reset** beside it, and **Undo** covers every change.
- **Picture books:** the text font, bold and heading fonts (the book's files, or a Google Font by name or fonts.google.com link, downloaded with its licence), text and heading size, line spacing, text margin, colours, alignment and position, and the band, outline and glow for words over a picture. Writes the `font` block, `heading_font` and `text_margin_in`.
- **Words on this page:** the page shown, its heading and its text in a box the user can edit (change or delete words), with buttons that mark the selected words as **Text**, **Bold**, **Subheading**, **List item** or the page's **Heading**. In `book.json` text: `**bold**`, a line starting `## ` for a subheading (set in the heading font at `subheading_size_pt`, default 1.15 times the text size, in the heading colour; the builder and the Word file both honour it), `- ` for a list item, `1. ` for a numbered step. Use `## ` for a cookbook's INGREDIENTS and METHOD and its ingredient groups, or a textbook's section titles, rather than a bold line.
- **Pages with settings of their own** (a cookbook's section openers, recipe pages and title page; a textbook's chapter openers): **Apply to** offers **Whole book**, **Pages like this one** (the title page, the section openers, the numbered pages and the pages after them, or pages of one kind) and **This page only**, and the same controls then set those pages' own `size_pt`, `align`, colours and effects, `font` and `heading_font` (a page's own heading font). A blue dot marks a page's own setting; **Reset** gives it the book's. Apply to appears only in books whose pages have such settings. A template saved from such a book also keeps each group's shared style and fonts, and applying it styles the matching pages of the other book (a size the group's pages don't share, such as recipe pages fitted at different sizes, is left to each page).
- **Chapter books:** a template to start from (**Apply**), then each setting in groups: fonts and which face sets each part (chapter numbers, titles, drop cap, running heads, page numbers and more), body text, page and margins (the inside margin grows to KDP's gutter when that is wider), chapter openings, running heads and page numbers, title page, parts and maps, pictures. A book with more than one language sets its fonts per edition through the Working language choice. Writes `prose.template`, `prose.print` (only the values that differ from the template) and `prose.fonts`.
- **Templates:** **Save as template...** keeps the look under a name, in the browser (listed for every book opened there) and as `templates/<name>.json` in the book folder, so it travels with the book; **Load template from a folder...** reads one from anywhere; **Rename or delete...** manages the browser's list. A template holds styling only, never words or pictures. Applying one writes its values into the settings above and its name into `text_template`; the build never reads the template file. Its fonts: a Google Font is downloaded, a file the folder lacks is named in the status line for the user to add. A chapter-book template keeps fonts per language, and a font for one script is never applied to a book in another (a Latin template on a Hindi book keeps the book's Devanagari fonts). A template of the other kind (a picture-book template on a chapter book, or the reverse) applies its fonts only, listed as "fonts only": a picture book's text, bold and heading fonts become a chapter book's body (with the family's italic when it is a Google Font), bold and display faces, and the reverse; sizes and layout stay, and pages with fonts of their own keep them.
- In Code, set the book's text settings in `book.json` yourself as before; offer the step when the user wants to adjust them by eye or reuse a look across books.

**Layers from the demo cover.** When the user had a demo cover made at intake (`project-intake.md`, Cover title), write the cover layers into `book.json` yourself, as close to the demo's lettering as the builder can draw, so the user's work in the editor is fine-tuning rather than starting from nothing:
- **Read the demo at full size**: each piece of lettering (title, author, any tagline), its lines and line breaks, where its box sits as fractions of the picture, its letter height against the picture height, its alignment, colour (sample it from the pixels), letter spacing, and its effects (outline and its colour, glow, drop shadow, gradient, a curve).
- **Choose the font**: the book's licensed font files nearest the demo's lettering in kind (rounded, serif, script, slab, display), weight and width. Never name or imitate a commercial typeface the demo resembles; say which font stands in for it.
- **Write the layers** with the same fields the editor saves: `{title}` and `{author}` as the text, position, width and size as fractions of the trim, font, weight, colour, alignment, outline, glow, shadow, gradient and curve. Front first; then copy them onto the eBook cover (`ebook_layers`) and refit them to its 1600 x 2560 shape; add the blurb as a layer on the back. Where the final cover art differs from the demo, put the lettering on the same calm areas of the final art rather than at the demo's exact position.
- **Check before handing over**: build the covers (or open the editor's preview) and show the user the demo and the built front cover side by side, with what differs and why (a stand-in font, an effect the builder draws differently), and that every layer is inside the safe area and clear of the barcode. Then tell them what's left to adjust in the cover text editor, if anything.

Offer the editor when the user wants to adjust a cover's lettering by eye: a name or tagline the art doesn't letter, a title over a busy picture, or the blurb's place on the back. The report warns when a layer leaves the safe area or touches the barcode area.

**Give the user these steps**, in their language, as a numbered list:

1. Put everything for the book in one folder: `book.json` at the top, the pictures with the names they have in `book.json`, and the font files. *(Name the folder and the subfolders for them.)*
2. Open `book-builder.html` from that folder: double-click it and it opens in your web browser. *(The formats the book asks for are ticked: KDP's, the reading PDF, the print-shop PDF or the Word document.)*
3. On the page's first step, **Book folder**, press **Choose folder** (some browsers say **Choose Files**) and pick the book's folder itself, the one with `book.json` in it, not a folder inside it. The page shows that folder's location with a **Copy** button: paste it into the folder window's address bar and press Enter (on a Mac, press Cmd+Shift+G, paste, Enter), then choose the folder.
   - **Chrome or Edge:** the browser asks whether the page may view and edit the folder. Allow it: the page saves `book.json` and the KDP files into it. Next time **Open last book** opens it without the folder window.
   - **Other browsers:** if the browser asks whether to upload the files to the site, say yes. That is the browser's standard wording, but the page only reads them and nothing leaves your computer.

   The page then shows the book's title and number of pages at the top.
4. *(Optional, when you want to change it.)* **Pages** shows every page in order. Click a page and press **Move up** or **Move down**, or drag it; drag a section by its name to move it with all its pages. **Book text** sets how the words look: change the font, size or spacing and watch the page change. To use the same look in another book, press **Save as template...**, give it a name and press **Save template**; in the other book, choose it under **Template** and press **Apply**. On any step, press **Save book.json** when you're happy, and save it into the book folder in place of the old one.
5. Press **Next** at the bottom of the page until you reach **Build** (or press **Build** in the bar at the top), then press the **Build** button and keep the tab open until it says Done, about half a minute for a 32-page book. *(A book with translated editions: first choose the edition under **Edition language**, and build each language in turn.)*
6. When it's done, the page moves on to **Save the files**. Look at the report there, under the list of files. **Warnings: none** means the files are ready. If there are warnings, copy the report and send it to me.
7. Save the files: in Chrome or Edge, press **Save all into [book folder]\build** (the button names your book's folder): they go straight into a `build` folder inside the book's folder, without asking, replacing files with the same names. To save them somewhere else, press **Save all into another folder...** and choose the folder. In other browsers press **Save all as one zip**; it goes to your Downloads folder, and you unzip it into the book's folder.
8. Tell me when they're saved.

**After the build** (the assistant): read `report.txt` (in Chat, ask the user to paste it): every picture found and at its resolution, no "text does not fit", no missing alt text. Fix `book.json` for any warning and have the user build again. Then look at the eBook cover and a few interior pages with the user, have them read `alt-text.txt`, and give the upload checklist below.

- **An EPUB self-check warning** is a fault in the builder, not in `book.json` or the pictures, so building again won't fix it. Tell the user not to upload that EPUB, to use the Kindle Create route for the eBook instead (`ebook-pages.zip`, upload checklist step 6), and to report the warning to the skill's author.
- **Kindle Previewer**, when the user has it (see SKILL.md, Kindle Previewer): on Windows, run `kindlepreviewer4 "<book folder>/build/<title>-kindle.epub" --convert --output "<book folder>/build/kindle-check"`, making the `kindle-check` folder first (it refuses one that doesn't exist). It takes about 15 seconds. Read `kindle-check/Summary_Log.csv` (Conversion Status, Error Count, Quality Issue Count) and the log in `kindle-check/Logs/`, and tell the user about any error, warning or notice. "Enhanced Typesetting not supported" is expected for a fixed-layout picture book. Then run it with `--showpreview` in place of `--convert` to open the book in Kindle Previewer for the user to page through. It accepts some broken files without complaint, so it doesn't replace the self-check: it's for seeing the book as readers will. On a Mac (command line untested), ask the user to open the EPUB in Kindle Previewer themselves.

## Comic pages

A page with `"kind": "comic"` is a comic or manga page: a grid of panels, each a picture cropped to its frame, with balloons, captions and sound effects set by the builder in a lettering font. Artistly draws each panel with clear space and no lettering (`artistly.md`, Panels for comic pages); the builder letters it, so the words are always spelled right, in any script, and can be changed and rebuilt. Plan the panels first (`page-plan.md`, Comic pages).

**Book-wide settings**, `comic` in `book.json` (all optional except the lettering font):
- `fonts`: `lettering` (the balloon font, such as Comic Neue Bold), `lettering_bold` (for `**stressed**` words; Comic Neue Bold Italic is the classic), `caption` and `sfx` (a display face such as Bangers). Files in `fonts/` or Google Fonts names, as for any font; TrueType outlines only.
- `direction`: `"rtl"` for manga or a right-to-left language (otherwise it follows `language`): panels and pages read right to left, the book is bound on the right, and the EPUB opens from the right.
- `margins_in` (`top`, `bottom`, `outside`, `inside`; 0.5 in by default, the inside never under KDP's gutter): the live area the panels fill. `gutter_in`: the space between panels (0.16). `border`: `width_pt` and `color` of the panel borders. `paper`: the gutter colour.
- `lettering`, `caption`, `sfx`: `size_pt`, `caps` (balloons default to capitals, captions don't), `color`, `fill`, `stroke`, `line_height`; `caption.max_w_in`. `tail`: `max_in`, `gap_in` (how far short of the speaker the tail stops), `curve`.
- `interior`: `"greyscale"` for a comic printed in black ink (KDP's black and white paperback): the print PDFs (interior, print-shop, reading) set every page in grey, and the review copy its comic pages, the panels as greyscale pictures and the lettering, balloons and sound effects in their greys, so the book is proofed as it will print rather than left to KDP's conversion. It is the default on white or cream paper (`paper` in `book.json`); `"colour"` turns it off. The covers and the eBook stay in colour. A style's colour accent (Book 8's orange-red) turns grey too, so choose black ink only when the art was made for it.
- `writing`: `"vertical"` for Japanese or Chinese lettering in columns (縦書き), top to bottom with the columns right to left, as print manga is lettered; a map keeps another edition horizontal: `"writing": {"en": "horizontal", "ja": "vertical"}`. Balloons become tall ovals and captions tall boxes; sound effects run down too (a line of the text is a column). Punctuation, brackets, small kana and the long-vowel mark take the font's vertical forms (a font without one for a character gets it turned); a run of up to `tcy_max` (3) half-width digits, or 2 letters, sits across the column (tate-chū-yoko: "62秒"), a longer one ("4×400m") is turned to run down it. `**stressed**` text gets emphasis dots (傍点) beside each character instead of the bold face (`lettering.emphasis: "bold"` keeps the bold face). `lettering.column_pitch` sets the distance between columns (1.35 of the size). The font needs vertical forms: M PLUS Rounded 1c, Dela Gothic One and Noto Sans JP have them. Switching a book to vertical changes every balloon's shape, so look at every page in the comic editor afterwards and move the balloons that now cover a face or leave the safe area (the checks list them).

**A comic page**: `layout`, a preset (`"1"`, `"2"` stacked, `"3"` rows, `"2x2"`, `"2+1"`, `"1+2"` (a wide top with two below), `"2x3"` (six panels), `"3x3"`, `"1|2"` (a tall panel beside two), `"2|1"`, or any rows like `"1+3+2"` and columns like `"2|1|2"`), or `{ "rows": [2, 1], "heights": [0.4, 0.6], "widths": [[0.6, 0.4], [1]] }`; `splash: true` for one picture to the page edges; `gutter_in`; `panels`, in reading order. In a right-to-left book the presets are mirrored, so panel 1 is at the top right.

**A panel**: `image`; `focus` `[x, y]` (the point of the picture kept in view) and `zoom` (1 shows as much as fits, 2 half the width), or `crop` `[x, y, w, h]`, all fractions of the picture, which is never stretched; `rect` `[x, y, w, h]` (fractions of the live area) to place it outside the layout; `bleed` (`true`: the sides at the live area's edge run off the page; or a list of sides); `border` (`false` for none); `background` for a panel with no picture; `faces` `[[x, y, r], ...]` (picture fractions, `r` a fraction of its width) that no balloon may cover; `alt` (the eBook description); `balloons`.

**A balloon**, listed in reading order: `type` (`speech`, `thought`, `whisper` (dashed), `shout` (a burst), `caption`, `sfx`); `text` (`**word**` for stress, `\n` for a forced line break; Chinese and Japanese break between characters by themselves, Translated editions); `who` (the speaker, for the alt text); `x`, `y`, its centre in fractions of the panel (`anchor` `"top-left"` and so on to give a corner instead; captions default to their top left), where values outside 0 to 1 cross the panel's border; `tail` `[x, y]`, the speaker's mouth in fractions of the panel's picture (or `{ "to": [x, y], "panel": 2, "length_in": 0.6, "curve": 0.1 }`); `join: true` to join it to the balloon before (the same speaker); `shape: "box"` for a squared balloon (a robot, a radio); `w_in`, `h_in` for a fixed size, otherwise it is sized to its text, with balanced lines shaped to the balloon; `size_pt`, `font`, `caps`, `color`, `fill`; `writing` (`"vertical"` or `"horizontal"`, overriding the book's); for `sfx`, `rotate` (degrees), `size_pt`, `color`, `outline`, `outline_pt`.

```json
{
  "kind": "comic", "layout": "1+2",
  "panels": [
    { "image": "images/p03-harbour.png", "focus": [0.5, 0.42], "alt": "A harbour town at sunrise...",
      "balloons": [ { "type": "caption", "text": "Gullhaven. A little harbour town...", "x": 0.03, "y": 0.05 } ] },
    { "image": "images/p03-workshop.png", "faces": [[0.35, 0.45, 0.08]], "alt": "Mara kneels by her glider...",
      "balloons": [ { "type": "speech", "who": "Mara", "text": "One more bolt, and the **Dragonfly** will fly!", "x": 0.62, "y": 0.31, "tail": [0.37, 0.49] } ] },
    { "image": "images/p03-window.png", "alt": "Sprocket points at the storm...",
      "balloons": [ { "type": "speech", "shape": "box", "who": "Sprocket", "text": "Mara... the sky is doing the scary thing again.", "x": 0.3, "y": 0.17, "tail": [0.68, 0.61] },
                    { "type": "sfx", "text": "KRAKA-BOOM!", "x": 0.5, "y": 0.8, "rotate": -9 } ] }
  ]
}
```

**Writing the balloons**: open each panel's picture at full size and read off the speaker's mouth and each face as fractions of the picture (a grid laid over a copy helps); read them from the upscaled file that goes in the book, not an earlier candidate. Put the balloons over the calm area the panel was drawn with, in reading order (top to bottom, left to right, or right to left in manga), the first speaker's balloon nearest the top. Then build, and look at every page with the user.

**The comic editor** (the builder's **Comic pages** step, shown when the book has comic pages): the page list with **Previous** and **Next** beside it, and each comic page drawn by the build's own code, with a box on every balloon (drag to move, the corner handle to set its size, the pink handle to aim the tail at the speaker), a box on every panel (drag to move the picture in its frame; zoom in the side panel) and the selected panel's faces marked. The side panel changes a balloon's type, shape, text, writing (horizontal or vertical), speaker, size, join and tail, and the page's layout and gutter. Add, Duplicate, Delete and Undo; **Save book.json** saves everything, cover text included.

**Checks** (the report and the editor): text that doesn't fit a size set by hand, a word too wide for its panel, lettering outside the safe area (0.375 in inside the trim, the gutter from the binding), a balloon over a marked face or over another balloon, a balloon placed so it will be read before the one listed before it, a tail aimed at a part of the picture the crop cuts off, a letter the font lacks, a panel picture under 100 DPI, a layout whose panel count doesn't match the page's panels. The report also lists the part of each picture each panel shows and its resolution.

**The files**: the interior, reading and print-shop PDFs have each panel as a picture, the balloons and borders as vector shapes and the lettering as real text in the embedded fonts (copy and search work); other pages are pictures as before. The fixed-layout EPUB has each page as one picture with its lettering, `book-type` comic, and alt text that describes each panel and then gives its captions, dialogue and sound effects in reading order; a right-to-left book gets `page-progression-direction="rtl"`. The review copy shows each comic page beside its script. The Word file has comic pages as pictures with their lettering (edit balloons in the builder). **Kindle Panel View**: on a comic page of two or more panels the EPUB marks each panel as Amazon's Kindle Publishing Guidelines describe (section 13, region magnification): a tap target per panel, the targets tiling the page, numbered in reading order (right to left in manga), each opening a view of the panel with its own balloons, enlarged to 150% where the page has room. `ebook.panel_view: false` leaves it out. Test pages built from the Comic Book Test pictures, and Book 8's manga with Panel View, passed EPUBCheck with no messages and Kindle Previewer with no errors (December 2026). **Untested**: KDP's own print and eBook previewers, a printed proof, an upload of the mirrored right-to-left cover, and Panel View on a Kindle device or in the Previewer app (the command line can't show it).

## The Kindle eBook

A chapter book's eBook is a reflowable EPUB instead, with the same upload (`chapter-books.md`, Building a chapter book); the rest of this section is about picture books and comics.

**Upload a fixed-layout EPUB.** KDP accepts a fixed-layout EPUB 3 as the manuscript for a children's picture book. The book builder writes one (`<title>-kindle.epub`): every page the trim's shape with its text set in, 2048 px on the long side, spreads paired left and right for landscape, blank pages left out, and with `ebook.back_cover` set, the back cover as the last page. Upload it with `ebook-cover.jpg` as the cover, then look at every page in KDP's online previewer on tablet, in both orientations. The first book's EPUB passed a full EPUB validation with no errors or warnings and opened correctly in KDP's previewer. The builder also checks every EPUB it writes, reading it back (zip, package metadata, manifest, reading order, each page's markup, links and pictures), and lists any problem under Warnings as "EPUB self-check".

- **Alt text.** Each page image's alternative text is the page's story text followed by a description of the picture, from the page's `alt` in `book.json`. Write it once the picture is approved: what is in the picture, plainly, for a listener who can't see it (who, doing what, where, the colours and objects the story mentions). A spread is described once, on its left page; when its text is on the left half, the right page carries `alt_continued`, one short line. `cover.back_alt` describes the back cover. The builder names any picture page without a description in its report and writes all the alt text to `alt-text.txt` for the user to read through. The EPUB also carries accessibility metadata (alternative text, reading order, no hazards).
- **Contents**: pages with a `toc` label ("Title page", "The story", "The End") make the table of contents.
- **Copyright line**: `copyright` in `book.json` ("Copyright 2026 Jane Example"); otherwise this year and the author.
- **Text size**: children's text must be at least 4 mm cap height on a 7" screen; on a square 8.5" page, 16 pt and up is enough.
- **Spreads** show side by side in landscape and one page at a time in portrait, so keep spread text on one half.
- **eBook cover**: a separate JPEG, ideally 1600 x 2560 px (width x height, a 1.6 ratio), RGB, under 50 MB; minimum 625 x 1000. A square or landscape book still needs a portrait eBook cover: make it at 9:16 in Artistly and fit it to 1600 x 2560 (`artistly.md`, eBook cover), set as `ebook.cover`. Without one, the builder places the front art on a 1600 x 2560 canvas, cropped or with a colour band for the title, and reports which it did.
- **File size and royalty**: at the 70% royalty KDP charges a delivery fee per megabyte of the eBook (December 2026: 0.15 per MB on amazon.com in USD and on amazon.com.au in AUD, GBP 0.10 on amazon.co.uk); at 35% there is no fee. A 32-page square book at 2048 px is about 20 MB, about 3.00 a sale at 70%, so 35% pays more below a list price of roughly 6.25 before tax (AUD 6.87 including GST). Show the user both royalties at their price before they choose; `ebook.epub_long_side_px` and `ebook.epub_quality` make the file smaller.

**Kindle Create** is the other route: Amazon's free app builds a fixed-layout eBook (KPF) from page images. Kindle Kids' Book Creator is no longer covered in KDP's help and appears to be retired; don't send users to it. The builder's `ebook-pages.zip` holds the pages in sequence (0001.jpg, 0002.jpg …) with their text set in, the long side 2560 px; Kindle Create adds images in the order they're selected. Pages wider than 1.125 times their height become single landscape pages, and pages of different sizes can't face each other, so every page is the trim's shape at one size. A Kindle Create eBook carries no alt text.

## Translated editions

A translated edition is the same book, with the same pictures and layout, with all its text in another language. Each edition is its own KDP book (each edition's build report says so, with the language to choose at setup): its own title, listing, blurb and description, and for print its own ISBN (KDP's free one is per edition). Check KDP's current list of supported languages for paperback, hardcover and eBook before promising a language.

**In `book.json`**, list the editions in `languages` (`["en", "fr"]`; `language` stays the language the book was written in) and give every text as a map keyed by language instead of a plain string: `"text": {"en": "Moss wakes up...", "fr": "Moss se réveille..."}`. That covers `title`, each page's `text`, `heading`, `alt`, `alt_continued` and `toc`, and the cover's `blurb` and `back_alt`. Any other value can be a map too: a lettered cover is a picture per language (`"front": {"en": "images/cover-front.png", "fr": "images/cover-front-fr.png"}`, and the same for `ebook.cover`), and a longer language can have its own `size_pt` (`{"en": 20, "fr": 18}`) or `text_area_y` on a page that needs it. Values that are the same in every language (pictures, layout, the author's name) stay plain.

**Building**: the book builder shows a **Working language** choice at the top of the page when the book has more than one language: the cover text and comic editors show and edit that edition's words (typing in another language turns a plain text into a map by language), and Build makes that edition (the Build step's **Edition language** is the same choice). A translated edition's files end in the language (`interior-fr.pdf`, `cover-paperback-fr.pdf`, `ebook-cover-fr.jpg`, `report-fr.txt`, and the EPUB named from the translated title), so every edition can be saved into the same `build` folder. The EPUB's language is the edition's. The report lists every text still in one language only (built from the source language instead) and warns when the cover title is lettered into the art (`title_box` `none`) without a picture for that language.

**Before an edition goes to KDP**:
- **A native speaker reads every page.** The assistant can translate, but a picture book's rhythm, read-aloud sound and words for young children need a fluent reader. Ask the user who will check it.
- **Text length**: French, German and Spanish often run 15 to 30% longer than English. Build the edition and read the report for "text does not fit"; shorten the translation, or give that page a smaller size or a larger text area.
- **Font**: the font must have every letter the language uses (accents, ß, Ł, Cyrillic or Greek letters). A letter the font lacks prints as a box; check the built pages.
- **Lettered covers**: make a new cover per language with the translated title (`artistly.md`, Lettering in the art) and check it letter by letter; the image prompt stays in English, only the quoted title changes.
- **Right-to-left languages** (Arabic, Hebrew) only partly: a right-to-left book (from `language`, or `direction: "rtl"`) is bound on the right, its pages mirrored and its picture-page and comic EPUB set to open from the right, and prose books set right-to-left lines; but picture-page text boxes, cover layers and the Word file aren't right to left yet, and nothing has been read by a fluent reader.
- **Chinese and Japanese line breaks**: the builder breaks lines between characters, as these languages are written without spaces, in balloons, captions, cover layers, picture-page text, the blurb and prose. It follows the Japanese line-start and line-end rules (kinsoku): no line starts with small kana, ー, 、。 or a closing bracket, and none ends with an opening bracket. Latin words and numbers inside the text stay whole. In balloons it keeps phrases whole where it can, guessing them from the change of script (no dictionary), so read every balloon: a `\n` in the text still forces a break where a phrase came out split. Prose is justified with a little space between characters. Korean breaks at its spaces only. Tested on a Japanese manga and a Japanese prose chapter (December 2026), not yet read by a Japanese reader.

## Outputs besides KDP

Not every book goes to KDP. Intake asks first what the user wants (`project-intake.md`); the book builder makes any mix of these from the same `book.json`:

| Output | Files | What it is |
|---|---|---|
| **Reading PDF** | `reading.pdf` | The whole book to read on screen, share, or print at home: the front cover, every page cut to the trim size with its text set in, and the back cover; no bleed, blank pages left out. |
| **Print-shop PDF** | `print-interior.pdf`, `print-cover.pdf` | For a local printer or another print service: every page with bleed on all four sides, and a wrap cover with the spine. Ask the printer for its specifications and put them in `book.json` under `print`: `bleed_in` (often 0.125), `spine_in` (from the printer's spine calculator for the page count and paper), `spine_text` (true or false) and `cover` (false when they only print the interior). Until both are set, the report warns and the spine is estimated from KDP's paper. Trim sizes and page counts are the printer's, not KDP's. |
| **Word document** | `<title>.docx` | An editable Word file: one page per book page at the trim size, the picture filling the page behind an editable text box with the page's text, the covers as pictures. For changing the words or handing the book to an editor or designer. The text uses the book's font by name: the user needs it installed to see it as built. Text outlines, glows and bands are left out (plain text). |

KDP's rules (trim list, page minimums and maximums, the language list) apply only when a KDP format is built. The 300 DPI picture check applies to anything printed. The Word file was tested in Word for Windows (it opened with its pictures and editable text and exported to PDF page for page); other word processors are untested.

## Languages

KDP publishes 47 languages, some in only some formats (kdp.amazon.com/help/topic/G200673300, December 2026). Check the book's language, and every translated edition's, against this before promising a format; the builders warn when a KDP format is built in a language or format KDP doesn't take.

- **All formats** (eBook, paperback, hardcover): Afrikaans, Alsatian, Basque, Breton, Catalan, Cornish, Corsican, Danish, Dutch/Flemish, English, Finnish, French, Frisian (also Eastern and Northern), Galician, German, Icelandic, Irish, Italian, Latin, Luxembourgish, Manx, Norwegian (Bokmål, Nynorsk), Portuguese, Provençal, Romansh, Scots, Scottish Gaelic, Spanish, Swedish, Welsh; and Hebrew (right to left).
- **Kindle eBook only**: Arabic, Chinese (Traditional), Gujarati, Hindi, Malayalam, Marathi, Persian, Tamil.
- **Print only** (paperback and hardcover): Polish, Ukrainian; Yiddish (paperback, and hardcover only for left-to-right books).
- **Japanese**: eBook and paperback, no hardcover.
- **Right to left is partly built** (Translated editions): Arabic, Hebrew, Persian and Yiddish books need a test with a fluent reader before they're offered. Manga in a left-to-right language reads right to left with `comic.direction` (Comic pages). Japanese has been built in test books (line breaks: Translated editions); Chinese and the Indian scripts other than Hindi are untested (they need a font with every character).
- Set `language` in `book.json` to the language code (`en`, `fr`, `pt`; `zh-Hant` for Traditional Chinese); the EPUB carries it, and KDP asks for the same language at upload.

## AI content disclosure

KDP asks, when a book is set up, whether it contains AI-generated content, and AI-generated images must be declared. Every image in this skill's books is AI-generated (Artistly). Tell the user to answer yes for images at upload; the text is theirs to declare as they wrote it.

## Upload checklist (give it with the built files)

1. KDP Bookshelf → Create → Paperback (then Hardcover, then Kindle eBook, each its own setup, linked to the same title).
2. Details: title and author exactly as on the cover, the AI content question answered.
3. Content: ISBN (KDP's free one or the user's own), Print options: premium colour, white paper, the trim, **Bleed: Yes**, cover finish (matte suits most picture books). Upload `interior.pdf` and `cover-paperback.pdf`.
4. Launch the Previewer and look at every page: text inside the margins, nothing important at the gutter, no white edges.
5. Pricing: KDP shows the printing cost and minimum list price.
6. eBook: a Kindle eBook setup, upload the EPUB as the manuscript and `ebook-cover.jpg` as the cover, check every page in the previewer, and choose the royalty with the delivery fee in mind (above). Kindle Create route: Comics or Kids' book from images, add the pages from `ebook-pages.zip` in order, save the KPF and upload that instead.
