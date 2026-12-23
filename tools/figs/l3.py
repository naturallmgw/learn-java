from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'A hash table finds a key in one jump; a tree keeps keys sorted', size=14, weight=700, mono=False)
# HashMap
f.text(20, 58, 'HashMap', size=13.5, weight=700, fill='a')
f.box(20, 72, 96, 34, '"tea"', col='a', size=12.5, fill_op=.18)
f.arrow(118, 89, 146, 89)
f.box(150, 72, 150, 34, 'hashCode()', col='a', size=12, sub=None)
f.arrow(302, 89, 330, 89)
f.text(334, 85, 'index =', size=11.5, fill='mute')
f.text(334, 100, 'hash & 15', size=11.5, fill='mute')
f.text(250, 226, 'slots 0 to 7 of 16', size=11, fill='mute')
f.cells(20, 144, ['', 'tea', '', 'chai', '', '', '', ''], w=52, h=32, col='a', labels=['0', '1', '2', '3', '4', '5', '6', '7'], size=11.5, hi=(1, 3))
f.path('M 380 106 C 380 130, 98 116, 98 140', stroke='a', arrow=True)
f.rect(118, 206, 88, 30, fill='a', stroke='a', op=.1, r=6)
f.text(162, 226, 'cortado', size=11.5, anchor='middle')
f.arrow(112, 177, 140, 204, stroke='a')
f.lines(20, 258, ['tea and cortado share slot 1: a short chain;', 'get = hash, jump, check equals: O(1)', 'order of iteration: none promised'], size=11.5, fill='ink2')
# TreeMap
f.text(470, 58, 'TreeMap', size=13.5, weight=700, fill='o')
f.text(560, 58, 'a red-black tree, smaller keys to the left', size=11, fill='mute')
nodes = {'latte': (670, 92), 'chai': (560, 152), 'tea': (780, 152), 'americano': (505, 212), 'flat white': (615, 212), 'mocha': (725, 212), 'water': (835, 212)}
edges = [('latte', 'chai'), ('latte', 'tea'), ('chai', 'americano'), ('chai', 'flat white'), ('tea', 'mocha'), ('tea', 'water')]
for a, b in edges:
    (x1, y1), (x2, y2) = nodes[a], nodes[b]
    f.line(x1, y1 + 14, x2, y2 - 14, stroke='o')
for k, (x, y) in nodes.items():
    w = max(62, len(k) * 8 + 16)
    f.rect(x - w / 2, y - 14, w, 28, fill='o', stroke='o', op=.12, r=14)
    f.text(x, y + 4.5, k, size=11.5, anchor='middle')
f.lines(470, 258, ['get, put, remove: walk one path, O(log n)', 'iteration: sorted by key', 'extras: firstKey, floorKey, headMap, tailMap'], size=11.5, fill='ink2')
# table
f.rect(20, 314, 860, 96, fill='panel', stroke='line', r=12)
rows = [('', 'get / put / contains', 'iteration order', 'set version'),
        ('HashMap', 'O(1) on average', 'none promised', 'HashSet'),
        ('LinkedHashMap', 'O(1) on average', 'insertion order', 'LinkedHashSet'),
        ('TreeMap', 'O(log n)', 'sorted by key', 'TreeSet')]
for i, r in enumerate(rows):
    y = 338 + i * 21
    w = 700 if i == 0 else 400
    for x, t in zip((40, 220, 470, 690), r):
        f.text(x, y, t, size=12, weight=w if (i == 0 or x == 40) else 400)
f.save('l3-maps')
