from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'Gradle builds a graph of tasks, then runs only the ones whose inputs or outputs changed', size=14, weight=700, mono=False)
pos = {'compileJava': (20, 60), 'processResources': (20, 120), 'classes': (200, 90), 'jar': (360, 60), 'compileTestJava': (360, 130),
       'test': (520, 130), 'assemble': (520, 60), 'check': (660, 130), 'build': (780, 95)}
edges = [('compileJava', 'classes'), ('processResources', 'classes'), ('classes', 'jar'), ('classes', 'compileTestJava'),
         ('compileTestJava', 'test'), ('jar', 'assemble'), ('test', 'check'), ('assemble', 'build'), ('check', 'build')]
W = {'compileJava': 130, 'processResources': 150, 'classes': 100, 'jar': 80, 'compileTestJava': 140, 'test': 80, 'assemble': 100, 'check': 80, 'build': 90}
for a, b in edges:
    xa, ya = pos[a]; xb, yb = pos[b]
    f.arrow(xa + W[a], ya + 15, xb, yb + 15)
for t, (x, y) in pos.items():
    col = 'a' if t == 'build' else 'c'
    f.rect(x, y, W[t], 30, fill=col, stroke=col, op=.2, r=6); f.text(x + W[t] / 2, y + 20, t, size=11.5, anchor='middle')
f.text(20, 200, 'Up-to-date checking', size=13, weight=700, mono=False)
f.rect(20, 214, 220, 70, fill='panel', stroke='line', r=6); f.lines(32, 236, ['inputs: src/main/java/**', 'hash 5120e383...'], size=11.5, gap=20)
f.arrow(242, 249, 300, 249)
f.rect(302, 224, 150, 50, fill='k', stroke='k', op=.2, r=6); f.text(377, 254, 'compileJava', size=12, anchor='middle', weight=700)
f.arrow(454, 249, 512, 249)
f.rect(514, 214, 200, 70, fill='panel', stroke='line', r=6); f.lines(526, 236, ['outputs: build/classes', 'still there?'], size=11.5, gap=20)
f.text(730, 240, 'same inputs and', size=11.5, fill='mute', mono=False); f.text(730, 258, 'outputs present:', size=11.5, fill='mute', mono=False)
f.text(730, 276, 'UP-TO-DATE, skipped', size=11.5, weight=700, mono=False)
f.text(20, 316, 'The script, build.gradle.kts, is Kotlin code that configures this graph; it doesn\'t run the steps itself.', size=11.5, fill='ink2', mono=False)
f.save('t2-gradle')
