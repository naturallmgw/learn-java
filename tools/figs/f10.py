from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'A stack trace is the call stack at the moment things went wrong, newest call first', size=14, weight=700, mono=False)

# trace panel
f.rect(20, 48, 560, 196, fill='panel', stroke='line', r=10)
rows = [
    ('Exception in thread "main" java.lang.NumberFormatException:', 'bad'),
    ('    For input string: "3.60"', 'bad'),
    ('  at java.base/java.lang.NumberFormatException.forInput...', 'mute'),
    ('  at java.base/java.lang.Integer.parseInt(Integer.java:565)', 'mute'),
    ('  at java.base/java.lang.Integer.parseInt(Integer.java:662)', 'mute'),
    ('  at Main.priceOf(Main.java:19)', 'f'),
    ('  at Main.takeOrder(Main.java:12)', 'ink'),
    ('  at Main.main(Main.java:6)', 'ink'),
]
for i, (t, col) in enumerate(rows):
    f.text(32, 74 + i * 21, t, size=11.5, fill=col, weight=700 if col in ('bad', 'f') else 400)

# annotations on the right of the panel, lined up with the rows
f.line(586, 62, 586, 99, stroke='bad', sw=2)
f.text(596, 74, '1. what went wrong, and why:', size=12, fill='bad', weight=700)
f.text(596, 92, 'exception type + message', size=11.5, fill='mute')
f.line(586, 104, 586, 164, stroke='mute', sw=2)
f.text(596, 129, '2. inside the JDK: skip these,', size=12, fill='mute', weight=700)
f.text(596, 147, 'they show how it got to throw', size=11.5, fill='mute')
f.line(586, 168, 586, 184, stroke='f', sw=2)
f.text(596, 180, '3. first line in YOUR code: start here', size=12, fill='f', weight=700)
f.line(586, 189, 586, 226, stroke='ink', sw=2)
f.text(596, 205, '4. who called it, and from', size=12, weight=700)
f.text(596, 223, 'which line', size=12, weight=700)

# call stack picture
f.text(20, 276, 'The call stack when parseInt threw:', size=12.5, weight=700)
frames = [('main', 'line 6: takeOrder("mocha")', 'l'), ('takeOrder', 'line 12: priceOf(drink)', 'l'),
          ('priceOf', 'line 19: parseInt("3.60")', 'f'), ('Integer.parseInt', 'JDK code', 'k')]
for i, (n, sub, col) in enumerate(frames):
    x = 20 + i * 218
    f.box(x, 290, 200, 54, n, col=col, size=13, sub=sub)
    if i < 3: f.arrow(x + 202, 317, x + 216, 317)
f.text(20, 368, 'calls go this way: main called takeOrder, which called priceOf, which called parseInt', size=11.5, fill='mute')
f.text(20, 392, 'The trace lists the same frames bottom-up: the last frame pushed (parseInt) is printed first.', size=11.5, fill='ink2')
f.save('f10-stacktrace')
