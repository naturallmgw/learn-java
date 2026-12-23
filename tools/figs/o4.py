from svg import Fig
f = Fig(900, 430)
f.text(20, 28, 'A class hierarchy, one object built from every level, and the constructor chain', size=14, weight=700, mono=False)

# hierarchy
f.box(150, 50, 160, 48, 'Object', col='mute', size=13, sub='toString equals', fill_op=.10)
f.box(150, 138, 160, 48, 'Shape', col='o', size=13, sub='area() draw()', fill_op=.14)
f.box(20, 230, 130, 48, 'Rect', col='o', size=13, sub='width height', fill_op=.14)
f.box(165, 230, 130, 48, 'Circle', col='o', size=13, sub='radius', fill_op=.14)
f.box(310, 230, 130, 48, 'Triangle', col='o', size=13, sub='base height', fill_op=.14)
f.box(20, 324, 130, 48, 'Square', col='o', size=13, sub='final class', fill_op=.24)
f.arrow(230, 136, 230, 100)
f.arrow(85, 228, 200, 188)
f.arrow(230, 228, 230, 188)
f.arrow(375, 228, 260, 188)
f.arrow(85, 322, 85, 280)
f.text(240, 120, 'extends', size=11, fill='mute')
f.text(165, 400, 'arrows mean is-a: a Square is a Rect,', size=11.5, fill='ink2')
f.text(165, 418, 'a Rect is a Shape, and all are Objects', size=11.5, fill='ink2')

f.line(462, 50, 462, 420, stroke='line', dash='3 4')

# one object
f.text(480, 64, 'new Square(3): one object, fields from each level', size=12.5, weight=700)
layers = [('header', 'class = Square', 'mute', .08), ('Shape', 'name, ink', 'o', .10),
          ('Rect', 'width = 3, height = 3', 'o', .16), ('Square', '(adds no fields)', 'o', .22)]
for i, (lvl, txt, col, op) in enumerate(layers):
    y = 78 + i * 34
    f.rect(480, y, 230, 34, fill=col, stroke=col, op=op, r=3)
    f.text(492, y + 22, lvl, size=12, weight=700)
    f.text(570, y + 22, txt, size=12)

# constructor chain, drawn top-down like the hierarchy
f.text(480, 244, 'calls go up the chain ...', size=12.5, weight=700)
chain = ['Object()', "Shape(\"square\", '@')", 'Rect(..., 3, 3)', 'Square(3)']
for i, t in enumerate(chain):
    y = 262 + i * 36
    f.rect(480, y, 180, 24, fill='panel', stroke='line', r=5)
    f.text(490, y + 17, t, size=12)
    if i > 0:
        f.arrow(570, y - 1, 570, y - 11, stroke='o')
f.text(680, 244, '... bodies run down', size=12.5, weight=700)
order = ['1. Object body', '2. Shape body', '3. Rect body', '4. Square body']
for i, t in enumerate(order):
    f.text(690, 262 + i * 36 + 17, t, size=12, fill='ink2')
f.path('M 860 268 L 860 372', stroke='o', sw=1.8, arrow=True)
f.text(480, 420, 'super(...) passes arguments up; the parent finishes first.', size=11.5, fill='mute')
f.save('o4-hierarchy')
