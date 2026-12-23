from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'static means one copy for the class; immutable means changes make new objects', size=14, weight=700, mono=False)

# left: static
f.text(30, 62, 'static: shared by every object', size=12.5, weight=700, fill='o')
f.rect(30, 74, 400, 92, fill='o', stroke='o', op=.10, r=10)
f.text(46, 98, 'class Order', size=13, weight=700)
f.text(414, 98, 'one per program', size=11.5, anchor='end', fill='mute')
f.text(46, 124, 'static int nextNumber = 4', size=12.5)
f.text(46, 148, 'static int created()  -> 3', size=12.5)
for i, (n, d) in enumerate([(1, 'latte'), (2, 'mocha'), (3, 'tea')]):
    x = 30 + i * 140
    f.rect(x, 236, 120, 84, fill='panel', stroke='o', r=8)
    f.text(x + 60, 258, 'an Order', size=12, anchor='middle', weight=700)
    f.text(x + 12, 282, f'number = {n}', size=12)
    f.text(x + 12, 304, f'drink = {d}', size=12)
    f.arrow(x + 60, 234, x + 60 + (1 - i) * 30, 170, stroke='o', dash='4 3')
f.lines(30, 344, ['Each order has its own number and drink.', 'There is one nextNumber, in the class,', 'read and bumped by every constructor.'], size=11.5, fill='ink2')

# divider
f.line(455, 50, 455, 384, stroke='line', dash='3 4')

# right: immutable
f.text(475, 62, 'immutable: plus() returns a new Money', size=12.5, weight=700, fill='o')
vars_ = [('Money price', 96), ('Money tip', 186), ('Money total', 276)]
for name, y in vars_:
    f.text(475, y + 6, name, size=12.5)
    f.rect(580, y - 12, 28, 28, fill='o', stroke='o', op=.12, r=5)
    f.circle(594, y + 2, 4, fill='o', stroke='o')
objs = [(76, '2.50 EUR', False), (166, '0.50 EUR', False), (256, '3.00 EUR', True)]
for y, amt, new in objs:
    f.rect(680, y - 4, 190, 60, fill='o', stroke='o', op=.16 if new else .08, r=8, sw=2 if new else 1.5)
    f.text(694, y + 18, 'Money ' + amt, size=12.5, weight=700)
    f.text(694, y + 40, 'final cents, currency', size=11.5, fill='mute')
for (name, y), (oy, _, _) in zip(vars_, objs):
    f.arrow(598, y + 2, 678, oy + 26, stroke='o', sw=1.8)
f.text(680, 340, 'total = price.plus(tip)', size=12, weight=700)
f.lines(680, 360, ['made the third object;', 'price still says 2.50'], size=11.5, fill='ink2')
f.text(475, 340, 'No method changes', size=11.5, fill='ink2')
f.text(475, 358, 'an existing Money,', size=11.5, fill='ink2')
f.text(475, 376, 'so sharing is safe.', size=11.5, fill='ink2')
f.save('o3-static-immutable')
