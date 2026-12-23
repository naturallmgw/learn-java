from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'An array is one object on the heap: a fixed length and numbered slots from 0 to length - 1', size=14, weight=700, mono=False)

# left: 1D array
f.text(20, 66, 'int[] cups = new int[5];', size=12.5, weight=700)
f.box(20, 84, 96, 46, 'cups', col='f', size=13, sub='a reference')
f.arrow(118, 107, 176, 107)
f.rect(178, 78, 300, 80, fill='a', stroke='a', op=.05, r=8, dash='5 4')
f.text(188, 96, 'length = 5', size=11.5, fill='mute')
f.cells(188, 102, ['0', '0', '0', '0', '0'], w=56, h=30, col='a', labels=['[0]', '[1]', '[2]', '[3]', '[4]'])
f.text(20, 182, 'New slots start at the default value:', size=12, fill='ink2')
f.lines(20, 202, ['int, long, double -> 0 / 0.0', 'boolean -> false   char -> \\u0000', 'String, any object -> null'], size=12, fill='ink2')
f.text(20, 262, 'cups[5] or cups[-1]  -> ArrayIndexOutOfBoundsException', size=12, fill='bad')
f.text(20, 280, 'The JVM checks every index, so you never read past the end.', size=11.5, fill='mute')

# right: jagged 2D array
f.text(520, 66, 'char[][] rows = new char[3][];  // jagged', size=12.5, weight=700)
f.box(520, 84, 96, 46, 'rows', col='f', size=13, sub='a reference')
f.arrow(618, 107, 650, 107)
f.text(652, 96, 'outer array of 3 references', size=11.5, fill='mute')
for i in range(3):
    f.rect(652, 104 + i * 40, 50, 32, fill='k', stroke='k', op=.12, r=4)
    f.text(677, 125 + i * 40, f'[{i}]', size=12, anchor='middle')
rows = [['A', 'B', 'C'], ['A', 'B', 'C', 'D'], ['A', 'B']]
for i, r in enumerate(rows):
    y = 120 + i * 40
    f.arrow(703, y, 726, y)
    f.cells(728, y - 16, r, w=36, h=32, col='o')
f.text(520, 248, 'rows.length is 3, rows[1].length is 4.', size=12, fill='ink2')
f.text(520, 268, 'Each row is its own array, any length.', size=12, fill='ink2')

# bottom strip: Arrays helpers
f.rect(20, 298, 860, 86, fill='panel', stroke='line', r=10)
f.text(36, 322, 'java.util.Arrays does the everyday jobs for you', size=12.5, weight=700)
helpers = [('toString', '[1, 2, 3]'), ('sort', 'in place'), ('fill', 'every slot'), ('copyOf', 'new array'), ('equals', 'slot by slot')]
for i, (n, s) in enumerate(helpers):
    f.box(36 + i * 168, 334, 152, 42, n, col='l', size=12.5, sub=s)
f.save('f7-arrays')
