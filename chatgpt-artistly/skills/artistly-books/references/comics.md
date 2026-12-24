# Comics and manga

Read after intake picks a comic or a manga. A comic is planned panel by panel, each panel made in Artistly as a picture with no words, and lettered by the book builder: balloons, captions and sound effects in a lettering font, always spelled right, in any language. Two test books were made this way in December 2026 and approved: a colour comic (8 pages, 26 panels, 7 x 10) and a manga in English and Japanese from the same pictures (10 pages, 33 panel pictures, read right to left, 6 x 9, black and white with one colour accent).

Where the rest is:
- Planning the pages and panels, reading order, words a panel, balloon space: `page-plan.md`, Comic pages.
- Panel pictures in Artistly (one picture per panel, shape words, no drawn lettering): `artistly.md`, Panels for comic pages.
- The comic pages in `book.json` (layouts, panels, balloons, tails, faces, right to left, vertical Japanese, black ink), the comic editor, the checks and Kindle Panel View: `kdp.md`, Comic pages.

## The script

A comic is written as a script before anything is prompted, page by page and panel by panel. For each panel: its number and shape (from the page's layout), what the picture shows (one moment, who is where, facing which way), then its words in reading order: captions (time, place, narrator), each balloon with its speaker and type (speech, thought, whisper, shout), and sound effects. About 25 words or fewer a panel, in 2 or 3 balloons. When the user writes it with Claude (`project-intake.md`, Manuscript), write and sign off one page at a time. The script is what the review copy shows beside each page.

Plan the page count up front: KDP's paperback minimum is 24 pages, and the test comic of 8 pages needed 14 blank pages to reach it, which KDP's review can fail as "excessive blank pages" (`kdp.md`). Plan 24 or more pages of story for print, or publish a short comic as an eBook alone.

## Character route

Run the route test (`project-intake.md`, Style test) with one panel each way and let the user choose; the two test books went opposite ways:
- **Consistent Characters held a mechanical character that words could not** (the comic's robot dog: off-model from words, matched from his sheet). It also duplicated him (four panels), turned running into walking (three panels), and added a shoulder bag to the girl in 3 of about 20 pictures.
- **v6 Create From Prompt held three human characters across 32 panels** of the manga with no swaps, from their full blocks; Consistent Characters on a busy race panel doubled the hero and dropped his prop, and looked flatter.

Suggest Consistent Characters for a non-human or mechanical character, and v6 from the blocks for human characters with simple, strongly coloured outfits. Either way the prompt carries each character's full block.

## Prompt rules from the test books

These add to `artistly.md` (Panels for comic pages) and `prompt-rules.md`; each was seen in a test book (design ids in its results).

- **Name the balloon area as part of the scene**: "the upper quarter of the picture is plain pale sky". For night panels, "the upper quarter of the picture is plain, flat black night sky" gave a black balloon area in 14 of 14; white balloons and white sound effects with a black outline read well on it. Floodlights tended to land in a top corner (10 of 14): put the balloons away from them.
- **"Only X in the picture" stops a duplicate**: "Bolt is the only robot dog in the picture" fixed Consistent Characters' doubles, unless a prop reference took the other slot.
- **Place a sidekick unambiguously**: "beside her" doubled a referenced sidekick three times; "trots ahead of her at the left" and "in front of her at her feet" fixed it.
- **A prop beside two referenced characters breaks from words**: put the prop's world reference in a slot with the sidekick's own sheet, and let a simply drawn, strongly coloured character come from words. With a prop reference loaded, write the prop in the view the reference shows (a kite flying on a short string, not carried), and expect a carried prop to be drawn twice.
- **A pair sheet enlarged the smaller character**: use each character's own sheet.
- **Features and outfits swap** when a third character comes from words beside two referenced ones.
- **Write a one-sided feature the way Artistly draws it** after two rounds: a single ear became two on 4 of 4 sheets; a vest's diagonal stripe ran the same wrong way on 6 of 6.
- **Pose words for a non-human**: a robot dog sat on a stool like a person until "stands on all four of his tube legs on top of the stool".
- **Something broken or loose ends "in empty air"**: a snapped kite string joined itself to a hand until "trailing loose below it and ending in empty air".
- **A worn item put in a hand is drawn twice** (a stopwatch on a cord and in the hand, three times). Write the cord into the scene, or use a block without the worn item for that panel. A prop held at rest (an ice pack) went missing.
- **Effect clauses in a look line go onto reference sheets**: "radiating speed lines" drew speed lines on 14 of 14 sheets. Use a sheet look line without effect clauses (**untested**).

### Manga in black and white with one accent

- **Keep colour words out of the medium sentence** and name the accent on its object in the scene sentence: "everything in black, white and grey except his loosened tie, the one hot orange-red accent" held 4 of 4, while a palette in the medium sentence with "black, white and grey only" came out in colour 2 of 2. An accent named only in the look line turned grey in daylight panels (three first rolls).
- **"Japanese manga drawing", not "animation still"**: it gave bare white paper for the sky (good ground for balloons) where the other gave a grey gradient.
- **Draw characters facing left**, the reading direction, and leave the balloon space at the top right of a page's first panel.
- KDP prints right to left only in Japanese, Hebrew and Yiddish (paperback only; `kdp.md`, The paperback cover PDF): an English manga read right to left is an eBook, or a left-to-right paperback.

## Upscaling panels

Upscale a panel only when the report's DPI column says it prints soft. At 6 x 9, 2:3 panels in `1+2` and `2x2` layouts printed at 310 DPI and 9:21 panels at about 410 DPI as made; full-width panels (4:3, 5:4, 16:9), a full-height tall panel (`1|2`, 192 DPI as made) and the covers needed upscaling. A close-up cut from a wider picture needs the wider one upscaled.

## Styles to offer

Offer these first (`project-intake.md`, Art direction), each with its demo link from `styles/README.md`, and the full catalogue: https://docs.wesdev.com.au/videoexpress/styles/.

| Book | Shortlist | Tested |
|---|---|---|
| Comic | Colour Comic, Comic Book (noir), Modern 2D Cartoon, Risograph, Rubber-Hose Cartoon, Ghibli-style | Colour Comic made the whole test comic. |
| Manga | Anime: Shōnen Action, Anime: Shōjo, Anime: 1990s Cel, Anime: Modern Digital TV, Anime: Cyberpunk 90s Cel, Anime: Mecha | Anime: Shōnen Action made the whole manga in black and white with one accent; Anime: Shōjo made a chapter book's pictures in colour. |

The rest are **untested** in a comic.

## Fonts and lettering

- **English**: Comic Neue Bold for balloons and captions, Comic Neue Bold Italic for stressed words, Bangers for sound effects and the cover title. 9.5 pt balloons and 9 pt captions on 7 x 10 read well on a phone in the test.
- **Japanese**: M PLUS Rounded 1c Bold for balloons and captions, M PLUS Rounded 1c Black for stress and the author, Dela Gothic One for sound effects and the cover title, at 10.5 pt; a narrow 9:21 panel holds about 6 characters a line. All three have the vertical forms vertical lettering needs (`kdp.md`, Comic pages).
- All are Google Fonts under the Open Font License.
- A translated edition's sound effects are its own words (the manga's ZAAAN became FWOOSH! in English).

## KDP

- **Trims**: 7 x 10 or 6 x 9. Colour comics, and black-and-white manga with a colour accent, print in premium colour (standard colour needs 72 pages or more); a manga entirely in black ink prints in black and white (`comic.interior` `greyscale`, `kdp.md`).
- **The eBook** is a fixed-layout EPUB with Kindle Panel View, each page's alt text describing its panels and giving the words in reading order. Both test books passed the builder's self-check, EPUBCheck and Kindle Previewer with no errors.
- **Images**: a comic takes many: about 70 Artistly images for 26 panels in the colour comic (15 of 24 panels needed more than one roll), 67 for 33 panel pictures in the manga. Plan across days (`project-intake.md`, Feasibility check).
