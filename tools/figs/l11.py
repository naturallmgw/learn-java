from svg import Fig
f = Fig(900, 340)
f.text(20, 28, 'Annotations are labels in the class file; reflection reads them, and the code they label, at run time', size=14, weight=700, mono=False)
f.rect(20, 54, 300, 200, fill='o', stroke='o', op=.07, r=12)
f.text(36, 80, 'class CoffeeTest', size=13, weight=700)
f.lines(48, 108, ['@Test void brews() {...}', '@Test void pours() {...}', 'void helper() {...}', '@Test @Disabled', 'void grinds() {...}'], size=12.5, gap=26)
f.text(36, 240, 'source, then CoffeeTest.class', size=11.5, fill='mute')
f.box(370, 70, 200, 56, 'Class<?> c', col='a', size=13, sub='CoffeeTest.class')
f.arrow(322, 98, 368, 98)
f.box(370, 150, 200, 56, 'c.getDeclaredMethods()', col='a', size=12, sub='Method objects')
f.arrow(470, 128, 470, 148)
rows = [('brews', '@Test', 'run'), ('pours', '@Test', 'run'), ('helper', '', 'skip'), ('grinds', '@Test @Disabled', 'skip')]
for i, (m, a, act) in enumerate(rows):
    y = 64 + i * 46
    f.rect(620, y, 260, 38, fill='l' if act == 'run' else 'line', stroke='l' if act == 'run' else 'line', op=.12, r=6)
    f.text(632, y + 17, m + '()', size=12.5, weight=700)
    f.text(632, y + 32, a or '(no annotation)', size=11, fill='mute')
    f.text(868, y + 24, act, size=12, anchor='end', fill='l' if act == 'run' else 'mute')
    f.arrow(572, 178, 618, y + 19, stroke='line')
f.rect(20, 276, 860, 52, fill='panel', stroke='line', r=10)
f.text(36, 298, '@Retention(RUNTIME) keeps the annotation in the class file where reflection can see it;', size=12, fill='ink2')
f.text(36, 316, 'SOURCE annotations (like @Override) vanish after javac, CLASS ones stay in the file but not at run time.', size=12, fill='ink2')
f.save('l11-reflect')
