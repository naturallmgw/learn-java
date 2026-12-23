from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Every call has two types: javac checks the variable, the JVM runs the object', size=14, weight=700, mono=False)

# code
f.rect(20, 52, 290, 92, fill='panel', stroke='line', r=8)
f.lines(34, 80, ['PowerUp p = new Shield(3);', 'p.apply(hero);', 'p.strength();'], size=12.5, gap=24)
f.text(300, 128, 'error: not in PowerUp', size=11, fill='bad', anchor='end')

# variable
f.box(326, 64, 150, 68, 'p', col='o', size=15, sub='static type PowerUp')
f.arrow(478, 98, 536, 98)
f.text(507, 90, 'refers to', size=11, fill='mute', anchor='middle')

# object
f.rect(540, 52, 340, 148, fill='o', stroke='o', op=.08, r=10)
f.text(554, 76, 'Shield object on the heap', size=13, weight=700)
f.text(554, 96, 'dynamic type Shield', size=12, fill='mute')
rows = [('apply(Hero)', 'Shield.apply', 'overridden'), ('describe()', 'PowerUp.describe', 'inherited'), ('strength()', 'Shield.strength', 'Shield only')]
for i, (m, body, note) in enumerate(rows):
    y = 108 + i * 28
    f.rect(554, y, 312, 24, fill='panel', stroke='line', r=4)
    f.text(562, y + 16.5, m, size=11.5)
    f.text(652, y + 16.5, body, size=11.5, fill='o')
    f.text(860, y + 16.5, note, size=10.5, fill='mute', anchor='end')

# compile time / run time
f.rect(20, 222, 420, 92, fill='a', stroke='a', op=.07, r=10)
f.text(34, 246, 'javac, at compile time', size=13, weight=700)
f.lines(34, 268, ['Looks only at the static type PowerUp.', 'Does PowerUp have apply(Hero)? Yes: compiles.', 'Does it have strength()? No: compile error.'], size=12, gap=19, fill='ink2')
f.rect(460, 222, 420, 92, fill='k', stroke='k', op=.07, r=10)
f.text(474, 246, 'the JVM, at run time', size=13, weight=700)
f.lines(474, 268, ['Looks at the object p points to: a Shield.', 'Finds the most specific apply: Shield.apply.', 'Runs it. This is dynamic dispatch.'], size=12, gap=19, fill='ink2')
f.arrow(440, 268, 458, 268)

# overload vs override
f.box(20, 332, 420, 54, 'Overloading: same name, other parameters', col='a', size=12.5, sub='javac picks one, from the static types of the arguments', weight=700)
f.box(460, 332, 420, 54, 'Overriding: same signature in a subclass', col='k', size=12.5, sub='the JVM picks one, from the dynamic type of the object', weight=700)
f.save('o6-dispatch')
