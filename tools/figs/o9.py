from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'One line in, a whole class out: what javac writes for a record', size=14, weight=700, mono=False)
# what you write
f.rect(20, 56, 300, 118, fill='o', stroke='o', op=.08, r=10)
f.text(34, 78, 'what you write', size=12, weight=700, fill='o')
f.lines(34, 106, ['record Coffee(', '    String name,', '    int shots) ' + '{' + '}'], size=13.5)
f.arrow(324, 115, 356, 115)
# what you get
f.rect(360, 56, 520, 230, fill='o', stroke='o', op=.05, r=10)
f.text(376, 78, 'what you get (javap -p Coffee)', size=12, weight=700, fill='o')
f.text(376, 104, 'final class Coffee extends java.lang.Record', size=13, weight=700)
rows = [
    ('private final String name;', 'one field per component'),
    ('private final int shots;', ''),
    ('Coffee(String name, int shots)', 'canonical constructor'),
    ('name()   shots()', 'accessors, no get'),
    ('equals(Object o)', 'same components, equal'),
    ('hashCode()', 'built from all components'),
    ('toString()', 'Coffee[name=Latte, shots=2]'),
]
for i, (code, note) in enumerate(rows):
    y = 132 + i * 21.5
    f.text(376, y, code, size=12.5)
    if note: f.text(640, y, note, size=12, fill='mute')
f.line(376, 116, 864, 116, stroke='line', sw=1)
# shallow immutability
f.text(20, 206, 'Shallow immutability', size=12.5, weight=700)
f.box(20, 222, 120, 52, 'Order', col='o', size=12.5, sub='final items')
f.box(190, 222, 150, 52, 'ArrayList', col='bad', size=12.5, sub='[latte, mocha]')
f.arrow(142, 248, 188, 248, stroke='bad')
f.lines(20, 296, ['The field never changes, but the list it',
                  'points to can. Copy it with List.copyOf',
                  'in the compact constructor.'], size=12, fill='ink2')
f.lines(376, 312, ['A record is final, extends Record, and has no other instance fields.',
                   'You may add methods, static members and your own constructors.'], size=12, fill='ink2')
f.save('o9-record')
