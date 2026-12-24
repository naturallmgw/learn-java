from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'Inside Main.class: a fixed layout, and methods made of stack instructions', size=14, weight=700, mono=False)
rows = [('magic', 'CA FE BA BE'), ('version', '69 = Java 25'), ('constant pool', 'names, types, strings, numbers'),
        ('access, this, super', 'public class Main extends Object'), ('interfaces', ''), ('fields', 'name, type, flags'),
        ('methods', 'each with a Code attribute'), ('attributes', 'SourceFile, records, ...')]
for i, (k, v) in enumerate(rows):
    y = 54 + i * 34
    f.rect(20, y, 360, 28, fill='k' if k in ('constant pool', 'methods') else 'panel', stroke='k' if k in ('constant pool', 'methods') else 'line', op=.15 if k in ('constant pool', 'methods') else 1, r=5)
    f.text(32, y + 18, k, size=12, weight=700)
    f.text(190, y + 18, v, size=11, fill='mute')
f.text(420, 64, 'static int add(int a, int b) { return a + b; }', size=12, weight=700)
steps = [('iload_0', ['a'], 'push local 0'), ('iload_1', ['a', 'b'], 'push local 1'), ('iadd', ['a+b'], 'pop two, push sum'), ('ireturn', [], 'pop and return it')]
for i, (ins, stack, note) in enumerate(steps):
    x = 420 + i * 118
    f.text(x, 96, ins, size=12, weight=700, fill='k')
    f.text(x, 112, note, size=10, fill='mute')
    for j, v in enumerate(stack):
        f.rect(x, 230 - j * 30, 90, 26, fill='a', stroke='a', op=.2, r=4)
        f.text(x + 45, 247 - j * 30, v, size=12, anchor='middle')
    f.line(x - 4, 258, x + 94, 258, stroke='line')
f.text(420, 280, 'operand stack after each instruction', size=11, fill='mute')
f.text(420, 312, 'locals: slot 0 = a, slot 1 = b      max stack 2, max locals 2', size=12, fill='ink2')
f.text(420, 336, 'every value is pushed, worked on, popped: no registers', size=12, fill='ink2')
f.save('k2-bytecode')
