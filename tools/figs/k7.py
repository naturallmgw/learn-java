from svg import Fig
f = Fig(900, 340)
f.text(20, 28, 'What you write, and what javac actually puts in the class file', size=14, weight=700, mono=False)
rows = [('for (String s : list)', 'Iterator it = list.iterator(); while (it.hasNext()) { String s = (String) it.next(); ... }'),
        ('"Hi " + name + "!"', 'invokedynamic makeConcatWithConstants  (recipe "Hi \\u0001!")'),
        ('switch (drink) { case "tea" -> ... }', 'switch (drink.hashCode()) { ... } then drink.equals("tea")'),
        ('enum Size { S, M, L }', 'final class Size extends Enum: static fields S, M, L, $VALUES, values(), valueOf()'),
        ('record Cup(int ml)', 'private final field, constructor, ml(), toString/equals/hashCode via invokedynamic'),
        ('x -> x * 2', 'private static lambda$main$0(int) + invokedynamic LambdaMetafactory'),
        ('class Inner (not static)', 'final field this$0 holding the outer object'),
        ('try (var r = open()) { }', 'finally-style close(), addSuppressed() for a second exception'),
        ('Integer n = 5; int m = n;', 'Integer.valueOf(5) ... n.intValue()')]
for i, (src, gen) in enumerate(rows):
    y = 52 + i * 31
    f.rect(20, y, 270, 26, fill='a', stroke='a', op=.12, r=4)
    f.text(30, y + 17, src, size=11.5)
    f.arrow(294, y + 13, 312, y + 13, stroke='line')
    f.rect(316, y, 564, 26, fill='k', stroke='k', op=.10, r=4)
    f.text(326, y + 17, gen, size=11)
f.save('k7-javac')
