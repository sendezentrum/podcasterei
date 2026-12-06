
This file provides guidance to AI Agents e.g. Claude Code (claude.ai/code) when working with files in this repository.

## What this repository is

An **Obsidian vault** documenting the German-speaking (DACH) podcast ecosystem — its people, organizations, projects, networks, and events. Content is in German. There are no build, lint, or test commands.

Remote `origin` (`ssh://git@codeberg.org/sendezentrum/podcasterei.git`) is configured with a second pushurl to `git@github.com:sendezentrum/podcasterei.git` — a plain `git push origin main` pushes to both codeberg and GitHub as equal masters (not a one-way mirror). Separate `github` and `codeberg` remotes also exist, each pointing at just one host, for fetching from or pushing to a single remote alone if needed.

## Directory structure

| Folder | Content |
|--------|---------|
| `01_event-series/` | Recurring podcast conferences and events |
| `02_networks/` | Podcast networks and communities |
| `03_orgs/` | Organizations (companies, platforms) |
| `04_projects/` | Tools and larger initiatives (Podlove, Ultraschall, etc.) |
| `05_shows/` | Individual podcasts |
| `10_people/` | Person profiles |
| `50_questionnaires/` | Survey and interview data |
| `99_community/` | Contribution guidelines and template examples |
| `templates/` | Obsidian Templater templates (one per entity type) |

## Frontmatter schema by type

All notes use YAML frontmatter. The `type` field uses [schema.org](https://schema.org) type names. The `type` field determines the template:

- **Person** (`templates/Personen_Vorlage.md`): `name`, `contributes`, `orgs`, `podcasts`, `topics`, `source`, `checked`
- **Project** (`templates/Projekt_Vorlage.md`): `name`, `beteiligte`, `podcasts`, `events`, `topics`, `source`, `checked`
- **Organization** (`templates/Firma_Vorlage.md`): `name`, `podcasts`, `projekte`, `labels`, `events`, `topics`, `source`, `checked`
- **Event** (`templates/Event_Vorlage.md`): `name`, `date`, `participants`, `orgs`, `podcasts`, `topics`, `source`, `checked`
- **PodcastSeries** (shows): `name`, `participants`, `orgs`, `podcasts`, `topics`, `url`, `inception`, `source`, `checked`
- **PodcastEpisode** (individual talks): `name`, `event`, `speakers`, `video`, `topics`, `source`, `checked`
- **EventSeries**: `name`, `inception` (year), `url`, `organizers`, `topics`, `source`, `checked`

### Dates

All dates are ISO 8601 (the old field name `datum` is replaced by `date`):

- **Events / editions**: `date: 2016-05-06/2016-05-08` (interval start/end), a single day as `date: 2016-06-04`; if only month or year is known, `date: 2016-05` or `date: 2016`.
- **Talks / sessions**: `date: 2024-10-20 15:00` (local time) plus `duration: 00:45`; if only the month is known, `date: 2016-05`.
- **Series and shows**: `inception: 2013` (year of the first edition/episode), no `date`.
- Schedules: `schedule_url` (where the schedule was published), `schedule_xml` / `schedule_json` (repo path of the stored copy under `raw/events/<series>/`). `scripts/fetch_schedule.py` downloads a schedule and sets these fields.

Custom subtypes in use (not strict schema.org, treated as refinements of Organization/Event):
`PodcastLabel`, `PodcastNetwork`, `EventSeries`, `talk`

`source` is typically `community`. `checked: false` until the entry has been reviewed by a human. Never change `checked: false` to `checked: true` — that field is for human review only.

## Content conventions (from `99_community/README_Checkliste.md`)

- Use `[[Wikilinks]]` for all connections between entities — one link per line in list fields
- Do **not** use Wikilinks for `topics` values (plain text only: `politik`, `tech`, etc.)
- Use official names
- Keep prose sections to **6–8 sentences total** per note; focus on relationships, not details
- No markdown formatting inside YAML values
- Each note has four sections: **Beschreibung**, **Verbindungen/Beteiligte**, **Bedeutung/Einordnung**, **Quellen / Hinweise**
- Do **not** use `---` horizontal rules between sections — use headings only

## Obsidian plugins in use

`dataview`, `templater-obsidian`, `notebook-navigator`, `obsidian-icon-folder`, `calendar` — configuration lives in `.obsidian/`.

## Git commits

- Always add `Assisted-By: <model>` trailer to every commit message.
- Set author to the same ident when the model wrote the content. User is only committer, not author.
