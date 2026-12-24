from svg import Fig
f = Fig(900, 320)
f.text(20, 28, 'Data flows one way: the database to the ViewModel to the screen; the user\'s actions flow back', size=14, weight=700, mono=False)
boxes = [(20, 'Room database', 'todo.db, a SQLite file', 'k'), (250, 'TodoDao', '@Query returns LiveData', 'k'),
         (480, 'TodoViewModel', 'survives rotation', 'c'), (710, 'MainActivity', 'RecyclerView + adapter', 'a')]
for x, name, sub, col in boxes:
    f.rect(x, 60, 170, 62, fill=col, stroke=col, op=.18, r=8)
    f.text(x + 85, 86, name, size=12.5, anchor='middle', weight=700); f.text(x + 85, 106, sub, size=10.5, anchor='middle', fill='mute')
for x in (190, 420, 650):
    f.arrow(x, 80, x + 60, 80); f.arrow(x + 60, 104, x, 104, stroke='a')
f.text(200, 146, 'LiveData<List<TodoItem>> flows right', size=11, fill='mute', mono=False)
f.text(520, 146, 'add, toggle, clear flow left', size=11, fill='a', mono=False)
f.text(20, 190, 'Database work runs on a background thread; LiveData delivers results on the main thread,', size=12, fill='ink2', mono=False)
f.text(20, 210, 'and only while the screen is showing.', size=12, fill='ink2', mono=False)
f.rect(20, 232, 860, 64, fill='panel', stroke='line', r=8)
f.text(34, 256, 'RecyclerView: 1,000 items, about 8 row views', size=12, weight=700, mono=False)
f.text(34, 280, 'onCreateViewHolder makes a row view; onBindViewHolder fills it with an item; rows that scroll off are reused.', size=11, fill='mute', mono=False)
f.save('u7-data')
