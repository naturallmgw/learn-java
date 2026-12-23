from svg import Fig
f = Fig(900, 366)
f.text(20, 28, 'What each kind of nested class carries: objects on the heap', size=14, weight=700, mono=False)
# outer object
f.rect(40, 140, 200, 92, fill='o', stroke='o', op=.12, r=10)
f.text(56, 164, 'Cafe object', size=13, weight=700)
f.lines(56, 190, ['total = 12', 'name = "Bean Bar"'], size=12.5)
f.text(40, 256, 'the outer object', size=12, fill='mute')
# static nested
f.rect(370, 52, 260, 60, fill='a', stroke='a', op=.12, r=8)
f.text(384, 74, 'Cafe$Item  (static nested)', size=12.5, weight=700)
f.text(384, 98, 'name = "latte"  price = 320', size=12.5)
# inner
f.rect(370, 130, 260, 60, fill='k', stroke='k', op=.12, r=8)
f.text(384, 152, 'Cafe$Till  (inner)', size=12.5, weight=700)
f.text(384, 176, 'this$0 = ', size=12.5)
f.circle(458, 172, 4, fill='k', stroke='k')
f.path('M454 172 C 330 172, 300 170, 244 176', stroke='k', arrow=True)
# anonymous / local
f.rect(370, 208, 260, 104, fill='u', stroke='u', op=.12, r=8)
f.text(384, 230, 'Cafe$1  (anonymous)', size=12.5, weight=700)
f.lines(384, 254, ['val$name = "Ana"', 'val$cups = 3', 'this$0 = '], size=12.5, gap=20)
f.circle(458, 290, 4, fill='u', stroke='u')
f.path('M454 290 C 330 290, 300 240, 244 214', stroke='u', arrow=True)
# notes
f.lines(650, 72, ['No link to any Cafe.', 'Like a top-level class', 'with a longer name.'], size=12, fill='ink2', gap=17)
f.lines(650, 148, ['Every Till holds a hidden', 'reference to the Cafe', 'that made it.'], size=12, fill='ink2', gap=17)
f.lines(650, 232, ['Copies of the local', 'variables it uses, plus', 'this$0 when it uses the', 'outer object.'], size=12, fill='ink2', gap=17)
f.lines(20, 336, ['Captured locals are copied, so they must be effectively final.', 'this$0 is a real reference, so an inner object keeps its outer object alive.'], size=12, fill='mute', gap=17)
f.save('o11-nested')
