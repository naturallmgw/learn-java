from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'A stream is a pipeline: nothing moves until a terminal operation pulls the elements through', size=14, weight=700, mono=False)
f.text(20, 56, 'games.stream().filter(g -> g.rating() >= 8).map(Game::title).sorted().limit(2).toList()', size=12.5, fill='ink2')
# stage headers
heads = [(20, 150, 'source', 'k'), (180, 130, 'filter', 'l'), (320, 140, 'map', 'l'), (500, 160, 'sorted', 'o'), (700, 180, 'limit(2), toList', 'a')]
for x, w, t, col in heads:
    f.box(x, 74, w, 30, t, col=col, size=12.5, fill_op=.16)
for x1, x2 in [(170, 180), (310, 320), (470, 500), (670, 700)]:
    f.arrow(x1 - 2, 89, x2, 89)
rows = [('Moss Road', '8.7', True), ('Kite', '6.9', False), ('Ember', '9.1', True), ('Tidepool', '8.2', True), ('Gridlock', '7.4', False)]
for i, (t, r, ok) in enumerate(rows):
    y = 120 + i * 34
    f.rect(20, y, 150, 26, fill='k', stroke='k', op=.08, r=5)
    f.text(30, y + 18, f'{t} {r}', size=12)
    f.arrow(172, y + 13, 186, y + 13)
    f.rect(188, y, 114, 26, fill='ok' if ok else 'bad', stroke='ok' if ok else 'bad', op=.1, r=5)
    f.text(245, y + 18, 'keep' if ok else 'drop', size=12, anchor='middle', fill='ink' if ok else 'bad')
    if ok:
        f.arrow(304, y + 13, 318, y + 13)
        f.rect(320, y, 140, 26, fill='l', stroke='l', op=.1, r=5)
        f.text(330, y + 18, f'"{t}"', size=12)
        f.arrow(462, y + 13, 498, 214 if True else 0, stroke='line')
# sorted buffer
f.rect(500, 150, 160, 128, fill='o', stroke='o', op=.07, r=8, dash='5 4')
f.text(512, 170, 'buffers all three,', size=11.5, fill='mute')
f.text(512, 186, 'then sorts them', size=11.5, fill='mute')
for j, t in enumerate(['"Ember"', '"Moss Road"', '"Tidepool"']):
    f.rect(512, 196 + j * 26, 136, 22, fill='o', stroke='o', op=.12, r=4)
    f.text(522, 212 + j * 26, t, size=12)
# limit and result
f.arrow(650, 207, 698, 207)
f.arrow(650, 233, 698, 233)
f.rect(700, 196, 180, 22, fill='a', stroke='a', op=.14, r=4); f.text(710, 212, '"Ember"', size=12)
f.rect(700, 222, 180, 22, fill='a', stroke='a', op=.14, r=4); f.text(710, 238, '"Moss Road"', size=12)
f.text(700, 266, '"Tidepool" is never taken:', size=11.5, fill='mute')
f.text(700, 282, 'limit is full, so it stops', size=11.5, fill='mute')
# notes
f.rect(20, 300, 860, 92, fill='panel', stroke='line', r=10)
f.lines(36, 324, ['filter and map are stateless: each element passes through on its own, one at a time, so nothing is copied.',
                   'sorted and distinct are stateful: they must see every element before they can pass anything on.',
                   'limit, findFirst and anyMatch short-circuit: they stop pulling as soon as they have their answer.',
                   'Without the last call, toList(), none of this runs. A stream can be used once only.'], size=12, fill='ink2', gap=19)
f.save('l6-pipeline')
