# Pre-Generation Destination Gate

**When to load:** Load when resolving the Obsidian vault path, indexing existing notes, or configuring `/scribe-setfolder`.

## Instructions

Resolve the approved vault destination in this strict order without asking `"which type of notes?"`:

1. Explicit vault path in the user prompt.
2. `SCRIPTORIUM_VAULT_PATH` environment variable.
3. `~/.scriptorium-config.json` (only when local home storage is readable).
4. Current session folder if inside an Obsidian vault.
5. Chat or downloadable Markdown fallback when vault access is unavailable or declined.

Before any write, confirm the target path stays inside the approved vault root. Reject `..` traversal and escaping symlinks.

Index existing notes natively using search or file tools so you link existing notes instead of duplicating them. Create new topic folders only after the draft passes review.

If vault writes fail or are declined, do not prompt repeatedly. Deliver complete copyable Markdown blocks or downloadable `.md` files with any verified raster images. Report the delivery mode honestly.

## Examples

### Vault Configuration File (`~/.scriptorium-config.json`)

```json
{
  "vault_path": "/home/user/Obsidian/Vault",
  "notes_folder": "Learning",
  "notes_path": "/home/user/Obsidian/Vault/Learning"
}
```
