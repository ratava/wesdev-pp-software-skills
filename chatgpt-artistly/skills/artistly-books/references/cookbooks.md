# Cookbooks

Read after intake picks a cookbook. A cookbook is the user's recipes, set as recipe pages with a photo of every dish, and often step photos, section openers and a contents page and index. The test cookbook (December 2026, approved) had 15 Indian recipes in three sections on 42 pages at 8 x 10, every picture made in Artistly: 87 step photos, 15 dish photos, three section openers and the covers.

It is built as **picture pages**: split pages whose text uses the recipe markup (`page-plan.md`, Page layouts; `kdp.md`, Book text step), and a fixed-layout Kindle EPUB.

## What the user supplies

- **The recipes**, as they cook them: title, a line or two about the dish, serves, preparation and cooking times, ingredients with quantities, method steps, tips. Quote them exactly; offer to make the wording consistent (the same unit names, the same step style), and show every change.
- **Measures**: the user's own units, with the other system beside them when they want both (`200 g (7 oz)`). The assistant can suggest the conversion, but **every conversion is confirmed by the user**: the test book had 74 metric quantities, and the user checked each of the 42 conversions before they went in. Spoon and cup measures stay as the user writes them.
- **Nutrition panels**, only with figures the user supplies (from their own calculation or a nutrition tool they trust). **Never calculate nutrition figures** and never fill a panel with estimates; leave it out when there are none. The test book's panels held placeholder figures labelled as such.
- **Photos of their own**, only where they own the right to publish them. A photo from a stock site or a friend needs its licence checked; the test book dropped a set of stock photos with mixed licences and made every picture in Artistly instead.

## The recipe plan

In place of a page plan, a table of the book: sections in order, each recipe in its section with its number, its pages and its pictures, plus the front and back matter. Signed off at intake (`project-intake.md`, Sign-off).

- **A recipe is a spread** in the test book's layout: the left page with the hero photo of the finished dish over its introduction, serves and times, and the ingredients; the right page with the method, the tip, the nutrition line and a grid of step photos. A short recipe fits one page; a long one runs onto a second with "(continued)" after its heading.
- **Number the recipes in their headings** ("3. Naan"), and point the contents and index at those numbers: the builder doesn't print page numbers on picture pages yet.
- **Contents by section and an index** (recipe names and main ingredients) are text pages the assistant writes from the plan. After any move in the builder's Pages step, the numbers in headings follow the new order; update the contents and index to match, with the user's go-ahead (`kdp.md`, Pages step).
- **Section openers**: a photo with half of it bare surface, for the section's title.
- **Fit the text before the pictures**: a long recipe at the book's text size may not fit its spread. In the test book the text was fitted per recipe at 9.5, 9 or 8.5 pt (8 pt for the longest), and the pictures sized to what was left. Build the sample with the longest recipe first (`project-intake.md`, Layout).
- **Headings in the text**: `## INGREDIENTS`, `## METHOD` and ingredient groups as subheadings, `- ` for each ingredient, `1. ` for each step (`kdp.md`, Book text step). The Book text step's **Apply to** sets the recipe pages, the section openers and the title page their own sizes and fonts.

## Pictures

- **Match the user's own food photos** when they want the book to look like them: Artistly's **Mirror Magic** describes a photo's light, angle and surface; write a custom style sheet from that wording (`artistly.md`, Artwork the user supplies) and take each dish and its ingredients from the recipe, not from the description (it called a shaping photo a dumpling with meat). In the test book this gave a custom "dark table" food-photograph style that held the whole book.
- **One kitchen from words**: a kitchen sentence and blocks for the cooking vessels (pot, pan, board, bowls), pasted word for word, held one kitchen across 87 pictures with no reference image; blocks for the food held a filling the same across its steps.
- **Subject first, close up**: "A close-up shot of ..." with the dish or the step, then the kitchen in one sentence, "Behind, softly out of focus, ...", then the photographic keywords. A full kitchen description first made wide shots in 12 of 12; subject first filled the frame in 6 of 6.
- **Keywords are drawn**: "non-stick pan, gas cooktop" in the keyword list put a pan in every background. Leave out the stove words for shots away from it.
- **Name food by what it has become**: a vegetable named in a sauce was drawn whole in it, while "puréed passata" gave the sauce; "slit green chillies" became capsicum strips, while "two whole slender green chillies, each slit lengthways, lying on top" drew them; "one thin rolled oval" of dough drew a rolled scroll, while "a thin, flat oval sheet ... cut into two flat half-moon pieces" drew the sheet.
- **Describe oil in its own words**: the spoon "lifted clear of the oil", the oil "shimmering golden with small white bubbles".
- **Small counts of food held**: "four" samosas on every plate; two chillies came out three once. Check counts the recipe names.
- **Avoid "knob"**: Artistly refused "a knob of fresh ginger" twice without a message (the generation never started); "a piece of fresh ginger root" worked.
- **A surface to the edge, never a strip**: "a narrow strip of bare matte charcoal slate runs along the bottom" drew a separate band with a seam; "more of the same ... all one continuous surface down to the bottom edge" drew one surface.
- **A generation can come back empty**: one returned no picture; repeating it worked.
- **Check every photo for food that looks right and appetising**: no extra or merged items (a bowl grew a saucepan handle once), raw meat as the recipe has it (skin-on chicken survived two rounds of rewording), the dish as it really looks (a matched photo of a curry came out steamed and too tidy).

Shapes in the test book: step photos 3:2, the hero photo 4:5, section openers 3:2, the front cover 4:5, the eBook cover 9:16 with bare surface in its top third and bottom fifth for the lettering.

## Styles to offer

Most cookbooks want photographs; offer these first (`project-intake.md`, Art direction), each with its demo link from `styles/README.md`, and the full catalogue: https://docs.wesdev.com.au/videoexpress/styles/.

| Shortlist | Tested |
|---|---|
| A style written from the user's own food photos | Made the whole test book. |
| Cinematic Photoreal | Passed a dish test, softer than "vivid, saturated" asks. |
| Watercolor, Gouache Picture Book, Pencil and Watercolour Picture Book, Folk Art, Travel Poster | **Untested** for food; illustrated cookbooks (for children, gifts, a family's recipes) suit them. |

## Fonts

A readable serif for the recipes and a display face for the titles: the test book used **Lora** for the text, **Aladin** for the headings and **Yeseva One** for the cover title (PT Serif before Lora). Google Fonts under the Open Font License. A variable font file for both regular and bold drew bold words as regular on picture pages in the test, with no warning: give bold its own static file.

## KDP

- **Trims**: 8 x 10 (the test book) or 8.5 x 11, premium colour.
- **Resolution**: hero photos and covers upscaled; a section opener across a spread printed at 252 DPI from a 4096 px upscale. Step photos in a grid printed well over 300 DPI as made.
- The test book passed the builder's checks, EPUBCheck and Kindle Previewer with no errors.

**Not in the builder yet** (the test book set them by hand): page numbers on picture pages, a recipe page kind that flows ingredients and method onto the next page, a step-photo grid with captions, nutrition panels as a ruled table, an index made from recipe tags, and unit conversion. Until they are, the assistant writes the contents and index as text pages and sets nutrition as a text line; a step grid is one picture, laid out from the step photos on a canvas in Artistly's 6.5 editor and exported (**untested**: the test book's grids were laid out outside Artistly), or the steps go without photos.
