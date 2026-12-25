# Artistly Books: what's new

The current release notes are the 1.0.1 and 1.0.0 sections below.

## 1.0.1

### New
- **Checks for updates.** At the start of each conversation the skill checks GitHub for a newer version. If there is one, it tells you and gives the update steps for your app: useful when automatic updates are off, the skill was installed from a zip, or Grok hasn't done its weekly check yet.
- **One line to install or update.** Paste `set up https://install.wesdev.com.au/pp-skills/setup.md` into your assistant and it installs the skills from the marketplace for your app (or walks you through it), so updates keep arriving.
- **Title and author up front.** Intake asks the book's title and author with the book type, with **Decide later** as an option, and asks again before anything is signed off if they were put off. A working title is fine.
- **Front and back matter for chapter books.** The book builder sets a dedication, epigraph, foreword, preface, introduction, acknowledgements, afterword, appendix, glossary, notes, About the Author and Also by pages, in the print book (each starting on a right-hand page or the next page, the headed ones in the contents) and in the eBook's navigation. Headings follow the book's language.
- **Pages step for chapter books.** The front matter, the chapters (from the manuscript) and the back matter in one list with their page numbers: add, remove and reorder pages, type their words, choose where each starts, switch the half title and contents on or off, and see the facing pages as they'll print.

## 1.0.0

### Headline
- **Artistly Picture Book is now Artistly Books.** Beyond picture books, it makes chapter books, comics, manga and cookbooks, each tried as a whole test book before release. The plugin has a new name, so an existing install needs removing and installing again: see the install page.
- **Start from the book type.** Intake asks what kind of book it is and who it's for: a first-words book (0-2), a picture book (3-5), an early reader (6-8), a middle-grade or YA chapter book (fantasy, mystery or crime, romance), a comic, a manga or a cookbook. Each type has its own reference with words a page, trims, five or six styles that suit it (plus the full catalogue), fonts, and the prompt rules its test book proved.
- **Chapter books in real text.** The book builder sets a manuscript in real text: a print PDF with the fonts embedded, hyphenation, chapter openings, running heads, a contents page, pictures between paragraphs, a map with its place names set as text, and a reflowable Kindle eBook. Two layouts to start from, Classic Middle Grade and Fantasy Epic.
- **Comics and manga.** Each panel is made in Artistly with no words in it; the builder letters the balloons, captions and sound effects, always spelled right, in any language. Manga reads right to left, Japanese can be lettered in vertical columns, and the eBook has Kindle Panel View.

### New
- **Write the book together.** With no manuscript, the assistant writes it with you: outline, chapter plan, then one chapter at a time at the reading level of the age band, each shown for sign-off.
- **Layout first.** The look of the pages is settled before any picture is made, from a template or by copying a book you like, with a sample to sign off.
- **Book text step.** In the book builder, set fonts, sizes and spacing by eye with a preview of real pages, edit a page's words, and save the look as a template for your next book.
- **Pages step.** Move pages and sections by dragging; headings and their numbers follow the new order.
- **Cover text from a demo cover.** A quick Artistly demo cover shows a lettering idea; the assistant recreates it as editable text on the final cover art, spelled right and the same for every translated edition.
- **Cookbooks.** Recipe spreads with hero and step photos, contents by section and an index, measures in both systems (each conversion confirmed by you), nutrition only from your own figures, and food photographs matched to your own photos.
- **More languages.** Hindi and other complex scripts are shaped correctly in print and eBook, Japanese and Chinese lines break properly, and a book's own words ("Contents", "About the Author") follow its language.
- **Any Google Font** by name or link: the builder downloads it with its licence into the book folder.
- **Images per generation.** Intake asks how many candidates each Artistly generation makes, 1 to 4, with 1 as the default: a picture is re-rolled only when it fails, with Artistly's free Re-generate, and after 5 tries the skill asks you what to do. It tells you about Artistly's fair use limit of 400 image generations a day (https://artistly.ai/blog/faq/#output-limits).
- **Working language.** In a book with translated editions, the builder's editors show and edit the edition you pick, and Build makes that edition.
- **The eBook cover without the editor.** The builder fits the upscaled cover to KDP's 1600 x 2560 itself; you check the crop in the Cover text step.

### Removed
- **The Python layout script.** `build_book.py` is gone: the book builder, a page that runs in any web browser, makes every file.
