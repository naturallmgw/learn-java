from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Generics are checked by javac, then erased: the JVM sees one class with Object inside', size=14, weight=700, mono=False)
# left: what you write
f.rect(20, 48, 260, 196, fill='l', stroke='l', op=.06, r=12, dash='5 4')
f.text(34, 70, 'what you write', size=12, weight=700)
f.box(36, 84, 228, 44, 'Stack<String>', col='l', size=13, sub='push("latte") ok')
f.box(36, 138, 228, 44, 'Stack<Integer>', col='l', size=13, sub='push(42) ok')
f.box(36, 192, 228, 40, 'push("x") on Stack<Integer>', col='bad', size=11.5, weight=400)
# middle: javac
f.box(330, 110, 200, 74, 'javac', col='f', size=15, sub='checks every use')
f.arrow(282, 147, 326, 147)
f.text(430, 208, 'compile error here,', size=11.5, fill='bad', anchor='middle')
f.text(430, 224, 'not a crash later', size=11.5, fill='bad', anchor='middle')
f.path('M266 212 C 300 214, 330 214, 360 214', stroke='bad', arrow=True, dash='4 3')
f.arrow(532, 147, 576, 147)
# right: run time
f.rect(580, 48, 300, 196, fill='a', stroke='a', op=.06, r=12, dash='5 4')
f.text(594, 70, 'what the JVM runs', size=12, weight=700)
f.box(596, 84, 268, 64, 'one Stack.class', col='a', size=13, sub='Object[] items; Object pop()')
f.lines(596, 172, ['javac adds the casts for you:', 'String s = (String) st.pop();', 'Stack<String> and Stack<Integer>', 'share it: same getClass()'], size=11.5, fill='ink2')
# bottom: PECS
f.rect(20, 262, 860, 124, fill='panel', stroke='line', r=12)
f.text(34, 286, 'Wildcards: PECS, producer extends, consumer super', size=12.5, weight=700)
f.box(36, 300, 400, 72, 'List<? extends Number>', col='u', size=13, sub='a producer: read Numbers out, add nothing')
f.box(462, 300, 400, 72, 'List<? super Integer>', col='o', size=13, sub='a consumer: put Integers in, read Objects')
f.save('l1-erasure')
