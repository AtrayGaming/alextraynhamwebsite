# Alex Traynham’s portfolio

[Visit the live site](https://alextraynham.com/) · [Browse the work](https://alextraynham.com/work) · [Download the résumé](https://alextraynham.com/resume)

I make videos, work with guests, and train new Team Members at Epic Universe. This site brings together published creator work, campaign and writing samples, and guest-experience projects.

## Start here

| Project | What’s inside |
| --- | --- |
| [AtrayGaming](https://alextraynham.com/youtube-content) | A YouTube channel I run, published videos, and a dated look at what people watched. |
| [Game Generations](https://alextraynham.com/game-generations) | The first three posts our UCF team published for a retro-versus-modern gaming brand, and what I owned as content strategist. |
| [One Group, Different Speeds](https://alextraynham.com/one-group-different-speeds) | An independent Celestial Park video concept with a script, storyboard, and email-to-landing-page sample. |

## How the site is organized

| Path | Purpose |
| --- | --- |
| `index.html`, `work.html`, other top-level HTML | The pages. Cloudflare Pages serves them at extensionless URLs. |
| `style.css`, `script.js` | Shared styles and the redirect helper for old homepage links. |
| `assets/`, top-level PDFs | Images, audio, video, and public documents. Keep existing public filenames and links stable. |
| `functions/api/contact.js` | The contact form handler. Production uses Turnstile and a configured email binding. Never commit local credentials. |
| `_redirects`, `robots.txt`, `sitemap.xml` | Public redirects and search engine settings. |
| `scripts/check_release.py` | Checks local links, section anchors, the sitemap, and the résumé file. |

## Work on a change

The site uses static HTML, CSS, and JavaScript. There’s no package install or build command for the pages.

1. Edit on a feature branch. For a quick local look, run `python3 -m http.server 8000` from the repository root and open `http://localhost:8000/index.html`. That server doesn’t mimic Cloudflare’s extensionless routes or contact form.
2. Run `python3 scripts/check_release.py`. The pull request runs the same check in GitHub Actions.
3. Open the Cloudflare Pages preview linked in the pull request. Check the changed pages on desktop and mobile, including any downloads, keyboard navigation, and links into those pages. Use the contact email link if the preview does not have the form bindings.
4. Merge to `main` only after approving the preview. That publishes to [alextraynham.com](https://alextraynham.com/). Check the public pages after deployment. If needed, roll back in Cloudflare Pages and revert the release commit so Git matches production.

## Publishing notes

- Label published work, coursework, and untested concepts accurately. Keep dated metrics tied to their sources, and update Home, Experience, and the résumé together when training numbers change.
- Check time-sensitive entries, including school and job start dates, when updating the page that mentions them.
- Add new public pages to the sitemap. Keep existing routes, section links, and PDF filenames stable. Bump the version in CSS or JavaScript links if shared files change.
