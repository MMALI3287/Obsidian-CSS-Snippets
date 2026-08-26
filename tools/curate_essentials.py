#!/usr/bin/env python3
"""Select the broadly-useful snippets from the full collection.

Inclusion test: would most vaults benefit, does it stand alone, does it avoid
depending on a specific theme or plugin. Decorative one-offs stay out.
"""
import os, shutil, sys

SRC = '/home/user/Obsidian-CSS-Snippets/css'
DST = '/home/user/Obsidian-CSS-Snippets/essentials'

PICKS = [
    ('Reading and typography', [
        ('headings - rainbow underline and hr',        'Colour-codes H1-H6 so heading depth is obvious at a glance'),
        ('code block - language label',                'Shows the language in the corner of every fenced code block'),
        ('code block - left border accent',            'Accent stripe down the left of code blocks'),
        ('link styling (external) - custom icon',      'Marks external links with an icon so they are distinct from internal ones'),
        ('list styling (unordered) - nested bullet symbols', 'Different bullet shape per nesting level'),
    ]),
    ('Callouts', [
        ('callout styling - classic',                  'Flat left-bar callouts; a clean default that stays out of the way'),
        ('callout styling - responsive aside',         'Floats a callout into the margin as a side note'),
    ]),
    ('Tables', [
        ('table styling - rounded corners',            'Rounded borders and tidier cell padding'),
        ('table styling - first column header',        'Treats the first column as a header for row-oriented tables'),
    ]),
    ('Tasks and checkboxes', [
        ('checkbox - faded completed tasks',           'Fades finished tasks so open ones stand out'),
        ('custom checkbox - task progress',            'Progress indicator across a task list'),
        ('custom checkbox - task priorities',          'Priority markers on task items'),
    ]),
    ('Images', [
        ('image styling - zoom on click',              'Click an image to open it full-screen, click again to close'),
        ('image styling - grid layout',                'Lays consecutive images out in a grid instead of stacking them'),
        ('image styling - alt text overlay on hover',  'Shows alt text over an image on hover'),
    ]),
    ('Explorer and sidebar', [
        ('explorer styling - rainbow folder titles',   'Colours top-level folders so the tree is scannable'),
        ('explorer styling - new note button',         'Adds a visible new-note button to the file explorer'),
        ('sidebar - outline numbering',                'Numbers the outline pane to match heading depth'),
        ('sidebar - no animations',                    'Removes sidebar transitions; snappier on slower machines'),
    ]),
    ('Properties and tags', [
        ('properties - column layout',                 'Lays frontmatter properties in columns instead of one long list'),
        ('properties - show on hover',                 'Collapses the properties block until you hover it'),
        ('tag styling - simple tags',                  'Quieter, pill-shaped tags'),
        ('tag styling - hide hash symbol',             'Drops the leading # from rendered tags'),
    ]),
    ('Text', [
        ('text styling - spoiler text',                'Hides text until hovered - useful for self-testing on study notes'),
    ]),
]

def main():
    os.makedirs(DST, exist_ok=True)
    for f in os.listdir(DST):
        if f.endswith('.css'):
            os.remove(os.path.join(DST, f))
    n = missing = 0
    for _, items in PICKS:
        for stem, _desc in items:
            src = os.path.join(SRC, stem + '.css')
            if not os.path.exists(src):
                print(f'  !! missing: {stem}')
                missing += 1
                continue
            shutil.copy2(src, os.path.join(DST, stem + '.css'))
            n += 1
    print(f'copied {n} curated snippets ({missing} missing)')
    return PICKS

if __name__ == '__main__':
    main()
