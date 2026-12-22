# Want to read for MangaVibe

A [MangaVibe](https://github.com/ivokolarov0/manga-vibe) plugin: a list of series you **don't have yet**.

![The Want to read page](want_to_read/shots/list.webp)

- **Add one** from its page by searching AniList and MangaBaka (words or a link), or with the **Want to read**
  button on a recommendation, when the
  [Recommendations](https://github.com/ivokolarov0/manga-vibe-ext-recommendations) plugin is on.
- Each entry keeps its title, cover, author, status and how much is out, so the list works without asking the
  sites again.
- **When a series turns up in your library** it leaves the list by itself and becomes *Plan to read*, unless it
  already has a status or you started it.
- Sort it by date added or title, or export it as a CSV file. With Accounts on, each person has their own.

It's a page of its own, listed in **Settings → My reading**.

## Install

It was part of MangaVibe before. **If you had it on, MangaVibe installs it by itself when it updates**, with
your settings and data.

Otherwise, in MangaVibe: **Settings → Plugins → Get more → Want to read → Install**. Or by hand: copy the
`want_to_read/` folder from the newest release's source zip into the `plugins` folder of your data folder, then
**Settings → Plugins → Reload plugins**.

A MangaVibe that still has it built in doesn't need this one.

**Updating:** MangaVibe offers a new version in **Settings → Plugins** when one is released.

**To publish a version:** raise `version` in `want_to_read/__init__.py`, push it, then create a release tagged
`v<version>` (e.g. `gh release create v1.1.0 --generate-notes`).

## Tests

With a MangaVibe checkout next to this repo (`../manga-vibe`, or set `MANGAVIBE_DIR`):

    ..\manga-vibe\.venv\Scripts\python -m pytest        (Windows)
    ../manga-vibe/.venv/bin/python -m pytest              (Linux/macOS)

## Licence

MIT.
