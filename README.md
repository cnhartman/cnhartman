# Chelsey Hartman | Portfolio

Static portfolio hosted on GitHub Pages, showcasing microsites I designed and coded.

**Live site:** https://cnhartman.github.io/cnhartman/

## Projects

| Folder | Project | Highlights |
| --- | --- | --- |
| [`ddho/`](ddho/) | Debates and Didactics in Hematology and Oncology | Conference microsite built with Bootstrap 4: tabbed and accordion content, faculty, agenda, fee tables, and accommodations. |
| [`yif/`](yif/) | Young Investigators Forum | Event microsite with a canvas countdown timer, faculty and past-winner modals, a colorbox gallery, and a responsive layout. |

## Documentation

| Project | Description |
| --- | --- |
| [Git and VS Code for Content Teams](guides/git-vscode/) | A plain-language guide to adopting Git for web content teams: setup, daily workflow, release process, and troubleshooting. A generalized version of a guide I wrote when rolling out Git for an online production team. Markdown source: [`docs/git-vscode-guide/`](docs/git-vscode-guide/). |

## Tech

HTML5, CSS3, JavaScript, Bootstrap 4.1, jQuery 1.11, Popper.js, Colorbox, Font Awesome, and Google Fonts (Overpass). No build step.

## Note on content

These are portfolio samples of past work. Client names, logos, faculty names and photos, venue details, and contact information have been replaced with placeholders. Forms are non-functional demos.

## Structure

```
cnhartman/            # repo root, served at https://cnhartman.github.io/cnhartman/
├── index.html        # landing page (/cnhartman/)
├── README.md
├── .nojekyll         # disables Jekyll processing on GitHub Pages
├── guides/
│   └── git-vscode/   # generated HTML pages for the guide (served at /cnhartman/guides/git-vscode/)
├── docs/
│   └── git-vscode-guide/   # Markdown source for the guide
├── tools/
│   └── build-guides.py     # rebuilds guides/ from docs/ (needs pandoc)
├── ddho/             # served at /cnhartman/ddho/
│   ├── index.html
│   ├── css/
│   ├── cbox/
│   └── images/
└── yif/              # served at /cnhartman/yif/
    ├── index.html
    ├── css/
    ├── js/
    ├── cbox/
    ├── fonts/
    └── images/
```

## Run locally

Open `index.html` in a browser, or serve the folder:

```
python -m http.server 8000
```

Then visit http://localhost:8000.

## Updating the guide

Edit the Markdown in `docs/git-vscode-guide/`, then rebuild the HTML pages:

```
python tools/build-guides.py
```

This needs [pandoc](https://pandoc.org) installed. Commit both the Markdown and the regenerated `guides/` files.

## Deployment

Published as a GitHub Pages project site from the `main` branch at the repository root, at https://cnhartman.github.io/cnhartman/. Pushing to `main` updates the site. Use relative links (`ddho/`, not `/ddho/`) so paths keep working under the `/cnhartman/` prefix.

File paths are case-sensitive on GitHub Pages, so keep file names and references exactly matched and avoid spaces in file names.
