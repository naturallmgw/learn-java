from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'A JavaFX window is a tree of nodes; the stage shows one scene at a time', size=14, weight=700, mono=False)
f.rect(20, 50, 160, 40, fill='mute', stroke='mute', op=.2, r=6); f.text(100, 75, 'Stage (window)', size=12, anchor='middle', weight=700)
f.arrow(100, 90, 100, 110)
f.rect(20, 110, 160, 40, fill='c', stroke='c', op=.2, r=6); f.text(100, 135, 'Scene', size=12, anchor='middle', weight=700)
f.arrow(100, 150, 100, 170)
f.rect(20, 170, 160, 40, fill='a', stroke='a', op=.2, r=6); f.text(100, 195, 'BorderPane', size=12, anchor='middle', weight=700)
kids = [('top: HBox', ['ToggleButton x 6', 'CheckBox "Fill"', 'Button "Save..."'], 230), ('center: Canvas', ['the tile grid,', 'drawn by redraw()'], 450), ('bottom: Label', ['text bound to', 'the status property'], 670)]
for name, sub, x in kids:
    f.path(f'M180 190 C {x-40} 190, {x-60} 120, {x} 120', stroke='mute')
    f.rect(x, 100, 190, 40, fill='a', stroke='a', op=.12, r=6); f.text(x + 95, 125, name, size=12, anchor='middle', weight=700)
    f.lines(x + 10, 162, sub, size=11, gap=18)
f.text(20, 260, 'Events go from the mouse to handlers; handlers change the model; properties and bindings update the view.', size=12, fill='ink2', mono=False)
f.text(20, 284, 'All of it happens on one thread, the JavaFX application thread; slow work goes elsewhere and reports back with', size=12, fill='ink2', mono=False)
f.text(20, 304, 'Platform.runLater.', size=12, fill='ink2', mono=False)
f.save('u5-scene')
