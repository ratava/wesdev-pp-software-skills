# What's new

Read on the skill's first use in a conversation, when the user says yes to a summary of what's new (SKILL.md, First use in a conversation). The current release notes are every section from the top of this file down to and including the latest x.y release (now 2.9.0): show them as a bulleted list: a short heading per version, newest first, then one short bullet per Headline and New item (a version's Fixed items can share one bullet), in plain words, Headline items first. Never fold the notes into a sentence or a parenthesis, and offer every Headline item that has a question. Don't paste this file. Older versions are on the [releases page](https://github.com/ratava/wesdev-pp-software-skills/releases).

## 2.9.1

### New
- **Checks for updates.** At the start of each conversation the skill checks GitHub for a newer version. If there is one, it tells you and gives the update steps for your app: useful when automatic updates are off, the skill was installed from a zip, or Grok hasn't done its weekly check yet.
- **One line to install or update.** Paste `set up https://install.wesdev.com.au/pp-skills/setup.md` into your assistant and it installs the skills from the marketplace for your app (or walks you through it), so updates keep arriving.

## 2.9.0

### New

- **Props and places hold their shape.** The bible now has a prop block for every major prop (a vehicle, a machine, a building, a story object), written as how its parts fit together, its size against the characters, its colours and counts, and the view it's usually seen from, not as a list of parts. Recurring places get their fixed landmarks and where each sits. Each major prop and set gets a plain world reference image, checked and accepted with the character references.
- **A continuity check on every start image.** Before you pick a start image, each candidate is compared at full size with the world references and every accepted start image showing the same characters, props or places, and the skill says what changed.
- **One question about your PaulPonna products.** In place of the old Artistly and CloneVoice question, the skill asks once which PaulPonna.com products you own (VideoExpress, Artistly, CloneVoice and the rest), checks how the ones you have are linked by their API keys if you agree, and remembers the answer. VideoExpress Prompt and Artistly Books share the note, so you're asked only once across the three skills.
