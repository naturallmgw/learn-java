from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'Variables hold references; objects live on the heap', size=14, weight=700, mono=False)

# stack frame
f.rect(20, 50, 300, 320, fill='panel', stroke='line', r=12)
f.text(36, 74, "the stack: main's frame", size=12.5, weight=700)
rows = [('BankAccount ana', None), ('BankAccount alias', None), ('BankAccount rafi', None),
        ('BankAccount nobody', 'null'), ('int cups', '3')]
ys = []
for i, (name, val) in enumerate(rows):
    y = 92 + i * 52
    ys.append(y)
    f.text(36, y + 22, name, size=12.5)
    f.rect(232, y + 4, 72, 28, fill='o' if val is None else 'panel', stroke='o' if val is None else 'line', op=.12, r=5)
    if val is None:
        f.circle(268, y + 18, 4, fill='o', stroke='o')
    else:
        f.text(268, y + 23, val, size=12.5, anchor='middle', fill='mute' if val == 'null' else 'ink')
f.text(36, 358, 'primitives sit right in the frame', size=11.5, fill='mute')

# heap
f.rect(400, 50, 480, 320, fill='o', stroke='o', r=12, op=.04, dash='5 4')
f.text(416, 74, 'the heap: every object made with new', size=12.5, weight=700)

def obj(x, y, w, title, fields):
    h = 30 + 26 * len(fields)
    f.rect(x, y, w, h, fill='o', stroke='o', op=.10, r=8)
    f.text(x + 12, y + 20, title, size=12.5, weight=700)
    for i, (k, v) in enumerate(fields):
        f.text(x + 12, y + 44 + i * 26, k, size=12.5, fill='ink2')
        f.text(x + w - 12, y + 44 + i * 26, v, size=12.5, anchor='end')
    return h

obj(470, 92, 210, 'BankAccount', [('owner', '"Ana"'), ('balance', '15000'), ('history', '[...]')])
obj(470, 236, 210, 'BankAccount', [('owner', '"Rafi"'), ('balance', '0'), ('history', '[]')])

# arrows from stack to heap
f.path(f'M268 {ys[0]+18} C 380 {ys[0]+18}, 400 120, 468 120', stroke='o', sw=1.8, arrow=True)
f.path(f'M268 {ys[1]+18} C 380 {ys[1]+18}, 400 135, 468 135', stroke='o', sw=1.8, arrow=True)
f.path(f'M268 {ys[2]+18} C 380 {ys[2]+18}, 400 262, 468 262', stroke='o', sw=1.8, arrow=True)

f.lines(700, 110, ['ana and alias', 'point at the', 'same object:', 'a change made', 'through one is', 'seen by both.'], size=12, fill='ink2')
f.lines(700, 262, ['rafi is a', 'separate', 'object with', 'its own fields.'], size=12, fill='ink2')
f.text(416, 358, 'using nobody (it holds null) throws NullPointerException', size=11.5, fill='mute')
f.save('o1-heap')
