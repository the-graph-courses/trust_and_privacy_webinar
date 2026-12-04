# Trust & Privacy for AI Agents in Health Research

Materials from the live session for the University of Geneva's CAS in Health Data Science (2 December 2026).

- **Slides:** [PDF](slides/trust_privacy_ai_agents_slides.pdf) · [PowerPoint](slides/trust_privacy_ai_agents_slides.pptx)
- **Example notebooks:** <https://the-graph-courses.github.io/trust_and_privacy_webinar/> (short audit example) and [figure1.html](https://the-graph-courses.github.io/trust_and_privacy_webinar/figure1.html) (full Figure 1 notebook from the live demo)
- **Data** (public, de-identified Yaoundé COVID-19 serosurvey, [Nwosu et al. 2021](https://www.nature.com/articles/s41467-021-25946-0)):
  [survey data](audit_notebook/data/yaounde_covid_en.zip) · [neighbourhood shapefiles](audit_notebook/data/cite_verte_health_areas.zip)

## Repo layout

| Folder | Contents |
|---|---|
| `slides/` | Session slides |
| `audit_notebook/` | Quarto source for the notebooks (`index.qmd`, `figure1.qmd`), plus the data |
| `docs/` | Rendered site served by GitHub Pages (don't edit by hand) |

To rebuild the site: `cd audit_notebook && quarto render` (needs R with tidyverse).
