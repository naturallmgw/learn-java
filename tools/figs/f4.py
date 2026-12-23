from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'Three loop shapes: where the test sits decides how often the body runs', size=14, weight=700, mono=False)
BW, BH = 156, 34
def b(cx, y, label, col):
    f.box(cx - BW / 2, y, BW, BH, label, col=col, size=12.5)
def down(cx, y1, y2, lab=None):
    f.arrow(cx, y1, cx, y2 - 2)
    if lab: f.text(cx + 6, (y1 + y2) / 2 + 4, lab, size=11, fill='ok')
def back(cx, yfrom, yto, lab=None):
    f.path(f'M{cx - BW / 2} {yfrom + BH / 2} H{cx - BW / 2 - 24} V{yto + BH / 2} H{cx - BW / 2 - 3}', stroke='mute', arrow=True)
def out(cx, yfrom, yexit, lab='false'):
    f.path(f'M{cx + BW / 2} {yfrom + BH / 2} H{cx + BW / 2 + 24} V{yexit + BH / 2} H{cx + BW / 2 + 3}', stroke='bad', arrow=True)
    f.text(cx + BW / 2 + 19, yfrom + BH + 15, lab, size=11, fill='bad', anchor='end')
EXIT = 330
panels = [(20, 'while (test) body', 'runs 0 or more times'), (315, 'do body while (test);', 'runs 1 or more times'),
          (610, 'for (init; test; update) body', 'counting loops')]
for x0, code, note in panels:
    f.rect(x0, 42, 270, 340, fill='panel', stroke='line', op=.5, r=10)
    f.text(x0 + 12, 64, code, size=12, weight=700)
    f.text(x0 + 12, 82, note, size=11, fill='mute')
# while
cx = 20 + 145
b(cx, 122, 'test', 'gold'); b(cx, 192, 'body', 'f'); b(cx, EXIT, 'after the loop', 'ok')
down(cx, 156, 192, 'true'); back(cx, 192, 122); out(cx, 122, EXIT)
# do while
cx = 315 + 145
b(cx, 122, 'body', 'f'); b(cx, 192, 'test', 'gold'); b(cx, EXIT, 'after the loop', 'ok')
down(cx, 156, 192); back(cx, 192, 122)
f.text(cx - 104, 116, 'true', size=11, fill='ok')
out(cx, 192, EXIT)
# for
cx = 610 + 145
b(cx, 100, 'init (once)', 'u'); b(cx, 152, 'test', 'gold'); b(cx, 204, 'body', 'f'); b(cx, 256, 'update', 'u')
b(cx, EXIT, 'after the loop', 'ok')
down(cx, 134, 152); down(cx, 186, 204, 'true'); down(cx, 238, 256); back(cx, 256, 152); out(cx, 152, EXIT)
f.text(20, 400, 'break jumps straight to after the loop.  continue skips the rest of the body: to the test, or to the update in a for.', size=11.5, fill='ink2')
f.save('f4-loops')
