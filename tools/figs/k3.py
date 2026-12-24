from svg import Fig
f = Fig(900, 350)
f.text(20, 28, 'A class\'s life: found by a class loader, linked, initialised once, on first real use', size=14, weight=700, mono=False)
stages = [('load', 'find the bytes,\nmake a Class object', 'k'), ('verify', 'check the bytecode\nis safe', 'k'), ('prepare', 'static fields get\ndefault values', 'k'),
          ('resolve', 'symbolic names become\nreal references (lazily)', 'k'), ('initialise', 'run static {} blocks\nand field initialisers', 'a')]
for i, (t, d, col) in enumerate(stages):
    x = 20 + i * 172
    f.rect(x, 52, 156, 82, fill=col, stroke=col, op=.15, r=8)
    f.text(x + 12, 74, t, size=13, weight=700)
    f.lines(x + 12, 96, d.split('\n'), size=11, fill='ink2', gap=16)
    if i < 4: f.arrow(x + 158, 92, x + 170, 92, stroke='line')
f.text(194, 150, 'linking', size=11, fill='mute'); f.line(192, 140, 670, 140, stroke='line')
f.text(20, 190, 'class loaders ask their parent first (delegation):', size=12.5, weight=700)
loaders = [('bootstrap', 'java.lang.*, java.util.* (java.base)', 'built into the JVM; shows as null'),
           ('platform', 'java.sql, java.net.http, ...', 'other JDK modules'),
           ('app (system)', 'your classes and jars on the classpath', 'ClassLoader.getSystemClassLoader()'),
           ('your own', 'plugins, hot reload, app servers', 'extends ClassLoader')]
for i, (n, w, d) in enumerate(loaders):
    y = 204 + i * 34
    f.rect(20 + i * 24, y, 270, 28, fill='l', stroke='l', op=.15, r=6)
    f.text(32 + i * 24, y + 18, n, size=12, weight=700)
    f.text(330, y + 18, w, size=11.5, fill='ink2')
    f.text(640, y + 18, d, size=11, fill='mute')
f.save('k3-loading')
