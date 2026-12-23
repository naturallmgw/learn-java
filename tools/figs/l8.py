from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'Bytes or characters: every file is bytes, and a charset turns them into text', size=14, weight=700, mono=False)
# file
f.rect(20, 56, 200, 150, fill='k', stroke='k', op=.08, r=10)
f.text(36, 80, 'notes.txt on disk', size=12.5, weight=700)
f.cells(36, 96, ['63', '61', '66', 'C3', 'A9'], w=34, h=30, col='k', size=12)
f.text(36, 148, 'c   a   f   é (2 bytes)', size=11.5, fill='mute')
f.text(36, 172, 'UTF-8 bytes, in hex', size=11.5, fill='mute')
# byte path
f.box(280, 60, 230, 48, 'InputStream / OutputStream', col='a', size=12, sub='bytes: images, zip, anything')
f.box(280, 140, 230, 48, 'Reader / Writer', col='l', size=12, sub='chars, decoded with a charset')
f.arrow(222, 100, 278, 84); f.arrow(222, 140, 278, 164)
f.text(232, 210, 'InputStreamReader(in, UTF_8)', size=11, fill='mute')
f.box(570, 140, 150, 48, 'BufferedReader', col='l', size=12, sub='readLine(), lines()')
f.arrow(512, 164, 568, 164)
f.box(570, 60, 150, 48, 'byte[]', col='a', size=12, sub='readAllBytes()')
f.arrow(512, 84, 568, 84)
f.box(750, 140, 130, 48, '"café"', col='o', size=13, sub='a String')
f.arrow(722, 164, 748, 164)
# Files shortcuts
f.rect(20, 236, 860, 112, fill='panel', stroke='line', r=10)
f.text(36, 260, 'java.nio.file.Files does the plumbing for you (UTF-8 by default):', size=12.5, weight=700)
f.lines(36, 284, ['Files.readString(path)   Files.readAllLines(path)   Files.lines(path)   Files.readAllBytes(path)',
                  'Files.writeString(path, text)   Files.write(path, lines)   Files.newBufferedReader / newBufferedWriter',
                  'Files.exists  createDirectories  list  walk  copy  move  delete  size'], size=12, fill='ink2', gap=20)
f.save('l8-io')
