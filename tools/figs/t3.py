from svg import Fig
f = Fig(900, 320)
f.text(20, 28, 'For every @Test method: a new instance, setup, the test, teardown; an exception means failure', size=14, weight=700, mono=False)
tests = [('depositAddsToTheBalance', True), ('withdrawingMoreIsRefused', True), ('transferToNoAccount', False)]
for i, (name, ok) in enumerate(tests):
    y = 54 + i * 70
    steps = [('new BankAccountTest()', 'c'), ('@BeforeEach', 'c'), (name + '()', 'a'), ('@AfterEach', 'c')]
    x = 20
    for j, (lab, col) in enumerate(steps):
        w = 190 if j != 2 else 230
        f.rect(x, y, w, 36, fill=col, stroke=col, op=.15, r=6); f.text(x + w / 2, y + 23, lab, size=11, anchor='middle')
        if j < 3: f.arrow(x + w, y + 18, x + w + 14, y + 18)
        x += w + 16
    f.rect(x, y, 66, 36, fill='k' if ok else 'r', stroke='k' if ok else 'r', op=.3, r=6)
    f.text(x + 33, y + 23, 'pass' if ok else 'FAIL', size=12, anchor='middle', weight=700)
f.text(20, 270, 'Each test starts from nothing, so tests can run in any order, alone or together.', size=12, fill='ink2', mono=False)
f.text(20, 294, 'A failure report names the test, the expected value, the actual value and the line.', size=12, fill='ink2', mono=False)
f.save('t3-junit')
