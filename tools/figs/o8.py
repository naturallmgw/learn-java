from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'An enum is a class with a fixed list of objects, each made once when the class loads', size=14, weight=700, mono=False)

f.rect(20, 48, 290, 176, fill='panel', stroke='line', r=8)
f.lines(34, 74, ['enum Size {', '    SMALL(250),', '    MEDIUM(350),', '    LARGE(450);', '', '    final int ml;', '    Size(int ml) { ... }', '}'], size=12.5, gap=19)

f.text(350, 66, 'three objects, no more, ever', size=12, fill='mute')
objs = [('SMALL', 'ordinal 0  ml 250'), ('MEDIUM', 'ordinal 1  ml 350'), ('LARGE', 'ordinal 2  ml 450')]
for i, (n, sub) in enumerate(objs):
    y = 76 + i * 50
    f.box(350, y, 220, 42, n, col='o', size=13, sub=sub)
    f.arrow(312, 98 + i * 19, 348, y + 21)

f.rect(600, 48, 280, 176, fill='o', stroke='o', op=.05, r=10)
f.text(614, 72, 'what every enum gets', size=13, weight=700)
f.lines(614, 96, ['Size.values()', '  -> [SMALL, MEDIUM, LARGE]', 'Size.valueOf("LARGE")', '  -> LARGE', 's.name()     "LARGE"', 's.ordinal()  2', 's == Size.LARGE  safe'], size=12, gap=18.5, fill='ink2')

# EnumSet
f.text(20, 262, 'EnumSet: one bit per constant', size=13, weight=700)
f.text(20, 280, 'EnumSet.of(SMALL, LARGE)', size=12, fill='mute')
f.cells(20, 292, ['1', '0', '1'], w=74, h=36, col='a', labels=['SMALL', 'MEDIUM', 'LARGE'], hi=(0, 2))
f.lines(260, 306, ['stored in one long:', 'contains is a bit test,', 'union is a bitwise OR'], size=12, gap=18, fill='ink2')

# EnumMap
f.text(470, 262, 'EnumMap: an array indexed by ordinal', size=13, weight=700)
f.text(470, 280, 'cups sold today', size=12, fill='mute')
f.cells(470, 292, ['12', '30', '7'], w=74, h=36, col='k', labels=['SMALL', 'MEDIUM', 'LARGE'])
f.lines(710, 306, ['no hashing at all;', 'always iterates in', 'declaration order'], size=12, gap=18, fill='ink2')
f.text(20, 396, 'Both are faster and smaller than HashSet and HashMap, and print their keys in the order the enum declares them.', size=12, fill='ink2')
f.save('o8-constants')
