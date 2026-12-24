from svg import Fig
f = Fig(900, 320)
f.text(20, 28, 'Every request passes the security filters before it reaches a controller', size=14, weight=700, mono=False)
steps = [('request', 'mute', 'POST /scores'), ('who are you?', 'c', 'Basic auth or a token'), ('may you?', 'c', 'rules by method and path'),
         ('validate', 'a', '@Valid record'), ('controller', 'a', 'your code'), ('response', 'k', 'JSON or a problem')]
x = 20
for i, (name, col, sub) in enumerate(steps):
    f.rect(x, 56, 126, 56, fill=col, stroke=col, op=.18, r=8)
    f.text(x + 63, 80, name, size=12, anchor='middle', weight=700); f.text(x + 63, 99, sub, size=9.5, anchor='middle', fill='mute')
    if i < 5: f.arrow(x + 126, 84, x + 144, 84)
    x += 146
f.text(166, 140, '401 Unauthorized', size=11.5, fill='r'); f.text(166, 158, 'no or wrong password', size=10.5, fill='mute', mono=False)
f.text(312, 140, '403 Forbidden', size=11.5, fill='r'); f.text(312, 158, 'signed in, not allowed', size=10.5, fill='mute', mono=False)
f.text(458, 140, '400 Bad Request', size=11.5, fill='r'); f.text(458, 158, 'fields listed as a problem', size=10.5, fill='mute', mono=False)
f.rect(20, 186, 860, 96, fill='panel', stroke='line', r=8)
f.text(34, 208, 'An error as application/problem+json (RFC 9457), from @RestControllerAdvice:', size=11.5, weight=700, mono=False)
f.lines(34, 232, ['{"title":"Invalid score","status":400,"detail":"The score has invalid fields.",', ' "fields":{"game":"must not be blank","points":"must be greater than or equal to 0"}}'], size=11, gap=20)
f.save('u4-security')
