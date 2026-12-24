from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'The crawler, one level at a time: every page on a level is fetched at once, each on its own virtual thread', size=14, weight=700, mono=False)
# level boxes
lv = [('depth 0', ['/']), ('depth 1', ['/menu', '/about', '/blog/']), ('depth 2', ['/menu/coffee', '/menu/tea', '/about/team', 'post-1 ...']), ('depth 3', ['/menu/cakes  404', 'old-team  404', '...'])]
for i, (name, pages) in enumerate(lv):
    x = 20 + i * 222
    f.rect(x, 50, 200, 150, fill='c', stroke='c', op=.12, r=8)
    f.text(x + 12, 72, name, size=12.5, weight=700)
    for j, p in enumerate(pages):
        col = 'r' if '404' in p else 'ink'
        f.text(x + 12, 98 + j * 24, p, size=11.5, fill=col)
    if i < 3:
        f.arrow(x + 202, 125, x + 220, 125)
f.text(20, 222, 'links found on one level, not seen before and allowed by robots.txt, become the next level', size=11.5, fill='mute', mono=False)
parts = [('virtual threads', 'one per page fetch', 'a'), ('a Semaphore', 'at most N requests at once', 'k'),
         ('a pace lock', '20 ms between request starts', 'k'), ('HttpClient + regex', 'fetch, then pull out href links', 'c'),
         ('ConcurrentHashMap sets', 'seen pages, who links where', 'c'), ('streams', 'the report: status, depth, broken', 'mute')]
for i, (what, why, col) in enumerate(parts):
    x = 20 + (i % 3) * 293; y = 240 + (i // 3) * 56
    f.rect(x, y, 278, 46, fill=col, stroke=col, op=.15, r=8)
    f.text(x + 12, y + 20, what, size=12, weight=700); f.text(x + 12, y + 37, why, size=11, fill='mute', mono=False)
f.save('u9-crawler')
