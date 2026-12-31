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

## Five cards

Each one is a 1080 by 1350 GIF: an intro with the headline number, how it added
up over the year, then the details.

| Card | What it shows | Made from |
| --- | --- | --- |
| [GitHub, you](#github-your-profile) | Your name, workplace and bio; contributions, commits, pull requests, reviews, languages and top public repositories | A JSON file saved with the GitHub CLI |
| [GitHub, a repository](#github-a-repository) | Commits, pull requests merged, issues closed, releases, stars and contributors | A JSON file saved with the GitHub CLI |
| [GitHub, an organization](#github-an-organization) | The public repositories of an organization added up: contributions, contributors, pull requests, issues, releases, stars, forks, new repositories and the top five repositories | A JSON file saved with the GitHub CLI |
| [LinkedIn, you](#linkedin-your-profile) | Impressions, followers, engagements and top posts | The export of your content analytics |
| [LinkedIn, a page](#linkedin-a-page) | Impressions, reactions, comments, reposts, clicks, the number of posts and top posts | The content export of a page you administer |

## Make your card

1. Install year-wrap. It needs Python 3.15, on Linux, macOS or Windows.
2. Get your data yourself: one script for GitHub, or the "Export" button of
   LinkedIn.
3. Run one command on the file. The GIF is written to `output/`.

```sh
pip install year-wrap
year-wrap --version
```

The steps for each platform follow. The [README][readme] has every option and
an install with all dependencies pinned by hash.

## GitHub

year-wrap does not call GitHub. You fetch your own data with the
[GitHub CLI](https://cli.github.com), and year-wrap reads the file. Check first
that `gh` is signed in to the right account:

```sh
gh auth status
```

### GitHub: your profile

year-wrap carries a shell script that asks GitHub for a year of your
contributions. Print it and pipe it to `sh` with the year:

```sh
year-wrap github-script | sh -s -- profile 2026
```

This writes `github-profile-2026.json` and prints the command for the next
step, with the address of your avatar filled in as the photo:

```sh
year-wrap github-profile github-profile-2026.json \
  --photo "https://avatars.githubusercontent.com/u/<your id>?v=4"
```

Your name, workplace and bio come from the file. `--name` and `--description`
draw others in place of the name and the bio, and `--no-description` leaves
the bio out.

- The script only reads from GitHub, with one query. To read it before you run
  it, run `year-wrap github-script` on its own.
- Private contributions count in the totals if your token can see them. Private
  repositories are never named on the card.
- The file may name private repositories. Keep it out of public places.

### GitHub: a repository

A card about one repository instead of one person: any repository your `gh`
account can read. The same script saves the data, with the owner, the name and
the year:

```sh
year-wrap github-script | sh -s -- repository OWNER/NAME 2026
year-wrap github-repository github-repository-OWNER-NAME-2026.json
```

The name and the description come from the file. `--photo logo.png` adds a
logo, and `--no-description` leaves the description out.

![The three screens of a repository card: commits counting up, a cumulative curve with pull requests, issues, releases and stars, then commits per month and weekday.](img/repository-light.png)

*A repository card. Contributors are counted; they are named only if you ask.*

- Allow about a minute for every 1,500 commits, and longer for a repository
  with tens of thousands of stars.
- Pull requests merged, issues closed and contributors are compared with the
  year before, such as "+12%".
- `--contributors` lists the five accounts with the most commits. Without it
  the card names nobody.

### GitHub: an organization

A card about every public repository of one organization, added up. The same
script saves the data, with the name of the organization and the year:

```sh
year-wrap github-script | sh -s -- organization NAME 2026
year-wrap github-organization github-organization-NAME-2026.json
```

The name and the description come from the page of the organization.
`--photo logo.png` adds a logo, and `--no-description` leaves the description
out.

![The three screens of an organization card: contributions counting up, a cumulative curve with repositories, contributors and commits, then stars, forks, new repositories and contributors as they grew, with the top repositories and languages.](img/organization-light.png)

*An organization card. It names repositories, and no person.*

- Only public repositories are read, whatever your account can see. Forks are
  left out: their commits are those of the repositories they were made from.
- A repository is read when something happened in it in the year or the year
  before. Pull requests merged, issues closed, releases, new stars, new forks,
  commits and contributors are compared with the year before.
- A large organization takes a while. The script waits when GitHub allows no
  more requests, and a run that was stopped goes on where it was when you run
  the same command again in the same directory.
- To try it on a few repositories first, name them after the year:
  `organization NAME 2026 FIRST SECOND`.

## LinkedIn

year-wrap never contacts LinkedIn. You download an export, and year-wrap reads
it. LinkedIn's figures are normally about 24 hours behind: if you want today's
stats on the card, export tomorrow.

### LinkedIn: your profile

1. On LinkedIn, open your profile.
2. Find the Analytics section, right below your summary, and press "Show all".
3. Open "Content analytics". You can also go straight to
   <https://www.linkedin.com/analytics/creator/content/>.
4. Change the date range from "Past 7 days" to "Custom", and choose the year:
   January 1 to December 31.
5. Press "Export". LinkedIn downloads an `.xlsx` file.

Keep the name of the file: your name on the card is taken from it. The export
holds no photo or headline, so pass your own:

```sh
year-wrap linkedin-profile "AggregateAnalytics_Jane Doe_2026-01-01_2026-12-31.xlsx" \
  --photo photo.jpg --description "Staff engineer and open source maintainer"
```

![The three screens of a LinkedIn card: impressions counting up, a cumulative curve with followers and engagements, then charts and top posts by date.](img/linkedin-light.png)

*A LinkedIn card. Top posts are shown by date and figures only.*

- `--demographics` adds who saw your posts: the top job title, industry and
  company size.
- Only personal profiles in English are supported.

### LinkedIn: a page

A card about a page you administer.

1. Open the page as an admin and go to Analytics, then Content. The address is
   `https://www.linkedin.com/company/<company ID>/admin/analytics/updates/`,
   with the numeric ID of your page in place of `<company ID>`.
2. Choose the date range, up to a year.
3. Press "Export". LinkedIn downloads an `.xls` file.
4. Open the file in Excel, Numbers or LibreOffice and save it as `.xlsx`.
   Change nothing else.

The export does not hold the name of the page, so pass it:

```sh
year-wrap linkedin-page page-content.xlsx --name "Your Page" \
  --description "What the page is about" --photo logo.png
```

![The three screens of a LinkedIn page card: impressions counting up, a cumulative curve with reactions, comments, reposts and clicks, then charts and top posts by date.](img/page-light.png)

*A LinkedIn page card.*

- Figures are organic and sponsored together.
- A post is shown by its date and figures only. Its title, link and author are
  never read from the file.

## Options for every card

| Option | Effect |
| --- | --- |
| `--color NAME_OR_HEX` | Main color of the charts and figures: `blue`, `green` (default), `orange`, `pink`, `purple`, `teal`, or a hex code such as `#8250df` |
| `--description TEXT` | Draw a line under the name. For GitHub it replaces the bio |
| `--force` | Overwrite existing output files |
| `--name TEXT` | Draw this name instead of the one from the file |
| `--no-description` | GitHub cards only: draw no line under the name, not even the one from the file |
| `--photo PATH_OR_URL` | Draw a picture above the name, cut to a circle |
| `--summary` | Also write the totals as JSON, named like the animation |
| `--theme NAME` | Colors of the card: `dark` (default) or `light` |

A hex code that is too close to the background of the theme is refused: a
color that reads well on the dark theme may need a deeper one on the light.

Each command lists its own options:

```sh
year-wrap linkedin-profile --help
```

## With an AI assistant

year-wrap uses no AI, but a coding assistant such as Claude Code can run it for
you. You still get the data yourself: the assistant cannot export your LinkedIn
analytics, and the GitHub script is yours to run, with your own sign-in. A
prompt like this one tells it so:

```text
Make my 2026 year-in-review cards with year-wrap
(https://github.com/year-wrap/year-wrap). Follow its README.

1. Check that it is installed with `year-wrap --version`. If it is not, ask me
   before you run `pip install year-wrap`. It needs Python 3.15.

2. GitHub. Do not fetch my data yourself. Tell me to run these two commands,
   and wait until I say they are done:

     gh auth status
     year-wrap github-script | sh -s -- profile 2026

   Then run `year-wrap github-profile github-profile-2026.json`.

3. LinkedIn. You cannot get this file. Tell me to export it, and wait for the
   path of the download:

   - open https://www.linkedin.com/analytics/creator/content/
   - change the date range to "Custom", January 1 to December 31, 2026
   - press "Export", and keep the name of the file as it is

   Then run `year-wrap linkedin-profile "<the path I give you>"`.

4. Ask me for a photo and a description, and pass only what I give you. Do not
   look them up.

5. Do not open my data files, the JSON summaries or the GIFs. Tell me only the
   status lines and the paths the tool prints.
```

For a repository, an organization or a LinkedIn page, name it in the prompt:
the commands are in the sections above. A file you saved from LinkedIn is
from yesterday at best, because its figures are about 24 hours behind.

The repository also has a [skill for Claude Code][skill] that holds these
rules, so the prompt can be one line: "make my year-wrap card from this file".
Either way the rules are instructions, not a lock: nothing technical stops a
model from opening a file, and the paths and anything you type do pass through
it.

## What it does with your data

- It runs offline. The one network request it can make is for a photo you give
  as a URL, before your file is opened.
- It prints status lines and file paths, never values from your file.
- Private GitHub repositories are never named, and an organization card leaves
  them out whole. Other people are named only when you ask for it.
- It uses no AI: the same file gives the same card.

The README says [how to verify these claims][verify] yourself.

[readme]: https://github.com/year-wrap/year-wrap#readme
[skill]: https://github.com/year-wrap/year-wrap/tree/main/skill/year-wrap
[verify]: https://github.com/year-wrap/year-wrap#how-to-verify-the-privacy-claims
