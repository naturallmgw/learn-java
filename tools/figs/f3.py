from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'Precedence decides the shape of an expression; evaluation then runs left to right', size=14, weight=700, mono=False)
rows = [
    ('x++  x--', 'postfix'),
    ('++x  --x  -x  !  ~  (cast)', 'unary'),
    ('*  /  %', 'multiplicative'),
    ('+  -', 'additive'),
    ('<<  >>  >>>', 'shift'),
    ('<  >  <=  >=  instanceof', 'relational'),
    ('==  !=', 'equality'),
    ('&', 'bitwise AND'),
    ('^', 'bitwise XOR'),
    ('|', 'bitwise OR'),
    ('&&', 'logical AND'),
    ('||', 'logical OR'),
    ('?  :', 'ternary'),
    ('=  +=  -=  *=  /=  ...', 'assignment'),
]
f.text(20, 54, 'binds tighter', size=11, fill='mute')
y = 62
for i, (ops, name) in enumerate(rows):
    f.rect(20, y, 390, 21, fill='f' if i % 2 == 0 else 'none', stroke='none', op=.07, r=3)
    f.text(30, y + 15, ops, size=12.5, weight=700)
    f.text(290, y + 15, name, size=11.5, fill='mute')
    y += 22.5
f.text(20, y + 14, 'binds looser (assignment and ?: group right to left)', size=11, fill='mute')
f.line(430, 45, 430, 395, stroke='line')
# expression tree
f.text(450, 62, 'bill + bill * tip / 100 > 50 && !paid', size=13, weight=700, fill='f')
def node(x, y, t, col='f', step=None):
    w = len(t) * 8 + 22
    f.rect(x - w / 2, y - 14, w, 28, fill=col, stroke=col, op=.14, r=12)
    f.text(x, y + 5, t, size=13, anchor='middle', weight=700)
    if step:
        f.circle(x + w / 2 + 11, y - 10, 9, fill='bg', stroke='gold')
        f.text(x + w / 2 + 11, y - 6, str(step), size=11, anchor='middle', fill='ink', weight=700)
N = {
    'and': (665, 100, '&&', 'f', 6), 'gt': (560, 155, '>', 'f', 4), 'not': (790, 155, '!', 'f', 5),
    'plus': (500, 210, '+', 'f', 3), 'fifty': (625, 210, '50', 'mute', None), 'paid': (790, 210, 'paid', 'mute', None),
    'bill1': (460, 265, 'bill', 'mute', None), 'div': (560, 265, '/', 'f', 2),
    'mul': (520, 320, '*', 'f', 1), 'hund': (615, 320, '100', 'mute', None),
    'bill2': (475, 375, 'bill', 'mute', None), 'tip': (565, 375, 'tip', 'mute', None),
}
edges = [('and', 'gt'), ('and', 'not'), ('gt', 'plus'), ('gt', 'fifty'), ('not', 'paid'), ('plus', 'bill1'), ('plus', 'div'),
         ('div', 'mul'), ('div', 'hund'), ('mul', 'bill2'), ('mul', 'tip')]
for a, b in edges:
    xa, ya = N[a][0], N[a][1]; xb, yb = N[b][0], N[b][1]
    f.line(xa, ya + 14, xb, yb - 14, stroke='line', dash='4 3' if a == 'not' or b == 'not' else None)
for k, (x, y, t, col, st) in N.items():
    node(x, y, t, col, st)
f.lines(680, 262, ['Numbers show the order', 'the operators finish in.', '', 'If step 4 gives false,', '&& is already false:', 'step 5 is skipped, so', '!paid never runs.'], size=11.5, fill='ink2', gap=16)
f.save('f3-precedence')
