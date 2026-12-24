# How a Bean to Bytecode lesson is written

The site: an Astro + MDX course called **Bean to Bytecode** that teaches Java 25 (JDK 25 LTS) from zero to confident.
Source: `/mnt/project-files/java-learning-site/site/`. Course map: `src/data/curriculum.js` (read-only for lesson writers).
Each module row is `[id, title, level, topics, what students build, slug, take after]`. Your lesson must cover **every topic
in the topics field** and its project must build **what the "build" field says**. The "You'll build" box at the top of the
page shows the build field automatically, so don't repeat it as a heading.

The finished example to copy is `src/pages/lessons/hello.mdx`. A longer example of the same format (in C#, from the sister
site) is `/mnt/project-files/cs-learning-site/site/src/pages/lessons/generics.mdx`.

## File and frontmatter

`src/pages/lessons/<slug>.mdx`, slug exactly as in curriculum.js.

```
---
layout: ../../layouts/Lesson.astro
title: "Generics"
track: l
module: l1
meta: about 60 minutes · 7 programs · 5-question quiz · 3 exercises
lede: "Two or three plain sentences: what this lesson is about, what you'll learn, what the project is."
---
import Fig from '../../components/Fig.astro';
import Run from '../../components/Run.astro';
import Callout from '../../components/Callout.astro';
import Quiz from '../../components/Quiz.astro';
```

Don't write `next:` (tools/link.py adds it). Count the programs honestly in `meta` (Run blocks in The code + The project; not the ones in exercises).

## Sections, in this order

1. `## <span class="sec-tag">The picture</span>Short title` – one `<Fig name="<id>-<word>" wide caption="..." />`, then
   "Three ideas carry this lesson:" and a numbered list of 3 bold ideas, each 1-3 sentences.
2. `## <span class="sec-tag">The theory</span>...` – `###` subsections explaining every topic in the topics field, with short
   ```java snippets (not runnable, no Run wrapper), tables where they help. Explain *why*, not only how.
3. `## <span class="sec-tag">The code</span>...` – 4 to 7 `<Run>` programs, each preceded or followed by a sentence or two
   that says what to notice.
4. `## <span class="sec-tag">The project</span>...` – one bigger `<Run>` (or for multi-file/tool lessons, the files and
   commands with real output) that builds the module's build field, then a paragraph explaining the interesting parts.
5. `## <span class="sec-tag">Check yourself</span>Quiz` – `<Quiz q={[ ... ]} />` with exactly 5 questions
   `{q:"...", o:["a","b","c","d"], a:1, w:"why"}` (a = index of the right option, 0-based; vary which index is right).
6. `## Exercises` – exactly 3 exercises, each:

```
<div class="ex">

#### <span>Ex 1</span>Short title

What to do, in a few sentences.

<details>
<summary>Show a solution</summary>

<Run title="...">
...
</Run>

One or two sentences about the solution if useful.

</details>
</div>
```

Use 1-3 `<Callout>`s per lesson: kinds `note`, `tip`, `warn`, `core` (Under the hood: what the JVM/javac really does),
`cs` (Coming from C#: one short comparison, at most one per lesson, only where it genuinely helps).
Inside a Callout use HTML (`<code>`, `<b>`), not Markdown backticks, and never `{` or `}` (write `&#123;` `&#125;`).

Length: about 15-25 KB per lesson (internals and capstones may be longer). Every lesson written in full: no "TODO",
no "coming soon", no placeholder sections.

## Runnable programs: `<Run>`

````
<Run title="2. Short title">

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        System.out.println("Hi");
    }
}

record Point(int x, int y) {}
```

```text
Hi
```

</Run>
````

Rules (the site's Run button sends the code to Compiler Explorer, JDK 25; `tools/check.py` treats it the same way):
- One file. Exactly one class has `public static void main(String[] args)`; call it `Main` and make it `public class Main`.
  Other types go **after** Main as top-level types **without** `public` (or nested inside Main).
- Imports at the top. Only the JDK: no third-party libraries in Run blocks.
- Output must be **deterministic**: no random without a fixed seed, no times/dates of "now" (or print them in a way that
  doesn't change), no hash-order dependence you can't guarantee (HashMap iteration order of small Integer/String keys is
  stable in practice on the same JDK, but prefer TreeMap/LinkedHashMap when order matters for the lesson's point),
  no thread timing. If a program genuinely can't be deterministic (threads, timing, memory addresses), use
  `check="skip"` (only compiled) and paste output from a real local run, and say in the text that their run may differ.
- Programs that write files, open sockets, start many threads, run long, or need lots of memory: `check="local"`.
  check.py still compiles and runs them; the site shows no Run button but says to run it locally. Files must go under a
  temp dir (`Files.createTempDirectory`) and be cleaned up; print paths relative or by file name only.
- A program meant to fail to compile: `check="error"`; the output fence holds javac's messages (check.py prints them).
- `stdin="line one\nline two"` feeds System.in. `args="a b"` gives command-line arguments.
- An uncaught exception prints a stack trace; that's fine and is compared too (the file shows as Main.java).
- Keep programs readable: 10-80 lines, 4-space indent, no line longer than ~100 chars.
- javac runs with `-Xlint:all`; a warning is a failure unless `check="nowarn"` (use only when the warning is the point).

Writing the expected output: put `FILL` as the whole text fence, then run
`python3 tools/check.py --fill <slug>`; it runs the program and writes the real output in. Then **read the output** and
make sure the text around it is true. Finally `python3 tools/check.py <slug>` must report `0 problems`.

Non-runnable snippets (Maven files, shell sessions, Spring Boot, Android, multi-file projects): plain fences ```xml,
```shell, ```java, ```kotlin, ```properties, ```yaml, ```sql, ```dockerfile. Where you can, really run them on this machine
(JDK 25 at /usr/lib/jvm/java-25-openjdk-amd64, Maven `mvn`, Gradle `gradle`, Maven Central reachable; set
`JAVA_TOOL_OPTIONS=` for clean output and `JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64`) in a scratch dir under /tmp, and paste
real output (trimmed). Don't invent version numbers: use versions you actually resolved. The Android SDK and
start.spring.io are not reachable from here: Android code can't be built here, so write it carefully against the real
Android APIs and keep it conventional.

## Figures

Each lesson has one figure (more allowed): a script `tools/figs/<id>.py` (e.g. `l1.py`) using `tools/figs/svg.py`
(read it: `Fig(w, h)`, `text`, `lines`, `rect`, `box`, `cells`, `arrow`, `line`, `path`, `circle`, `save(name)`).
Colours: `ink`, `ink2`, `mute`, `line`, track colours `f o l a k t u`, `gold`, `ok`, `bad`, `panel`.
Run `cd tools/figs && python3 <id>.py` to write `src/figs/<name>.svg`. Width 880-900, height 250-420. Keep text inside
the box (estimate ~7.5 px per character at size 12.5 in the monospace font) and no overlapping labels. The figure should
explain the lesson's main idea visually (memory diagrams, flows, tables of cost, before/after), not decorate.
Captions may use `<b>` and `<code>` but no `{ }` and no `"`.

## Voice

- Plain, friendly, exact. Second person ("you"). Short paragraphs. British spelling (behaviour, optimise, initialise).
- Never say "simply", "just", "obviously". No emoji. Don't use em dashes in prose; use commas, colons or full stops.
- Say why things are the way they are. Name the trap before the student falls in it.
- Tie examples to coffee/cafés, games, school, small shops, everyday things. Names can include Mahin, Rafi, Ana, Nadia, Tom.
- Java 25 facts must be right. Prefer modern Java (records, switch expressions, var where it helps, text blocks,
  enhanced instanceof, List.of, streams) but teach the classic forms too where students will meet them.
- MDX gotchas: in prose, `<` and `{` must be inside backticks or written as `&lt;` `&#123;`. Don't start a line with `<`
  unless it's a component. Generic types in prose go in backticks: `List<String>`.

## Don't

- Don't edit anything outside your own lesson files and `tools/figs/<id>.py` / `src/figs/<id>-*.svg`.
- Don't run `npm`, `astro build`, `git`, or `tools/link.py` (the coordinator does those).
- Never call any `mcp__hearthbot__` tool.

## Limits of the online runner (Compiler Explorer), found Dec 24
- No sockets at all: ServerSocket/Socket/DatagramSocket/HttpServer fail with "Permission denied". Mark such programs check="local".
- About ten platform threads per program (a pool of 200 failed at its 11th thread). Virtual threads are fine. CE has 2 cores.
  Run `python3 tools/threads.py <slug>` to list runnable programs whose peak thread count is over 8 (measured on 4 cores, so it overestimates).
- Programs that need a library (H2, JUnit...) use lib="h2" etc.: jars live in tools/lib/<name>/, the site shows no Run button and names the library.
- Timing programs: check="skip" (output written from a real run). If they also can't run online, check="skip local".
