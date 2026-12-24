from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'Garbage = anything no longer reachable from a root. Most objects die young, so the heap is split by age.', size=14, weight=700, mono=False)
f.rect(20, 50, 150, 150, fill='a', stroke='a', op=.12, r=8)
f.text(34, 72, 'roots', size=12.5, weight=700)
f.lines(34, 96, ['local variables', 'static fields', 'thread objects', 'JNI references'], size=11, fill='ink2', gap=20)
live = [(230, 60, 'A'), (330, 60, 'B'), (230, 130, 'C'), (330, 130, 'D')]
dead = [(450, 60, 'E'), (450, 130, 'F'), (540, 95, 'G')]
for x, y, n in live:
    f.rect(x, y, 60, 40, fill='l', stroke='l', op=.25, r=6); f.text(x + 30, y + 25, n, size=13, anchor='middle', weight=700)
for x, y, n in dead:
    f.rect(x, y, 60, 40, fill='panel', stroke='line', r=6); f.text(x + 30, y + 25, n, size=13, anchor='middle', fill='mute')
f.arrow(172, 90, 228, 80, stroke='ink2'); f.arrow(290, 80, 328, 80, stroke='ink2'); f.arrow(172, 150, 228, 150, stroke='ink2'); f.arrow(290, 150, 328, 150, stroke='ink2')
f.arrow(510, 80, 540, 105, stroke='line'); f.arrow(480, 100, 480, 128, stroke='line'); f.arrow(538, 120, 512, 140, stroke='line')
f.text(230, 222, 'reachable: kept', size=11.5, fill='ink2'); f.text(450, 222, 'unreachable (even in a cycle): freed', size=11.5, fill='mute')
# generations
f.text(20, 262, 'a generational heap:', size=12.5, weight=700)
f.rect(20, 274, 220, 50, fill='a', stroke='a', op=.15, r=6); f.text(30, 296, 'young: eden + survivors', size=12, weight=700); f.text(30, 314, 'collected often, quickly', size=10.5, fill='mute')
f.arrow(242, 299, 290, 299, stroke='line'); f.text(244, 290, 'survives', size=10, fill='mute')
f.rect(292, 274, 330, 50, fill='k', stroke='k', op=.15, r=6); f.text(302, 296, 'old: long-lived objects', size=12, weight=700); f.text(302, 314, 'collected rarely; this is where long pauses come from', size=10.5, fill='mute')
f.text(650, 280, 'G1: regions, short pauses', size=11, fill='ink2'); f.text(650, 300, 'ZGC: concurrent, pauses < 1 ms', size=11, fill='ink2'); f.text(650, 320, 'Serial, Parallel: stop the world', size=11, fill='ink2')
f.save('k5-gc')
