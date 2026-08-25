#!/usr/bin/env python3
"""Extract ready-to-use .css snippet files from the markdown snippet collection."""
import glob, os, re, sys, textwrap

SRC = 'snippets'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'css'

# Upstream snippets carrying CSS syntax errors. Fixed here so the extracted
# file is valid CSS; each fix is also flagged in the generated file's header.
PATCHES = {
    'image styling - gallery ui': [
        ('  background: var(--background-primary);\n}\n}',
         '  background: var(--background-primary);\n}',
         'removed a stray extra "}" that closed a rule twice'),
    ],
}

PLUGIN_NAMES = {
    'style-settings': 'Style Settings',
    'calendar': 'Calendar',
}

def parse_frontmatter(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        return {}, text
    fm, body = {}, text[m.end():]
    key = None
    for line in m.group(1).splitlines():
        if re.match(r'^\s*-\s+', line) and key:          # yaml list item
            fm.setdefault(key, []).append(line.split('-', 1)[1].strip())
        else:
            mm = re.match(r'^([\w-]+):\s*(.*)$', line)
            if mm:
                key, val = mm.group(1), mm.group(2).strip()
                fm[key] = val if val else []
    return fm, body

def as_list(v):
    if not v:
        return []
    return v if isinstance(v, list) else [v]

def strip_leading_author_comment(css):
    """Drop the duplicated /* author: ... source: ... */ block at the top."""
    return re.sub(r'\A\s*/\*\s*\n?\s*author:.*?\*/\s*\n', '', css, flags=re.S | re.I)

def wrap_note(label, value, width=72, nowrap=False):
    prefix = f'   {label:<10}'
    # Never break URLs across lines - it makes them unclickable.
    if nowrap or '://' in value:
        return [prefix + value]
    lines = textwrap.wrap(value, width=width) or ['']
    out = [prefix + lines[0]]
    out += [' ' * len(prefix) + l for l in lines[1:]]
    return out

def apply_patches(stem, css):
    notes = []
    for find, repl, reason in PATCHES.get(stem, []):
        if find in css:
            css = css.replace(find, repl, 1)
            notes.append(reason)
        else:
            print(f'  !! patch no longer applies for {stem}: {reason}')
    return css, notes


def build_header(title, fm, deps, fixes=()):
    bar = '   ' + '=' * 66
    lines = [f'/* {"=" * 66}', f'   {title}', '   ' + '-' * 66]
    authors = ', '.join(as_list(fm.get('author'))) or 'unknown'
    lines += wrap_note('Author:', authors)
    src = fm.get('source') or fm.get('reference')
    if src and not isinstance(src, list):
        lines += wrap_note('Source:', src, nowrap=True)
    for d in deps:
        lines += wrap_note('Requires:', f'{PLUGIN_NAMES.get(d, d)} plugin')
    ver = fm.get('obsidian-version')
    if ver:
        lines += wrap_note('Tested:', f'Obsidian {ver}, default theme')
    for fix in fixes:
        lines += wrap_note('Fixed:', fix)
    lines.append(bar + ' */')
    return '\n'.join(lines)

def main():
    os.makedirs(OUT, exist_ok=True)
    files = sorted(glob.glob(os.path.join(SRC, '*.md')))
    written, index = 0, []
    for path in files:
        raw = open(path, encoding='utf-8').read()
        fm, body = parse_frontmatter(raw)
        stem = os.path.splitext(os.path.basename(path))[0]

        title = stem[0].upper() + stem[1:]
        m = re.search(r'^#\s+(.+)$', body, re.M)
        if m:
            title = re.sub(r'\s{2,}', ' ', m.group(1).strip())

        # Collect fenced css blocks together with the heading that precedes them.
        blocks = []
        for fence in re.finditer(r'^```css[ \t]*\n(.*?)^```', body, re.S | re.M):
            heading = None
            prior = body[:fence.start()]
            hm = list(re.finditer(r'^##\s+(.+)$', prior, re.M))
            if hm:
                heading = hm[-1].group(1).strip()
            blocks.append((heading, fence.group(1).rstrip()))

        if not blocks:
            print(f'  !! no css block: {path}')
            continue

        deps = as_list(fm.get('dependencies'))
        primary = strip_leading_author_comment(blocks[0][1]).strip()
        primary, fixes = apply_patches(stem, primary)
        parts = [build_header(title, fm, deps, fixes), '', primary]

        # Extra blocks are optional add-ons; keep only the ones that are real CSS.
        for heading, css in blocks[1:]:
            if '{' not in css or '}' not in css:
                continue          # usage examples written in markdown, not CSS
            css = strip_leading_author_comment(css).strip()
            label = heading or 'Optional addition'
            parts += ['', f'/* --- {label} (optional) --- */', '', css]

        out_path = os.path.join(OUT, stem + '.css')
        with open(out_path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('\n'.join(parts).rstrip() + '\n')
        written += 1
        index.append((stem, title, deps))

    print(f'wrote {written} css files to {OUT}/')
    return index

if __name__ == '__main__':
    main()
