from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'From Main.java to a running program: javac compiles once, the JVM runs it anywhere', size=14, weight=700, mono=False)
stages = [
    (20, 'Main.java', 'source you write', 'o'),
    (200, 'javac', 'the compiler', 'f'),
    (380, 'Main.class', 'bytecode + constant pool', 'a'),
    (560, 'JVM', 'loads, verifies, runs', 'k'),
    (740, 'Output', 'your terminal', 'l'),
]
for x, t, sub, col in stages:
    f.box(x, 60, 140, 64, t, col=col, size=14, sub=sub)
for i in range(4):
    x = stages[i][0] + 142
    f.arrow(x, 92, x + 54, 92)
f.text(270, 150, 'javac Main.java', size=11.5, fill='mute', anchor='middle')
f.text(630, 150, 'java Main', size=11.5, fill='mute', anchor='middle')
# inside the JVM
f.rect(470, 172, 410, 136, fill='k', stroke='k', op=.06, r=12, dash='5 4')
f.text(482, 194, 'inside the JVM', size=12, weight=700)
parts = [(482, 'class loader', 'finds Main.class'), (612, 'interpreter', 'runs bytecode now'), (742, 'JIT compiler', 'hot code to x64/ARM')]
for x, t, s in parts:
    f.box(x, 208, 124, 54, t, col='k', size=12, sub=s, fill_op=.14)
f.arrow(607, 235, 611, 235); f.arrow(737, 235, 741, 235)
f.text(482, 290, 'One .class file runs on Windows, macOS and Linux, on Intel or ARM.', size=11.5, fill='mute')
f.path('M630 124 C 630 150, 640 160, 650 172', stroke='mute', arrow=False, dash='4 3')
f.lines(20, 200, ['Main.class is not machine code.', 'It is bytecode: compact instructions', 'for a stack machine, the same on', 'every computer. The JVM turns it', 'into real machine code as it runs.'], size=12.5, fill='ink2')
f.save('f1-pipeline')
