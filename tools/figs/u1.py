from svg import Fig
f = Fig(900, 300)
f.text(20, 28, 'What happens to GET /scores/asteroids/top?limit=1 inside a Spring Boot app', size=14, weight=700, mono=False)
boxes = [('curl or a browser', 'mute', 'HTTP request'), ('Tomcat', 'c', 'embedded web server'), ('DispatcherServlet', 'c', 'finds the route'),
         ('ScoreController.top', 'a', 'your method'), ('Jackson', 'k', 'record to JSON')]
x = 20
for i, (name, col, sub) in enumerate(boxes):
    w = 150 if i != 3 else 180
    f.rect(x, 60, w, 56, fill=col, stroke=col, op=.18, r=8)
    f.text(x + w / 2, 84, name, size=12, anchor='middle', weight=700); f.text(x + w / 2, 104, sub, size=10.5, anchor='middle', fill='mute')
    if i < 4: f.arrow(x + w, 88, x + w + 22, 88)
    x += w + 24
f.text(20, 150, '@GetMapping("/{game}/top") matched the path; @PathVariable game = "asteroids"; @RequestParam limit = 1', size=11.5)
f.text(20, 176, 'The method returns List<Score>; Jackson writes it as JSON; the response goes back with status 200.', size=11.5, fill='ink2', mono=False)
f.rect(20, 200, 860, 70, fill='panel', stroke='line', r=8)
f.lines(34, 224, ['HTTP/1.1 200', 'Content-Type: application/json', '[{"game":"asteroids","player":"rafi","points":7450}]'], size=11.5, gap=18)
f.save('u1-spring')
