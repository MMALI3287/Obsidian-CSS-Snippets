#!/usr/bin/env python3
"""Check that every generated .css file is syntactically valid CSS."""
import glob, re, sys

def mask_comments(t):
    """Blank comment bodies, keeping newlines so line numbers stay aligned."""
    out = list(t); i = 0; n = len(t)
    while i < n - 1:
        if t[i] == '/' and t[i+1] == '*':
            j = t.find('*/', i + 2)
            j = n if j == -1 else j + 2
            for k in range(i, j):
                if out[k] != '\n':
                    out[k] = ' '
            i = j
        else:
            i += 1
    return ''.join(out)

def check(path):
    t = open(path, encoding='utf-8').read()
    m = mask_comments(t)
    m = re.sub(r'"[^"\n]*"|\'[^\'\n]*\'', '""', m)
    iss = []
    depth = 0; neg = False
    for ch in m:
        if ch == '{': depth += 1
        elif ch == '}':
            depth -= 1
            if depth < 0: neg = True; break
    if neg: iss.append('stray closing brace')
    elif depth: iss.append(f'{depth} unclosed brace(s)')
    if t.count('/*') != t.count('*/'): iss.append('unterminated comment')
    if '```' in m: iss.append('markdown fence in live CSS')
    if re.search(r'<[a-zA-Z/][^>]*>', m): iss.append('HTML in live CSS')
    if re.search(r'^\s*>\s*\[!', m, re.M): iss.append('markdown callout in live CSS')
    if re.search(r'^\s*#{1,6}\s+\w', m, re.M): iss.append('markdown heading in live CSS')
    if '\u200b' in t: iss.append('zero-width character')
    if not m.strip() and 'DISABLED' not in t: iss.append('no CSS content')
    return iss

def main():
    files = sorted(glob.glob(sys.argv[1] if len(sys.argv) > 1 else 'css/*.css'))
    bad = [(f, i) for f in files if (i := check(f))]
    for f, i in bad:
        print(f'  FAIL {f}: {", ".join(i)}')
    print(f'{len(files)} files checked, {len(bad)} invalid')
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main())
