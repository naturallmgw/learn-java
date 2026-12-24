from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'A request to book seats, from the outside in: each layer has one job', size=14, weight=700, mono=False)
layers = [('Spring Security', 'who are you? may you book?', '401 / 403', 'r'),
          ('BookingController', 'JSON in, @Valid, JSON out', '400 with the fields', 'k'),
          ('BookingService', '@Transactional: the rules', '404, 409 too late, 409 taken', 'a'),
          ('repositories (Spring Data JPA)', 'save the booking and its seats', '', 'c'),
          ('the database', 'unique (screening, seat)', '409 if two raced', 'c')]
for i, (name, job, err, col) in enumerate(layers):
    y = 50 + i * 58
    f.rect(20 + i * 14, y, 560 - i * 28, 46, fill=col, stroke=col, op=.14, r=8)
    f.text(36 + i * 14, y + 20, name, size=12.5, weight=700); f.text(36 + i * 14, y + 37, job, size=11, fill='mute', mono=False)
    if err:
        f.text(600, y + 28, err, size=11.5, fill='r')
        f.arrow(578 - i * 14, y + 24, 596, y + 24)
f.text(600, 40, 'what goes back if a rule is broken', size=11, fill='mute', mono=False)
f.text(20, 352, 'ApiErrors turns every refusal into a problem-details JSON body. Around it all: JUnit + MockMvc tests and a Docker image.', size=12, fill='ink2', mono=False)
f.save('u10-cinema')
