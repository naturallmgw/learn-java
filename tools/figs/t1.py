from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'mvn package runs every phase up to package, in order; plugins do the work of each phase', size=14, weight=700, mono=False)
phases = [('validate', ''), ('compile', 'compiler:compile'), ('test-compile', 'compiler:testCompile'), ('test', 'surefire:test'),
          ('package', 'jar:jar, shade:shade'), ('verify', 'failsafe, checks'), ('install', 'install:install'), ('deploy', 'deploy:deploy')]
w = 104
for i, (p, g) in enumerate(phases):
    x = 20 + i * (w + 6)
    on = i <= 4
    f.rect(x, 50, w, 40, fill='a' if on else 'panel', stroke='a' if on else 'line', op=.25 if on else 1, r=6)
    f.text(x + w / 2, 75, p, size=12, anchor='middle', weight=700)
    if g: f.text(x + w / 2, 108, g, size=9.5, anchor='middle', fill='mute')
f.text(20, 142, 'mvn package', size=12, weight=700); f.line(110, 138, 20 + 5 * (w + 6) - 6, 138, stroke='a', sw=2)
f.text(20, 162, 'mvn install also copies the JAR to ~/.m2/repository, where other projects on this computer can find it', size=11, fill='mute', mono=False)
# layout
f.text(20, 200, 'The standard layout Maven expects', size=13, weight=700, mono=False)
f.lines(20, 222, ['menu-tool/', '  pom.xml', '  src/main/java/cafe/MenuTool.java', '  src/main/resources/', '  src/test/java/cafe/MenuToolTest.java', '  target/   (everything Maven builds)'], size=11.5, gap=17)
f.text(470, 200, 'Coordinates name every artifact', size=13, weight=700, mono=False)
f.rect(470, 212, 410, 34, fill='panel', stroke='line', r=6); f.text(482, 234, 'com.google.code.gson : gson : 2.13.2', size=12.5)
f.text(482, 266, 'groupId           artifactId   version', size=11, fill='mute')
f.text(470, 300, 'found in Maven Central, cached in ~/.m2/repository', size=11, fill='mute', mono=False)
f.save('t1-maven')
