---
name: scribe-setfolder
description: Set or inspect the default Obsidian vault and notes folder used by Scriptorium. Use for /scribe-setfolder or any request to view or change where Scriptorium saves notes.
---

# `/scribe-setfolder`

**When to load:** Load when the user invokes `/scribe-setfolder` or asks to view or change the default vault folder.

## Instructions

Locate the Obsidian vault root by verifying its `.obsidian/` directory. If `.obsidian/` is missing, ask the user which directory is the vault root before writing config.

Confirm the selected notes folder stays inside that vault root, and reject `..` traversal or escaping symlinks per [pre-gen-gate.md](../../docs/procedures/pre-gen-gate.md). Use native file tools to read or update `~/.scriptorium-config.json` with `vault_path`, `notes_folder`, and `notes_path`, preserving unrelated fields.

Output the current or saved paths and whether the target folder exists. Never edit unrelated files.

## Examples

```markdown
/scribe-setfolder ~/Obsidian/Vault/Learning
-> Verify `.obsidian/` in `~/Obsidian/Vault`, save `~/.scriptorium-config.json`, and print saved paths.
```
