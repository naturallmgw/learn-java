from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'JDBC: your code talks to one standard API; a driver turns it into the database\'s own protocol', size=14, weight=700, mono=False)
boxes = [(20, 'your code', ['DriverManager', '  .getConnection(url)', 'PreparedStatement', 'ResultSet'], 'a'),
         (250, 'java.sql (JDBC API)', ['Connection', 'PreparedStatement', 'ResultSet', 'SQLException'], 'l'),
         (480, 'driver (a jar)', ['H2, PostgreSQL,', 'MySQL, SQLite ...', 'picked by the URL:', 'jdbc:h2:mem:cafe'], 'k'),
         (710, 'database', ['tables, rows,', 'indexes,', 'transactions'], 'u')]
for x, title, lines, col in boxes:
    f.rect(x, 60, 170, 160, fill=col, stroke=col, op=.12, r=10)
    f.text(x + 14, 84, title, size=12.5, weight=700)
    f.lines(x + 14, 110, lines, size=11.5, fill='ink2', gap=20)
for x in (190, 420, 650):
    f.arrow(x + 2, 140, x + 56, 140, stroke='line')
f.text(20, 256, 'One query, every time:  open connection  >  prepare SQL with ? placeholders  >  bind values  >  execute  >  read rows  >  close', size=12, fill='ink2')
f.text(20, 284, 'try-with-resources closes ResultSet, statement and connection, even when an exception is thrown.', size=12, fill='mute')
f.text(20, 310, 'Never glue user input into SQL text: bind it with setString / setInt, or you invite SQL injection.', size=12, fill='mute')
f.save('a7-jdbc')
