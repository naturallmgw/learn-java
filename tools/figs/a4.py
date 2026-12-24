from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'Virtual threads: millions of cheap Java threads, mounted on a few carrier threads only while they run', size=14, weight=700, mono=False)
f.text(20, 62, 'virtual threads (in the heap)', size=12.5, weight=700)
for i in range(12):
    x = 20 + (i % 6) * 72; y = 74 + (i // 6) * 40
    st = 'running' if i in (1, 7, 9) else 'blocked'
    f.rect(x, y, 64, 30, fill='a' if st == 'running' else 'line', stroke='a' if st == 'running' else 'line', op=.25 if st == 'running' else .15, r=6)
    f.text(x + 32, y + 19, f'v{i+1}', size=11.5, anchor='middle', fill='ink' if st == 'running' else 'mute')
f.text(20, 176, 'v1, v3 ... waiting for I/O: unmounted, they use no OS thread at all', size=11.5, fill='mute')
f.text(20, 230, 'carrier threads (a small ForkJoinPool, one per core)', size=12.5, weight=700)
for i, v in enumerate(['v2', 'v8', 'v10', 'idle']):
    x = 20 + i * 110
    f.rect(x, 242, 96, 40, fill='k', stroke='k', op=.15, r=8)
    f.text(x + 48, 260, f'carrier {i+1}', size=11, anchor='middle', fill='mute')
    f.text(x + 48, 275, v, size=12, anchor='middle', weight=700)
f.arrow(106, 110, 70, 240, stroke='line'); f.arrow(538, 150, 182, 240, stroke='line'); f.arrow(250, 150, 290, 240, stroke='line')
f.rect(480, 200, 400, 140, fill='panel', stroke='line', r=10)
f.text(496, 224, 'platform thread vs virtual thread', size=12.5, weight=700)
f.lines(496, 250, ['stack       ~1 MB reserved   vs  grows in the heap, ~KBs', 'create      ~50-100 us       vs  ~1 us', 'how many    thousands        vs  millions', 'blocking    holds an OS thread vs  unmounts, frees it', 'use for     CPU work, few    vs  many waiting tasks'], size=11.5, fill='ink2', gap=19)
f.save('a4-virtual')
