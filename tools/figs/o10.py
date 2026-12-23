from svg import Fig
f = Fig(900, 340)
f.text(20, 28, 'A sealed type names every kind it can be, so a switch can prove it covers them all', size=14, weight=700, mono=False)
# hierarchy
f.box(40, 56, 330, 52, 'sealed interface Expr', col='o', size=13.5, sub='permits Num, Add, Mul, Neg', fill_op=.14)
kids = [('Num', 'o'), ('Add', 'a'), ('Mul', 'k'), ('Neg', 'u')]
for i, (name, col) in enumerate(kids):
    x = 40 + i * 86
    f.line(205, 108, x + 37, 150, stroke='mute', sw=1.2)
    f.box(x, 150, 74, 50, name, col=col, size=13.5, sub='record', fill_op=.16)
f.lines(40, 232, ['Records are final, so the list is closed:',
                  'no other class may implement Expr.',
                  'Add a fifth kind and javac shows you',
                  'every switch that must learn about it.'], size=12, fill='ink2')
# switch
f.rect(410, 56, 470, 262, fill='panel', stroke='line', r=10)
f.text(426, 80, 'one arm per kind, checked by the compiler', size=12, weight=700, fill='o')
code = [('double eval(Expr e) {', None),
        ('  return switch (e) {', None),
        ('    case Num n            -> n.value();', 'o'),
        ('    case Add(var l, var r) -> eval(l) + eval(r);', 'a'),
        ('    case Mul(var l, var r) -> eval(l) * eval(r);', 'k'),
        ('    case Neg(var x)       -> -eval(x);', 'u'),
        ('  };   // no default needed', None),
        ('}', None)]
for i, (t, col) in enumerate(code):
    y = 108 + i * 21
    if col: f.circle(426, y - 4, 5, fill=col, stroke=col)
    f.text(438, y, t, size=12.5)
f.rect(426, 272, 438, 36, fill='bad', stroke='bad', op=.1, r=6)
f.text(436, 287, 'Delete the Neg arm and javac says: the switch', size=11.5, fill='bad')
f.text(436, 302, 'expression does not cover all possible input values', size=11.5, fill='bad')
f.save('o10-sealed')
