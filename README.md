# Hangcheng Dong's academic homepage

A lightweight, responsive static homepage for https://donghangcheng.github.io.
Inspired by the clean sidebar and typography of AcademicPages. No external
JavaScript, fonts, analytics, or build dependencies are needed to view the site.

## Pages

- Homepage: `/`
- Publications: `/publications/`
- Awards: `/awards/`
- Academic Activities: `/academic-activities/`
- Interests & Projects: `/selected-projects/`

## Update content

Edit `site.json`, then run:

```sh
python3 build.py
python3 check_site.py
python3 -m http.server 8000
```

Open http://localhost:8000. Commit the data and generated HTML together.
Layout and shared styles live in `build.py` and `style.css`.

Only confirmed profile details are populated. Awards, activities, education,
research interests, projects, photograph, and Google Scholar remain empty until
confirmed. The HD monogram is a placeholder, not a personal photograph.

## Publication policy

List only published papers or acceptance announcements already made public by an
author or the venue. An accepted paper must be marked **Accepted**, not published.
Never add a private manuscript, submission draft, private repository URL, abstract,
or unpublished research asset. Do not import papers based on a matching name alone.

Public metadata checked on 2026-12-03:

- **FlexSpGEMM** — publicly announced as accepted to PPoPP 2027 on
  [Prof. Zhuoran Song's homepage](https://songzhuoran.github.io/).
  No publisher record or public manuscript was verified; no PDF is linked.
- **PQuant** — online publication dated 2026-11-14 in the publisher-deposited
  [Crossref record](https://api.crossref.org/works/10.1145/3860528).
  [Publisher DOI](https://doi.org/10.1145/3860528). No manuscript is bundled.

The source URLs and verification dates are recorded per paper in `site.json`.

## GitHub Pages

Publish from the `main` branch and repository root in Settings → Pages.
The checked-in HTML is ready to serve; `.nojekyll` disables Jekyll processing.
No secrets or private credentials belong in this repository.
