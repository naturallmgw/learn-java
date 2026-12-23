# Bean to Bytecode

A website where students learn Java from their first program through the standard library, concurrency and real tools, and down to how the JVM runs their code. Working title.

## Run it on your computer

```sh
npm install
npm run dev
```

Then open the address it prints (it ends in `/learn-java/`).

## How it's organised

- `src/data/curriculum.js`: the whole course map. Seven sections and their lessons. A lesson counts as written once its `.mdx` file exists.
- `src/pages/lessons/*.mdx`: one file per lesson, written in Markdown. The frontmatter sets the title, track and module.
- `src/components/`: `Run` (a runnable Java program and its output), `Fig` (a drawing from `src/figs/`), `Quiz`, `Callout`.
- `src/layouts/`: the page frame and the lesson frame.
- `public/widgets.js`: the Run buttons (Compiler Explorer, JDK 25), quizzes, progress, the roast chart and the theme switch.
- `public/styles.css`: all the styling. Light ("cafe menu") and dark ("chalkboard") themes share one set of CSS variables.
- `tools/check.py`: compiles and runs every program with JDK 25 and compares the output. `tools/figs/*.py` draw the figures. `tools/link.py` sets every lesson's Next button.

## Publishing

Every push to `main` builds the site and publishes it with GitHub Pages (see `.github/workflows/deploy.yml`). In the repository's Settings > Pages, set Source to "GitHub Actions" once.

If the repository isn't called `learn-java`, change `base` in `astro.config.mjs` to match.

Progress is stored in the browser under `jv-done` (and the last lesson under `jv` by the NLM Learn hub's sync script).
