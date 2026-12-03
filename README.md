# Hangcheng Dong's academic homepage

A lightweight, responsive static homepage for https://donghangcheng.github.io.
Inspired by the clean sidebar and typography of AcademicPages. No external
JavaScript, fonts, analytics, or build dependencies are needed to view the site.

## Homepage sections

- Homepage: `/`
- News: `/#news`
- Publications: `/#publications`
- Academic Activities: `/#academic-activities`
- Research Interests: `/#research-interests`

The former subpage URLs redirect to the corresponding sections of the homepage.

## Update content

Edit `site.json`, then run:

```sh
python3 build.py
python3 check_site.py
python3 -m http.server 8000
```

Open http://localhost:8000. Commit the data and generated HTML together.
Layout and shared styles live in `build.py` and `style.css`.

The profile photo is a lightly retouched version of a user-provided graduation
portrait. Only the final portrait is published; the original photo is not bundled.
Activities, education, and Google Scholar remain empty until confirmed. Interests
focus on GPU computing, sparse linear algebra, architecture, and efficient AI.
Projects have been removed. RPPS-TDC is not used to infer research interests.

News appears before Publications and lists only PQuant and FlexSpGEMM, newest
first. PQuant uses its verified online publication date, 2026-11-14. Hangcheng Dong
confirmed FlexSpGEMM's acceptance date as 2026-10-28. Each news sentence begins
with 🎉; there are no Details links. RPPS-TDC remains in Publications only.

## Publication policy

List only published papers or acceptance announcements already made public by an
author or the venue. An accepted paper must be marked **Accepted**, not published.
Never add a private manuscript, submission draft, private repository URL, abstract,
or unpublished research asset. Do not import papers based on a matching name alone.

Public metadata checked on 2026-12-03:

- **FlexSpGEMM** — publicly announced as accepted to PPoPP 2027 on
  [Prof. Zhuoran Song's homepage](https://songzhuoran.github.io/).
  No publisher record or public manuscript was verified; no PDF is linked.
  Hangcheng Dong confirmed equal contribution by Ruiyang Chen and Hangcheng Dong,
  and corresponding authorship by Zhuoran Song, on 2026-12-03.
- **PQuant** — online publication dated 2026-11-14 in the publisher-deposited
  [Crossref record](https://api.crossref.org/works/10.1145/3860528).
  [Publisher DOI](https://doi.org/10.1145/3860528). No manuscript is bundled.
- **RPPS-TDC** — IEEE Transactions on Services Computing 17(6): 4239–4253 (2024).
  [Publisher DOI](https://doi.org/10.1109/TSC.2024.3470320),
  [Crossref record](https://api.crossref.org/works/10.1109/TSC.2024.3470320), and
  [coauthor's public record](https://faculty.csu.edu.cn/liuanfeng/en/lwcg/4267/content/61062.htm).

All three venues are marked CCF-A using the CCF recommended venue lists for
[architecture and parallel computing](https://www.ccf.org.cn/Academic_Evaluation/ARCH_DCP_SS/)
and [software engineering](https://www.ccf.org.cn/Academic_Evaluation/TCSE_SS_PDL/).

The source URLs and verification dates are recorded per paper in `site.json`.

## GitHub Pages

Publish from the `main` branch and repository root in Settings → Pages.
The checked-in HTML is ready to serve; `.nojekyll` disables Jekyll processing.
No secrets or private credentials belong in this repository.
