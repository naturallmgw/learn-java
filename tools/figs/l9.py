from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Each java.time type knows a different amount; an Instant is one moment that every zone shows differently', size=14, weight=700, mono=False)
# left: what each type knows
cols = [('date', 282), ('time', 330), ('offset', 382), ('zone', 434)]
for name, x in cols:
    f.text(x, 62, name, size=11, anchor='middle', fill='mute', weight=700)
rows = [
    ('LocalDate', '2026-10-17', 'yyyn'[:0] + 'ynnn'),
    ('LocalTime', '20:00', 'nynn'),
    ('LocalDateTime', '2026-10-17T20:00', 'yynn'),
    ('OffsetDateTime', '2026-10-17T20:00+06:00', 'yyyn'),
    ('ZonedDateTime', '2026-10-17T20:00+06:00[Asia/Dhaka]', 'yyyy'),
    ('Instant', '2026-10-17T14:00:00Z', 'nnnn'),
]
for i, (t, ex, marks) in enumerate(rows):
    y = 74 + i * 44
    col = 'o' if t == 'Instant' else 'l'
    f.rect(20, y, 438, 38, fill=col, stroke=col, op=.07, r=6)
    f.text(30, y + 16, t, size=12.5, weight=700)
    f.text(30, y + 31, ex, size=10.5, fill='mute')
    for (name, x), m in zip(cols, marks):
        if m == 'y':
            f.rect(x - 9, y + 10, 18, 18, fill=col, stroke=col, op=.55, r=4)
        else:
            f.text(x, y + 23, '-', size=12, anchor='middle', fill='mute')
f.lines(20, 352, ['Instant has no calendar fields at all: it is a count of',
                  'seconds and nanoseconds since 1970-01-01T00:00Z.'], size=11.5, fill='ink2')
# right: one instant, three wall clocks
f.rect(490, 56, 390, 40, fill='o', stroke='o', op=.14, r=8)
f.text(685, 81, 'Instant 2026-10-17T14:00:00Z', size=13, anchor='middle', weight=700)
zones = [('Asia/Dhaka', 490), ('Europe/London', 622), ('America/New_York', 754)]
def clocks(y, vals, head):
    f.text(490, y - 10, head, size=11.5, fill='mute')
    for (z, x), (off, t, changed) in zip(zones, vals):
        colr = 'gold' if changed else 'a'
        f.rect(x, y, 126, 66, fill=colr, stroke=colr, op=.12, r=8)
        f.text(x + 63, y + 18, z, size=11.5, anchor='middle', weight=700)
        f.text(x + 63, y + 36, off, size=11, anchor='middle', fill='mute')
        f.text(x + 63, y + 57, t, size=15, anchor='middle', weight=700)
clocks(138, [('+06:00', 'Sat 20:00', 0), ('+01:00 BST', 'Sat 15:00', 0), ('-04:00 EDT', 'Sat 10:00', 0)], '')
for _, x in zones:
    f.arrow(x + 63, 97, x + 63, 136)
    f.text(x + 69, 121, 'atZone(...)', size=10.5, fill='mute')
clocks(248, [('+06:00', 'Sat 20:00', 0), ('+00:00 GMT', 'Sat 14:00', 1), ('-04:00 EDT', 'Sat 10:00', 0)], 'two weeks later, 2026-10-31T14:00Z: London has put its clocks back')
f.lines(490, 352, ['Dhaka never changes its clocks. London and New York do,',
                   'on different dates. Store Instants; convert at the edge.'], size=11.5, fill='ink2')
f.save('l9-types')
