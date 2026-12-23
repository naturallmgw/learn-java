from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'Optional is a box that holds one value or nothing, and makes you decide what to do when it is empty', size=14, weight=700, mono=False)
# two boxes
f.rect(20, 54, 250, 110, fill='l', stroke='l', op=.1, r=12)
f.text(36, 80, 'Optional.of("latte")', size=12.5, weight=700)
f.rect(60, 96, 170, 44, fill='l', stroke='l', op=.22, r=8); f.text(145, 123, '"latte"', size=13, anchor='middle')
f.rect(20, 184, 250, 110, fill='o', stroke='o', op=.08, r=12, dash='6 4')
f.text(36, 210, 'Optional.empty()', size=12.5, weight=700)
f.rect(60, 226, 170, 44, fill='none', stroke='o', op=1, r=8, dash='4 4'); f.text(145, 253, 'nothing', size=13, anchor='middle', fill='mute')
ops = [('.map(String::toUpperCase)', '"LATTE"', 'empty'),
       ('.filter(s -> s.length() > 3)', '"latte"', 'empty'),
       ('.orElse("tea")', '"latte"', '"tea"'),
       ('.orElseGet(() -> brew())', '"latte"', 'brew() runs'),
       ('.orElseThrow()', '"latte"', 'throws')]
f.text(320, 66, 'call', size=12, fill='mute'); f.text(640, 66, 'full gives', size=12, fill='mute'); f.text(770, 66, 'empty gives', size=12, fill='mute')
for i, (op, a, b) in enumerate(ops):
    y = 80 + i * 40
    f.rect(310, y, 570, 32, fill='panel', stroke='line', r=6)
    f.text(322, y + 21, op, size=12.5)
    f.text(640, y + 21, a, size=12.5, fill='l')
    f.text(770, y + 21, b, size=12.5, fill='bad' if b == 'throws' else 'o')
f.text(310, 300, 'Every step on an empty Optional stays empty until an orElse... decides.', size=12, fill='ink2')
f.text(310, 320, 'Calling get() on an empty Optional throws, which is why orElseThrow() names the risk.', size=12, fill='ink2')
f.save('l7-optional')
