from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'A package name is a folder path: source, classes and JAR all keep the same shape', size=14, weight=700, mono=False)

def tree(x, y, title, rows, col, w=250, h=170):
    f.rect(x, y, w, h, fill=col, stroke=col, op=.07, r=10)
    f.text(x + 12, y + 22, title, size=12.5, weight=700)
    for i, (indent, t, kind) in enumerate(rows):
        fill = {'d': 'ink2', 'f': 'ink', 'm': 'gold'}[kind]
        f.text(x + 14 + indent * 16, y + 46 + i * 17, t, size=11.5, fill=fill, weight=700 if kind == 'm' else 400)

tree(20, 52, 'src/   (what you write)', [
    (0, 'com/beanbar/', 'd'), (1, 'app/', 'd'), (2, 'Main.java', 'f'),
    (1, 'menu/', 'd'), (2, 'Drink.java', 'f'), (2, 'Menu.java', 'f'),
    (1, 'util/', 'd'), (2, 'Money.java', 'f')], 'f')
tree(325, 52, 'out/   (javac -d out)', [
    (0, 'com/beanbar/', 'd'), (1, 'app/', 'd'), (2, 'Main.class', 'f'),
    (1, 'menu/', 'd'), (2, 'Drink.class', 'f'), (2, 'Menu.class', 'f'),
    (1, 'util/', 'd'), (2, 'Money.class', 'f')], 'a')
tree(620, 52, 'cafe.jar   (a zip file)', [
    (0, 'META-INF/MANIFEST.MF', 'm'), (1, 'Main-Class: com.beanbar.app.Main', 'm'),
    (0, 'com/beanbar/app/Main.class', 'f'), (0, 'com/beanbar/menu/...', 'f'),
    (0, 'com/beanbar/util/Money.class', 'f')], 'k', w=270)
f.arrow(272, 137, 323, 137); f.text(297, 128, 'javac', size=11, anchor='middle', fill='mute')
f.arrow(577, 137, 618, 137); f.text(597, 128, 'jar', size=11, anchor='middle', fill='mute')
f.text(620, 246, 'java -jar cafe.jar reads Main-Class', size=11.5, fill='mute')

# package line
f.rect(20, 262, 860, 40, fill='panel', stroke='line', r=8)
f.text(36, 287, 'package com.beanbar.menu;', size=12.5, weight=700, fill='f')
f.text(260, 287, 'must live in .../com/beanbar/menu/ and its full name is com.beanbar.menu.Menu', size=12, fill='ink2')

# classpath search
f.text(20, 330, 'java -cp out:lib/money.jar com.beanbar.app.Main', size=12.5, weight=700)
f.text(20, 350, 'The JVM turns the name into com/beanbar/app/Main.class and looks for it in each classpath entry, in order:', size=11.5, fill='ink2')
f.box(20, 362, 150, 30, 'out/', col='a', size=12)
f.arrow(172, 377, 206, 377)
f.box(208, 362, 170, 30, 'lib/money.jar', col='k', size=12)
f.arrow(380, 377, 414, 377)
f.text(420, 382, 'not found anywhere: ClassNotFoundException', size=12, fill='bad')
f.save('f9-packages')
