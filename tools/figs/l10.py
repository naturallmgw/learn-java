from svg import Fig
f = Fig(900, 340)
f.text(20, 28, 'A regular expression is a tiny pattern language; groups capture the parts you want', size=14, weight=700, mono=False)
f.text(20, 64, 'pattern', size=12, fill='mute')
parts = [('(?<time>', 'a'), ('\\d{2}:\\d{2}', 'a'), (')', 'a'), (' ', 'mute'), ('(?<level>', 'o'), ('ERROR|WARN|INFO', 'o'), (')', 'o'), (' ', 'mute'), ('(?<msg>', 'l'), ('.+', 'l'), (')', 'l')]
x = 90
for t, col in parts:
    f.text(x, 64, t, size=14, fill=col, weight=700)
    x += len(t) * 8.6
f.text(20, 104, 'input', size=12, fill='mute')
f.text(90, 104, '07:42 ERROR grinder jammed again', size=14)
# underline groups
f.line(90, 112, 90 + 5 * 8.6, 112, stroke='a', sw=3)
f.line(90 + 6 * 8.6, 112, 90 + 11 * 8.6, 112, stroke='o', sw=3)
f.line(90 + 12 * 8.6, 112, 90 + 32 * 8.6, 112, stroke='l', sw=3)
rows = [('m.group("time")', '"07:42"', 'a'), ('m.group("level")', '"ERROR"', 'o'), ('m.group("msg")', '"grinder jammed again"', 'l')]
for i, (k, v, col) in enumerate(rows):
    y = 140 + i * 34
    f.rect(90, y, 520, 26, fill=col, stroke=col, op=.1, r=6)
    f.text(102, y + 18, k, size=12.5); f.text(330, y + 18, v, size=12.5, fill=col)
f.rect(20, 252, 860, 76, fill='panel', stroke='line', r=10)
f.lines(36, 276, ['\\d digit   \\w word char   \\s space   .  any char   [a-z] a set   ^ $ start/end of line',
                  'x? optional   x* zero or more   x+ one or more   x{2,4} two to four   a|b either   (...) a group'], size=12.5, fill='ink2', gap=22)
f.save('l10-regex')
