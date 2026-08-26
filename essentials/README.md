# Essentials

27 snippets worth having in almost any vault. This is the curated cut of the
[full 107](../css) - the ones that improve daily reading and writing, rather than the
decorative one-offs.

## What got left out, and why

The full collection is broad and a lot of it is deliberately niche - celtic-bordered
callouts, lyric callouts, brutalist canvas cards, a macOS titlebar clone, three
theme-specific checkbox sets. Good work, but not things most people keep switched on.
The filter here was: would most vaults benefit, does it stand alone, and does it avoid
depending on a particular theme or plugin.

Nothing here needs a community plugin. Nothing here is theme-specific.

## Install

1. **Settings → Appearance → CSS snippets → Open snippets folder**.
2. Copy these `.css` files in - directly in the folder, Obsidian ignores subfolders.
3. **Reload snippets**, then toggle on the ones you want.

They arrive switched off, so nothing changes until you flip a toggle. Saving an edit
applies it live.

## The snippets

### Reading and typography

| Snippet | What it does |
| --- | --- |
| `headings - rainbow underline and hr.css` | Colour-codes H1-H6 so heading depth is obvious at a glance |
| `code block - language label.css` | Shows the language in the corner of every fenced code block |
| `code block - left border accent.css` | Accent stripe down the left of code blocks |
| `link styling (external) - custom icon.css` | Marks external links with an icon so they are distinct from internal ones |
| `list styling (unordered) - nested bullet symbols.css` | Different bullet shape per nesting level |

### Callouts

| Snippet | What it does |
| --- | --- |
| `callout styling - classic.css` | Flat left-bar callouts; a clean default that stays out of the way |
| `callout styling - responsive aside.css` | Floats a callout into the margin as a side note |

### Tables

| Snippet | What it does |
| --- | --- |
| `table styling - rounded corners.css` | Rounded borders and tidier cell padding |
| `table styling - first column header.css` | Treats the first column as a header for row-oriented tables |

### Tasks and checkboxes

| Snippet | What it does |
| --- | --- |
| `checkbox - faded completed tasks.css` | Fades finished tasks so open ones stand out |
| `custom checkbox - task progress.css` | Progress indicator across a task list |
| `custom checkbox - task priorities.css` | Priority markers on task items |

### Images

| Snippet | What it does |
| --- | --- |
| `image styling - zoom on click.css` | Click an image to open it full-screen, click again to close |
| `image styling - grid layout.css` | Lays consecutive images out in a grid instead of stacking them |
| `image styling - alt text overlay on hover.css` | Shows alt text over an image on hover |

### Explorer and sidebar

| Snippet | What it does |
| --- | --- |
| `explorer styling - rainbow folder titles.css` | Colours top-level folders so the tree is scannable |
| `explorer styling - new note button.css` | Adds a visible new-note button to the file explorer |
| `sidebar - outline numbering.css` | Numbers the outline pane to match heading depth |
| `sidebar - no animations.css` | Removes sidebar transitions; snappier on slower machines |

### Properties and tags

| Snippet | What it does |
| --- | --- |
| `properties - column layout.css` | Lays frontmatter properties in columns instead of one long list |
| `properties - show on hover.css` | Collapses the properties block until you hover it |
| `tag styling - simple tags.css` | Quieter, pill-shaped tags |
| `tag styling - hide hash symbol.css` | Drops the leading # from rendered tags |

### Text

| Snippet | What it does |
| --- | --- |
| `text styling - spoiler text.css` | Hides text until hovered - useful for self-testing on study notes |

### Added to fill gaps

| Snippet | What it does |
| --- | --- |
| `editor - note width control.css` | Override readable line length per note via `cssclasses` - wide, full or narrow |
| `table styling - full width.css` | Stop tables shrinking to their content; use the whole note width |
| `export - clean pdf.css` | Keep code blocks and tables from splitting across pages on PDF export |

## Conflicts to know about

- Enabling a second `callout styling - *` from the full collection alongside
  `callout styling - classic` means whichever loads last wins. Pick one.
- `workspace - simple editor` from the full collection is a broad typography overhaul
  that restyles headings, code blocks and callouts at once. It is good, but it fights
  the code-block and callout snippets here. Use it *instead of* them, not with them.
- `editor - note width control` only does anything with **Readable line length** on in
  Settings → Editor. With it off, notes are already full width.

## A note on the three additions

The last three were not in the source collection - they cover gaps that kept coming up
in the community threads (per-note width, tables that shrink to their content, PDF
exports that split code blocks). They are written against the same CSS variables the
tested snippets use, and they pass the same syntax check, but unlike the other 24 they
have not been visually verified against a running Obsidian. If one misbehaves, delete it -
nothing else depends on it.
