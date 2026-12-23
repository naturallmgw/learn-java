from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'How a HashSet finds an object: hashCode picks the bucket, then equals confirms the match', size=14, weight=700, mono=False)

def side(x0, title, sub, col, a_b, b_b, q_b, verdict, ok, notes):
    f.rect(x0, 46, 420, 300, fill=col, stroke=col, op=.05, r=12)
    f.text(x0 + 14, 70, title, size=13.5, weight=700)
    f.text(x0 + 14, 90, sub, size=12, fill='mute')
    vals = ['' for _ in range(8)]
    hi = set()
    for b in (a_b, b_b):
        vals[b] = 'QH'; hi.add(b)
    bx = x0 + 18
    f.cells(bx, 110, vals, w=48, h=34, col=col, labels=[str(i) for i in range(8)], hi=hi)
    f.text(bx + 8 * 48 + 2, 102, 'buckets', size=11, fill='mute', anchor='end')
    # cards
    cards = [(a_b, 'card a', 'add'), (b_b, 'card b', 'add')]
    for i, (b, name, verb) in enumerate(cards):
        cx = x0 + 18 + i * 132
        f.box(cx, 196, 120, 44, name, col=col, size=12.5, sub='Queen of Hearts')
        f.path(f'M{cx + 60} 194 L{bx + b * 48 + 24} 168', stroke='mute', arrow=True)
    qx = x0 + 282
    f.box(qx, 196, 120, 44, 'contains(q)', col='u', size=12.5, sub='another QH')
    f.path(f'M{qx + 60} 194 L{bx + q_b * 48 + 24} 168', stroke='u', arrow=True, dash='4 3')
    f.text(x0 + 14, 270, verdict, size=12.5, weight=700, fill='ok' if ok else 'bad')
    f.lines(x0 + 14, 292, notes, size=12, gap=19, fill='ink2')

side(20, 'equals overridden, hashCode not', 'each object keeps its own identity hash', 'o', 1, 6, 4,
     'size 2, contains(q) false', False,
     ['Equal cards land in different buckets,', 'so the set never compares them. The', 'lookup searches bucket 4 and gives up.'])
side(460, 'equals and hashCode overridden', 'hash computed from rank and suit', 'a', 3, 3, 3,
     'size 1, contains(q) true', True,
     ['Equal cards always hash alike. In', 'bucket 3 the set compares hashes, then', 'calls equals: a match, so b is a duplicate.'])
f.text(20, 372, 'The contract: if a.equals(b) then a.hashCode() == b.hashCode().', size=12.5, weight=700)
f.text(20, 394, 'The reverse need not hold: two different cards may share a hash code. That only makes one bucket a little longer.', size=12, fill='ink2')
f.save('o7-buckets')
