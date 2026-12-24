from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'An activity\'s lifecycle: Android calls these methods; your code reacts', size=14, weight=700, mono=False)
states = [('created', 60), ('started', 300), ('resumed', 540)]
for name, x in states:
    f.rect(x, 120, 170, 50, fill='c', stroke='c', op=.18, r=25); f.text(x + 85, 150, name, size=13, anchor='middle', weight=700)
f.rect(760, 120, 120, 50, fill='mute', stroke='mute', op=.18, r=25); f.text(820, 150, 'destroyed', size=12, anchor='middle', weight=700)
f.text(20, 150, '●', size=18); f.arrow(34, 145, 58, 145)
f.text(18, 110, 'onCreate', size=11)
f.arrow(230, 135, 298, 135); f.text(240, 125, 'onStart', size=11)
f.arrow(470, 135, 538, 135); f.text(480, 125, 'onResume', size=11)
f.arrow(538, 158, 470, 158); f.text(482, 178, 'onPause', size=11)
f.arrow(298, 158, 230, 158); f.text(242, 178, 'onStop', size=11)
f.path('M145 170 C 145 230, 820 230, 820 172', stroke='mute'); f.text(420, 222, 'onDestroy (Back, or rotation)', size=11)
f.text(20, 262, 'Visible and taking input only while resumed. A dialog on top pauses; Home stops; rotation destroys and creates again.', size=11.5, fill='ink2', mono=False)
f.text(20, 284, 'Android may end a stopped app\'s process to free memory, without calling onDestroy: anything not saved is lost.', size=11.5, fill='ink2', mono=False)
f.text(20, 306, 'onSaveInstanceState(Bundle) keeps small values across both; onCreate gets them back.', size=11.5, fill='ink2', mono=False)
f.save('u6-lifecycle')
