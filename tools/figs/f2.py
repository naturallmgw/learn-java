from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'The eight primitives, their sizes, and which way values may flow without a cast', size=14, weight=700, mono=False)
rows = [
    ('byte', 8, '-128 to 127', 'f'),
    ('short', 16, '-32,768 to 32,767', 'f'),
    ('int', 32, 'about plus/minus 2.1 billion', 'f'),
    ('long', 64, 'about plus/minus 9.2e18', 'f'),
    ('float', 32, '~7 digits, up to 3.4e38', 'a'),
    ('double', 64, '~16 digits, up to 1.8e308', 'a'),
    ('char', 16, '0 to 65,535 (UTF-16 unit)', 'o'),
    ('boolean', 1, 'true or false', 'k'),
]
y = 58
for name, bits, rng, col in rows:
    f.text(20, y + 17, name, size=13, weight=700)
    w = bits * 3.5
    f.rect(92, y + 3, max(w, 6), 20, fill=col, stroke=col, op=.22, r=3, dash='3 2' if name == 'boolean' else None)
    lab = f'{bits} bits' if name != 'boolean' else 'size up to the JVM'
    f.text(92 + max(w, 6) + 6 if bits < 40 else 92 + 8, y + 17, lab, size=11, fill='ink2')
    f.text(330, y + 17, rng, size=11.5, fill='mute')
    y += 36
f.line(545, 50, 545, 360, stroke='line')
# widening chain
f.text(565, 60, 'Widening: automatic, safe', size=12.5, weight=700)
bx = {'byte': (565, 120), 'short': (645, 120), 'int': (725, 120), 'long': (805, 120),
      'char': (725, 74), 'float': (725, 178), 'double': (805, 178)}
cols = {'byte': 'f', 'short': 'f', 'int': 'f', 'long': 'f', 'char': 'o', 'float': 'a', 'double': 'a'}
for k, (x, yy) in bx.items():
    f.box(x, yy, 62, 30, k, col=cols[k], size=12)
f.arrow(627, 135, 643, 135); f.arrow(707, 135, 723, 135); f.arrow(787, 135, 803, 135)
f.arrow(756, 104, 756, 118)
f.arrow(822, 150, 790, 176)
f.arrow(787, 193, 803, 193)
f.text(565, 196, 'long to float', size=11, fill='mute')
f.text(565, 210, 'may round', size=11, fill='mute')
f.text(565, 246, 'Narrowing: needs a cast, may lose data', size=12.5, weight=700, fill='bad')
f.lines(565, 270, ['(int) 3.99      gives 3', '(byte) 200      gives -56', '(int) 3_000_000_000L', '                gives -1294967296'], size=12, fill='ink2', gap=19)
f.text(565, 352, 'Against an arrow? Write the cast.', size=11.5, fill='mute')
f.save('f2-primitives')
