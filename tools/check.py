#!/usr/bin/env python3
"""Compile and run every <Run> block in the lessons with JDK 25 and compare with the output shown.

  python3 tools/check.py                 # all lessons
  python3 tools/check.py hello ...       # only these slugs
  python3 tools/check.py --fill hello    # write real output into output fences that say FILL

A <Run> holds a ```java fence, then a ```text fence with what it prints.
Each program is treated exactly as the site's Run button treats it on Compiler Explorer:
the word public is dropped from top-level types, the file is saved as example.java, compiled with javac,
the class with public static void main(String[]) is found with javap and run. "example.java" in the output
becomes "Main.java", as on the site.
Props read here: stdin ("\\n" between lines), args (space separated), check ("skip" to only compile,
"local" to run here although the site shows no Run button, lib="h2,junit" adds tools/lib/<name>/*.jar to the classpath (the site then shows no Run button); a lib="junit" program with no main is run as a test suite by JUnit's console launcher, "nowarn" to allow javac warnings, "error" for a program that must fail to compile: its output fence holds javac's messages).
Also checks figures, quiz answers, braces in callouts and captions, and counts exercises and solutions.
"""
import json, os, re, subprocess, sys, tempfile, pathlib, concurrent.futures as cf
FILL = '--fill' in sys.argv
ROOT = pathlib.Path(__file__).resolve().parent.parent
LES = ROOT / 'src/pages/lessons'
FIGS = ROOT / 'src/figs'
JDK = os.environ.get('JDK25', '/usr/lib/jvm/java-25-openjdk-amd64/bin')
ENV = {k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS', 'JDK_JAVA_OPTIONS')}
ENV['TZ'] = 'UTC'
RUN = re.compile(r'<Run\b((?:[^>"\']|"[^"]*"|\'[^\']*\')*)>(.*?)</Run>', re.S)
PROP = re.compile(r'(\w+)=(?:"([^"]*)"|\'([^\']*)\')')
FENCE = re.compile(r'```(\w+)[^\n]*\n(.*?)\n```', re.S)
PUB = re.compile(r'^public\s+((?:final\s+|abstract\s+|sealed\s+|non-sealed\s+|strictfp\s+)*(?:class|interface|enum|record|@interface)\s)', re.M)
MAIN = re.compile(r'public static ?(.*?) void main\(java\.lang\.String\[\]\)')

def main_class(d):
    cls = [f for f in os.listdir(d) if f.endswith('.class')]
    if not cls: return 'Main'
    out = subprocess.run([f'{JDK}/javap'] + cls, capture_output=True, text=True, cwd=d, env=ENV).stdout
    for part in re.split(r'\n}\n', out):
        if MAIN.search(part):
            m = re.search(r'^(?:[\w-]+ )*(?:class|interface) ([^\s<{]+)', part, re.M)
            if m: return m.group(1)
    return 'Main'

def has_main(d):
    cls = [f for f in os.listdir(d) if f.endswith('.class')]
    out = subprocess.run([f'{JDK}/javap'] + cls, capture_output=True, text=True, cwd=d, env=ENV).stdout
    return bool(MAIN.search(out))

def run_tests(d, cp):
    """A JUnit program with no main: run its tests with the console launcher, keep the tree,
    the failures and the test counts, and drop timings and container counts, which vary."""
    jar = next((ROOT / 'tools/lib/junit').glob('junit-platform-console-standalone-*.jar'))
    agent = [f'-javaagent:{j}' for j in cp.split(os.pathsep) if os.path.basename(j).startswith('mockito-core')]
    p = subprocess.run([f'{JDK}/java'] + agent + ['-Xshare:off' if agent else '-Xshare:auto', '-cp', cp + os.pathsep + str(jar),
                        'org.junit.platform.console.ConsoleLauncher', 'execute', '--scan-class-path',
                        '--disable-banner', '--disable-ansi-colors', '--details=tree', '--include-engine=junit-jupiter'],
                       capture_output=True, text=True, timeout=120, cwd=d, env=ENV)
    keep = []
    for line in (p.stdout + p.stderr).splitlines():
        if re.match(r'Test run finished after \d+ ms', line) or 'containers' in line: continue
        if re.match(r'\[\s+\d+ tests (found|started|skipped|aborted)\s+\]', line) and not re.search(r'[1-9]\d* tests (skipped|aborted)', line): continue
        keep.append(line.rstrip())
    got = '\n'.join(keep).strip().replace('example.java', 'Main.java').replace(d + '/', '')
    got = re.sub(r'\n{3,}', '\n\n', got)
    return (None, got, p.returncode)

def run_one(code, props):
    """Returns (error or None, output text or None, exit code)."""
    chk = props.get('check', '')
    names = [n.strip() for n in props.get('lib', '').split(',') if n.strip()]
    if any(n in ('mockito', 'assertj') for n in names) and 'junit' not in names: names.insert(0, 'junit')
    props = dict(props, lib=','.join(names))
    libs = [str(j) for n in names for j in sorted((ROOT / 'tools/lib' / n).glob('*.jar'))]
    with tempfile.TemporaryDirectory() as d:
        cp = os.pathsep.join([d] + libs)
        src = os.path.join(d, 'example.java')
        open(src, 'w').write(PUB.sub(r'\1', code) + '\n')
        r = subprocess.run([f'{JDK}/javac', '-Xlint:all', '-Xlint:-serial', '-cp', cp, '-d', d, src], capture_output=True, text=True, cwd=d, env=ENV)
        msgs = (r.stdout + r.stderr).replace(src, 'Main.java').strip()
        if r.returncode:
            if 'error' in chk: return (None, msgs, 1)
            return ('does not compile\n' + msgs[-2500:], None, 0)
        if 'error' in chk:
            return ('was meant to fail to compile (check="error") but it compiled', None, 0)
        if 'warning' in msgs and 'nowarn' not in chk:
            return ('warnings\n' + msgs[-2000:], None, 0)
        if chk.startswith('skip'):
            return (None, None, 0)
        if 'junit' in props.get('lib', '') and (not has_main(d) or re.search(r'@(Test|ParameterizedTest)\b', code)):
            return run_tests(d, cp)
        try:
            p = subprocess.run([f'{JDK}/java', '-Xshare:auto', '-cp', cp, main_class(d)] + props.get('args', '').split(),
                               input=props.get('stdin', '').replace('\\n', '\n'), capture_output=True, text=True, timeout=120, cwd=d, env=ENV)
        except subprocess.TimeoutExpired:
            return ('timed out', None, 0)
        got = (p.stdout + p.stderr).rstrip().replace('example.java', 'Main.java').replace(d + '/', '')
        return (None, got, p.returncode)

def check_file(path):
    src = path.read_text()
    errs, fills, jobs = [], [], []
    fm = src.split('---')[1] if src.startswith('---') else ''
    for key in ('layout:', 'title:', 'track:', 'module:', 'meta:', 'lede:'):
        if key not in fm: errs.append(f'frontmatter has no {key}')
    for m in RUN.finditer(src):
        props = {k: a or b for k, a, b in PROP.findall(m.group(1))}
        fences = FENCE.findall(m.group(2))
        title = props.get('title', '?')
        if len(fences) < 2 or fences[0][0] != 'java':
            errs.append(f'{title}: needs a ```java fence and an output fence'); continue
        jobs.append((m, props, title, fences[0][1], fences[1][1]))
    with cf.ThreadPoolExecutor(4) as ex:
        results = list(ex.map(lambda j: run_one(j[3], j[1]), jobs))
    for (m, props, title, code, want), (err, got, rc) in zip(jobs, results):
        if err: errs.append(f'{title}: {err}'); continue
        if got is None:
            if want.strip() == 'FILL': errs.append(f'{title}: check="skip" output must be written by hand')
            continue
        if FILL and want.strip() == 'FILL':
            fills.append((m.group(0), m.group(0).replace('```text\nFILL\n```', '```text\n' + got + '\n```', 1)))
            print(f'--- {title} (exit {rc})\n{got}')
        elif got != want.rstrip():
            errs.append(f'{title}: output differs (exit {rc})\n--- shown\n{want.rstrip()}\n--- got\n{got}')
    nopen = len(re.findall(r'^<Run[\s>]', src, re.M))
    if nopen != src.count('</Run>'): errs.append(f"<Run> opened {nopen} times but closed {src.count('</Run>')} times")
    for block in re.findall(r'<Callout[^>]*>(.*?)</Callout>', src, re.S):
        if re.search(r'[{}]', block): errs.append('a Callout contains { or }: write &#123; and &#125; instead')
    for cap in re.findall(r'caption="([^"]*)"', src):
        if re.search(r'[{}]', cap): errs.append('a Fig caption contains { or }')
    for name in re.findall(r'<Fig name="([^"]+)"', src):
        if not (FIGS / f'{name}.svg').exists(): errs.append(f'missing figure {name}')
    # outside code fences, a bare < or { in prose breaks MDX
    prose = re.sub(r'```.*?```', '', src, flags=re.S)
    prose = re.sub(r'`[^`\n]*`', '', prose)
    for line in prose.split('\n'):
        if re.search(r'(?<![\\&])\{', line) and not re.search(r'<(Quiz|Fig|Run|Callout)|^\{q:|^\]\}|^import ', line) and not line.startswith('{q:'):
            errs.append(f'a {{ in prose (MDX reads it as code): {line[:80]}')
        if re.search(r'<(?![A-Za-z/!])', line) and not line.lstrip().startswith('{q:'):
            errs.append(f'a < in prose that is not a tag (MDX fails): {line[:80]}')
    nq = 0
    for q in re.findall(r'<Quiz q=\{(\[.*?\])\}\s*/>', src, re.S):
        try:
            data = json.loads(subprocess.run(['node', '-e', f'process.stdout.write(JSON.stringify({q}))'], capture_output=True, text=True).stdout)
            for x in data:
                nq += 1
                if not (0 <= x['a'] < len(x['o'])): errs.append(f'quiz answer out of range: {x["q"]}')
        except Exception as e:
            errs.append(f'quiz does not parse: {e}')
    if fills:
        for a, b in fills: src = src.replace(a, b, 1)
        path.write_text(src)
    return len(jobs), nq, src.count('<div class="ex">'), src.count('<details>'), errs

def main():
    only = set(a for a in sys.argv[1:] if not a.startswith('--'))
    bad = 0
    for path in sorted(LES.glob('*.mdx')):
        if only and path.stem not in only: continue
        n, nq, nex, sol, errs = check_file(path)
        print(f'{path.stem}: {n} programs, {nq} quiz questions, {nex} exercises, {sol} solutions, {len(errs)} problems')
        for e in errs: print('  ' + e.replace('\n', '\n    '))
        bad += len(errs)
    sys.exit(1 if bad else 0)

main()
