# Artistly Picture Book: what's new

The current release notes are the 0.2 section below.

## 0.2.0

### Headline
- First version: a story script to a KDP picture book (paperback, hardcover and Kindle eBook) with pictures made in Artistly, in the VideoExpress Scripting style sheets.

### New
- Intake from a script, KDP feasibility check (trims, page minimums, hardcover's 75 pages), style test, page plan with text-safe composition.
- Artistly guide: which designer for which page, Consistent Characters (3D and 2D, two characters), aspect ratios per trim, and how the shared VideoExpress references apply.
- The book builder (`book-builder.html`): opens in any web browser with nothing to install and makes the interior PDF with bleed, paperback wrap cover with spine, hardcover cover from the KDP calculator's sizes, the review copy, the eBook cover, and a fixed-layout Kindle EPUB with alt text and accessibility metadata. `build_book.py` makes the same print files and Kindle Create pages with Python. Text can be centred in a picture's plain area (`text_area_y`); the cover title can have a soft glow instead of a band, and the author can go under the title or in a corner, set separately for the eBook cover.
- Driving Artistly in the browser.
