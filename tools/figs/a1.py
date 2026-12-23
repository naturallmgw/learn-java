from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Threads share one heap but each has its own stack, so two threads can trample the same field', size=14, weight=700, mono=False)
# left: the process
f.rect(20, 46, 420, 340, fill='panel', stroke='line', r=12)
f.text(36, 70, 'one JVM process', size=12.5, weight=700)
# heap
f.rect(36, 82, 388, 92, fill='a', stroke='a', op=.08, r=8)
f.text(48, 102, 'heap: shared by every thread', size=12, weight=700, fill='a')
f.box(48, 114, 110, 46, 'Main.count', col='a', size=12, sub='static int = 5')
f.box(170, 114, 110, 46, 'Order', col='a', size=12, sub='object')
f.box(292, 114, 120, 46, 'ArrayList', col='a', size=12, sub='object')
# stacks
names = [('main', 48), ('rafi', 184), ('ana', 320)]
for n, x in names:
    f.rect(x, 194, 104, 150, fill='u', stroke='u', op=.07, r=8)
    f.text(x + 52, 214, n, size=12.5, weight=700, anchor='middle', fill='u')
    f.text(x + 52, 232, 'own stack', size=10.5, anchor='middle', fill='mute')
    f.cells(x + 8, 244, ['frame'], w=88, h=26, col='u', size=11)
    f.cells(x + 8, 274, ['frame'], w=88, h=26, col='u', size=11, hi=(0,))
    f.text(x + 52, 320, 'own PC', size=10.5, anchor='middle', fill='mute')
    f.text(x + 52, 336, 'locals', size=10.5, anchor='middle', fill='mute')
f.arrow(236, 192, 118, 163, stroke='bad')
f.arrow(372, 192, 138, 163, stroke='bad')
f.text(36, 370, 'Locals: private, on a stack. Fields: shared, on the heap.', size=11.5, fill='ink2')
# right: lost update timeline
f.text(470, 70, 'count++ is three steps, and threads interleave them', size=12.5, weight=700)
f.text(470, 100, 'time', size=11, fill='mute')
f.arrow(510, 96, 870, 96, stroke='mute')
f.text(470, 136, 'rafi', size=12.5, weight=700, fill='u')
f.text(470, 196, 'ana', size=12.5, weight=700, fill='o')
steps_r = [(510, 'read 5'), (600, '5+1=6'), (790, 'write 6')]
steps_a = [(555, 'read 5'), (645, '5+1=6'), (735, 'write 6')]
for x, t in steps_r:
    f.box(x, 116, 82, 30, t, col='u', size=11.5, weight=400)
for x, t in steps_a:
    f.box(x, 176, 82, 30, t, col='o', size=11.5, weight=400)
f.rect(470, 230, 410, 74, fill='bad', stroke='bad', op=.07, r=8)
f.lines(484, 254, ['Two increments ran, but count went 5 -> 6.', "Ana's write was overwritten: a lost update."], size=12, fill='ink')
f.text(484, 292, 'Nothing crashed. The answer is only quietly wrong.', size=11.5, fill='mute')
f.lines(470, 332, ['start() makes a new thread with a new stack.', 'join() waits until that thread has finished.', 'After join, the main thread sees all its writes.'], size=11.5, fill='ink2')
f.save('a1-threads')
