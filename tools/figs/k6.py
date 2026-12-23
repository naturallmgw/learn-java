from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'Tiered compilation: a method climbs from the interpreter to C2, and can fall back down', size=14, weight=700, mono=False)
# tiers
tiers = [
    (20, 'tier 0', 'interpreter', 'runs bytecode, counts calls'),
    (240, 'tier 3', 'C1 + profiling', 'quick code, records types'),
    (460, 'tier 4', 'C2', 'optimised with the profile'),
]
for x, t, name, sub in tiers:
    f.rect(x, 56, 190, 84, fill='k', stroke='k', op=.12, r=10)
    f.text(x + 95, 80, t, size=12, anchor='middle', fill='mute')
    f.text(x + 95, 102, name, size=14, anchor='middle', weight=700)
    f.text(x + 95, 124, sub, size=11, anchor='middle', fill='mute')
f.arrow(212, 98, 238, 98, stroke='ink2')
f.arrow(432, 98, 458, 98, stroke='ink2')
f.text(225, 162, '~200 calls', size=11, anchor='middle', fill='ink2')
f.text(445, 162, '~5,000 calls', size=11, anchor='middle', fill='ink2')
# deopt path
f.path('M555 140 C 555 215, 115 215, 115 142', stroke='bad', arrow=True, dash='5 4')
f.text(335, 222, 'deoptimise: a guess turned out wrong (uncommon trap)', size=11.5, anchor='middle', fill='bad')
# side notes
f.rect(680, 56, 200, 84, fill='panel', stroke='line', r=10)
f.lines(692, 78, ['tier 1: C1, no profile,', '  for trivial getters', 'OSR (%): swap a running', '  loop into compiled code'], size=11.5, gap=15, fill='ink2')
# measured bar chart
f.text(20, 262, 'Same work, 100 calls of brew(1000), measured on JDK 25 (lower is faster):', size=12.5, weight=700, mono=False)
bars = [('interpreter only (-Xint)', 1430, 'mute'), ('C1 only (TieredStopAtLevel=1)', 930, 'k'), ('C2 after warm-up', 257, 'ok')]
for i, (lab, us, col) in enumerate(bars):
    y = 280 + i * 32
    f.text(20, y + 16, lab, size=12, fill='ink2')
    w = us * 0.36
    f.rect(270, y + 2, w, 20, fill=col, stroke=col, op=.35, r=4)
    f.text(278 + w, y + 17, f'{us:,} us', size=12)
f.text(880, 376, 'timings vary by machine; the ratio is what matters', size=11, fill='mute', anchor='end')
f.save('k6-tiers')
