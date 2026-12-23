from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'Two ways to share a shape: a half-built class you extend, or a contract you implement', size=14, weight=700, mono=False)

# left: abstract class
f.rect(20, 48, 420, 322, fill='o', stroke='o', op=.05, r=12)
f.text(36, 74, 'abstract class Drink', size=14, weight=700)
f.text(36, 94, 'a class with a hole in it', size=12, fill='mute')
rows = [('String name;', 'state (fields)'),
        ('Drink(String name)', 'constructor'),
        ('String label()', 'finished method'),
        ('abstract double price()', 'the hole: no body')]
for i, (code, what) in enumerate(rows):
    y = 108 + i * 34
    hole = i == 3
    f.rect(36, y, 388, 28, fill='o' if hole else 'panel', stroke='o' if hole else 'line', op=.2 if hole else 1, r=5, dash='5 3' if hole else None)
    f.text(46, y + 19, code, size=12.5)
    f.text(414, y + 19, what, size=11.5, fill='mute', anchor='end')
f.box(36, 268, 180, 46, 'Espresso', col='o', size=13, sub='extends Drink')
f.box(244, 268, 180, 46, 'Latte', col='o', size=13, sub='extends Drink')
f.arrow(126, 266, 126, 246); f.arrow(334, 266, 334, 246)
f.text(36, 340, 'One parent only. Children fill the hole', size=12, fill='ink2')
f.text(36, 358, 'and inherit the fields and constructor.', size=12, fill='ink2')

# right: interface
f.rect(460, 48, 420, 322, fill='a', stroke='a', op=.05, r=12)
f.text(476, 74, 'interface Scorer', size=14, weight=700)
f.text(476, 94, 'a promise: no fields, no constructor', size=12, fill='mute')
rows = [('int score(Round r);', 'abstract'),
        ('default String describe()', 'body, may override'),
        ('static Scorer zero()', 'Scorer.zero()'),
        ('private int clamp(int x)', 'helper, hidden')]
for i, (code, what) in enumerate(rows):
    y = 108 + i * 34
    first = i == 0
    f.rect(476, y, 388, 28, fill='a' if first else 'panel', stroke='a' if first else 'line', op=.2 if first else 1, r=5, dash='5 3' if first else None)
    f.text(486, y + 19, code, size=12.5)
    f.text(854, y + 19, what, size=11.5, fill='mute', anchor='end')
for i, (t, s) in enumerate([('TimeScorer', 'implements'), ('CoinScorer', 'implements'), ('Player', 'implements both')]):
    x = 476 + i * 132
    f.box(x, 268, 124, 46, t, col='a', size=12.5, sub=s)
    f.arrow(x + 62, 266, x + 62, 246)
f.text(476, 340, 'Many per class. Any class, from any family,', size=12, fill='ink2')
f.text(476, 358, 'can make the promise and be used as a Scorer.', size=12, fill='ink2')
f.save('o5-contract')
