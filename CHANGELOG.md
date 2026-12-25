# Changelog

Release notes for the skills in this repo. Full notes for each release are on the [releases page](https://github.com/ratava/wesdev-pp-software-skills/releases).

Each skill also carries its latest notes in `references/changelog.md`, and offers a short summary of what's new the first time it's used in a conversation.

## 4.0.1: update checks, chapter-book front and back matter (2026-12-26)

VideoExpress Scripting 2.9.1, VideoExpress Prompt 1.5.1, Artistly Books 1.0.1, combined plugin 4.0.1.

### All three skills

- **Checks for updates.** At the start of each conversation each skill checks GitHub for a newer version. If there is one, it tells you and gives the update steps for your app: useful when automatic updates are off, the skill was installed from a zip, or Grok hasn't done its weekly check yet.
- **One line to install or update.** Paste `set up https://install.wesdev.com.au/pp-skills/setup.md` into your assistant and it installs the skills from the marketplace for your app (or walks you through it), so updates keep arriving.

### Artistly Books 1.0.1

- **Title and author up front.** Intake asks the title and author with the book type, with Decide later as an option, and asks again before anything is signed off. A working title is fine.
- **Front and back matter for chapter books.** The book builder sets dedication, epigraph, foreword, preface, introduction, acknowledgements, afterword, appendix, glossary, notes, About the Author and Also by pages in the print book and the eBook (`prose.front_matter.pages`, `prose.back_matter.pages`). Books without the lists build as before.
- **Pages step for chapter books.** Front matter, the chapters and back matter in one list with page numbers: add, remove and reorder pages, type their words, choose where each starts, switch the half title and contents on or off, with a facing-pages preview.

## 4.0.0: Artistly Books 1.0.0 (2026-12-24)

VideoExpress Scripting 2.9.0, VideoExpress Prompt 1.5.0, Artistly Books 1.0.0, combined plugin 4.0.0.

### Artistly Books 1.0.0 (was Artistly Picture Book)

- **Renamed and out of beta.** Artistly Picture Book is now **Artistly Books** (plugin `artistly-books`). An existing install of `artistly-picture-book` needs removing and `artistly-books` installing; the combined plugin `wesdev-pp-software-skills` updates by itself.
- **Every book type, each made as a whole test book first:** picture books for ages 0-2, 3-5 and 6-8, middle-grade and YA chapter books (fantasy, mystery or crime, romance), comics, manga and cookbooks. Intake starts from the book type and age band, with a reference file per type.
- **Write the book together.** Without a manuscript, the book is written with you: outline, chapter plan, then one chapter at a time at the band's reading level.
- **Layout first.** The page look is settled from a template or a book you like, with a sample signed off, before any picture is prompted.
- **Chapter books in real text:** a print PDF with embedded fonts, hyphenation, chapter openings, running heads and a contents page, and a reflowable Kindle EPUB.
- **Comics and manga:** panels made with no words in them; the builder letters balloons, captions and sound effects. Manga reads right to left, Japanese can be lettered vertically, Kindle Panel View is offered, and black-ink interiors print in greyscale.
- **Cookbooks:** recipe spreads with hero and step photos, contents by section and an index, both measuring systems (each conversion confirmed by you), nutrition only from your figures.
- **The book builder** gains Pages (move pages and sections), Book text (fonts, sizes and spacing by eye, saved as templates for your next book), a Working language for translated editions, Previous and Next in the comic editor, and Japanese, Chinese and Hindi text shaped and broken correctly.
- **Images per generation,** 1 to 4 (default 1): re-roll only a failed picture, with Artistly's free Re-generate, and ask after 5 tries; Artistly's fair use limit of 400 image generations a day is explained with its FAQ link.
- **The eBook cover** is fitted to 1600 x 2560 by the builder; no editor canvas step.
- **Removed:** the Python `build_book.py`; the browser book builder makes every file.

### VideoExpress Scripting 2.9.0

- **Prop blocks and world references.** Major props and recurring places are described as structures (how the parts fit, size against the characters, colours, counts, the usual view), with a plain world reference image of each.
- **A continuity check** on every start image against the world references and the accepted images showing the same things.
- **One PaulPonna products question,** shared by all three skills, in place of the Artistly and CloneVoice question; it checks how the products you own are linked if you agree.

### VideoExpress Prompt 1.5.0

- **The PaulPonna products question,** shared with the other two skills.
- **Prop blocks** in the shared bible guidance.

## 3.1.0: eight new styles, Artistly Picture Book 0.3.0 (2026-12-20)

VideoExpress Scripting 2.8.2, VideoExpress Prompt 1.4.2, Artistly Picture Book 0.3.0, combined plugin 3.1.0.

### New styles (all three skills)

- **Eight new styles, 75 in all.** Four colour siblings of Greyscale Airbrush: Colour Airbrush (glossy full colour, best on vehicles and products), Retro Airbrush (1980s poster: sunset gradients, chrome, palms), Accent Airbrush (black and white with one spot colour) and Pastel Airbrush (soft pastel, picture-book figures). Four surrealist oil-painting styles inspired by Stef Kappel's Artistly work, with her permission: Animal Artisans, Impossible Craft, Monumental Surrealism and Metamorphosis Portrait. Each was tested in VideoExpress and has a demo clip in the [style catalogue](https://docs.wesdev.com.au/videoexpress/styles/) (`styles/`, `styles/README.md`).
- **Documentation moved** from the GitHub wiki to [docs.wesdev.com.au](https://docs.wesdev.com.au); the skills and READMEs link there.

### Artistly Picture Book 0.3.0

- **Outputs besides KDP.** Intake asks first what to make: a KDP book, a reading PDF (trim size, no bleed, covers included), a print-shop PDF (bleed on every side, spine from `book.json` `print`) or a Word document (the browser builder; each page's text editable over its picture). KDP's rules, costs and languages apply only to KDP.
- **Translated editions from one `book.json`.** Any value can be a map keyed by language, with the editions in `languages`. Both builders make one edition at a time (Edition language in the page, `--lang` in `build_book.py`), name its files with the language, set the EPUB language, and warn about untranslated text and lettered covers. `kdp.md` covers publishing them as separate KDP books.
- **EPUB self-check.** `book-builder.html` reads back every EPUB it writes and checks the zip, package metadata, manifest, spine, page markup, viewport, pictures, links and alt text; the report says "EPUB self-check: passed" or lists the problems.
- **Kindle Previewer.** In Code, the skill checks once for Kindle Previewer, offers KDP's download page, and uses its command line at the build (Windows tested; Mac untested).
- **Upscale every picture** in Artistly's 6.5 editor before the build; **eBook cover at 9:16** fitted to 1600 x 2560; **Perfect Text with Enhance Prompt off** for lettered titles.
- **Back-cover picture** (`cover.back_thumb`), placed under the blurb, in the middle or beside the barcode, also on the EPUB's back page.
- **KDP languages:** KDP's 47 languages and their format limits; the builders warn when a KDP format is built in a language KDP doesn't take, and for right-to-left languages.
- **Daily limits:** Artistly's daily image and inpainting limits (shared with VideoExpress), with an image estimate per book.
- **Fixed:** the what's-new question is asked first; PNG transparency is flattened onto white (no dark edges); `build_book.py` reads a relative `font.file` from the book folder, wherever it is run from.

## 3.0.0: Artistly Picture Book 0.2.0 and the combined plugin (2026-12-18)

Releases now carry one number for the whole repo, the combined plugin's version. Each skill keeps its own version; VideoExpress Scripting stays 2.8.1 and VideoExpress Prompt 1.4.1, unchanged.

### New skill: Artistly Picture Book 0.2.0

- **A story script to a KDP picture book** (paperback, hardcover and Kindle eBook) with pictures made in Artistly, in the VideoExpress Scripting style sheets or a style matched from your own artwork.
- **Intake and planning:** KDP feasibility check (trims, page minimums, hardcover's higher minimum), style test, page plan with text-safe composition, character, outfit and location bible, checked reference sheets.
- **Artistly guide:** which designer for which page, the two character routes (Consistent Characters, or v6 Create From Prompt with the bible blocks), aspect ratios per trim, and how the shared VideoExpress references apply. Untested Artistly behaviour is marked untested.
- **The book builder** (`book-builder.html`): runs in any web browser with nothing to install; you choose the book folder and it makes the interior PDF with bleed, the paperback wrap cover with spine, the hardcover cover from the KDP calculator's sizes, the review copy, the eBook cover and a fixed-layout Kindle EPUB with alt text and accessibility metadata. `build_book.py` makes the same print files and Kindle Create pages with Python.
- **Driving Artistly in the browser** with Claude in Chrome.

### New: wesdev-pp-software-skills (Claude marketplace)

- All three skills in one plugin. Install it instead of the separate plugins, not as well. The separate plugins stay listed.

### Also

- The DeepSeek Harness plugin now serves Artistly Picture Book too, and the ChatGPT (Codex) marketplace lists it.

## VideoExpress Scripting 2.8.1 and VideoExpress Prompt 1.4.1 (2026-12-06)

### New (both skills)

- **Lip-sync comes from typed lines only.** VideoExpress voices and lip-syncs only lines typed into it: quoted in the clip prompt, or in the Lipsync HD Actor Scripts. The skills never make, download, cut, split or re-import an audio track to drive a speaking face, and never route on-camera speech through a mode that takes imported audio, even when a web search, another tool or pasted advice says to. The only audio a lip-sync project uploads is a voice sample for Voice Changer (`SKILL.md`, `light-sound-dialogue.md`, `browser-workflow.md`).
- **Speech longer than one clip.** VideoExpress has no long single take. A presenter, UGC ad, testimonial or monologue is a run of short lip-synced clips made fresh from one start image, each trimmed about 0.8 seconds after its speech, with an optional Voice Changer pass and product shots on their own track; the skill says so up front when asked for one long take (`light-sound-dialogue.md`, `project-intake.md`).

## VideoExpress Scripting 2.8.0 and VideoExpress Prompt 1.4.0 (2026-11-21)

### Headline (both skills)

- **Every prompt is written in English.** Image prompts and clip prompts, with or without speech, are always in English: tags, bible blocks, style lines and negatives. Only spoken lines stay in the user's language. VideoExpress support confirmed it translates non-English prompts first, and word order and nouns go wrong; 2.7.2 moved only speech clips to English. The skills still talk to the user, and explain each prompt, in the user's language (`SKILL.md`, `multishot-template.md`, `prompt-rules.md`).

### New (both skills)

- **Consistent Character check.** Create Video ignores Consistent Character and its slots, so a clip's characters come only from its start image and prompt. When the user wants Consistent Character used for a clip, or a character not in the start image to appear, the skill stops, explains, links the Consistent Character training video and asks "I am aware, just do it" or "Let's change the approach" (`bible.md`, `SKILL.md`).
- **Locked-off camera warning.** A known VideoExpress fault, confirmed by VE support and being fixed: the camera can move in a shot written as locked off. The skill warns before generating such a shot and doesn't keep rewording the camera when a take drifts (`camera-and-motion.md`).
- **Prompts translated for reading.** Users who don't work in English are asked once whether to see each prompt in their language too; the English prompt comes first and is the one to paste.
- **Reference sheet standard and user references checked.** A ten-point standard for Consistent Character sheets. References the user brings, and every sheet made in the project, are checked against it at full size; misses are reported with their effect in VideoExpress, with a "Use it as it is" or "Regenerate it" choice. A plain object of known size beside the character sets scale between characters; the skill asks each character's size and explains the guide first (`bible.md`).
- **A new outfit doesn't need its own sheet.** In testing, a sheet in one outfit with a new outfit in the start-image prompt gave the new outfit as well as a sheet in that outfit did (a parka, and a strapless evening gown). A sheet per outfit is only for garment details that must match from shot to shot; new outfits are written in full, down to the footwear (`bible.md`, standard point 8).
- **Lipsync HD tested further.** Lines in another language work in the actor scripts (French tested), with the dialog's Video Prompt in English. There's no pause between the two actors, and emotion tags such as [laugh] do nothing, so dialogue in the clip prompt stays the default (`light-sound-dialogue.md`, `multishot-template.md`).
- **A line, an action and a line can share a clip** while the speech and action fit 10 seconds with room to spare: a full sentence counts three to four seconds and a laugh two or more. When it's close, the line and the action get one clip and the next line its own, because VideoExpress lets a laugh run long and squeezes or drops the answer (`light-sound-dialogue.md`, `prompt-rules.md`, `project-intake.md`). 2.7.2 always split them.
- **Signs keep the lettering of the start image.** A sign's wording goes in the start-image prompt, drawn large and well inside the frame; the clip prompt never spells it and says the sign keeps the lettering of the opening frame, with new or changing letters in [NEGATIVES]. VideoExpress holds lettering the start image shows and garbles text it has to invent (a carved sign held letter for letter until it left the shot). Screens whose content changes, and blank signs, stay abstract shapes and light (`SKILL.md`, `multishot-template.md`, `prompt-rules.md`, `styles/README.md`).
- **Advised prompt lengths.** VideoExpress's developers advise image prompts under about 2,000 characters and clip prompts under about 6,000; advice, not hard limits (`prompt-rules.md`, `SKILL.md`).
- **Garment states and one-sided details.** A suggestion to describe one finished garment state ("fully zipped to the top of the collar") when the user cares how a garment is worn, and a warning that a small one-sided detail (hair tucked behind one ear) may not render (`bible.md`).
- **Artistly prompts are all positive**, with no negatives block (`prompt-rules.md`).
- **Exports over 10 minutes.** VideoExpress exports up to 10 minutes; the browser workflow now covers exporting in parts with Save Project As (`browser-workflow.md`, scripting only).

## VideoExpress Scripting 2.7.2 and VideoExpress Prompt 1.3.2 (2026-11-18)

### Headline (both skills)

- **Speech prompts are written in English.** Any video prompt with a spoken line, one speaker or two, is written in English, with only the lines in the user's language, in plain double quotes and with "speaking [language] as a native [language] speaker" in each voice. Written in the user's language, wholly or partly, two-speaker clips merged the voices, dropped lines or gave them to the wrong mouth. Ruled out in about three hours of testing: voice pitch order, guillemets, open mouths in the start image, voice wording. Image prompts and clips without speech stay in the user's language. Lipsync HD with non-English lines is untested (`multishot-template.md`, Language; `light-sound-dialogue.md`, Other languages).

### Fixed

- **Dialogue timing.** One segment per line, sized to it (two short lines: 0-4 s and 4-8 s in an 8 s clip); no pauses written between lines; a line, an action and a line split across two clips (`light-sound-dialogue.md`, `prompt-rules.md`, `project-intake.md`).
- **2.7.1 / 1.3.1 voice-description fix withdrawn.** Its failure row and the word-for-word-within-a-prompt rule are replaced by the language and timing rows in `prompt-rules.md`; the closed-mouth baseline in `bible.md` is now optional good practice.

## VideoExpress Scripting 2.7.1 and VideoExpress Prompt 1.3.1 (2026-11-17)

### Fixed (both skills)

- **Two speakers in one clip.** A shared voice, a dropped line or a line from the wrong mouth came from a voice described differently in different places in one prompt, no stated contrast, or the listener's mouth open in the start image or character block. New failure row in `prompt-rules.md`; the voice-bleed rule in `light-sound-dialogue.md` now covers repeats within a prompt as well as across clips; `bible.md` keeps the expression baseline closed-mouthed and closes non-speakers' mouths in dialogue start images.
- **Dialogue in the multishot prompt by default**, with or without action between the lines. Two speakers with no action between them worked in VideoExpress, and the prompt controls the pause between speakers, which Lipsync HD makes hard. Lipsync HD is now used when the user prefers it, not for every talking-head clip (`light-sound-dialogue.md`, `project-intake.md`, the Prompt wizard's method choice).

## VideoExpress Scripting 2.7.0 and VideoExpress Prompt 1.3.0 (2026-11-09)

### Headline (both skills)

- **Works in your language.** The skills talk to you and write every prompt in the language you use with them (or have set), section tags and negatives included: `[SCÈNE]`, `[ACTION 0-5s]`, `[NÉGATIFS]` and "Pas de musique" in French, for example. Bible blocks and style lines are translated once and pasted word for word. A fully French prompt, tags, negatives and lip-synced dialogue included, worked first time in VideoExpress. Prompts switch to English only after a test shows the language is causing a failure (`multishot-template.md`, Language).
- **Cleaner start images.** Image prompts carry no bracketed label (VideoExpress painted it onto signs, boards and shirts: 3 of 7 tagged signage images, 0 of 6 untagged); rename each saved image in the Media Library instead. Image prompts carry no negatives: each exclusion is written as its positive, and the tagged start-image format has no [NEGATIVES] section. A location block's out-of-frame sentence goes into clip prompts only (drawn into start images 5 of 5 times, 0 of 5 without it).

### New

- **Thanksgiving festive add-on** (`styles/festive-addons.md`): harvest dinner table, roast turkey, pumpkin pie, cornucopia, plain pumpkins, autumn leaves, candle and late-afternoon light, with guards against carved pumpkins, Halloween and Christmas. Tested on one style (3 takes).

### Fixed

- VideoExpress rewrites an image prompt only when "Automatically enhance my image prompt" is ticked, not because Consistent Character is on.
- Saved images can be renamed from the Media Library (Organize → Rename); only the save step can't set a name.
- Removed "references revive features VE used to ignore": no recorded evidence.
- VideoExpress Prompt: the wizard asks in the user's language, writes image prompts with no label and no negatives, and its checks flag either.

## VideoExpress Scripting 2.6.0 and VideoExpress Prompt 1.2.0 (2026-10-30)

### VideoExpress Scripting 2.6.0: headline

- **Consistent voices with Voice Changer.** When a character speaks in more than one clip, the skill keeps their voice the same with VideoExpress's Voice Changer, from a voice sample per character: audio saved from one of their clips, a clean upload or Voice Recorder take, CloneVoice.ai (sold separately), or VE's own text to speech. Asked at intake; the sample is saved when a speaker's first dialogue clip is accepted, and a voice pass is offered once the timeline is trimmed. Two-speaker clips are separated and cut at the pause so only one voice changes.
- **Narrated story videos.** A new format (`references/narrated-story.md`) for stickman videos, fables and children's stories: one narrated line per clip through Narration Video (VE text to speech, Voice Recording, Import Audio up to 10 s, or CloneVoice.ai), a character master in Reference Photo 1 and an empty-location reference in Reference Photo 2, a fresh start image per scene (chaining offered when the action needs it), then Add to Timeline and Auto Align Clips. Based on VideoExpress's own stickman workflow.
- **Festive styles and scenes for Christmas.** Four Christmas styles (Christmas Diorama, Snow Globe, Gingerbread, Holiday Stop-Motion) and two add-ons for any style, Festive Winter and Festive Summer, for the half of the world that has Christmas in summer. The add-ons were tested on ten styles across 2D, 3D, craft, painted and print looks; `styles/festive-addons.md` has the rules for limited-palette and character styles.

### VideoExpress Scripting 2.6.0: new

- **Artistly and CloneVoice.ai, if you have them.** On first use the skill asks once whether you have VideoExpress's companion products, offers to check in your browser that their API keys are added to VideoExpress (Edit profile; a key means linked), and remembers the answer. Artistly can make the start images; CloneVoice, voices. Products you don't have are named with an affiliate link, disclosed beside it. Everything works with VideoExpress alone.
- **Screen captures for training videos.** VideoExpress's Screen Recorder records a tab, window or screen with tab or system audio and your microphone, straight into the media library.
- **Timeline filters as suggestions.** Camera Pan, Zoom In, Titles, Audio Wave, Change Speed, audio fades, Opacity, Resize And Move and Green Screen, suggested when a video calls for them and applied on your yes.
- **18 new styles:** Greyscale Airbrush, Steampunk, Flat Vector Explainer, Marker Doodle, Modern 2D Cartoon, Chibi, Crayon Drawing, Impressionist, Colour Comic, Game Cinematic, Fantasy Painting, Travel Poster, Tilt-Shift Miniature, Voxel, Folk Art, Vintage Horror, Stickman, Miniature Pan. Style sheets gain an optional "Artistly match" field.
- **Browser workflow.** Reference Photo 2 can hold an empty location; Add to Timeline appends and Auto Align Clips closes gaps; lettering in start images is drawn large and well inside the frame.

### VideoExpress Prompt 1.2.0

- **Festive styles and scenes for Christmas** (headline), the **18 new styles**, **consistent voices** guidance, **Reference Photo 2 for a location**, and **companion product links** (affiliate, disclosed), all from the shared references.

## VideoExpress Scripting 2.5.6 (2026-10-23)

- **Straight into production.** As soon as the script is signed off, the skill gives the first paste-ready prompt in pack order (usually the first Consistent Character reference, otherwise Image 1A) in full with its settings, whoever operates VideoExpress. If the assistant operates it, the skill also asks whether to open the two VideoExpress tabs in the browser now, and runs Session setup on yes.
- **What's new as a list.** The what's-new summary is shown as a bulleted list, a heading per version and a bullet per item, never folded into a sentence. The same change is in VideoExpress Prompt's SKILL.md and changelog, without a version change (still 1.1.0).

## VideoExpress Scripting 2.5.5 and VideoExpress Prompt 1.1.0 (2026-10-23)

### VideoExpress Prompt 1.1.0

- **What's new.** The first time the prompt skill is used in a conversation it asks whether you'd like a summary of what's new, from its own `references/changelog.md`. Where memory is on, it asks once per version.
- **Conversations named after the shot.** Once the shot has a subject, the skill renames the conversation "[subject] · VideoExpress Prompt" where it has a tool for that (Claude Desktop's session title, Grok); ChatGPT can't rename chats.
- **Chat or Code (Claude build).** After the what's-new question, the skill checks for local file access; in Chat it tells you once that it can't open or save files on your computer, to upload images and copy prompts from the chat, and that the Code tab in Claude Desktop works with your files.
- **Bare invocation.** Started with only its name or slash command, the skill goes straight to the "Do you have something to start from?" card instead of a prose menu; a first message that already says what's wanted is acted on without asking.

### VideoExpress Scripting 2.5.5: new

- **Clip review: video and sound checks.** Asked to review takes, or handed take picks, the assistant checks each finished take inside VideoExpress without downloading it: a page script fetches the take from the library and draws twelve frames from start to end plus a spectrogram of its soundtrack on one sheet, with per-second level and high-band share. It reports the opening and ending frames, action beats, camera moves and drift, and the sound: no audio track, level, steady hiss or hum, a music bed, and whether planned sounds and speech land on time. It doesn't identify words, check lip-sync or see motion between the sampled frames. Part of the browser workflow; offered as a headline item in what's new.
- **Conversations named after the project.** Once a new project has a working title, the skill renames the conversation "[title] · VideoExpress" where it has a tool for that (Claude Desktop's session title, Grok); ChatGPT can't rename chats, so the name is left as it is there.
- **Chat or Code (Claude build).** After the what's-new questions, the skill checks for local file access; in Chat it tells you once that it can't open or save files on your computer, to upload scripts or images and download the pack, and that the Code tab in Claude Desktop works with your files for a full project.

### VideoExpress Scripting 2.5.5: fixed

- **Bare invocation.** Started with only its name or slash command, the skill goes straight to the "How do you want to start?" card instead of a prose menu; a first message that already says what's wanted is acted on without asking.
- **Private takes.** Takes with an empty `mediaPath` are fetched through `/library/download/<id>`, so Clip review no longer stops with "take not found or still rendering".
- **What's new once per version.** Before asking, the skill checks memory it can read for a note that this version's what's-new questions were shown, and skips them if so; after asking it saves that note when memory is on. Without memory it asks on first use in each conversation, as before.
- What's new only asks a Headline item's question when it has one.

## VideoExpress Scripting 2.5.1 (2026-10-13)

- **What's new is asked on first use.** The scripting skill now asks whether you'd like a summary of what's new (and offers headline additions) the first time it's used in a conversation, whatever the first message is, instead of only at the start of a new project. The summary covers 2.5 and 2.5.1 together.
- **Changelog wording.** The Consistent Character entry says plainly that VideoExpress hasn't changed: the skill's guidance was corrected.
- Also on `main` since 2.5.0, without a version change: VideoExpress Prompt's SKILL.md no longer says a clip sees reference images.

## VideoExpress Scripting 2.5.0 and VideoExpress Prompt 1.0.0 (2026-10-13)

### New

- **VideoExpress Prompt 1.0.0**, a companion skill: a step-by-step wizard for one image or clip prompt, or an image and its clip, using the same rules and styles. Installed from the same marketplace ([install guide](https://github.com/ratava/wesdev-pp-software-skills/wiki/Install-VideoExpress-Prompt)).
- **Grok support.** Both skills install in Grok (free trial and paid plans only) by asking Grok to install them from their GitHub folder links, with regular update checks; the local Grok Build CLI can use `npx skills add`. Grok uses the ChatGPT builds ([install guide](https://github.com/ratava/wesdev-pp-software-skills/wiki/Install-Grok)).
- **What's new on update.** The first time the scripting skill is used in a conversation it asks whether you'd like a summary of what's new, and offers headline additions such as VideoExpress Prompt with a link to install them.
- **New style: Graffiti** (aerosol spray-paint toon, caricatures, street mural).
- **Sitting and walking to a mark.** VE ignores collision and which way furniture faces: seats are chosen with no front (a crate, stool, low wall or bollard) with clear space around them, and a mark a character walks to sits clearly nearer the camera, with a short (1-2 s) walk.
- **A gesture under a Lipsync HD line.** The Lipsync dialog's Video Prompt steers one directed gesture described in frame terms: which arm by frame side, how high, which third of the frame, a hold, and a return to the opening pose.
- **Tagged start-image prompts.** Start images can use [SUBJECT], [FRAMING AND POSITION], [BACKGROUND], [LIGHT AND STYLE] and [NEGATIVES] tags as well as prose.
- **Misread words.** Respell a mispronounced word inside the quotes ("Skrip-ting") with a plain-English note outside them; never IPA inside the quotes.

### Changed

- **Corrected: Consistent Character in clips.** The skill no longer sets Consistent Character or its slots for clips, and a video prompt's [REFERENCE USE] names only the start image. VideoExpress hasn't changed: Consistent Character has only ever affected Create Image, and earlier versions of the skill wrongly treated it as affecting clips.
- **References and pose.** A reference in either slot can carry its pose and props; a pose stated in the prompt overrides it.
- **Numbers.** The blanket "digits only in labels" rule is replaced: ages, lengths and counts can be digits (tested, no numerals appeared), and only signs, screens and other text-bearing objects are described as abstract shapes and light.
- **Chaining inside VE.** Clips chain from VE's Save Last Frame, with no trimming or retiming outside VE. Plan the framing so a clip ends where the next begins; the skill flags detail risk and you decide.

### Removed

- The claim that face references turn clips realistic, which was never tested. The style anchor rule is unchanged.

## VideoExpress Scripting 2.4.0 (2026-10-08)

Exclusions only in [NEGATIVES]; never ask for silence; a detail holds only at the size VE last drew it; lip-sync in other languages; new style Anime: Shōnen Cyberpunk (44 styles); reference images made in VE; a tighter browser workflow.

## VideoExpress Scripting 2.3.0 (2026-10-05)

One [PRODUCTION SOUND] block per segment; detailed character reference sheets built in stages; props that hold their shape.

## VideoExpress Scripting 2.2.1 (2026-10-05)

Every prompt starts with its pack reference (`[Clip 12]`, `[Image 12A]`); install from the plugin marketplace in Claude Desktop and ChatGPT.

## VideoExpress Scripting 2.2.0 (2026-10-03)

32 new tested Creative mode styles (43 in all) with demo clips; the project wiki and style catalogue; SKILL.md restructured as a short router with on-demand references.

## VideoExpress Scripting 2.1.0 (2026-10-01)

Lip-synced dialogue inside the multishot prompt; how the engine reads a prompt.

## VideoExpress Scripting 2.0.0 (2026-09-29)

VE 3.5 production learnings and guided project intake.
