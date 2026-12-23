from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'Two ways to hold a list: one array of references, or a chain of nodes', size=14, weight=700, mono=False)
# ArrayList
f.text(20, 62, 'ArrayList', size=13.5, weight=700, fill='l')
f.text(118, 62, 'size 5, capacity 8: one block of memory, index i is a direct jump', size=11.5, fill='mute')
f.cells(20, 74, ['latte', 'mocha', 'tea', 'chai', 'flat', '', '', ''], w=62, h=34, col='l', labels=['0', '1', '2', '3', '4', '5', '6', '7'], size=12, hi=(0, 1, 2, 3, 4))
f.text(532, 86, 'get(3): one step, O(1)', size=11.5, fill='ink2')
f.text(532, 104, 'add at end: O(1), grows 1.5x when full', size=11.5, fill='ink2')
f.text(532, 122, 'add(0, x): shifts every element, O(n)', size=11.5, fill='ink2')
# LinkedList
f.text(20, 160, 'LinkedList', size=13.5, weight=700, fill='o')
f.text(126, 160, 'each element in its own node with prev and next', size=11.5, fill='mute')
xs = [20, 196, 372, 548, 724]
vals = ['latte', 'mocha', 'tea', 'chai', 'flat']
for x, v in zip(xs, vals):
    f.rect(x, 172, 150, 40, fill='o', stroke='o', op=.1, r=6)
    f.line(x + 38, 172, x + 38, 212, stroke='o', sw=1)
    f.line(x + 112, 172, x + 112, 212, stroke='o', sw=1)
    f.text(x + 19, 197, 'prev', size=10, anchor='middle', fill='mute')
    f.text(x + 75, 197, v, size=12.5, anchor='middle')
    f.text(x + 131, 197, 'next', size=10, anchor='middle', fill='mute')
for x in xs[:-1]:
    f.arrow(x + 150, 186, x + 174, 186, stroke='o')
    f.arrow(x + 176, 200, x + 152, 200, stroke='o')
f.text(20, 236, 'get(3): walk node by node, O(n)   add or remove at either end: O(1)   a 24-byte node per element', size=11.5, fill='ink2')
# cost table
f.rect(20, 256, 860, 142, fill='panel', stroke='line', r=12)
rows = [('operation', 'ArrayList', 'LinkedList'),
        ('get(i), set(i, x)', 'O(1)', 'O(n)'),
        ('add(x) at the end', 'O(1) amortised', 'O(1)'),
        ('add(0, x), remove(0)', 'O(n)', 'O(1)'),
        ('contains(x), indexOf(x)', 'O(n)', 'O(n)'),
        ('remove via iterator, mid-list', 'O(n)', 'O(1)')]
for i, (a, b, c) in enumerate(rows):
    y = 280 + i * 21
    w = 700 if i == 0 else 400
    f.text(40, y, a, size=12, weight=w)
    f.text(400, y, b, size=12, weight=w, fill='l' if i == 0 else 'ink')
    f.text(620, y, c, size=12, weight=w, fill='o' if i == 0 else 'ink')
f.save('l2-lists')
