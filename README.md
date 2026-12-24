# wesdev AI skills for PaulPonna.com software

Three [Agent Skills](https://agentskills.io) that teach your AI assistant to plan, script and prompt in **VideoExpress 3.5 and later** and **Artistly**, both by [PaulPonna.com](https://paulponna.com). They run in Claude, ChatGPT, Grok, Gemini and DeepSeek.

- **About the skills:** [wesdev.com.au/skills](https://wesdev.com.au/skills)
- **Documentation:** [docs.wesdev.com.au](https://docs.wesdev.com.au/): install guides with screenshots, the how-to and the style catalogue

| Skill | What it does | Docs |
|---|---|---|
| **VideoExpress Scripting** | Plans, scripts and produces multi-clip videos in VideoExpress from an idea, a script or a song: intake, a Core Bible, a clip-by-clip prompt pack, chaining, Consistent Character, lip-synced dialogue, and driving VideoExpress in the browser. | [How-To](https://docs.wesdev.com.au/videoexpress/guide/) |
| **VideoExpress Prompt** | A question-by-question wizard for **one** prompt: a start image, a clip, or an image and its clip, or a better version of a prompt you already have. | [Install and use](https://docs.wesdev.com.au/install/videoexpress-prompt/) |
| **Artistly Books** | Turns a story, manuscript, comic script or recipes into a book made in Artistly (picture books, chapter books, comics and manga, cookbooks), and builds the Amazon KDP files: paperback, hardcover and Kindle eBook. | [Install and use](https://docs.wesdev.com.au/install/artistly-books/) |

All three share one set of tested style sheets: **75 Creative mode styles plus 3 seasonal add-ons** ([style catalogue](https://docs.wesdev.com.au/videoexpress/styles/)).

## See it in action

[![Watch the example video on YouTube](https://img.youtube.com/vi/Ckht6Nc49Y8/hqdefault.jpg)](https://youtu.be/Ckht6Nc49Y8)

An example video planned, scripted and produced in VideoExpress with VideoExpress Scripting. Click the image to watch on YouTube.

## Install

This repo is a plugin marketplace. Add `ratava/wesdev-pp-software-skills` once and install any of the skills from it:

- **Claude Desktop:** Customize → Personal plugins → Add Marketplace. [Walkthrough](https://docs.wesdev.com.au/install/claude-desktop/)
- **ChatGPT:** Settings → Plugins → Add a Marketplace. [Walkthrough](https://docs.wesdev.com.au/install/chatgpt/)

On Claude, the marketplace also has **wesdev-pp-software-skills**: all three skills in one plugin. Install it *instead of* the separate plugins, not as well, or you get two copies of each skill.

Every skill has a Claude build and a platform-neutral ChatGPT build; Grok, Gemini and DeepSeek use the ChatGPT build.

| Platform | How to install | Guide |
|---|---|---|
| Claude (desktop, web, mobile) | The plugin marketplace, or upload the `<skill>-claude.zip` from the [latest release](https://github.com/ratava/wesdev-pp-software-skills/releases/latest) | [Claude Desktop](https://docs.wesdev.com.au/install/claude-desktop/) |
| ChatGPT | The plugin marketplace, or the `<skill>-chatgpt.zip` | [ChatGPT](https://docs.wesdev.com.au/install/chatgpt/) |
| Grok | Ask Grok to install the skill from its ChatGPT-build folder link, e.g. `chatgpt/skills/videoexpress-scripting` (free trial and paid plans only) | [Grok](https://docs.wesdev.com.au/install/grok/) |
| Gemini (web, Mac, CLI) | Unzip the `<skill>-chatgpt.zip` and upload the folder under Customize → Skills at gemini.google.com, or `gemini skills install` with `--path` set to the skill's ChatGPT-build folder | [Gemini](https://docs.wesdev.com.au/install/gemini/) |
| DeepSeek (Harness, Deep Code) | Plugins → add `github:ratava/wesdev-pp-software-skills` (installs all three skills), or unzip a `<skill>-chatgpt.zip` into `~/.agents/skills/` | [DeepSeek](https://docs.wesdev.com.au/install/deepseek/) |

Release zips: `videoexpress-scripting-`, `videoexpress-prompt-` and `artistly-books-` (`artistly-picture-book-` up to v3.1.0) + `claude.zip` / `chatgpt.zip`. What each assistant needs (plans, browser control): [Requirements](https://docs.wesdev.com.au/videoexpress/requirements/).

## Styles

**75 Creative mode styles**, one sheet each, every one tested in VideoExpress with a demo clip, plus **3 seasonal add-ons** that work with any style ([catalogue](https://docs.wesdev.com.au/videoexpress/styles/)):

- **10 Create Mode presets:** 3D animation, claymation, 8-bit pixel, stop-motion, comic book, watercolor, wool, paper cut, hand-drawn Japanese animation, low-poly.
- **65 custom styles**, written entirely in the prompt:
  - cinematic photoreal;
  - painted and drawn media: pencil sketch, pencil-and-watercolour picture book, charcoal and chalk, ink and wash, gouache, oil, acrylic, pure watercolour, impressionist, crayon drawing, marker doodle, fantasy painting;
  - print and craft media: linocut, risograph, engraving, chalkboard, blueprint, embroidery, tissue-paper collage, mosaic, stained glass, origami, travel poster, folk art;
  - five airbrush looks: greyscale, colour, retro, accent and pastel;
  - four surrealist oil-painting styles inspired by Stef Kappel's Artistly work: animal artisans, impossible craft, monumental surrealism, metamorphosis portrait;
  - cartoon and animation: 1930s rubber-hose, modern 2D cartoon, colour comic, flat vector explainer, stickman, chibi, graffiti spray-paint toon, and seven anime looks (modern digital TV, shōjo, 1990s cel, shōnen action, mid-1990s cyberpunk cel, mecha, shōnen cyberpunk);
  - Japanese painting: nihonga, suibokuga;
  - five two-media hybrids (e.g. clay puppet on a painted set, pixel sprite on painted scenery);
  - game and model looks: game cinematic, voxel, tilt-shift miniature, miniature pan, steampunk, vintage horror;
  - four for Christmas: Christmas diorama, snow globe, gingerbread, holiday stop-motion.
- **3 add-ons:** Festive Winter, Festive Summer and Thanksgiving.

Each sheet gives the medium phrase, the video style anchor, the stability line, guards and known failures; the index explains the style anchor that keeps custom styles from drifting toward realism. Watch them: [existing presets reel](https://youtu.be/FGaEioxNt3Y) · [v2.2 new styles reel](https://youtu.be/HKx2000WEyc) · [Stef Kappel surrealist collection](https://www.youtube.com/playlist?list=PLAvcOLtfZSfo) · [full playlist](https://www.youtube.com/playlist?list=PLGPXytdy02o0)

## VideoExpress Scripting

Turns a song, story or narration into a clip-by-clip prompt pack: start-image prompts, VE multishot video prompts, timing, and a generation QC checklist. It covers:

- **Guided project intake**: a question system that starts from a concept or a script. It covers delivery (use, platform, aspect ratio, length, audience), look (art style, palette, camera, on-screen text), characters (Consistent Character, references, likeness rights), sound and dialogue (production sound, music, Lipsync, narration, voices), script development, and logistics (budget, takes, who operates VE, chaining, editing). It also has a feasibility check against what VE does well and badly, optional image, video, sound and lip-sync tests, and a signed-off Core Bible.
- **The VE 3.5 multishot prompt format**: `[REFERENCE USE]`, `[IDENTITY / CONTINUITY]`, `[SCENE]`, `[ACTION]`, `[CAMERA]`, `[LIGHT AND IMAGE]`, `[PRODUCTION SOUND]`, `[NEGATIVES]`, with a blank template, a worked example, and a hard-cut multi-shot variant (several shots in one generation).
- **Continuity across chained clips**: character, outfit and location blocks; Consistent Character reference slots and their side effects; matching prompts to the frame; chaining from the cut frame; explicit camera direction; ending on the framing the next clip needs.
- **Action and staging**: describing actions against the frame's real geometry, cause-and-effect beat order, fixed left/right layouts for two-character fights, near-misses, and when to split a beat into its own clip.
- **Characters and props**: why humanoid designs beat multi-limbed ones, describing weapon-limbs joint by joint, and stopping mechanical arms turning into hands.
- **Sound**: transient-only production sound that avoids background hiss, heavy weapon sound vocabulary, and what's known (and not) about unwanted music.
- **How the engine reads a prompt**: quotation marks mean speech, two speakers per clip, positive anchors over prohibitions, camera moves with a destination, why auto-enhance stays off, and where the skill's long tagged format deliberately departs from one-clip house style.
- **Dialogue**: two methods — quoted lines inside the multishot prompt (lip-synced, works with Consistent Character, preferred when the clip also has action; the clip length is set by hand) or the Lipsync HD dialog with one or two actors (automatic timing, talking heads) — plus voices for mouthless characters, and the failure fixes for chewing at the start of dialogue clips, dropped lines from faceless speakers, accent bleed and VE's dialogue-length check.
- **Point-of-view and special shots**: helmet POV framing, tints, HUD overlays, and what didn't work (see-through-wall thermal effects).
- **Driving VideoExpress in the browser**: with Claude in Chrome, Claude can run an approved pack through app.videoexpress.ai. That covers separate Creation and Review tabs, the right dialog settings, Consistent Character slots, image candidate passes, five-take batches with position tracking, a question-driven render cycle that respects Claude's per-reply action budget, the library refresh workaround, user review checkpoints, saving last frames, building and saving the timeline, recovery after reloads, and prompt hardening.
- **Failure-mode fixes**: camera direction flipping, accessory and outfit drift, environments changing, time-lapse bleeding onto the subject, frozen or erratic motion, crowd scale and cloning, scenes darkening, text in footage, stylised clips turning realistic, props changing shape, actions happening in place or late, and background hiss. It also sets out a method for isolating stubborn failures with single-variable test takes and a control.

## VideoExpress Prompt

A step-by-step wizard for **one** prompt: a start image, a clip, or an image and its clip, or an improved version of a prompt you already have. It walks through look and style (with links to the style catalogue), what happens, dialogue, sound, camera, light and image, using the same prompt rules, multishot format, styles, Consistent Character advice and lip-sync methods as VideoExpress Scripting. For a multi-clip video, use VideoExpress Scripting instead.

## Artistly Books

Turns a story, manuscript, comic script or recipes, supplied or written with you, into a book with pictures made in [Artistly](https://artistly.ai): picture books for ages 0 to 8, middle-grade and YA chapter books, comics and manga, and cookbooks. It builds the Amazon KDP files: the paperback interior and wrap cover, the hardcover cover and the Kindle EPUB (fixed layout for picture books and comics, reflowable real text for chapter books). Intake starts from the book type and age band; the layout is settled from a template or a book you like before any picture is made. It plans the pages with room for the text, writes the character bible and a paste-ready Artistly prompt for every page in any of the 75 style sheets (or a style matched from your own artwork), keeps characters consistent with Artistly's Consistent Characters, and makes a client review copy with a status per page. The book builder is a page that runs in any web browser with nothing to install.

## What's new

See [CHANGELOG.md](CHANGELOG.md). The first time a skill is used in a conversation, it also offers a short summary of what's new in the installed version.

## Repo layout

```
claude/                              VideoExpress Scripting, Claude plugin root
├── README.md                        Claude install and usage
├── .claude-plugin/plugin.json       plugin manifest
└── skills/
    └── videoexpress-scripting/      the skill folder (upload or copy this)
        ├── SKILL.md
        └── references/

chatgpt/                             VideoExpress Scripting, Codex plugin root
├── README.md                        ChatGPT install and usage
├── plugin.json                      plugin manifest
├── .codex-plugin/plugin.json        compatibility manifest
└── skills/
    └── videoexpress-scripting/      the skill folder (upload or copy this)
        ├── SKILL.md
        ├── agents/openai.yaml       Codex app metadata
        └── references/

claude-prompt/, chatgpt-prompt/      VideoExpress Prompt plugin roots, same layout
claude-artistly/, chatgpt-artistly/  Artistly Books plugin roots, same layout plus scripts/ (the book builder)

CHANGELOG.md                         release notes for all three skills
package.json, cordis.patch.yml       make the repo root a DeepSeek Harness (dsh) plugin bundle
lib/index.js                         the dsh skill provider (serves the three ChatGPT-build skills)
.claude-plugin/marketplace.json      makes this repo a Claude plugin marketplace (Claude Desktop)
.agents/plugins/marketplace.json     makes this repo a Codex plugin marketplace
.codex/config.toml                   enables the plugins when the repo is opened as a project
```

The two builds of each skill share the same method, rules, prompt template, style sheets and failure fixes. They differ only in wording (which assistant is being addressed), the platform notes in the browser workflow, and platform metadata (`agents/openai.yaml` in the ChatGPT build).

In VideoExpress Scripting, `SKILL.md` is a short router: the two driving facts, the workflow, the rules that apply to every prompt, and a table of which reference to read for each step. The references are read on demand: `project-intake.md` (design-phase question system), `bible.md` (character, outfit and location blocks, references, start images), `multishot-template.md` (prompt structure and worked example), `camera-and-motion.md` (timing, chaining, camera and motion), `light-sound-dialogue.md` (light, sound, dialogue and lipsync, POV shots), `prompt-rules.md` (how the engine reads a prompt, and the failure → cause → rule table), `browser-workflow.md` (driving VideoExpress in the browser), `changelog.md` (what's new in this version) and `styles/` (an index with demo links plus one sheet per style; add a style by copying `_TEMPLATE.md` and adding an index row). VideoExpress Prompt carries copies of the prompt references and styles; Artistly Books carries the bible, prompt rules and styles, plus its own Artistly, KDP and page-plan references and one reference per book type (picture books, chapter books, comics, cookbooks).

## Support

Questions, tips and help: join the **[VideoExpress Scripting community chat](https://m.me/ch/p3Ct4_m0slYtKCdB/)** on Facebook Messenger. What to include when asking for help: [Support](https://docs.wesdev.com.au/support/).

## Notes

These are independent community skills. They are not affiliated with, endorsed by or supported by VideoExpress, Artistly, PaulPonna.com or Amazon. VideoExpress, Artistly, Kindle and other product names are trademarks of their respective owners. The guidance reflects hands-on production experience with VideoExpress 3.5 and Artistly and may need updating as the tools change.

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) © 2026 Brent Wesley.

**What you make with the skills can be used commercially**: scripts, prompts, images, videos, books and KDP files, with no permission, payment or credit needed. The non-commercial limit is on the skills themselves. You may share and adapt them for non-commercial purposes with attribution; selling them or a fork of them, or including them in a paid product or service, needs Brent Wesley's written approval. See `LICENSE` and [the licence explained](https://docs.wesdev.com.au/licence/).
