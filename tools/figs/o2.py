from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'Encapsulation: private fields, public methods that guard them', size=14, weight=700, mono=False)

# the object
f.rect(220, 52, 230, 318, fill='o', stroke='o', op=.07, r=12)
f.text(335, 76, 'a Temperature object', size=12.5, anchor='middle', weight=700)
f.box(236, 96, 198, 52, 'setCelsius(c)', col='o', size=12.5, sub='checks c >= -273.15', fill_op=.16)
f.box(316, 176, 118, 52, 'getCelsius()', col='o', size=12.5, sub='kelvin - 273.15', fill_op=.16)
f.rect(246, 266, 178, 74, fill='panel', stroke='ink2', r=8, dash='4 3')
f.text(335, 290, 'private', size=12, anchor='middle', fill='mute')
f.text(335, 312, 'double kelvin', size=12.5, anchor='middle', weight=700)
f.text(335, 330, '= 294.15', size=12, anchor='middle')
f.arrow(270, 149, 270, 264, stroke='o')
f.arrow(375, 264, 375, 230, stroke='o')
f.text(276, 252, 'writes', size=11, fill='mute')
f.text(381, 252, 'reads', size=11, fill='mute')

# callers outside
f.text(20, 112, 't.setCelsius(21)', size=12.5)
f.arrow(150, 108, 234, 112, stroke='ok', sw=1.8)
f.text(20, 128, 'accepted', size=11.5, fill='ok')
f.text(20, 156, 't.setCelsius(-300)', size=12.5)
f.arrow(160, 152, 234, 136, stroke='bad', sw=1.8)
f.text(20, 172, 'refused: exception', size=11.5, fill='bad')
f.text(20, 206, 't.getCelsius()', size=12.5)
f.arrow(136, 202, 314, 202, stroke='ok', sw=1.8)
f.text(20, 222, 'returns 21.0', size=11.5, fill='ok')
f.text(20, 304, 't.kelvin = -5', size=12.5)
f.arrow(122, 300, 218, 300, stroke='bad', sw=1.8)
f.text(20, 320, 'compile error:', size=11.5, fill='bad')
f.text(20, 336, 'kelvin has private', size=11.5, fill='bad')
f.text(20, 352, 'access', size=11.5, fill='bad')

# access table
x0, y0 = 490, 62
f.text(x0, y0, 'Who can use a member marked...', size=12.5, weight=700)
cols = ['same', 'same', 'subclass', 'any']
cols2 = ['class', 'package', 'elsewhere', 'code']
cw = 72
for i, (a, b) in enumerate(zip(cols, cols2)):
    f.text(x0 + 110 + i * cw + cw / 2, y0 + 30, a, size=11.5, anchor='middle', fill='mute')
    f.text(x0 + 110 + i * cw + cw / 2, y0 + 45, b, size=11.5, anchor='middle', fill='mute')
rows = [('private', 1), ('(nothing)', 2), ('protected', 3), ('public', 4)]
for r, (name, n) in enumerate(rows):
    y = y0 + 60 + r * 46
    f.text(x0, y + 24, name, size=12.5, weight=700)
    for i in range(4):
        yes = i < n
        f.rect(x0 + 110 + i * cw + 6, y + 4, cw - 12, 32, fill='ok' if yes else 'panel', stroke='ok' if yes else 'line', op=.16 if yes else .6, r=5)
        f.text(x0 + 110 + i * cw + cw / 2, y + 25, 'yes' if yes else 'no', size=12, anchor='middle', fill='ink' if yes else 'mute')
f.text(x0, y0 + 268, '(nothing) is package-private: the default', size=11.5, fill='mute')
f.text(x0, y0 + 286, 'when you write no modifier at all.', size=11.5, fill='mute')
f.text(x0, y0 + 304, 'Fields: private. Methods others need: public.', size=11.5, fill='ink2')
f.save('o2-access')
