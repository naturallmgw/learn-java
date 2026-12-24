from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'Design patterns: named, reusable shapes for code that has to change in a particular way', size=14, weight=700, mono=False)
groups = [('create objects', 'o', ['Builder', 'Static factory', 'Singleton (enum)'], 'when construction is complicated'),
          ('arrange objects', 'l', ['Decorator', 'Adapter', 'Composite'], 'when you wrap or join objects'),
          ('share behaviour', 'a', ['Strategy', 'Observer', 'Command', 'Template method'], 'when behaviour must vary')]
for i, (title, col, items, note) in enumerate(groups):
    x = 20 + i * 292
    f.rect(x, 54, 276, 196, fill=col, stroke=col, op=.12, r=10)
    f.text(x + 16, 80, title, size=13, weight=700)
    f.text(x + 16, 100, note, size=11, fill='mute')
    for j, it in enumerate(items):
        f.rect(x + 16, 114 + j * 32, 244, 26, fill='panel', stroke='line', r=6)
        f.text(x + 28, 131 + j * 32, it, size=12)
f.text(20, 280, 'Modern Java makes several of them small: a Strategy or Command is often just a lambda, a Singleton an enum,', size=12, fill='ink2')
f.text(20, 302, 'a value object a record. Reach for a pattern when the problem it solves is actually in front of you.', size=12, fill='ink2')
f.save('a8-patterns')
