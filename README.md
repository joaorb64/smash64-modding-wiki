https://joaorb64.github.io/smash64-modding-wiki/

# Smash 64 Modding Wiki

Docs for making characters, stages and items with Smash Remix +Extra and Blender. Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

## Serve locally

With [uv](https://docs.astral.sh/uv/) (no install needed):

```
uv run --with mkdocs-material --with mkdocs-redirects \
  --with mkdocs-git-committers-plugin-2 --with mkdocs-git-revision-date-localized-plugin \
  mkdocs serve
```

Open http://127.0.0.1:8000. It reloads when you save a page.

Or with pipenv: `pipenv install && pipenv run mkdocs serve`.

`mkdocs build` writes the static site to `site/` (ignored by git). The committers plugin
only shows authors when `MKDOCS_GIT_COMMITTERS_APIKEY` is set; otherwise it warns, which is fine.

## Layout

- `docs/` pages, one folder per tab. Images go next to the page that uses them.
- `docs/legacy-tools/` old GoldEditor-era pages, kept for reference. Old URLs redirect there.
- `PLAN.md` rework plan.
- Pushing to `main` deploys to GitHub Pages (`.github/workflows/ci.yml`).

## Writing pages

Short and simple: a few steps, one screenshot per step, no long prose.
Examples use Dream Land (stages) and Mario / Kirby (characters).
