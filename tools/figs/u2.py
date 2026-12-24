from svg import Fig
f = Fig(900, 320)
f.text(20, 28, 'At start-up Spring builds each bean once and passes it to the constructors that ask for it', size=14, weight=700, mono=False)
layers = [('ScoreController', '@RestController', 'HTTP in, JSON out', 'a'), ('ScoreService', '@Service', 'the rules: limits, top lists', 'c'),
          ('ScoreRepository', '@Repository', 'where scores are kept', 'k')]
for i, (name, ann, job, col) in enumerate(layers):
    y = 56 + i * 76
    f.rect(20, y, 260, 54, fill=col, stroke=col, op=.18, r=8)
    f.text(34, y + 22, ann, size=11, fill='mute'); f.text(34, y + 42, name, size=13, weight=700)
    f.text(300, y + 32, job, size=12, fill='ink2', mono=False)
    if i < 2: f.arrow(150, y + 54, 150, y + 76)
f.rect(560, 56, 320, 206, fill='panel', stroke='line', r=8)
f.text(574, 80, 'application context', size=12, weight=700, mono=False)
f.lines(574, 104, ['scoreRepository  = new ScoreRepository()', 'scoreSettings    = bind("scores.*")', 'scoreService     = new ScoreService(', '                     scoreRepository,', '                     scoreSettings)', 'scoreController  = new ScoreController(', '                     scoreService)'], size=10.5, gap=21)
f.text(20, 300, 'Each layer depends only on the one below, through its constructor, so each can be tested alone with a stand-in.', size=12, fill='ink2', mono=False)
f.save('u2-context')
