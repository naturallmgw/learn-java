from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'ArrayDeque is a ring of slots used from both ends; PriorityQueue is a heap kept in an array', size=14, weight=700, mono=False)
# ArrayDeque ring as a row of cells
f.text(20, 60, 'ArrayDeque', size=13.5, weight=700, fill='a')
f.text(124, 60, 'head and tail move; the array wraps around, so nothing shifts', size=11.5, fill='mute')
vals = ['job5', '', '', '', 'job1', 'job2', 'job3', 'job4']
f.cells(150, 92, vals, w=70, h=36, col='a', labels=[str(i) for i in range(8)], size=12, hi=(0, 4, 5, 6, 7))
f.text(430, 84, 'head', size=11.5, anchor='middle', fill='a', weight=700)
f.arrow(430, 87, 430, 91, stroke='a')
f.text(220, 84, 'tail', size=11.5, anchor='middle', fill='a', weight=700)
f.arrow(220, 87, 220, 91, stroke='a')
f.path('M 712 128 C 760 178, 110 178, 156 130', stroke='a', arrow=True, dash='4 3')
f.text(440, 182, 'after slot 7 comes slot 0', size=11, fill='mute', anchor='middle')
f.lines(20, 106, ['8 slots', '5 in use'], size=11.5, fill='ink2')
f.text(20, 210, 'poll, pop and peek use the head; offer and add use the tail; push adds in front of the head', size=11.5, fill='ink2')
# PriorityQueue heap
f.text(20, 232, 'PriorityQueue', size=13.5, weight=700, fill='o')
f.text(150, 232, 'a binary min-heap: every parent is no bigger than its children', size=11.5, fill='mute')
pos = {0: (190, 264), 1: (110, 318), 2: (270, 318), 3: (70, 372), 4: (150, 372), 5: (230, 372)}
vals = {0: '1', 1: '3', 2: '2', 3: '5', 4: '4', 5: '7'}
for p, c in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)]:
    (x1, y1), (x2, y2) = pos[p], pos[c]
    f.line(x1, y1 + 15, x2, y2 - 15, stroke='o')
for i, (x, y) in pos.items():
    f.circle(x, y, 16, fill='bg', stroke='o')
    f.text(x, y + 4.5, vals[i], size=12.5, anchor='middle', weight=700 if i == 0 else 400)
f.text(190, 412, 'peek: the root, O(1)', size=11.5, anchor='middle', fill='ink2')
# array form
f.text(380, 274, 'the same heap, stored in an array:', size=11.5, fill='mute')
f.cells(380, 286, ['1', '3', '2', '5', '4', '7'], w=50, h=34, col='o', labels=['0', '1', '2', '3', '4', '5'], size=12.5, hi=(0,))
f.lines(380, 356, ['children of slot i: 2i+1 and 2i+2', 'offer: add at the end, swap up, O(log n)', 'poll: move last to root, swap down, O(log n)', 'printing it shows this order, not sorted'], size=11.5, fill='ink2')
f.save('l4-deques')
