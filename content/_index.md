---
description: >-
  year-wrap makes a looping year-in-review card from your own GitHub or
  LinkedIn data, on your own machine. It logs in to nothing, posts nothing and
  uses no AI.
headline: Your year in review, from your own data.
lead: >-
  year-wrap turns a file you downloaded yourself into a looping card in three
  screens, on your own machine. It logs in to nothing, posts nothing and uses
  no AI.
title: "year-wrap: a year-in-review card from your own data"
---

![The three screens of a GitHub card: contributions counting up, a cumulative curve with totals and languages, then charts per month and weekday with top repositories.](img/github-light.png)

*The three screens of a GitHub card. Every name and number in the examples on
this page is made up.*

## Four cards

Each one is a 1080 by 1350 GIF: an intro with the headline number, how it added
up over the year, then the details.

| Card | What it shows | Command |
| --- | --- | --- |
| GitHub, you | Contributions, commits, pull requests, reviews, languages and top public repositories | `year-wrap github-profile` |
| GitHub, a repository | Commits, pull requests merged, issues closed, releases, stars and contributors | `year-wrap github-repository` |
| LinkedIn, you | Impressions, followers, engagements and top posts from your creator analytics export | `year-wrap linkedin-profile` |
| LinkedIn, a page | Impressions, reactions, comments, reposts and clicks from a page's content export | `year-wrap linkedin-page` |

![The three screens of a LinkedIn card: impressions counting up, a cumulative curve with followers and engagements, then charts and top posts by date.](img/linkedin-light.png)

*A LinkedIn card. Top posts are shown by date and figures only.*

![The three screens of a repository card: commits counting up, a cumulative curve with pull requests, issues, releases and stars, then commits per month and weekday.](img/repository-light.png)

*A repository card. Contributors are counted; they are named only if you ask.*

![The three screens of a LinkedIn page card: impressions counting up, a cumulative curve with reactions, comments, reposts and clicks, then charts and top posts by date.](img/page-light.png)

*A LinkedIn page card.*

## Make your card

1. Get your data yourself: one script for GitHub, or the "Export" button
   of your [LinkedIn analytics](https://www.linkedin.com/analytics/creator/content/).
2. Install year-wrap. It needs Python 3.15.
3. Run one command on the file. The GIF is written to `output/`.

```sh
pip install year-wrap
year-wrap github-profile github-profile-2026.json --theme dark
```

The [README][readme] has the exact steps for each source, every option, and an
install with all dependencies pinned by hash.

## What it does with your data

- It runs offline. The one network request it can make is for a photo you give
  as a URL, before your file is opened.
- It prints status lines and file paths, never values from your file.
- Private GitHub repositories are never named. Other people are named only when
  you ask for it.
- It uses no AI: the same file gives the same card.

The README says [how to verify these claims][verify] yourself.

[readme]: https://github.com/year-wrap/year-wrap#readme
[verify]: https://github.com/year-wrap/year-wrap#how-to-verify-the-privacy-claims
