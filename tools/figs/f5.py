from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Every call gets its own stack frame, and every argument is passed as a copy', size=14, weight=700, mono=False)
# left: call stack for factorial(4)
f.text(30, 60, 'The call stack during factorial(4)', size=12.5, weight=700)
frames = [('main', 'answer = ?', 'k'), ('factorial', 'n = 4', 'f'), ('factorial', 'n = 3', 'f'), ('factorial', 'n = 2', 'f'), ('factorial', 'n = 1', 'f')]
rets = [None, 'returns 4 * 6 = 24', 'returns 3 * 2 = 6', 'returns 2 * 1 = 2', 'returns 1 (base case)']
y0 = 330
for i, (name, loc, col) in enumerate(frames):
    y = y0 - i * 50
    f.rect(40, y, 210, 42, fill=col, stroke=col, op=.13 if i < 4 else .3, r=6)
    f.text(52, y + 18, name, size=12.5, weight=700)
    f.text(52, y + 34, loc, size=12, fill='ink2')
    if rets[i]:
        f.path(f'M252 {y + 28} C 282 {y + 32}, 282 {y + 60}, 255 {y + 64}', stroke='ok', arrow=True)
        f.text(290, y + 51, rets[i], size=11.5, fill='ok')
f.text(40, 108, 'top: the frame running now', size=11, fill='mute')
f.text(40, 390, 'bottom: main, where the program began', size=11, fill='mute')
f.line(455, 45, 455, 390, stroke='line')
# right: pass by value
f.text(475, 60, 'A primitive: the value is copied', size=12.5, weight=700)
f.box(475, 72, 180, 50, 'main', col='k', size=12, sub='price = 300', weight=700)
f.box(695, 72, 185, 50, 'addTip(price)', col='f', size=12, sub='price = 300, then 345', weight=700)
f.arrow(657, 97, 693, 97, stroke='mute')
f.text(675, 140, 'main still has 300 afterwards', size=11.5, fill='mute', anchor='middle')
f.text(475, 182, 'A reference: the arrow is copied, not the array', size=12.5, weight=700)
f.box(475, 196, 180, 50, 'main', col='k', size=12, sub='cups = (ref)', weight=700)
f.box(475, 286, 180, 50, 'fill(cups)', col='f', size=12, sub='cups = (ref copy)', weight=700)
f.text(695, 212, 'the heap', size=11.5, fill='mute')
f.cells(695, 238, ['5', '5', '5'], w=46, h=34, col='a')
f.text(695, 292, 'was 2 0 1 before fill', size=11.5, fill='mute')
f.path('M655 221 C 680 221, 680 250, 693 252', stroke='a', arrow=True)
f.path('M655 311 C 680 311, 680 266, 693 262', stroke='a', arrow=True)
f.lines(695, 318, ['Both arrows reach one array,', 'so main sees the change.', 'Pointing cups at a new array', 'inside fill would not.'], size=11.5, fill='ink2', gap=16)
f.save('f5-calls')
