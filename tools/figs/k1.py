from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'What happens between typing java Main and the first line of main (times from a real run)', size=14, weight=700, mono=False)
stages = [
    ('1 launcher', 'bin/java', ['read the command', 'find the JDK root', 'read lib/jvm.cfg', 'load libjvm.so'], '~2 ms', 'mute'),
    ('2 start HotSpot', 'JNI_CreateJavaVM', ['pick GC, heap size', 'map CDS archive', 'build interpreter', 'start VM threads'], '~10 ms', 'k'),
    ('3 boot the library', 'still CreateJavaVM', ['init java.lang:', 'System, Thread,', 'String, Class', 'boot module layer'], '~6 ms', 'f'),
    ('4 load Main', 'LauncherHelper', ['app class loader', 'finds Main.class', 'verify and link', 'look up main'], '~1 ms', 'a'),
    ('5 run main', 'thread "main"', ['initialise Main', 'call main(args)', 'wait for threads', 'then exit'], 'then your code', 'o'),
]
x0, w, gap = 14, 162, 14
for i, (t, sub, rows, ms, col) in enumerate(stages):
    x = x0 + i * (w + gap)
    f.rect(x, 50, w, 150, fill=col, stroke=col, op=.10, r=10)
    f.text(x + 10, 72, t, size=12.5, weight=700)
    f.text(x + 10, 90, sub, size=11, fill='mute')
    f.lines(x + 10, 114, rows, size=11.5, gap=18, fill='ink2')
    f.text(x + 10, 190, ms, size=11.5, fill='mute', weight=700)
    if i < 4:
        f.arrow(x + w + 1, 125, x + w + gap - 1, 125)

# nested boxes: JDK > runtime > JVM
f.rect(14, 222, 420, 172, fill='panel', stroke='line', r=12)
f.text(28, 244, 'JDK: everything in the download', size=12.5, weight=700)
f.text(28, 262, 'javac  javap  jshell  jcmd  jar  jlink ...', size=11.5, fill='mute')
f.rect(28, 274, 392, 108, fill='f', stroke='f', op=.06, r=10)
f.text(42, 294, 'runtime (what a JRE used to be)', size=12, weight=700)
f.text(42, 311, 'java launcher + class library (lib/modules)', size=11.5, fill='mute')
f.rect(42, 322, 364, 50, fill='k', stroke='k', op=.14, r=8)
f.text(56, 342, 'JVM: lib/server/libjvm.so (HotSpot)', size=12, weight=700)
f.text(56, 360, 'loader, interpreter, JIT, GC, threads', size=11.5, fill='ink2')

# timeline bar
f.text(456, 244, 'one run, 0 to 25 ms of wall-clock time', size=12.5, weight=700)
segs = [(0, 2, 'mute', '1'), (2, 12, 'k', '2'), (12, 18, 'f', '3'), (18, 19.5, 'a', '4'), (19.5, 25, 'o', '5')]
bx, bw = 456, 420
for a, b, col, lab in segs:
    xa, xb = bx + a / 25 * bw, bx + b / 25 * bw
    f.rect(xa, 262, xb - xa, 30, fill=col, stroke=col, op=.30, r=3)
    f.text((xa + xb) / 2, 282, lab, size=11.5, anchor='middle', weight=700)
for t in (0, 5, 10, 15, 20, 25):
    xx = bx + t / 25 * bw
    f.line(xx, 294, xx, 300, stroke='mute')
    f.text(xx, 314, f'{t} ms', size=10.5, fill='mute', anchor='middle')
f.lines(456, 342, ['About 430 classes load before main, almost all', 'from the CDS archive. Hello, World itself takes', 'a fraction of a millisecond.'], size=11.5, gap=17, fill='ink2')
f.save('k1-startup')
