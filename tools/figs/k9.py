from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'One small menu program, four ways to start it (median of 20 runs, same machine)', size=14, weight=700, mono=False)
rows = [('java -Xshare:off', 112, 51, 'mute', 'every JDK class read, checked and parsed from scratch'),
        ('java (default CDS)', 65, 48, 'c', "JDK classes mapped ready-made from the JDK's archive"),
        ('java -XX:AOTCache', 48, 44, 'a', 'app classes too, already linked, plus lambdas and profiles'),
        ('native-image', 5, 14, 'k', 'compiled ahead of time to machine code; no JVM at all')]
x0, scale = 210, 3.4
for i, (name, ms, mb, col, note) in enumerate(rows):
    y = 60 + i * 64
    f.text(20, y + 20, name, size=12.5, weight=700)
    f.rect(x0, y + 4, max(ms * scale, 4), 24, fill=col, stroke=col, op=.35, r=4)
    f.text(x0 + max(ms * scale, 4) + 8, y + 21, f'{ms} ms · {mb} MB', size=12)
    f.text(x0, y + 46, note, size=11, fill='mute', mono=False)
f.line(x0, 52, x0, 312, stroke='line')
f.text(20, 340, 'Time is the whole run, start to exit. Memory is the peak resident size. Bigger programs gain more from the AOT cache.', size=11.5, fill='ink2', mono=False)
f.save('k9-startup')
