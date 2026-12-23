from svg import Fig
f = Fig(900, 350)
f.text(20, 28, 'A module says what it needs (requires) and what others may use (exports); everything else stays inside', size=14, weight=700, mono=False)
def mod(x, y, w, h, name, col, pkgs):
    f.rect(x, y, w, h, fill=col, stroke=col, op=.08, r=12)
    f.text(x + 14, y + 24, 'module ' + name, size=13, weight=700)
    for i, (p, exp) in enumerate(pkgs):
        yy = y + 40 + i * 40
        f.rect(x + 14, yy, w - 28, 30, fill=col if exp else 'none', stroke=col, op=.18 if exp else 1, r=6, dash=None if exp else '4 3')
        f.text(x + 26, yy + 20, p, size=12.5)
        f.text(x + w - 24, yy + 20, 'exported' if exp else 'hidden', size=11, anchor='end', fill='ink' if exp else 'mute')
mod(20, 60, 300, 130, 'cafe.app', 'u', [('cafe.app', False)])
mod(400, 60, 300, 140, 'cafe.menu', 'l', [('cafe.menu', True), ('cafe.menu.internal', False)])
f.box(760, 60, 120, 50, 'java.base', col='k', size=12.5, sub='always there')
f.box(760, 130, 120, 50, 'java.logging', col='k', size=12, sub='a JDK module')
f.arrow(322, 110, 398, 116); f.text(332, 102, 'requires', size=11, fill='mute')
f.arrow(322, 160, 758, 155, stroke='line'); f.text(470, 236, '', size=1)
f.arrow(702, 110, 758, 86, stroke='line')
f.text(332, 176, 'requires java.logging', size=11, fill='mute')
f.line(322, 132, 412, 172, stroke='bad', sw=2, dash='4 3'); f.text(330, 210, 'cafe.app cannot import cafe.menu.internal', size=11.5, fill='bad')
f.rect(20, 252, 860, 84, fill='panel', stroke='line', r=10)
f.lines(36, 276, ['module-info.java:  module cafe.menu { exports cafe.menu; }      module cafe.app { requires cafe.menu; requires java.logging; }',
                  'javac and java check these at compile time AND at run time; a missing module stops the program before main.',
                  'jlink copies only the modules the app needs into a small runtime of its own.'], size=11.5, fill='ink2', gap=20)
f.save('l12-modules')
