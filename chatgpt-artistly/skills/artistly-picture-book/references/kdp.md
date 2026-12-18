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
- **Images at 300 DPI** at their printed size (KDP flags under 200 DPI). The script resamples every image to 300 DPI and reports each one's resolution before resampling, so the user knows which pages will print softest.
- **Fonts embedded, layers flattened, no crop marks, comments or metadata**. The script renders each page as one flattened image, text included, so there are no fonts to embed and nothing to flatten. Minimum text size 7 pt; picture-book text is usually 16 to 24 pt.
- **File size** under 650 MB. A 32-page square book is typically 40 to 120 MB.

## The paperback cover PDF

One PDF: back cover, spine, front cover, left to right, with 0.125" bleed on every outside edge.

- **Width** = 0.125 + trim width + spine width + trim width + 0.125.
- **Height** = 0.125 + trim height + 0.125.
- **Spine width** = page count x paper thickness: premium colour 0.002347" per page, standard colour or white 0.002252", cream 0.0025". A 32-page premium colour book has a 0.075" spine.
- **Spine text** only at 79 pages or more (KDP's Cover Creator needs 80), kept 0.0625" from each spine edge. Below that, the spine is a plain colour.
- **Safe area**: title, author and blurb at least 0.25" inside the trim on the front and back.
- **Barcode**: KDP places its barcode in a white box at the lower right of the back cover. The script keeps a clear area 2" wide by 1.2" high there, 0.25" from the trim (the size KDP gives for hardcover; confirm against the calculator's template for paperback).
- **Colour**: KDP's cover page says cover images "should be in CMYK" and strips colour profiles. The script writes RGB by default (accepted in practice) and has a `--cmyk-cover` option; a plain RGB-to-CMYK conversion can dull colours, so compare the two before choosing.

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
- Check every picture page has its `alt` description and the pack's statuses are current.
- In Code, copy `book-builder.html` into the book folder. In Chat, write `book.json` for the user to save into their book folder, and attach `book-builder.html` as a download (where you can't attach files, tell them it's in the skill's `scripts` folder).

**Give the user these steps**, in their language, as a numbered list:

1. Put everything for the book in one folder: `book.json` at the top, the pictures with the names they have in `book.json`, and the font files. *(Name the folder and the subfolders for them.)*
2. Open `book-builder.html` from that folder: double-click it and it opens in your web browser.
3. Under step 1 on the page, press **Choose folder** (some browsers say **Choose Files**) and pick the book's folder itself, the one with `book.json` in it, not a folder inside it. If the browser asks whether to upload the files to the site, say yes: that is the browser's standard wording, but the page only reads them and nothing leaves your computer. The page then shows the book's title and number of pages.
4. Under step 2, press **Build** and keep the tab open until it says Done, about half a minute for a 32-page book.
5. Look at the report at the bottom. **Warnings: none** means the files are ready. If there are warnings, copy the report and send it to me.
6. Save the files: in Chrome or Edge, press **Save all into a folder**, choose (or make) a folder called `build` inside the book's folder and allow the browser to save there. In other browsers press **Save all as one zip**; it goes to your Downloads folder, and you unzip it into the book's folder.
7. Tell me when they're saved.

**After the build** (the assistant): read `report.txt` (in Chat, ask the user to paste it): every picture found and at its resolution, no "text does not fit", no missing alt text. Fix `book.json` for any warning and have the user build again. Then look at the eBook cover and a few interior pages with the user, have them read `alt-text.txt`, and give the upload checklist below. A user who prefers Python can run `scripts/build_book.py book.json` for the print files and Kindle Create pages instead; it doesn't make the EPUB.

## The Kindle eBook

**Upload a fixed-layout EPUB.** KDP accepts a fixed-layout EPUB 3 as the manuscript for a children's picture book. The book builder writes one (`<title>-kindle.epub`): every page the trim's shape with its text set in, 2048 px on the long side, spreads paired left and right for landscape, blank pages left out, and with `ebook.back_cover` set, the back cover as the last page. Upload it with `ebook-cover.jpg` as the cover, then look at every page in KDP's online previewer on tablet, in both orientations. The first book's EPUB passed EPUBCheck with no errors or warnings and opened correctly in KDP's previewer.

- **Alt text.** Each page image's alternative text is the page's story text followed by a description of the picture, from the page's `alt` in `book.json`. Write it once the picture is approved: what is in the picture, plainly, for a listener who can't see it (who, doing what, where, the colours and objects the story mentions). A spread is described once, on its left page; when its text is on the left half, the right page carries `alt_continued`, one short line. `cover.back_alt` describes the back cover. The builder names any picture page without a description in its report and writes all the alt text to `alt-text.txt` for the user to read through. The EPUB also carries accessibility metadata (alternative text, reading order, no hazards).
- **Contents**: pages with a `toc` label ("Title page", "The story", "The End") make the table of contents.
- **Copyright line**: `copyright` in `book.json` ("Copyright 2026 Jane Example"); otherwise this year and the author.
- **Text size**: children's text must be at least 4 mm cap height on a 7" screen; on a square 8.5" page, 16 pt and up is enough.
- **Spreads** show side by side in landscape and one page at a time in portrait, so keep spread text on one half.
- **eBook cover**: a separate JPEG, ideally 1600 x 2560 px (width x height, a 1.6 ratio), RGB, under 50 MB; minimum 625 x 1000. A square or landscape book still needs a portrait eBook cover: the builder places the front art on a 1600 x 2560 canvas, cropped or with a colour band for the title, and reports which it did.
- **File size and royalty**: at the 70% royalty KDP charges a delivery fee per megabyte of the eBook (December 2026: 0.15 per MB on amazon.com in USD and on amazon.com.au in AUD, GBP 0.10 on amazon.co.uk); at 35% there is no fee. A 32-page square book at 2048 px is about 20 MB, about 3.00 a sale at 70%, so 35% pays more below a list price of roughly 6.25 before tax (AUD 6.87 including GST). Show the user both royalties at their price before they choose; `ebook.epub_long_side_px` and `ebook.epub_quality` make the file smaller.

**Kindle Create** is the other route: Amazon's free app builds a fixed-layout eBook (KPF) from page images. Kindle Kids' Book Creator is no longer covered in KDP's help and appears to be retired; don't send users to it. The builder's `ebook-pages.zip` (and `build_book.py`'s `ebook/` folder) holds the pages in sequence (0001.jpg, 0002.jpg …) with their text set in, the long side 2560 px; Kindle Create adds images in the order they're selected. Pages wider than 1.125 times their height become single landscape pages, and pages of different sizes can't face each other, so every page is the trim's shape at one size. A Kindle Create eBook carries no alt text.

## AI content disclosure

KDP asks, when a book is set up, whether it contains AI-generated content, and AI-generated images must be declared. Every image in this skill's books is AI-generated (Artistly). Tell the user to answer yes for images at upload; the text is theirs to declare as they wrote it.

## Upload checklist (give it with the built files)

1. KDP Bookshelf → Create → Paperback (then Hardcover, then Kindle eBook, each its own setup, linked to the same title).
2. Details: title and author exactly as on the cover, the AI content question answered.
3. Content: ISBN (KDP's free one or the user's own), Print options: premium colour, white paper, the trim, **Bleed: Yes**, cover finish (matte suits most picture books). Upload `interior.pdf` and `cover-paperback.pdf`.
4. Launch the Previewer and look at every page: text inside the margins, nothing important at the gutter, no white edges.
5. Pricing: KDP shows the printing cost and minimum list price.
6. eBook: a Kindle eBook setup, upload the EPUB as the manuscript and `ebook-cover.jpg` as the cover, check every page in the previewer, and choose the royalty with the delivery fee in mind (above). Kindle Create route: Comics or Kids' book from images, add the pages from `ebook-pages.zip` in order, save the KPF and upload that instead.
