#!/usr/bin/env python3
"""After adding lessons: point every lesson's Next button at the next written lesson in course order.
Course order and slugs come from src/data/curriculum.js."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
LES = ROOT / 'src/pages/lessons'
mods = []
for line in (ROOT / 'src/data/curriculum.js').read_text().splitlines():
    if line.startswith("['"):
        f = [s.replace("\\'", "'") for s in re.findall(r"'((?:[^'\\]|\\.)*)'", line)]
        mods.append((f[0], f[1], f[5]))
written = [(i, t, s) for i, t, s in mods if (LES / f'{s}.mdx').exists()]
for n, (i, t, s) in enumerate(written):
    p = LES / f'{s}.mdx'
    src = p.read_text()
    head, rest = src.split('\n---\n', 1)
    head = re.sub(r'\nnext:\n  href: .*\n  label: .*', '', head)
    if n + 1 < len(written):
        ni, nt, ns = written[n + 1]
        label = f'Next: {nt}'.replace('"', '\\"')
        head += f'\nnext:\n  href: lessons/{ns}/\n  label: "{label}"'
    src2 = head + '\n---\n' + rest
    if src2 != src:
        p.write_text(src2)
        print('linked', s)
print(f'{len(written)} of {len(mods)} lessons written')
