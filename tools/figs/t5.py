from svg import Fig
f = Fig(900, 330)
f.text(20, 28, 'Code writes to a logging API; configuration decides which lines go where', size=14, weight=700, mono=False)
f.rect(20, 60, 200, 110, fill='a', stroke='a', op=.15, r=8)
f.lines(32, 86, ['log.debug(...)', 'log.info(...)', 'log.warn(...)', 'log.error(..., e)'], size=12, gap=22)
f.arrow(222, 115, 262, 115)
f.rect(264, 70, 170, 90, fill='panel', stroke='line', r=8)
f.text(349, 100, 'API', size=12, anchor='middle', weight=700); f.text(349, 120, 'SLF4J or', size=11, anchor='middle'); f.text(349, 138, 'System.Logger', size=11, anchor='middle')
f.arrow(436, 115, 476, 115)
f.rect(478, 70, 170, 90, fill='panel', stroke='line', r=8)
f.text(563, 100, 'implementation', size=12, anchor='middle', weight=700); f.text(563, 120, 'Logback or', size=11, anchor='middle'); f.text(563, 138, 'java.util.logging', size=11, anchor='middle')
f.arrow(650, 95, 690, 80); f.arrow(650, 135, 690, 150)
f.rect(692, 60, 190, 40, fill='k', stroke='k', op=.15, r=6); f.text(702, 85, 'console, INFO and up', size=11)
f.rect(692, 130, 190, 40, fill='k', stroke='k', op=.15, r=6); f.text(702, 155, 'file or log service', size=11)
levels = [('TRACE', 'mute'), ('DEBUG', 'mute'), ('INFO', 'c'), ('WARN', 'a'), ('ERROR', 'r')]
f.text(20, 210, 'Levels, quietest to loudest. A logger set to INFO drops TRACE and DEBUG before building them.', size=12, fill='ink2', mono=False)
for i, (lv, col) in enumerate(levels):
    x = 20 + i * 140
    f.rect(x, 226, 126, 34, fill=col, stroke=col, op=.25 if i >= 2 else .1, r=6); f.text(x + 63, 248, lv, size=12, anchor='middle', weight=700)
f.text(20, 296, 'Settings follow the same idea: defaults, overridden by a file, by environment variables, then by the command line.', size=12, fill='ink2', mono=False)
f.save('t5-logging')
