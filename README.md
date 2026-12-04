# Trust & Privacy for AI Agents in Health Research

Materials from the live session for the University of Geneva's CAS in Health Data Science (2 December 2026).

- **Slides:** [PDF](https://the-graph-courses.github.io/trust_and_privacy_webinar/slides/trust_privacy_ai_agents_slides.pdf) · [PowerPoint](site/slides/trust_privacy_ai_agents_slides.pptx)
- **Example notebooks:** <https://the-graph-courses.github.io/trust_and_privacy_webinar/> (short audit example) and [figure1.html](https://the-graph-courses.github.io/trust_and_privacy_webinar/figure1.html) (full Figure 1 notebook from the live demo)
- **LinkedIn graphic:** [Trust and privacy for AI agents in health research](social/linkedin_4x5_B_medium_text.png)
- **Data** (public, de-identified Yaoundé COVID-19 serosurvey, [Nwosu et al. 2021](https://www.nature.com/articles/s41467-021-25946-0)):
  [survey data](site/data/yaounde_covid_en.zip) · [neighbourhood shapefiles](site/data/cite_verte_health_areas.zip)

## Slides QR code

<img src="site/slides/slides_qr.png" alt="QR code linking to the slides PDF" width="220">

<https://the-graph-courses.github.io/trust_and_privacy_webinar/slides/trust_privacy_ai_agents_slides.pdf>

## Repo layout

| Folder | Contents |
|---|---|
| `site/` | Quarto source for the site: notebooks (`index.qmd`, `figure1.qmd`), data and slides |
| `docs/` | Rendered site served by GitHub Pages (don't edit by hand) |
| `social/` | LinkedIn graphics, layout variants and their Python generator |

To rebuild the site: `cd site && quarto render` (needs R with tidyverse).
