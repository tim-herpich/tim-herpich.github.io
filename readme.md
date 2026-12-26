# Personal Website

This repository hosts my personal website, built with **Hugo** and the **Blowfish** theme.

Live site: <https://tim-herpich.github.io/>

The site serves as a professional and academic landing page, combining biographical information with publications, talks, and blog-style content.

## Overview

The site showcases:

- Academic and professional biography
- Curriculum Vitae
- Independent quantitative software and applications
- Academic and industrial publications
- Academic and industrial talks
- Blog posts on finance, technology, and science

Content is Markdown-driven and structured to be easy to maintain and extend over time.

## Project Structure

```text
├── config/_default/       # Hugo and Blowfish configuration
├── assets/                # Styles, scripts, and images processed by Hugo
├── content/               # Markdown content
│   ├── posts/             # Blog posts
│   ├── publications/      # Publication items and list page
│   ├── talks/             # Talk items and list page
│   ├── projects/          # Consulting projects
│   ├── software/          # Independent software projects
│   └── cv/                # CV page
├── layouts/               # Custom Hugo templates and partials
├── static/assets/         # Images, PDFs, and icons copied as-is
├── themes/blowfish/       # Vendored Blowfish theme
├── scripts/               # Link check used by the CI
├── .github/workflows/     # Build, check and deployment workflow
└── readme.md              # Repository documentation
```

## Local Setup

Install **Hugo Extended**, version **0.158.0 to 0.161.1**. This is the range the vendored
Blowfish theme supports (see `themes/blowfish/config.toml`); newer Hugo releases may not work.
The CI builds with 0.161.1. Installers for that version are on the
[Hugo release page](https://github.com/gohugoio/hugo/releases/tag/v0.161.1). Check yours with
`hugo version`, then start the local server:

```bash
hugo server
```

The local site will be available at:

```text
http://localhost:1313
```

To run the same build and link check as the CI (the check needs Python 3.11 or newer):

```bash
hugo --gc --minify --panicOnWarning --printPathWarnings
python scripts/check_links.py public
```

## Content Management

| Content | Directory |
| --- | --- |
| Home page | `content/_index.md` |
| Blog posts | `content/posts/` |
| CV page | `content/cv/_index.md` |
| Consulting projects | `content/projects/_index.md` |
| Publications | `content/publications/` |
| Talks | `content/talks/` |
| Software projects | `content/software/_index.md` |
| Images | `static/assets/images/` |
| Publication PDFs | `static/assets/publications/` |
| Presentation PDFs | `static/assets/presentations/` |

Existing content links use `/assets/...`; Hugo serves those files from `static/assets/...`.

### Adding a blog post

Create `content/posts/YYYY-MM-DD-ShortName.markdown` and write the text in Markdown below the front matter:

```yaml
---
title: "Post title"
date: 2026-12-26
lastmod: 2026-12-26
author: "Tim Herpich"
description: "One or two sentences for the blog list, search engines and link previews."
featureimage: "/assets/images/example.png"
featureimagealt: "Description of the image"
images: ["/assets/images/social/example.jpg"]
categories: [Finance, Risk Management]
tags: [Solvency II, risk]
---
```

- The address is `/posts/<year>/<month>/<title>/`, taken from `date` and `title`. Set `slug` to choose the last part yourself.
- `featureimage` is the thumbnail in the blog list and is optional.
- `images` is the preview shown when the link is shared, ideally 1200 × 630 pixels. Without it, the
  site-wide `social/default.jpg` is used. That image contains the headline from
  `config/_default/languages.en.toml`, so replace it when the headline changes.
- Posts with a future `date` are not published until the site is built on or after that date.

### Adding a publication

Create a file such as `content/publications/26Example.markdown`:

```yaml
---
type: "Journals"
title: "Publication title"
authors: "Herpich T., and Esposito M."
journal: "Physical Review E"
year: 2026
volume: 99
article: "022135"
link: "https://example.com/paper"
preprint: "https://arxiv.org/abs/0000.00000"
---
```

- `type` must be `Whitepapers`, `Journals`, `Theses` or `Other`. Any other value is missing from the "Type" view.
- `volume`, `article`, `link`, `preprint`, `press` and `thesis` are optional; the last four are shown as links.
- For a PDF hosted here, put it in `static/assets/publications/` and link to `/assets/publications/<file>.pdf`.

### Adding a talk

Put the slides in `static/assets/presentations/` and create a file such as `content/talks/26Example.markdown`:

```yaml
---
type: "Conferences"
title: "Talk title"
location: "Event, city, country"
year: 2026
presentation: "/assets/presentations/26Example.pdf"
---
```

`type` must be `Conferences` or `Online`. Any other value is missing from the "Type" view. `presentation` is optional.

### Adding a consulting project

Projects are entries in `content/projects/_index.md`. Add the project to `featured` (large cards) or
`additional` (compact cards), and add a matching line to `timeline`, newest first:

```yaml
portfolio:
  featured:
    - title: "Project title"
      role: "Project Lead"
      industry: "Global Insurance Group"
      icon: "shield"
      summary: "One sentence on the project."
      achievements:
        - "What was delivered."
      technologies:
        - "Python"
      competencies:
        - Risk Modelling
  timeline:
    - year: "2026"
      project: "Project title"
      industry: "Global Insurance Group"
```

`icon` is the name of a file in `themes/blowfish/assets/icons/` without `.svg`. Describe clients
generically and don't name them, because this site and repository are public.

### Adding software

Append an entry to the `software` list in `content/software/_index.md`, using Asset Alchemy as the example.
Optional fields that are left out are not shown.

| Field | Content |
| --- | --- |
| `id`, `title`, `subtitle`, `summary`, `description` | Always provide; `id` is a unique URL fragment |
| `technologies`, `domains` | Always provide, as lists |
| `category`, `status`, `version`, `release_date`, `license` | Optional details; the date is `YYYY-MM-DD` |
| `application`, `application_invitation` | Optional live URL and the text that follows its link |
| `source` | Optional public repository URL |
| `access` | For private repositories instead of `source`: `description`, `contact` (e.g. `/#contact`) and `label` |
| `post` | Optional related post as a Hugo content path |
| `preview`, `logo` | Optional images with `src`, `alt`, `width` and `height` |

## Continuous Integration and Deployment

`.github/workflows/ci.yml` runs on pull requests to `main`, pushes to `main` and manual starts.

1. **Build:** builds the site with Hugo and fails on errors and warnings.
2. **Link check:** `scripts/check_links.py` fails if an internal link, image, PDF or anchor doesn't exist.
   External links are not checked.
3. **Deploy:** on `main` only, and only if the first two steps pass, publishes the site to GitHub Pages.

`main` only accepts squash-merged pull requests with a passing `build` check. To publish a change, push a
branch, open a pull request and merge it; the site updates shortly afterwards.

The deployment requires **Settings → Pages → Source** to be set to **GitHub Actions**. Dependabot proposes
updates to the workflow's actions once a month.

## Software Licensing

Software shown on the site is developed independently, with all rights reserved. Any commercial use of an
application and any use of its source code require prior written permission from Tim Herpich, even after access
to a repository has been granted. Keep each project's repository license consistent with the notice on the
website, and check functionality and licensing before publishing an entry.

## License

© Tim Herpich. All rights reserved.

The content of this website, including but not limited to text, articles, blog posts, publications, figures, and presentations, is not licensed for reuse.

If you are interested in reusing any part of the content, please contact me directly to request permission.

Unauthorized use of this material is prohibited.
