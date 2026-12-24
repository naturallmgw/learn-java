from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'One program, four ways to ship it (sizes from the real builds in this lesson)', size=14, weight=700, mono=False)
rows = [('JAR', '2 KB', 'needs Java 25 installed', 'java -jar tipcalc-1.2.0.jar', 'mute', 2),
        ('jlink runtime', '42 MB', 'own trimmed Java, only java.base', 'runtime/bin/tipcalc', 'c', 70),
        ('jpackage .deb', '20 MB file', 'installs to /opt/tipcalc like any app', 'sudo dpkg -i tipcalc_1.2.0_amd64.deb', 'a', 55),
        ('container image', '79 MB', 'the runtime on Alpine Linux', 'docker run tipcalc:1.2.0 2400 10 4', 'k', 110)]
for i, (name, size, note, cmd, col, w) in enumerate(rows):
    y = 54 + i * 62
    f.text(20, y + 20, name, size=12.5, weight=700)
    f.rect(170, y + 4, w * 2.4, 24, fill=col, stroke=col, op=.35, r=4)
    f.text(180 + w * 2.4, y + 21, size, size=12)
    f.text(170, y + 46, note + ':  ' + cmd, size=10.5, fill='mute')
f.text(20, 316, 'jdeps finds the modules a JAR needs; jlink builds a runtime of just those; jpackage wraps it as an installer.', size=11.5, fill='ink2', mono=False)
f.save('t6-shipping')
