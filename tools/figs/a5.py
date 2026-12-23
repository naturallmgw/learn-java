from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'A producer and consumer pipeline: threads meet only at thread-safe collections', size=14, weight=700, mono=False)
# producers
for i, (name, sub) in enumerate([('till 1', 'producer'), ('till 2', 'producer')]):
    f.box(20, 62 + i * 76, 130, 52, name, col='o', size=13, sub=sub)
    f.arrow(152, 88 + i * 76, 214, 120 if i == 0 else 132)
f.text(183, 64, 'put()', size=11.5, fill='mute', anchor='middle')
# queue
f.rect(220, 92, 300, 66, fill='a', stroke='a', op=.06, r=10)
f.text(232, 86, 'ArrayBlockingQueue, capacity 4', size=12, weight=700)
f.cells(234, 104, ['latte', 'tea', 'mocha', ''], w=70, h=40, col='a', hi=(0, 1, 2), size=12.5)
f.text(232, 178, 'full: put() waits', size=11.5, fill='bad')
f.text(232, 196, 'empty: take() waits', size=11.5, fill='bad')
f.text(232, 214, 'the queue paces both sides', size=11.5, fill='ink2')
# consumers
for i, name in enumerate(['barista 1', 'barista 2', 'barista 3']):
    y = 50 + i * 60
    f.box(600, y, 130, 46, name, col='u', size=13, sub='consumer')
    f.arrow(522, 125, 596, y + 23)
f.text(556, 52, 'take()', size=11.5, fill='mute', anchor='middle')
# results map
f.rect(752, 62, 130, 120, fill='k', stroke='k', op=.08, r=10)
f.text(817, 84, 'results', size=12.5, weight=700, anchor='middle')
f.lines(764, 106, ['latte  4', 'mocha  2', 'tea    3'], size=12, gap=19)
f.text(817, 172, 'ConcurrentHashMap', size=10, fill='mute', anchor='middle')
for i in range(3):
    f.arrow(732, 73 + i * 60, 750, 110 + i * 10)
f.text(752, 202, 'merge() and LongAdder:', size=11, fill='ink2')
f.text(752, 218, 'no lost updates', size=11, fill='ink2')
# bottom table
f.rect(20, 238, 862, 150, fill='panel', stroke='line', r=12)
rows = [('job', 'reach for', 'why'),
        ('share a map between threads', 'ConcurrentHashMap', 'fine-grained locks, atomic merge and compute'),
        ('a list read often, changed rarely', 'CopyOnWriteArrayList', 'readers never lock, writers copy'),
        ('hand work from thread to thread', 'BlockingQueue', 'put and take wait, so it never overflows'),
        ('count from many threads', 'AtomicInteger, LongAdder', 'compare-and-set in hardware, no lock'),
        ('wait for N things / allow N at once', 'CountDownLatch, Semaphore', 'one-shot gate, a pool of permits')]
for i, (a, b, c) in enumerate(rows):
    y = 262 + i * 23
    w = 700 if i == 0 else 400
    f.text(36, y, a, size=11.5, weight=w)
    f.text(320, y, b, size=11.5, weight=w, fill='a' if i else 'ink')
    f.text(530, y, c, size=11.5, weight=w, fill='ink2' if i else 'ink')
f.save('a5-pipeline')
