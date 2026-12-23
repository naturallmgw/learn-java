from svg import Fig
f = Fig(900, 410)
f.text(20, 28, 'Every program gets three streams and leaves one number behind', size=14, weight=700, mono=False)

# sources
f.box(20, 70, 150, 50, 'keyboard', col='l', size=13, sub='typing in a terminal')
f.box(20, 140, 150, 50, 'a file or pipe', col='l', size=13, sub='< answers.txt')
f.arrow(172, 95, 228, 125); f.arrow(172, 165, 228, 140)
f.box(230, 108, 120, 48, 'System.in', col='a', size=13, sub='bytes in')

# program
f.rect(380, 60, 220, 150, fill='f', stroke='f', op=.08, r=12)
f.text(490, 84, 'your program', size=13, anchor='middle', weight=700)
f.lines(396, 108, ['Scanner / BufferedReader', 'reads System.in', 'println -> System.out', 'problems -> System.err', 'System.exit(n)'], size=11.5, fill='ink2', gap=19)
f.arrow(352, 132, 378, 132)

# outputs
f.box(640, 62, 120, 44, 'System.out', col='o', size=13, sub='normal output')
f.box(640, 120, 120, 44, 'System.err', col='bad', size=13, sub='errors, warnings')
f.box(640, 178, 120, 44, 'exit code', col='k', size=13, sub='0 = success')
f.arrow(602, 90, 638, 84); f.arrow(602, 140, 638, 142); f.arrow(602, 190, 638, 198)
f.text(772, 88, 'screen or > file', size=11.5, fill='mute')
f.text(772, 146, 'screen or 2> file', size=11.5, fill='mute')
f.text(772, 204, 'echo $? shows it', size=11.5, fill='mute')

# Scanner trap strip
f.rect(20, 240, 860, 156, fill='panel', stroke='line', r=10)
f.text(36, 264, 'The Scanner trap: nextInt() reads the number but leaves the end of the line behind', size=12.5, weight=700)
f.text(36, 296, 'input', size=12, fill='mute')
f.cells(100, 278, ['3', '\\n', 'A', 'n', 'a', '\\n'], w=46, h=30, col='a')
f.text(390, 298, 'what the user typed: 3 Enter Ana Enter', size=11.5, fill='mute')
f.rect(100, 314, 46, 8, fill='o', stroke='o', op=.6, r=2)
f.text(210, 323, 'nextInt() takes the 3', size=11.5, fill='o')
f.rect(146, 336, 46, 8, fill='bad', stroke='bad', op=.6, r=2)
f.text(210, 345, 'then nextLine() reads up to this \\n and returns an empty string', size=11.5, fill='bad')
f.text(36, 380, 'Fix: call nextLine() once more to finish the line, or read every line with nextLine() and parse it yourself.', size=11.5, fill='ink2')
f.save('f8-streams')
