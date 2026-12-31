# year-wrap.github.io

The source of <https://year-wrap.github.io>, the site of
[year-wrap](https://github.com/year-wrap/year-wrap), built with
[Hugo](https://gohugo.io). The text is Markdown.

| File | What it is |
| --- | --- |
| `content/_index.md` | The landing page: its text, in Markdown |
| `layouts/index.html` | The frame around the text: head, styles, header and footer |
| `layouts/_default/_markup/render-image.html` | Draws a picture for the light and the dark ground from one line of Markdown |
| `hugo.toml` | Site settings: the address, the repository, the footer line |
| `static/img/` | Example cards, drawn from the synthetic test fixtures of year-wrap |
| `static/logos/logo.svg` | The logo, in one color |
| `static/logos/png/` | The logo as PNG: four colors on a transparent ground and one on a dark tile, at 32, 64, 180 and 512 pixels |
| `static/logos.html` | The logo at several sizes on both grounds, for review; not linked from the landing page |
| `make_logos.py` | Redraws `static/logos/png/` after the logo changes: `uv run --with pillow python make_logos.py` |

A picture is written once in the Markdown, with its light version
(`img/github-light.png`). The dark one, named the same with `-dark`, is shown
to a reader whose system is set to dark.

To preview at `localhost:1313`:

```sh
hugo server
```

To build into `public/`, which git ignores:

```sh
hugo
```

## Example cards

The pictures in `static/img/` are drawn in the
[year-wrap](https://github.com/year-wrap/year-wrap) repository, from its test
fixtures. After the cards change, redraw them from a checkout of it, with the
path of this repository's `static/img/`:

```sh
uv run python scripts/make_examples.py ../year-wrap.github.io/static/img
```

## Publishing

The `Site` workflow builds the site and publishes it to GitHub Pages on every
push to `main`, and when it is run by hand. For it to work, set the source to
"GitHub Actions" under Settings, Pages in the repository. The workflow takes
the address from those settings.
