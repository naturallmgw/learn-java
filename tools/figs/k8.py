from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'Measure, don\'t guess: pick the tool that answers the question you have', size=14, weight=700, mono=False)
rows = [('Is A faster than B?', 'JMH benchmark', 'warm-up, forks, dead-code protection, error bars', 'a'),
        ('Where does the time go?', 'JFR or async-profiler', 'samples stacks; flame graphs; ~1% overhead', 'k'),
        ('What fills the heap?', 'jcmd GC.class_histogram, heap dump', 'objects per class; who holds them (Eclipse MAT)', 'l'),
        ('Why is it stuck?', 'jcmd Thread.print (thread dump)', 'what every thread is doing; finds deadlocks', 'o'),
        ('Is GC the problem?', 'jstat -gcutil, -Xlog:gc', 'collections, pause time, occupancy over time', 't')]
for i, (q, tool, what, col) in enumerate(rows):
    y = 52 + i * 52
    f.rect(20, y, 230, 42, fill=col, stroke=col, op=.15, r=6); f.text(32, y + 26, q, size=12.5, weight=700)
    f.arrow(252, y + 21, 280, y + 21, stroke='line')
    f.rect(284, y, 290, 42, fill='panel', stroke='line', r=6); f.text(296, y + 26, tool, size=12)
    f.text(590, y + 26, what, size=11, fill='mute')
f.text(20, 318, 'All of these ship with the JDK except JMH (a library) and async-profiler (a separate tool).', size=11.5, fill='ink2')
f.save('k8-tools')
