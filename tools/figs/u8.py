from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'One program, built from the course: each part and the lesson that taught it', size=14, weight=700, mono=False)
parts = [('records', 'Book, Member, Loan', 'Objects: records', 'a'), ('a checked exception', 'LibraryException', 'Library: exceptions', 'r'),
         ('maps and lists', 'books, members, loans', 'Library: collections', 'c'), ('streams', 'search, overdue, per decade', 'Library: streams', 'c'),
         ('java.time', 'due dates, a Clock', 'Library: dates and times', 'k'), ('text files', 'CSV save and load', 'Library: files', 'k'),
         ('a command loop', 'switch on the command', 'Foundations: control flow', 'mute'), ('JUnit', 'seven tests', 'Tools: testing', 'a')]
for i, (what, where, lesson, col) in enumerate(parts):
    x = 20 + (i % 2) * 440; y = 52 + (i // 2) * 64
    f.rect(x, y, 420, 52, fill=col, stroke=col, op=.15, r=8)
    f.text(x + 14, y + 22, what, size=12.5, weight=700); f.text(x + 14, y + 42, where, size=11, fill='mute')
    f.text(x + 406, y + 32, lesson, size=11, anchor='end', mono=False)
f.text(20, 318, 'The command loop only parses and prints; the Library class holds every rule, so tests can call it directly.', size=12, fill='ink2', mono=False)
f.save('u8-library')
