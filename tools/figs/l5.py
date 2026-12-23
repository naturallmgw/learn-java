from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'A lambda is an object that fills the one empty method of a functional interface', size=14, weight=700, mono=False)
# left: the slot
f.rect(20, 48, 420, 120, fill='l', stroke='l', op=.06, r=12)
f.text(36, 72, 'interface Predicate<T>', size=12.5, weight=700, fill='l')
f.text(36, 94, '  boolean test(T t);    <- the one slot', size=12.5)
f.text(36, 114, '  and(..), or(..), negate()   defaults', size=12.5, fill='mute')
f.rect(36, 128, 388, 30, fill='l', stroke='l', op=.16, r=6)
f.text(46, 148, 'Predicate<Order> big = o -> o.total() > 1000;', size=12.5)
f.lines(458, 72, ['The target type, Predicate<Order>, tells', 'javac what the lambda means: o is an Order,', 'the body must give a boolean, and calling', 'big.test(order) runs the body.', '', 'The same text o -> o.total() > 1000 could', 'also be a Function<Order, Boolean>.'], size=12, fill='ink2', gap=17)
# middle: family
f.text(20, 198, 'The core shapes in java.util.function', size=13, weight=700)
fam = [('Function<T,R>', 'T -> R', 'apply'), ('Predicate<T>', 'T -> boolean', 'test'),
       ('Supplier<T>', '() -> T', 'get'), ('Consumer<T>', 'T -> nothing', 'accept'),
       ('UnaryOperator<T>', 'T -> T', 'apply'), ('BinaryOperator<T>', '(T, T) -> T', 'apply')]
for i, (n, shape, m) in enumerate(fam):
    x = 20 + (i % 3) * 290
    y = 210 + (i // 3) * 56
    f.rect(x, y, 280, 48, fill='l', stroke='l', op=.1, r=8)
    f.text(x + 12, y + 20, n, size=12.5, weight=700)
    f.text(x + 12, y + 39, shape, size=12, fill='ink2')
    f.text(x + 268, y + 39, m, size=12, fill='mute', anchor='end')
# bottom: composition
f.text(20, 340, 'Composing', size=13, weight=700)
def chain(y, label, a, b):
    f.text(20, y + 22, label, size=12)
    x0 = 250
    f.text(x0, y + 22, 'x', size=12.5, anchor='middle')
    f.arrow(x0 + 10, y + 18, x0 + 40, y + 18)
    f.box(x0 + 44, y, 70, 32, a, col='o' if a == 'f' else 'a', size=12.5)
    f.arrow(x0 + 116, y + 18, x0 + 146, y + 18)
    f.box(x0 + 150, y, 70, 32, b, col='o' if b == 'f' else 'a', size=12.5)
    f.arrow(x0 + 222, y + 18, x0 + 252, y + 18)
    f.text(x0 + 258, y + 22, 'result', size=12.5)
chain(346, 'f.andThen(g)   f first', 'f', 'g')
f.text(600, 368, 'g.apply(f.apply(x))', size=12, fill='mute')
chain(384, 'f.compose(g)   g first', 'g', 'f')
f.text(600, 406, 'f.apply(g.apply(x))', size=12, fill='mute')
f.save('l5-lambdas')
