# VideoExpress Scripting — ChatGPT and Codex build

The ChatGPT/Codex build of the [VideoExpress Scripting](../README.md) skill, packaged as a **Codex plugin**. This folder is the plugin root: `plugin.json` is the manifest and `skills/videoexpress-scripting/` is the skill. The repo's `.agents/plugins/marketplace.json` lists it, so the repo doubles as a plugin marketplace you can add to Codex or the ChatGPT desktop app. Same method as the Claude build, with platform-neutral wording, a front-loaded trigger description (Codex shortens long descriptions in its skill list) and platform notes in the browser workflow for agent modes that can run long sessions.

## Installing

**As a plugin from the marketplace (recommended).** In ChatGPT, open Settings → Plugins → Add → Add a Marketplace, enter `ratava/wesdev-pp-software-skills`, then install VideoExpress Scripting from the Personal tab ([walkthrough with screenshots](https://github.com/ratava/wesdev-pp-software-skills/wiki/Install-ChatGPT)). From the Codex CLI:

```
codex plugin marketplace add ratava/wesdev-pp-software-skills
```

In Codex CLI, open the plugin directory, pick the **VideoExpress Scripting** marketplace and install the plugin. In the ChatGPT desktop app (Work mode), open the Plugins Directory and choose the same marketplace source. Pin a release with `codex plugin marketplace add ratava/wesdev-pp-software-skills --ref v2.5.0`, and pull updates later with `codex plugin marketplace upgrade videoexpress-scripting`. Codex caches the installed copy under `~/.codex/plugins/cache/videoexpress-scripting/videoexpress-scripting/`, so it keeps working when the repo isn't open.

If you clone this repo and open it as a trusted project, the repo-scoped marketplace is discovered automatically and `.codex/config.toml` enables the plugin for that project.

**As a plain skill.** Copy `skills/videoexpress-scripting/` into `~/.agents/skills/` for personal use, or into your repository's `.agents/skills/` to share it with a team. Codex picks it up automatically; restart if it doesn't appear. Invoke it explicitly with `$videoexpress-scripting` or let Codex match it from the description.

**ChatGPT without plugins or skills.** Download `videoexpress-scripting-chatgpt.zip` from the [releases page](../../../releases) (or zip the `skills/videoexpress-scripting` folder yourself) and upload it through ChatGPT's skills settings, or paste `SKILL.md` into a Project's instructions as a fallback. Native skills are rolling out by plan; Enterprise and Edu workspaces have them off by default until an admin enables them.

**Grok (xAI).** This build is also the one for Grok. Grok skills are available on the free trial and paid plans only. Ask Grok to install it from GitHub, giving it this folder, not the repo root (the root also holds the Claude build with the same name):

```
Install this skill into my skill library from GitHub. The link is one skill folder (SKILL.md plus its references folder); install only this folder:
https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt/skills/videoexpress-scripting
```

Answer yes when Grok asks whether to check for updates regularly. Step-by-step: [Install in Grok](https://github.com/ratava/wesdev-pp-software-skills/wiki/Install-Grok).

For the local Grok Build CLI instead, use the open-source [skills CLI](https://github.com/vercel-labs/skills) (needs Node.js); skills installed this way are seen only by Grok Build on that computer:

```
npx skills add https://github.com/ratava/wesdev-pp-software-skills/tree/main/chatgpt/skills/videoexpress-scripting -a grok -g
```

**Browser operation:** the browser workflow assumes an assistant that can control a browser (ChatGPT agent mode, the Codex app or Codex Chrome extension, or Grok with browser control). The skill works for planning and prompt writing without it.

**Gemini (Google).** This build is also the one for Gemini. In the Gemini app (gemini.google.com or the Mac app), download `videoexpress-scripting-chatgpt.zip` from the [releases page](../../../releases) and **unzip it**: Gemini needs `SKILL.md` at the top of what you upload, so upload the `videoexpress-scripting` folder itself under Customize → Skills → Create → Upload, not the zip. Gemini skills need an 18+ account with Keep Activity on, and the app doesn't update them from GitHub, so re-upload after a new release. In Gemini CLI:

```
gemini skills install https://github.com/ratava/wesdev-pp-software-skills.git --path chatgpt/skills/videoexpress-scripting
```

Step-by-step: [Install in Gemini](https://github.com/ratava/wesdev-pp-software-skills/wiki/Install-Gemini).

**DeepSeek.** This build is also the one for DeepSeek's agent tools: [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) (`dsh`, its desktop app and Web UI) and the Deep Code terminal assistant. The DeepSeek Chat website and app don't take skills. Two ways in:

- **As a dsh plugin.** The repo root is a dsh bundle (`package.json` with `dsh.bundle`, `cordis.patch.yml` and the skill provider in `lib/index.js`) that serves both VideoExpress Scripting and VideoExpress Prompt from this build. In the desktop app or Web UI, open **Plugins**, add a plugin, enter `github:ratava/wesdev-pp-software-skills` as the package, and choose **Enable now** when it has installed. From a terminal, install into the profile you use (`desktop` for the desktop app, `web` for the Web UI) while that app is closed:

  ```
  dsh plugin --profile desktop add github:ratava/wesdev-pp-software-skills
  ```

  The desktop app adds the `dsh` command through **Manage dsh Command… → Install**, and refuses terminal changes to its profile until it has been opened once. Add `#<tag or commit>` to the package to pin a release (any release from the first one that includes the bundle), and install again with a newer tag to update. The bundle declares the dsh versions it supports (`engines.dsh`); dsh is a developer preview, and it refuses a bundle whose range doesn't include the running version until the range is updated here.
- **As a plain skill folder.** Download `videoexpress-scripting-chatgpt.zip` from the [releases page](../../../releases), unzip it and copy the `videoexpress-scripting` folder into `~/.agents/skills/` (on Windows, `%USERPROFILE%\.agents\skills\`). dsh and Deep Code both read that folder; dsh picks the skill up without a restart. dsh also reads `~/.dsh/skills/` and, per project, `.dsh/skills/` or `.agents/skills/`. Updates are manual: replace the folder after each release. A copy here wins over the plugin's copy if both are installed.

Browser operation in dsh needs one of its experimental browser providers (for example Chrome DevTools MCP in `attach` mode, which keeps your open tabs and sign-ins); the browser workflow hasn't been tested there yet. Planning and prompt writing need no browser. Step-by-step: [Install in DeepSeek](https://github.com/ratava/wesdev-pp-software-skills/wiki/Install-DeepSeek).

## Contents

```
chatgpt/                             plugin root
├── plugin.json                      portable plugin manifest (Agent Plugins schema)
├── .codex-plugin/plugin.json        compatibility manifest for older Codex clients
└── skills/
    └── videoexpress-scripting/      the skill
        ├── SKILL.md                 core method and rules
        ├── agents/
        │   └── openai.yaml          display name, description, default prompt
        └── references/
            ├── project-intake.md            design-phase question system
            ├── multishot-template.md        prompt structure, templates, example
            ├── bible.md                     character, outfit and location blocks, references, start images
            ├── camera-and-motion.md         timing, chaining, camera and motion rules
            ├── light-sound-dialogue.md      light, production sound, dialogue and lipsync, POV shots
            ├── prompt-rules.md              how the engine reads a prompt; failure → cause → rule table
            ├── styles/                      one sheet per Create Mode or custom style, with an index
            └── browser-workflow.md          driving VideoExpress in the browser
```

## Using it

Ask ChatGPT or Codex things like:

- "I've got an idea for a VideoExpress video. Help me plan it."
- "Here's my script. Turn it into a VideoExpress production."
- "Script a ten-clip VideoExpress short film in claymation style."
- "Write a multishot prompt for this start frame: the camera should orbit her while she walks through the market."
- "My chained clips keep reversing camera direction. How do I fix it?"
- "Write a two-character standoff with dialogue, then a fight, for VideoExpress."
- "Open VideoExpress and generate clips 1 to 5 from my approved script, five takes each, stopping for me to pick each take."

## Notes

See the [master README](../README.md) for what the skill covers, affiliation notes and the licence.
