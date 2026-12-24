#!/usr/bin/env python3
"""Find Run blocks that start too many platform threads for Compiler Explorer.

Compiler Explorer's sandbox lets a Java program start only about ten threads of its own
(a fixed pool of 200 failed at its 11th thread). Virtual threads are fine: they share a few carriers.
This runs every Run block that the site lets students run (no check="local", no lib) under a wrapper
that prints the JVM's peak live thread count, and lists those above the limit.
  python3 tools/threads.py [slug ...]
"""
import os, re, subprocess, sys, tempfile, pathlib, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parent.parent
LES = ROOT / 'src/pages/lessons'
JDK = '/usr/lib/jvm/java-25-openjdk-amd64/bin'
ENV = {k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS', 'JDK_JAVA_OPTIONS')}
ENV['TZ'] = 'UTC'
RUN = re.compile(r'<Run\b((?:[^>"\']|"[^"]*"|\'[^\']*\')*)>(.*?)</Run>', re.S)
PROP = re.compile(r'(\w+)=(?:"([^"]*)"|\'([^\']*)\')')
FENCE = re.compile(r'```(\w+)[^\n]*\n(.*?)\n```', re.S)
PUB = re.compile(r'^public\s+((?:final\s+|abstract\s+|sealed\s+|non-sealed\s+|strictfp\s+)*(?:class|interface|enum|record|@interface)\s)', re.M)
MAIN = re.compile(r'public static ?(.*?) void main\(java\.lang\.String\[\]\)')
PEAK = '''import java.lang.management.*;
public class PeakWrap { public static void main(String[] a) throws Throwable {
  ThreadMXBean t = ManagementFactory.getThreadMXBean();
  int base = t.getThreadCount();
  Runtime.getRuntime().addShutdownHook(new Thread(() -> System.err.println("@@PEAK " + (t.getPeakThreadCount() - base))));
  String[] rest = java.util.Arrays.copyOfRange(a, 1, a.length);
  try { Class.forName(a[0]).getMethod("main", String[].class).invoke(null, (Object) rest); }
  catch (java.lang.reflect.InvocationTargetException e) { throw e.getCause(); }
}}'''
WRAP = tempfile.mkdtemp()
open(os.path.join(WRAP, 'PeakWrap.java'), 'w').write(PEAK)
subprocess.run([f'{JDK}/javac', '-d', WRAP, os.path.join(WRAP, 'PeakWrap.java')], check=True, env=ENV)
LIMIT = int(os.environ.get('LIMIT', '8'))

def main_class(d):
    cls = [f for f in os.listdir(d) if f.endswith('.class')]
    out = subprocess.run([f'{JDK}/javap'] + cls, capture_output=True, text=True, cwd=d, env=ENV).stdout
    for part in re.split(r'\n}\n', out):
        if MAIN.search(part):
            m = re.search(r'^(?:[\w-]+ )*(?:class|interface) ([^\s<{]+)', part, re.M)
            if m: return m.group(1)
    return 'Main'

def peak(code, props):
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, 'example.java')
        open(src, 'w').write(PUB.sub(r'\1', code) + '\n')
        r = subprocess.run([f'{JDK}/javac', '-nowarn', '-d', d, src], capture_output=True, text=True, env=ENV)
        if r.returncode: return None
        try:
            p = subprocess.run([f'{JDK}/java', '-cp', d + os.pathsep + WRAP, 'PeakWrap', main_class(d)] + props.get('args', '').split(),
                               input=props.get('stdin', '').replace('\\n', '\n'), capture_output=True, text=True, timeout=120, env=ENV)
        except subprocess.TimeoutExpired:
            return -1
        m = re.search(r'@@PEAK (\d+)', p.stderr)
        return int(m.group(1)) if m else None

jobs = []
only = set(sys.argv[1:])
for path in sorted(LES.glob('*.mdx')):
    if only and path.stem not in only: continue
    for m in RUN.finditer(path.read_text()):
        props = {k: a or b for k, a, b in PROP.findall(m.group(1))}
        if 'local' in props.get('check', '') or 'error' in props.get('check', '') or props.get('lib'): continue
        f = FENCE.findall(m.group(2))
        if f and f[0][0] == 'java': jobs.append((path.stem, props.get('title', '?'), f[0][1], props))
with cf.ThreadPoolExecutor(3) as ex:
    res = list(ex.map(lambda j: peak(j[2], j[3]), jobs))
bad = 0
for (slug, title, _, _), n in zip(jobs, res):
    if n is not None and n > LIMIT:
        bad += 1; print(f'{slug}: "{title}" peaks at {n} extra threads')
print(f'{len(jobs)} runnable programs, {bad} over {LIMIT} extra threads')
