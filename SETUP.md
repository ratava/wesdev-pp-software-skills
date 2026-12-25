# Set up the wesDev skills for PaulPonna.com software

This page is for an AI assistant. A user has asked you to set up these skills, usually by pasting "set up https://install.wesdev.com.au/pp-skills/setup.md". Read the whole page, then follow it. The same request also updates or repairs an install: follow the steps for the user's app, and where the skills are already installed from the marketplace, update them instead of installing again.

## What you are installing

Three skills by Brent Wesley (wesDev), free under CC BY-NC 4.0, from https://github.com/ratava/wesdev-pp-software-skills:

| Skill | What it does |
|---|---|
| VideoExpress Scripting | Plans, scripts and produces multi-clip videos in VideoExpress 3.5+ (PaulPonna.com). |
| VideoExpress Prompt | A step-by-step wizard for one VideoExpress image or clip prompt. |
| Artistly Books | Turns a story, manuscript, comic script or recipes into a KDP book with pictures made in Artistly (PaulPonna.com). |

The skills write prompts and plans. VideoExpress and Artistly are separate purchases from PaulPonna.com, and the user needs them to make the videos and pictures.

## Rules

1. **Install from the GitHub marketplace wherever the platform has one.** Marketplace installs update themselves when a new version is released. In order of preference:
   1. the platform's plugin marketplace, added from `ratava/wesdev-pp-software-skills` (Claude, ChatGPT, DeepSeek Harness);
   2. an install straight from the GitHub repo (Grok, Gemini CLI, a skills CLI);
   3. **last resort only:** the release zips, when the platform can't install from GitHub at all (today that is only the Gemini app). Never offer a zip where 1 or 2 works, and when you do use one, tell the user it won't update itself.
2. **Ask before you act.** Tell the user which platform you think you are in, which skills you will install and what it needs (a paid plan, an app restart), and go ahead only when they agree. Ask which skills they want; all three is the usual answer.
3. **Use the right build.** The repo holds two builds of each skill with the same names: a Claude build (`claude/`, `claude-prompt/`, `claude-artistly/`) and a build for every other assistant (`chatgpt/`, `chatgpt-prompt/`, `chatgpt-artistly/`). Claude installs from the Claude marketplace; everyone else uses the `chatgpt` folders. Never install the repo root as one skill.
4. **One copy of each skill.** In Claude, the plugin **wesdev-pp-software-skills** carries all three skills. Install it instead of the separate plugins, not as well. If the user already has a separate plugin, have them uninstall it first.
5. **Work out the platform from what you can see** (your own name, the app you run in, the tools you have). If you can't tell, ask the user which app they are using.
6. Where you can't install it yourself, give the user the steps for their app, one at a time, with the exact text to paste. Don't make up menu names that aren't below.
7. When it's done, tell the user to start a new chat or session and try: "I've got an idea for a VideoExpress video. Help me plan it." For a book: "I'd like to make a picture book with Artistly. Here's my story."

Full install guides with screenshots: https://docs.wesdev.com.au/install/claude-desktop/ (start there and follow the links for other apps).

## Claude Code (terminal or IDE, where you can run commands)

Plugins need a paid Claude plan (Pro, Max, Team or Enterprise).

Check first: `claude plugin marketplace list`. If a marketplace with the source `ratava/wesdev-pp-software-skills` (or the older `ratava/videoexpress-scripting-skill`) is already there, use its name below instead of adding it again.

```
claude plugin marketplace add ratava/wesdev-pp-software-skills
claude plugin install wesdev-pp-software-skills@wesdev-pp-software-skills
```

For one skill only, install `videoexpress-scripting`, `videoexpress-prompt` or `artistly-books` (each `@wesdev-pp-software-skills`) instead of the combined plugin. The skills load in new sessions: tell the user to restart Claude Code or start a new session. To update later: `claude plugin marketplace update wesdev-pp-software-skills`, then `claude plugin update wesdev-pp-software-skills@wesdev-pp-software-skills`.

## Claude Desktop (Chat, Cowork or the Code tab)

Plugins need a paid Claude plan (Pro, Max, Team or Enterprise). You can't install plugins from the chat; give the user these steps:

1. Click **Plugins** in the left sidebar under Customize. (In the Code tab: click **+** next to the prompt box, then **Plugins**.)
2. Choose **+ Add**, then **Add Marketplace**.
3. Enter this source and click **Sync**. Leave **Sync automatically** on: that is what keeps the skills up to date.

   ```
   ratava/wesdev-pp-software-skills
   ```

4. Open the **Discover** tab, find **wesdev-pp-software-skills** (all three skills) and click **+** to install it. For one skill only, install VideoExpress Scripting, VideoExpress Prompt or Artistly Books instead.
5. Start a new chat.

If the marketplace is already in their list (under that name, or **videoexpress-scripting-skill** if they added it before December 2026), skip steps 2 and 3.

## ChatGPT (web or desktop app)

Give the user these steps:

1. Click the user icon (bottom left), then **Settings → Plugins** (under Integrations).
2. Click **Add** (top right), then **Add a Marketplace**.
3. Enter this source and click **Add Marketplace**:

   ```
   ratava/wesdev-pp-software-skills
   ```

4. Open the **Personal** tab under Plugins and click **+** next to each skill they want: **VideoExpress Scripting**, **VideoExpress Prompt**, **Artistly Books**. (ChatGPT has no all-in-one plugin.)
5. Start a new chat.

If the marketplace is already added, have them update it and go to step 4.

## Grok (app or grok.com)

Grok skills need the free trial or a paid plan. Install these skill folders into the user's skill library yourself (each link is one skill folder; install only these folders, not the repo):

```
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt/skills/videoexpress-scripting
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt-prompt/skills/videoexpress-prompt
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt-artistly/skills/artistly-books
```

Then ask the user whether to check for updates regularly, and recommend yes: that keeps the skills current.

## DeepSeek Harness (desktop app, Web UI or dsh)

One plugin serves all three skills. Give the user these steps:

1. Click **Plugins** in the sidebar, then the arrow next to **Add plugin**, then **Install a third-party plugin**.
2. Enter `github:ratava/wesdev-pp-software-skills`, leave **Registry** as it is, and click **Install**.
3. Click **Enable now**, and check the plugin's toggle is on and its component shows **Running**.
4. Start a new session.

DeepSeek Harness doesn't update third-party plugins by itself: to update, uninstall the plugin and install it again. The DeepSeek Chat website and app don't take skills.

## Gemini

Gemini has no marketplace. Gemini skills need the user to be 18 or over, signed in, with Keep Activity on.

**Gemini CLI** (if you can run commands): install from GitHub.

```
gemini skills install https://github.com/ratava/wesdev-pp-software-skills.git --path chatgpt/skills/videoexpress-scripting
gemini skills install https://github.com/ratava/wesdev-pp-software-skills.git --path chatgpt-prompt/skills/videoexpress-prompt
gemini skills install https://github.com/ratava/wesdev-pp-software-skills.git --path chatgpt-artistly/skills/artistly-books
```

To update, `gemini skills uninstall <skill>` and install again.

**Gemini app (gemini.google.com or the Mac app): last resort.** The app can't install from GitHub, so this is the one place the release zips are used. Tell the user these copies don't update themselves, then give them these steps.

1. Download the zips they want from https://github.com/ratava/wesdev-pp-software-skills/releases/latest: `videoexpress-scripting-chatgpt.zip`, `videoexpress-prompt-chatgpt.zip`, `artistly-books-chatgpt.zip` (the **chatgpt** zips, not the claude ones).
2. Unzip each one. The folder inside (holding `SKILL.md`) is what gets uploaded, not the zip.
3. In Gemini, open **Customize → Skills**, click **Create → Upload**, choose the folder and click **Create**. Repeat for each skill.

To update after a release: download and unzip the new zip, then on the Skills page click the skill, **More → Replace skill**, and upload the new folder.

## Any other assistant that reads skill folders

If your assistant has a plugin marketplace that takes a GitHub source, use it with `ratava/wesdev-pp-software-skills`. Otherwise, if you can run commands and it reads skills from a folder (for example `~/.agents/skills/`), install the three `chatgpt` build folders straight from GitHub (each is a `SKILL.md` with its `references` folder, plus `scripts` for Artistly Books):

```
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt/skills/videoexpress-scripting
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt-prompt/skills/videoexpress-prompt
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt-artistly/skills/artistly-books
```

Use a git sparse checkout of those folders, or the user's skills CLI if they have one, so the install can be refreshed from GitHub later; don't use the release zips here. Tell the user how to update (run the same install again after a new release).

## If something goes wrong

- Marketplace sync fails: the source must be exactly `ratava/wesdev-pp-software-skills`, with no `https://` or trailing slash.
- The skill doesn't appear: start a new chat or session; check the plugin is enabled.
- Help: https://docs.wesdev.com.au/support/
