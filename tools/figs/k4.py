from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'Where things live: a stack per thread, one shared heap, and memory outside the heap', size=14, weight=700, mono=False)
# stacks
for t in range(2):
    x = 20 + t * 150
    f.text(x, 58, f'thread {t+1} stack', size=12, weight=700)
    frames = ['main', 'serve', 'price'] if t == 0 else ['run', 'brew']
    for i, fr in enumerate(frames):
        y = 200 - i * 44
        f.rect(x, y, 130, 38, fill='a', stroke='a', op=.15, r=5)
        f.text(x + 8, y + 16, fr + '()', size=11.5, weight=700)
        f.text(x + 8, y + 31, 'locals, operands', size=10, fill='mute')
f.text(20, 262, 'one frame per call; freed on return', size=11, fill='mute')
# heap
f.rect(330, 50, 330, 230, fill='l', stroke='l', op=.08, r=10)
f.text(344, 72, 'heap (shared by all threads, garbage collected)', size=12, weight=700)
objs = [(350, 92, 'Order'), (470, 92, 'String'), (580, 92, 'byte[]'), (350, 170, 'ArrayList'), (470, 170, 'Object[]'), (580, 170, 'Order')]
for x, y, n in objs:
    f.rect(x, y, 66, 40, fill='panel', stroke='line', r=5)
    f.text(x + 33, y + 25, n, size=11, anchor='middle')
f.arrow(150, 120, 348, 110, stroke='line'); f.arrow(416, 112, 468, 112, stroke='line'); f.arrow(536, 112, 578, 112, stroke='line')
f.arrow(416, 190, 468, 190, stroke='line'); f.arrow(536, 190, 578, 190, stroke='line')
f.text(344, 250, 'young: new objects  |  old: survivors', size=11, fill='mute')
# off heap
f.rect(690, 50, 190, 230, fill='k', stroke='k', op=.10, r=10)
f.text(704, 72, 'outside the heap', size=12, weight=700)
f.lines(704, 98, ['metaspace:', '  class metadata', 'code cache:', '  JIT machine code', 'thread stacks', 'direct buffers', 'GC bookkeeping'], size=11, fill='ink2', gap=19)
# layout
f.text(20, 300, 'an Order object (record Order(String drink, int qty, boolean hot)), 24 bytes:', size=12, weight=700)
parts = [('mark word', 8, 'k'), ('class ptr', 4, 'k'), ('drink ref', 4, 'a'), ('qty', 4, 'a'), ('hot', 1, 'a'), ('pad', 3, 'line')]
x = 20
for name, n, col in parts:
    w = n * 28
    f.rect(x, 314, w, 30, fill=col, stroke=col if col != 'line' else 'line', op=.18, r=3)
    f.text(x + w / 2, 333, name, size=10.5, anchor='middle')
    f.text(x + w / 2, 360, f'{n}', size=10, anchor='middle', fill='mute')
    x += w
f.text(x + 16, 333, 'header 12 bytes, fields 9, padded to a multiple of 8', size=11, fill='mute')
f.save('k4-memory')
