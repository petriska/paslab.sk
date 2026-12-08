# PASLAB

Personal site of Martin Petriska: programs, documentation, and notes on positron annihilation spectroscopy (PALS / CDB). Slovak is the default language at `/`. English is at `/en/`.

The published address is [https://paslab.sk/](https://paslab.sk/). The site is a static Hugo build. `hugo` writes plain files into `public/`, which can be served by GitHub Pages, Cloudflare Pages, Vercel, or nginx.

Hugo `baseURL` is `https://paslab.sk/` (`hugo.toml`).

## Requirements

- [Hugo](https://gohugo.io/installation/) **0.171.1** (the extended build is not required)
- Python 3, only for `scripts/check_site.py`

No Node.js and no asset bundler.

## Preview and build

```bash
make serve      # http://localhost:1313/  (drafts included)
make drafts     # same, explicit
make build      # production files in public/, drafts excluded
make check      # build, then check links and required pages
```

Equivalent commands:

```bash
hugo server -D --baseURL http://localhost:1313/
hugo --minify --baseURL https://paslab.sk/
python3 scripts/check_site.py public
```

`draft: true` pages are left out of `public/`. Preview them with `hugo server -D` or `make serve`.

A production build also copies `static/CNAME` to `public/CNAME`. That file is what GitHub Pages reads. Other hosts can ignore it.

## Layout

```text
hugo.toml                  baseURL, menus, languages
content/sk/                Slovak (primary, no URL prefix)
content/en/                English (/en/)
layouts/                   templates
static/                    CSS, fonts, favicon, CNAME
i18n/                      interface strings
archetypes/                hugo new skeletons
.github/workflows/pages.yml
deploy/nginx.conf.example  optional own-server config
```

Slovak and English pages that translate each other share a `translationKey`. The language switcher follows that key. If a translation is missing, it falls back to that language’s home page.

Top-level pages:

| Slovak | English |
| --- | --- |
| `/` | `/en/` |
| `/projekty/` | `/en/projects/` |
| `/dokumentacia/` | `/en/docs/` |
| `/blog/` | `/en/blog/` |
| `/o-mne/` | `/en/about/` |
| `/spolupraca/` | `/en/collaboration/` |

Projects: QtPALS, QtCDB2, cdbtools. Documentation for each program, plus tutorials and videos, lives under Dokumentácia / Docs and is linked from the project page.

Things that are not filled in yet are marked **TODO** on the page. Do not invent biography, publications, repository URLs, or screenshots. Replace the placeholders.

SourceForge projects: QtPALS `https://sourceforge.net/projects/qtpals/`, QtCDB2 `https://sourceforge.net/projects/qtcdb2/`, cdbtools `https://sourceforge.net/projects/cdbtools/`. The QtPALS branches to keep in the list are `master`, `mqtt`, `quadro`, and `trojdetektor`. What each branch contains is still TODO.

There is one unpublished Slovak post:

`content/sk/blog/casova-kalibracia-drs4-v4-adalm-pluto.md`

It stays out of the public build while `draft: true` is set.

## Add a blog post

Create both languages when you have both texts. A Slovak-only draft is fine; this repository already has one.

```bash
hugo new content/sk/blog/moj-clanok.md
hugo new content/en/blog/my-post.md
```

Set the same `translationKey` in both files. Example:

```yaml
---
title: "Názov"
date: 2026-12-06
draft: true
tags: ["DRS4"]
summary: "Jedna alebo dve vety."
translationKey: my-post
---
```

- `draft: true` hides the post from production. Remove that line when it is ready.
- `tags` build `/tags/…` and `/en/tags/…`.
- `summary` is the sentence on the home page and in the post list.
- Each language has an RSS feed: `/blog/index.xml` and `/en/blog/index.xml`.

## Add a project doc page

Docs are ordinary Markdown under the program’s folder. The sidebar lists the pages in that folder.

Slovak:

```bash
hugo new content/sk/dokumentacia/qtpals/nova-stranka.md
```

English (section name `docs`, so the `docs` archetype is used):

```bash
hugo new content/en/docs/qtpals/new-page.md
```

Give both files the same `translationKey` and a `weight` (lower numbers come first). The project page lists these pages automatically from `docsPath` in the project front matter (`/dokumentacia/qtpals` or `/docs/qtpals`).

QtCDB2 and cdbtools use the same pattern under `dokumentacia/qtcdb2`, `dokumentacia/cdbtools`, `docs/qtcdb2`, and `docs/cdbtools`.

## Add a tutorial

Tutorials are docs pages in the tutorials section. They show up in the docs sidebar under Tutoriály / Tutorials.

```bash
hugo new content/sk/dokumentacia/tutorialy/moj-navod.md
hugo new content/en/docs/tutorials/my-guide.md
```

Same `translationKey` in both. Keep unfinished steps marked TODO, as in `nastavenie-drs4-v4-v-qtpals`.

## Add a video

Add a page under the videos section:

```bash
hugo new content/sk/dokumentacia/videa/moje-video.md
hugo new content/en/docs/videos/my-video.md
```

Embed with the `youtube` shortcode. It uses a lite player: the page does not contact YouTube until the visitor clicks Play, and the iframe then loads from `youtube-nocookie.com`.

```markdown
{{< youtube id="VIDEO_ID" title="Názov videa" >}}
```

`VIDEO_ID` is the id in `https://www.youtube.com/watch?v=VIDEO_ID`, not the whole URL. Leave `id` empty for a placeholder that does not link to YouTube. That is what the two sample entries do.

## Screenshots on a project page

The QtPALS screenshots are `static/images/qtpals/qtpals-main.png` and `static/images/qtpals/qtpals-scope.png`. Both language versions of the project page list them under `screenshots`, main window first. Each picture is a link to the full-size PNG. The Scope image is also on the QtPALS documentation overview, next to the note about a 2-, 3-, or 4-detector setup.

A `png`, `jpg`, or `webp` file next to a project `index.md` still replaces the empty frame for that page. QtCDB2 and cdbtools use the empty frame.

## Theme

Light and dark follow the operating system. The header button stores an override in `localStorage`. The navigation and the theme work without JavaScript; JavaScript is only the theme memory and the YouTube click-to-play.

## GitHub Pages

The intended host is GitHub Pages on the account [petriska](https://github.com/petriska), with the custom domain `paslab.sk`.

1. Push this repository to GitHub under that account. The default branch should be `main`. The workflow deploys only pushes to `main` (and manual runs from `main`). Pull requests are built but not deployed.
2. In the repository: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Push to `main`. The workflow `.github/workflows/pages.yml` installs Hugo 0.171.1, runs `hugo --minify --baseURL https://paslab.sk/`, checks the output, and deploys the `public/` directory.
4. **Settings → Pages → Custom domain:** `paslab.sk`. Save. `static/CNAME` already contains that hostname, so later deploys keep it. Do not put `https://` in the CNAME file.
5. Add the DNS records below at Websupport. Wait until GitHub reports the DNS check as successful.
6. Then enable **Enforce HTTPS**.

The site is also a normal static directory. You do not have to use GitHub Pages. See [Other hosts](#other-hosts).

## DNS at Websupport

DNS for `paslab.sk` is at [websupport.sk](https://www.websupport.sk/). Change only the records for the apex and for `www`.

**Nechajte na pokoji záznam `hassio.paslab.sk` a všetky MX záznamy.** Do not edit, delete, or replace them. Do not add a wildcard `*.paslab.sk` — a wildcard would capture `hassio`. When you add a TXT record, add a new one. Do not overwrite an existing TXT (for example SPF for mail).

### Apex `paslab.sk`

GitHub Pages does not use a CNAME on the apex. Add four `A` records. The name in the Websupport form is `@` (or empty, meaning the domain itself).

| Type | Name | Value |
| --- | --- | --- |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |

Optional IPv6, four `AAAA` records, same name `@`:

| Type | Name | Value |
| --- | --- | --- |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |

Remove any old `A` / `AAAA` / `ANAME` / `ALIAS` on `@` that point somewhere else, or the domain will answer from both hosts. Do not remove records whose name is `hassio`, and do not remove `MX`.

### `www.paslab.sk`

| Type | Name | Value |
| --- | --- | --- |
| CNAME | `www` | `petriska.github.io` |

Websupport sometimes wants the target as `petriska.github.io.` with a trailing dot. Use the form the editor accepts. The target is the GitHub Pages host of the account, not a path to a repository.

GitHub serves `https://paslab.sk/` as the canonical site (that is the hostname in `static/CNAME` and in `baseURL`) and redirects `www.paslab.sk` to it once both names resolve to GitHub.

### Domain verification TXT

GitHub shows this after you enter the custom domain, under Pages settings. The value is unique and is not stored in this repository. Copy it from GitHub. Do not invent one.

| Type | Name | Value |
| --- | --- | --- |
| TXT | `_github-pages-challenge-petriska` | the code GitHub displays |

The name is a separate hostname, so it does not replace mail TXT records on `@`. Leave `MX` and the `hassio` record as they are.

### What a careless edit would break

- `hassio.paslab.sk` — already in use. Do not change its type, target, or proxy status.
- `MX` — mail delivery. Do not change the mail hosts, priorities, or related SPF/DKIM TXT records.
- A wildcard `*` record — would override `hassio` for names that do not have their own record. Do not create one.

## Other hosts

`make build` writes a finished site to `public/`. Upload that directory anywhere that serves static files. Keep `--baseURL https://paslab.sk/` so links and the RSS feeds use the real domain.

- **Cloudflare Pages:** build command `hugo --minify --baseURL https://paslab.sk/`, output directory `public`, Hugo 0.171.1. Point only `@` and `www` at Pages. Leave `hassio` and `MX` on their current records, and do not proxy them by accident with a wildcard.
- **Vercel:** same build command and output directory. Attach the domain `paslab.sk` and `www.paslab.sk` in the project settings. Same DNS warning.
- **nginx on your own machine:** build, copy `public/` to `/var/www/paslab`, and adapt `deploy/nginx.conf.example`. Point `@` and `www` at that server’s addresses with `A` / `AAAA` (and a CNAME from `www` to the apex if you prefer). Still do not touch `hassio` or `MX`.

`public/CNAME` is harmless on these hosts. Delete it from the upload if a host complains about an unknown file.

## Before the first public announcement

- [x] Replace the QtPALS SourceForge placeholder URL.
- [ ] Say what the four git branches are for.
- [ ] Set `params.contactEmail` in `hugo.toml` (the collaboration page then shows a `mailto` link).
- [ ] Replace the About TODOs, including publications, only with text you write yourself.
- [x] Add the QtPALS main-window screenshot.
- [ ] Add YouTube ids, and screenshots for the other programs.
- [ ] Edit the DRS4 / ADALM-Pluto draft and remove `draft: true` when it should be published.
- [ ] Confirm `hassio.paslab.sk` and the MX records still resolve exactly as before the DNS edit.
