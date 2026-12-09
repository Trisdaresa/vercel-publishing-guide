# Publishing your first website on Vercel

A self-paced workbook that teaches a beginner — a kid learning HTML, or an adult who never
published anything — how to get a page off their laptop and onto a real `https://` address.

Eight lessons, in order, each ending in something visible: a page in a browser, a live URL, a
green deployment. No prior knowledge of servers, Git or hosting is assumed.

**Start here:** [read the workbook (PDF, 26 pages)](publish-your-website-on-vercel.pdf) ·
[download the starter site (zip, 3 KB)](my-first-website.zip)

## What is inside

| File | What it is |
|---|---|
| [`publish-your-website-on-vercel.pdf`](publish-your-website-on-vercel.pdf) | The workbook, 26 pages, A4, printable. Start here. |
| [`publish-your-website-on-vercel.md`](publish-your-website-on-vercel.md) | The source of truth. Edit this, then rebuild the PDF. |
| [`starter-site/`](starter-site/) | A complete working site: `index.html`, `style.css`, `about.html`, `404.html`, `images/dog.svg`. |
| [`my-first-website.zip`](my-first-website.zip) | The same site zipped, for handing to someone who should not have to use git. |
| [`build.py`](build.py) | Renders the PDF from the Markdown and rebuilds the zip. |

## The lessons

1. Build a page that works on your own computer
2. The tags that do almost everything
3. Make it look good with CSS
4. **Publish it live, with no account** (Vercel Drop)
5. Claim the site and create an account
6. Deploy from the dashboard
7. GitHub + auto-deploy: every push publishes itself
8. More pages and polish

Then troubleshooting (the 11 failures the lessons actually create), safety rules, ten graded
challenges, a glossary, and a printable progress checklist.

## Read the eligibility gate before you start

Vercel's terms require you to be **16 or older** to hold an account; GitHub's require **13 or
older**. Lesson 4 needs no account at all, so a younger reader can complete that one alone. For
lessons 5–8 the account should be a parent's, with them present. The guide says this on page one
rather than burying it.

## Rebuild

The PDF is generated from the Markdown, so the two cannot drift. Python 3 with
[WeasyPrint](https://weasyprint.org/) and `markdown`:

```bash
python3 -m venv .venv
.venv/bin/pip install weasyprint markdown
.venv/bin/python build.py
```

That writes `publish-your-website-on-vercel.pdf` and `my-first-website.zip` from the current
sources. System fonts: Liberation Sans and DejaVu Sans Mono are assumed.

## Facts in this guide

Free-plan limits, the age floors, the Vercel Drop expiry behaviour and the preview/production
semantics were checked against Vercel's and GitHub's own documentation in December 2026, not
written from memory. Managed services move; if a step no longer matches the UI, the vendor docs
are right and this guide is stale — the prices, limits and gates are the parts most likely to
have changed.

## Licence

MIT — see `LICENSE`. Use it, fork it, teach with it.
