from svg import Fig
f = Fig(900, 300)
f.text(20, 28, 'The same CheckoutService, wired to the real world or to stand-ins', size=14, weight=700, mono=False)
for col, (x, title, gw, rc, note) in enumerate([(20, 'In production', 'StripeGateway: charges real cards', 'SmtpReceipts: sends real email', 'slow, costs money, hard to make fail'),
                                               (470, 'In a test', 'mock(PaymentGateway): scripted', 'fake inbox: a list in memory', 'instant, free, fails on demand')]):
    f.text(x, 62, title, size=13, weight=700, mono=False)
    f.rect(x, 78, 150, 60, fill='a', stroke='a', op=.2, r=6); f.text(x + 75, 104, 'Checkout', size=12, anchor='middle', weight=700); f.text(x + 75, 122, 'Service', size=12, anchor='middle', weight=700)
    c = 'mute' if col == 0 else 'k'
    f.arrow(x + 152, 96, x + 190, 96); f.rect(x + 192, 78, 220, 36, fill=c, stroke=c, op=.15, r=6); f.text(x + 202, 101, gw, size=10.5)
    f.arrow(x + 152, 128, x + 190, 150); f.rect(x + 192, 134, 220, 36, fill=c, stroke=c, op=.15, r=6); f.text(x + 202, 157, rc, size=10.5)
    f.text(x, 196, note, size=11.5, fill='mute', mono=False)
f.text(20, 236, 'Both sides implement the same interfaces, PaymentGateway and Receipts, passed in through the constructor.', size=12, fill='ink2', mono=False)
f.text(20, 262, 'A test checks what the service returned and what it asked its stand-ins to do: charge 6.70 once, send one receipt.', size=12, fill='ink2', mono=False)
f.save('t4-doubles')
