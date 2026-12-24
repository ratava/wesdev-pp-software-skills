# The page plan

Read when splitting a script into pages, planning spreads and text placement, or laying out front and back matter.

## Book length

- **32 pages is the standard picture book** (24 and 40 are common too). KDP's paperback minimum is 24; the hardcover minimum is 75 (`kdp.md`).
- Count every printed page, front matter included. Page 1 is a right-hand page.
- The count is even. Plan it that way rather than letting the script add a blank page at the end.

A typical 32-page plan:

| Pages | What |
|---|---|
| 1 | Title page: title and author on a quiet spot illustration or a plain colour |
| 2 | Copyright page (text only, small): copyright line, "Illustrations created with AI (Artistly)", ISBN if the user has one, edition |
| 3 | Dedication, or the story's first page |
| 4–31 | The story: 28 pages, about 12 to 14 spreads or single pages |
| 32 | The end, or an "About the author" page |

## Splitting the script

- **One beat per page or spread.** A beat is one picture's worth: a moment the reader can see in one look. A line of dialogue with its reaction is one beat; a chase across town is several.
- **Page turns carry the story.** End a right-hand page on a question, a reach or a door, and reveal on the next left page. Put the big surprises after a turn, never on the same spread as their set-up.
- **Check the text fits before it's written.** Size each page's words from the trim, the picture's shape and the text size: a placeholder build (any picture standing in on every page) shows how many lines a page holds. In the 6-8 test book (6 x 9 in, a full-width 4:3 picture above 16 pt Andika), a page held about 12 lines, roughly 80 words, and a brief of 80 to 150 words overflowed on 12 of 14 pages: plan 65 to 80 words there, or a smaller picture, or two pages per beat.
- **Text per page**: picture books run about 20 to 80 words a page. If the script has more, offer to split pages or trim the text, and show the user each change; never cut their words without asking.
- **Quote the user's text exactly** in the pack, with their line breaks. That text is what the layout script prints.

Show the whole page plan as a table (page, left or right, kind, text, beat) for sign-off before any prompt is written.

## Page layouts

Choose one layout for the book's story pages at intake (the user's example or a book they like usually settles it), and vary it only on purpose:
- **Text over the picture**: full-bleed art with the text set on a calm area of it. The classic picture book for young readers with a few lines a page.
- **Text beside the picture** (split page): picture on one side or top, heading and text on the rest of the same page. Suits longer text, older readers, and recipe or activity pages.
- **Text facing the picture**: the text on a left page (plain or tinted, perhaps with a small spot illustration), the full-bleed picture on the right. Suits long text with big pictures.

### Text on illustrated pages

Where text shares a page with a picture, it goes one of four ways, chosen at intake for the book (`project-intake.md`, Words on illustrated pages) and varied per page only on purpose:

| Way | How | Best for | What the picture prompt must do |
|---|---|---|---|
| **Calm area in the art** | Full-bleed picture, the text set over a plain part of the scene (`image` pages) | Ages 0-5, a few lines a page | Name the calm area as part of the scene and keep the subject out of it (Composition for text, below) |
| **Beside or below the picture** | A split page: the picture whole in its own shape, the text on plain paper (`split` pages) | Early readers, longer text, cookbooks | Nothing for the text; make the picture in the slot's shape, the whole scene inside the frame |
| **Caption box or balloon** | Set by the builder over a comic panel (`comics.md`) | Comics and manga | Name the balloon area as plain sky or wall, speakers below or beside it |
| **Fade into the paper** | Full-size picture whose bottom (or top) fades into the paper colour, the text on the faded part | Picture books with longer text | Keep every face, hand and key object above the fade line, only plain ground or sky below |

The fade is **not in the book builder yet**: don't offer it. In the 3-5 test book (December 2026, faded by hand before the build) it read cleanly: 3:4 pages with "everything in the upper two-thirds" and "the lower third of the picture is plain, soft, even grassy ground, empty and calm" kept faces and paws above about 0.62 of the height on the first roll, 11 of 11, while wider pictures (3:2, 4:3) put feet in the fade every time. A spread's fade covered only its text half, starting at the fold.

Pages can carry a **heading** ("A Special Delivery") above the text, set larger by the layout script. Recipe and activity pages use simple markup in the text: `- ` for a bullet, `1. ` for a numbered step, `**bold**` for a label ("**What you'll need:**").

## Kinds of page

| Kind | What it is | Image |
|---|---|---|
| **Full-bleed page** (`image`) | One illustration to all four edges of one page, text set over a calm area of it | Artistly ratio of the page with bleed (`artistly.md`) |
| **Split page** (`split`) | Picture and text on one page: the picture on the left, right, top or bottom part of the page, heading and text in the rest | The picture's own shape (2:3, 4:5 or 1:1 usually); shown whole, not cropped |
| **Spread** (`spread`) | One illustration across a left and a right page | Spread ratio; the script splits it at the gutter |
| **Spot page** (`spot`) | Text on a plain or tinted page with a small illustration (a vignette) | Square or the vignette's shape, on a plain light background described in the prompt |
| **Text page** (`text`) | Text only (copyright, dedication, about the author) | None |
| **Comic page** (`comic`) | Panels in a grid, each a picture cropped to its frame, with balloons, captions and sound effects set by the builder (Comic pages, below) | One picture per panel at the panel's shape, with clear space for the balloons (`artistly.md`, Panels for comic pages) |

Mix them within the chosen layout. A book of all spreads is soft (`artistly.md`, Resolution) and tiring; a book of all full-bleed singles looks like a slideshow. A good default for 28 story pages: 4 to 6 spreads for the big moments, the rest full-bleed singles, with a spot page or two for quiet beats.

## Comic pages

A comic or manga is planned panel by panel before any picture is prompted: each page's layout, each panel's shape, what it shows, who speaks and where the balloons go.

- **Panels a page**: 3 to 6 for most comics; 1 for a splash (the opening, a reveal, the turn of the story), never more than 9. Vary the layout: equal panels for steady action, a wide panel to open a scene or show a place, a tall one for height or a fall.
- **Layouts** (`kdp.md`, Comic pages): `1`, `2`, `3`, `2x2`, `2+1`, `1+2`, `2x3`, `3x3`, `1|2`, `2|1`, or any rows like `1+3+2`. Record each page's layout and each panel's shape in the pack: the panel's shape is the shape its picture is made in (`artistly.md`, Panels for comic pages).
- **Reading order**: panels left to right, then down; balloons top to bottom and left to right within a panel, the first speaker's balloon highest and nearest the start of the row. Manga reads right to left (`comic.direction: "rtl"`): panel 1 at the top right, balloons from the right, and the book opens from the right.
- **Words a panel**: about 25 or fewer, in 2 or 3 balloons, so the art isn't covered. Split a long speech into joined balloons or across panels. Captions for time, place and the narrator; sound effects for the noises that matter.
- **Balloon space in the picture**: decide where each panel's balloons sit (usually the upper quarter or third) and make that area calm in the prompt, with the speakers below or beside it. Mark each face in `book.json` (`faces`) so the builder warns if a balloon covers one.
- **One picture, several panels**: a close-up can be cut from a wider picture of the same moment (`zoom` and `focus`), which keeps the character identical. It needs an upscaled picture: a 2.4 times zoom of a 4096 px picture still printed at 386 DPI in the test.
- **Page turns**: put a reveal or a punchline on the first panel of a left-hand page (a right-hand one in manga), so the reader turns the page to it.
- **Splash and bleed panels** run off the page edge: keep faces and balloons inside the safe area (`kdp.md`, The interior PDF).

## Composition for text

Split and facing pages need no text area in the picture. Every illustration that carries text over it is composed for it, in the image prompt, before it's generated. Moving text afterwards rarely finds a clean spot.

- **Name the text area as part of the scene**: "the upper third of the picture is open pale-blue sky with two soft clouds", "the lower quarter is smooth sandy ground in soft shade". A calm area is low in detail and even in tone. Never name it as "space for text": Artistly might draw a sign or a box.
- **Translated editions**: size each text area for the longest language the book will have (`kdp.md`, Translated editions); French or German text can run a third longer than English.
- **Choose the text area per page and record it** in the pack as `top`, `bottom`, `left`, `right`, `top-left` and so on; the layout script places text there. When the picture's plain area doesn't line up with the top or bottom margin (a wash that starts halfway down, a band of sky below a beam), set the page's `text_area_y` to the area's top and bottom as fractions of the page height (`[0.56, 0.94]`) and the script centres the text in it. Check the built page, and the eBook previewer, against the picture: text left at the margin under a large empty wash reads as misplaced.
- **Light text on dark areas, dark text on light ones.** Record the text colour with the area. Night scenes need a light text colour or a soft band behind the text (the script can draw a semi-transparent band).
- **Keep the subject out of the text area**: say where the subject is in the frame ("Mia stands in the lower right third").
- **Spreads and the gutter**: faces, hands, eyes and the story's key object stay at least a third of the way in from each side of a spread, never across the middle. Text goes on one half only.
- **The trim**: the outer 0.125" of each page is cut off, and the script keeps text 0.5" inside the trim. Keep anything important out of the outer 5% of the image.
- **Leave the text off a page** (`text_box: none`) when the picture should speak alone. Many good picture books have a wordless spread.

## Front cover, back cover, spine

- **Front cover art** is made in the front cover's shape (the trim, portrait, square or landscape). Who letters the title is the user's choice at intake, with what each way gives (`project-intake.md`, Cover title); with builder-set lettering they can have a demo cover first (`artistly.md`, Demo cover). **When the builder sets the title, author and blurb, it always does so with text layers** (`cover.front_layers`, `back_layers` and `ebook_layers`, placed in the cover text editor or written from the demo cover; `kdp.md`, Building the files), and the art names a calm area at the top for the title and at the bottom for the author. Never use the older `title_box` and `author_box` settings for a new book: in the cookbook test book `author_box` `under_title` put the name over the dish, where a layer placed by eye sat clear, and the editor gives glow, outline and washes that those settings don't. When Artistly draws the title and author into the art (`artistly.md`, Lettering in the art), the cover takes no layers for them, with `cover.title_box` and `cover.author_box` set to `none` (and `ebook_title_box`, `ebook_author_box` for a lettered eBook cover) so nothing is set twice. Over a busy picture, give the title a glow or a soft wash that follows the letters rather than a band: in the first book's Kindle preview a cream band behind the title read as a box pasted on the art. Place the author where the art is calm and clear of the character and the story's key object. The main character is large, facing the reader or moving into the book (towards the spine side is out; towards the open edge is in).
- **Back cover**: the blurb (40 to 100 words) and **a small picture**, on a plain colour picked from the front art, with the barcode area kept clear at the lower right (`kdp.md`). The picture is a page from inside the book or a small vignette made for the back (the character waving, an object from the story, on plain paper, 1:1 in the book's style); a back with the blurb alone looks unfinished. In `book.json`: `cover.back_thumb` (the picture), `back_thumb_box` (`under_blurb`, the default: centred under the blurb; `middle`: centred in the space below the blurb; `bottom-left`: level with the barcode), `back_thumb_width_in` (default 60% of the back's width, made smaller to fit) and `back_thumb_border_color` (a thin frame, for example white). The builder fits the picture whole, never cropping it, and reports its resolution. Describe it in `cover.back_alt`. A full back-cover scene (`cover.back`) is the other choice, with the blurb set over a calm area.
- **Spine**: a plain colour unless the book has 79 pages or more, then the title and author.
- **eBook cover**: KDP wants 1600 x 2560. Make it as its own picture at 9:16, with the top and bottom strips described as sky or ground and the title and author a little in from them, then fit it to a 1600 x 2560 canvas in the Artistly editor (`artistly.md`, eBook cover). Without one, the builder puts the front art on the 1600 x 2560 canvas with a colour band for the title.
