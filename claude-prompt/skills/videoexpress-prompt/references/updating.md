# Checking for a newer version

Every wesDev skill checks GitHub for a newer release at the start of each conversation, so that a user whose copy didn't update itself (a zip upload, a marketplace with automatic sync off, Grok between its weekly checks) still hears about it. SKILL.md says when (Version check); this file says how, and what to tell the user.

## The check

1. **Development builds skip it.** If this skill's `metadata.version` ends in `-dev`, don't check.
2. **Fetch the published copy of this skill's SKILL.md.** Its address is in SKILL.md (Version check): a raw.githubusercontent.com link to the same skill and build on the public repo's `main` branch. Use whatever web fetch or browsing tool you have. This is a plain read of a public file: send nothing about the user or the project with it, and fetch nothing else.
3. **Read its version** from the frontmatter's `metadata:` block (`version: "X.Y.Z"`), and compare it with this file's `metadata.version`, number by number (major, then minor, then patch).
4. **Newer on GitHub:** tell the user (below). **Same or older, or the check fails** (no web tool, offline, blocked, not found, a version you can't read): say nothing about it and carry on. Try once; never hold the user up over it.
5. Once per conversation. Don't check again later in it, and don't save a memory note about it: the next conversation checks again.

## Telling the user

Say it once, short, before the what's-new question: "A newer version of [skill name] is available: [new version] (you're using [this version])." Then give the update steps for their platform from the list below, worked out from the app you are running in; if you can't tell, ask which app they use. Say that after updating they should start a new conversation, because a running conversation keeps the version it started with.

It never blocks the work: ask whether they want to update now or carry on with this version (question widget where there is one, numbered options where there is none), and if they carry on, don't mention it again in this conversation.

## Update steps by platform

The skills are meant to be installed from a GitHub marketplace (`ratava/wesdev-pp-software-skills`), which updates them. Release zips are a last resort, only for an app that can't install from GitHub.

- **Claude Desktop (Chat, Cowork or the Code tab):** updates arrive by themselves while **Sync automatically** is on for the marketplace. If it hasn't arrived: on the **Plugins** page, sync the **wesdev-pp-software-skills** marketplace (or **videoexpress-scripting-skill**, if it was added before December 2026), then update the plugin. If the user would rather it happened by itself, suggest turning **Sync automatically** on for that marketplace.
- **Claude Code:** two commands, which you can run for the user if they agree: `claude plugin marketplace update <marketplace>`, then `claude plugin update <plugin>@<marketplace>`. `claude plugin marketplace list` and `claude plugin list` show the names they installed under. Then restart Claude Code or start a new session.
- **ChatGPT:** in **Settings → Plugins**, update the **ratava/wesdev-pp-software-skills** marketplace; the plugin updates from it.
- **Grok:** Grok checks for skill updates by itself about once a week. To update now, reinstall the skill into the skill library from its folder link, which you can do for the user if they agree. The folder link is the SKILL.md address with `https://raw.githubusercontent.com/ratava/wesdev-pp-software-skills/main/` replaced by `https://github.com/ratava/wesdev-pp-software-skills/tree/main/` and `/SKILL.md` taken off the end.
- **DeepSeek Harness:** it doesn't update third-party plugins by itself. On the **Plugins** page, open the plugin, click **Uninstall**, then install `github:ratava/wesdev-pp-software-skills` again and enable it.
- **Gemini CLI:** `gemini skills uninstall <skill>`, then install it again from GitHub with the same `gemini skills install ... --path ...` command as before.
- **Installed from a zip** (the Gemini app, or a skill uploaded by hand anywhere else): a zip copy never updates. If the app has a GitHub marketplace, suggest moving to it now so this doesn't happen again: remove the uploaded skill and install from the marketplace. Otherwise download the new zip from https://github.com/ratava/wesdev-pp-software-skills/releases/latest (the **chatgpt** zip for every assistant except Claude), unzip it and replace the skill with the folder inside (in the Gemini app: **Customize → Skills**, the skill, **More → Replace skill**).
- **Copied into a skills folder from GitHub** (for example `~/.agents/skills/`): run the same install again.
- **Not sure how it was installed, or to move to a marketplace install:** the user can paste this into their assistant, which then installs from the right marketplace for their app:

  ```
  set up https://install.wesdev.com.au/pp-skills/setup.md
  ```

  The install guides with screenshots are at https://docs.wesdev.com.au/install/claude-desktop/, which link to every app.
