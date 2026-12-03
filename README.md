# Chelsey Hartman | Portfolio

Static portfolio hosted on GitHub Pages, showcasing microsites I designed and coded.

**Live site:** https://cnhartman.github.io

## Projects

| Folder | Project | Highlights |
| --- | --- | --- |
| [`ddho/`](ddho/) | Debates and Didactics in Hematology and Oncology | Conference microsite built with Bootstrap 4: tabbed and accordion content, faculty, agenda, fee tables, and accommodations. |
| [`yif/`](yif/) | Young Investigators Forum | Event microsite with a canvas countdown timer, faculty and past-winner modals, a colorbox gallery, and a responsive layout. |

## Tech

HTML5, CSS3, JavaScript, Bootstrap 4.1, jQuery 1.11, Popper.js, Colorbox, Font Awesome, and Google Fonts (Overpass). No build step.

## Note on content

These are portfolio samples of past work. Client names, logos, faculty names and photos, venue details, and contact information have been replaced with placeholders. Forms are non-functional demos.

## Structure

```
.
├── index.html        # landing page
├── .nojekyll         # disables Jekyll processing on GitHub Pages
├── ddho/
│   ├── index.html
│   ├── css/
│   ├── cbox/
│   └── images/
└── yif/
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

## Deployment

Published from the `main` branch at the repository root via GitHub Pages. Pushing to `main` updates the site.

File paths are case-sensitive on GitHub Pages, so keep file names and references exactly matched and avoid spaces in file names.
