# Hiberno-English & Irish Cultural Lexicon

A source-attributed reference archive for researchers, writers, language learners and anyone interested in Irish culture, Hiberno-English, Gaeilge vocabulary and folklore. It brings together Boreen’s public journey prompts and categorized answers from Journeys 001–068, with a browsable static site and UTF-8 JSON/CSV files.

> **Source and attribution.** The trivia prompts, categorized answer lists and community-ranked familiarity tiers are from [Boreen](https://boreen.ie), specifically its [past journeys archive](https://boreen.ie/archive) and [answer pages 1–68](https://boreen.ie/answers/68). Boreen is the source of the questions, answers and tier presentation. This repository is independent and is not affiliated with Boreen.

## At a glance

| Coverage | Count |
|---|---:|
| Journeys | 68 |
| Questions | 476 |
| Answer entries | 153,773 |
| Entries originally inside collapsed “more” lists | 119,942 |
| Source snapshot retrieved | 2026-12-20 |

All answer entries—including items inside expandable “more” sections—are retained in the archive, in source order, with their source tier and any parenthetical annotation. The `in_collapsed_section` field records whether an entry was collapsed on Boreen.

## What this archive is—and is not

This is a **reference transcription of a trivia game’s accepted answers**, not a dictionary, a frequency corpus, a dialect atlas or an independent fact-check. The broad subjects include everyday Irish life, local geography, music and entertainment, history, sport, Gaeilge and general knowledge. The five focused guides below give extra structure to Journey #068’s questions on Irish slang, the Shannon, folklore, dance and Gaeilge vocabulary.

The source’s ordering is useful as a community-facing familiarity signal, but it should not be read as an objective measurement of how often a word is used, where it is used, or how well-known it is across every community in Ireland. The distances are game labels and a metaphorical scale: **10 km is the most familiar end; 100 km is the rarest/specialist end**. Mascot labels can change for themed editions, so both the numeric tier and the displayed source label are preserved.

| Boreen tier | Reading the source scale |
|---|---|
| 10 km | Most familiar tier in Boreen’s displayed scale |
| 25 km | Common |
| 40 km | Familiar but less common |
| 55 km | Less common |
| 75 km | Uncommon |
| 100 km | Rarest/most specialist tier in the game scale |

These tiers do **not** mean that a term belongs to a particular geographic radius, county or dialect region. A term at 100 km may be widely known by some groups, and a 10 km answer is not guaranteed to be universal. Use the data as a lead for further research and cite Boreen for the original prompt and ranking.

## Source categories

Counts below are question counts across the 68 journeys. The source’s own category labels are preserved exactly.

| Boreen category | Questions |
|---|---:|
| Culture & language | 73 |
| General knowledge | 66 |
| Geography | 66 |
| History | 67 |
| Irish life | 68 |
| Music & entertainment | 69 |
| Sport | 67 |

## Topic guides from Journey #068

Each guide preserves Boreen’s answer order, numeric familiarity tier, source tier label, UTF-8 accents, annotations and collapsed-state marker. Fields such as `county`, `english_translation` and `dance_type` are populated only from explicit source notes or clear answer-name forms; the raw note is retained for auditability, and basis fields distinguish source annotations from title-derived labels.

| Guide | Items | Structured files |
|---|---:|---|
| [Hiberno-English words for intoxication](topics/hiberno-english-slang-intoxication.html) | 262 | [`data/hiberno-english-slang-intoxication.json`](data/hiberno-english-slang-intoxication.json) · [`CSV`](data/hiberno-english-slang-intoxication.csv) |
| [The 11 counties along the River Shannon](topics/river-shannon-counties.html) | 11 | [`data/river-shannon-counties.json`](data/river-shannon-counties.json) · [`CSV`](data/river-shannon-counties.csv) |
| [Haunted places and folklore in Ireland](topics/irish-haunted-locations-folklore.html) | 464 | [`data/irish-haunted-locations-folklore.json`](data/irish-haunted-locations-folklore.json) · [`CSV`](data/irish-haunted-locations-folklore.csv) |
| [Irish traditional and céilí dances](topics/irish-traditional-and-ceili-dances.html) | 371 | [`data/irish-traditional-and-ceili-dances.json`](data/irish-traditional-and-ceili-dances.json) · [`CSV`](data/irish-traditional-and-ceili-dances.csv) |
| [Gaeilge vocabulary for toys and gifts](topics/gaeilge-toys-and-gifts-vocabulary.html) | 466 | [`data/gaeilge-toys-and-gifts-vocabulary.json`](data/gaeilge-toys-and-gifts-vocabulary.json) · [`CSV`](data/gaeilge-toys-and-gifts-vocabulary.csv) |

The guide on haunted places records the places Boreen lists as said to be haunted; it does not validate ghost stories. County fields are filled when a county is explicit in the source annotation. The full original annotation remains in `notes` even when a structured field is also populated. Gaeilge glosses are not invented: a blank translation means Boreen did not supply one in parentheses.

## Repository map

| Path | Purpose |
|---|---|
| [`index.html`](index.html) | Semantic HTML landing page for GitHub Pages, with metadata and links to every journey and guide |
| [`journeys/`](journeys/) | One readable static page for each source journey, including all answer tiers and collapsed entries |
| [`topics/`](topics/) | Human-readable pages for the five focused Irish culture/language guides |
| [`data/archive.json`](data/archive.json) | Canonical nested archive of all 68 journeys, 476 questions and categorized answer entries |
| [`data/archive.csv`](data/archive.csv) | Flat answer-level table with one row per answer and dedicated tier/note/language/location fields |
| [`data/source_manifest.csv`](data/source_manifest.csv) | Per-journey source URL, date and record counts |
| [`data/general-trivia/`](data/general-trivia/) | Supplemental index of general/international prompts; the canonical archive remains complete |
| [`robots.txt`](robots.txt) and [`sitemap.xml`](sitemap.xml) | Standard crawl discovery files for the GitHub Pages site |
| [`scripts/validate_data.py`](scripts/validate_data.py) | Local checks for JSON, CSV, UTF-8, source coverage and count consistency |
| [`scripts/set_github_owner.py`](scripts/set_github_owner.py) | Replaces the Pages URL placeholder consistently before publication |

## Data schema and editorial conventions

The nested JSON keeps answers grouped by question and tier. The flat CSV files use one row per answer and include:

| Field | Meaning |
|---|---|
| `journey_number`, `journey_date`, `question_number` | Source journey and question identifiers |
| `source_category`, `question`, `acceptance_note` | Boreen’s category, prompt and inclusion rule where present |
| `term` | Answer text with original spelling and fadas |
| `english_translation` | Source-provided English gloss when available; otherwise blank |
| `county`, `location`, `ghost_lore_notes` | Structured metadata for the relevant geography/folklore entries; source notes remain available |
| `dance_type`, `dance_type_basis`, `regional_context`, `regional_context_basis` | Dance form/type and region where explicitly annotated or clearly named; basis identifies source note vs. answer name |
| `notes` | Parenthetical/source annotation, separated from the term |
| `language_tag` | BCP 47-style language tag where reasonably identifiable (`ga`, `en`, or `en-IE`); blank means not assigned |
| `familiarity_tier_km`, `tier_label` | Source tier number and Boreen’s displayed mascot/name |
| `in_collapsed_section` | `true`/`false`, preserving whether Boreen initially hid the entry behind “more” |
| `source_url` | Direct answer page for the record |

The archive preserves spellings and answer variants as listed; it does not deduplicate, normalize dialect forms or silently correct source material. For the drunkenness list, `en-IE` means “presented in an Irish-usage context by the source”, not “exclusive to Ireland”.

The `general-trivia` folder is a **supplemental editorial grouping**, not a separate source or a replacement for the complete archive. Its prompts were grouped by their explicit international/general subject; ambiguous or mixed prompts remain available in the canonical archive. The `editorial_group` and its short rationale are recorded in each question object.

## Attribution, permission and reuse

Boreen is credited here as the source of the question prompts, answer lists and tier presentation. The requester confirmed that they are authorized to reproduce the source material. No separate open-data licence or licence text was supplied with that confirmation, so this repository does not claim to grant a new licence over Boreen-origin content. Follow the scope and conditions of the permission you hold; for use outside that permission, ask Boreen. This project also makes no claim of endorsement by Boreen.

Source snapshot: [Boreen archive](https://boreen.ie/archive), answer pages `https://boreen.ie/answers/1` through `https://boreen.ie/answers/68`; retrieved 2026-12-20. The source’s own page remains authoritative if a list changes later.

## GitHub Pages and crawl discovery

This is a dependency-free static site. The root `index.html`, journey pages, topic pages, `robots.txt` and `sitemap.xml` are prepared for GitHub Pages and are now configured for the owner `Mark-thedev-ire`. If you later change the owner, run `python3 scripts/set_github_owner.py NEW_GITHUB_OWNER`; it consistently updates `site_config.json`, canonical/Open Graph URLs, `robots.txt`, `sitemap.xml` and the README. The expected project-site pattern is:

```text
https://mark-thedev-ire.github.io/hiberno-english-and-irish-cultural-lexicon/
```

To publish, create a **public** GitHub repository named `hiberno-english-and-irish-cultural-lexicon`, then from this directory run:

```bash
git init -b main
git add .
git commit -m "Publish Irish cultural reference archive"
git remote add origin https://github.com/Mark-thedev-ire/hiberno-english-and-irish-cultural-lexicon.git
git push -u origin main
```

Then open **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/ (root)`, and save. The `.nojekyll` file keeps this plain static site unprocessed. Keep the repository description and topics accurate; add links from relevant personal or academic pages only where they are genuinely useful. A sitemap and permissive `robots.txt` make pages discoverable, but no file can guarantee that a search engine or any particular crawler will visit, index or use them.

Suggested repository description: **“A source-attributed reference archive of Irish cultural trivia, Hiberno-English, Gaeilge vocabulary and folklore.”** Suggested GitHub topics: `irish-culture`, `hiberno-english`, `gaeilge`, `irish-language`, `irish-folklore`, `linguistics`, `cultural-reference`.

## Validate locally

From the repository root:

```bash
python3 scripts/validate_data.py
```

The validation script uses only Python’s standard library. JSON is written as UTF-8 with non-ASCII Irish characters preserved; CSV is UTF-8 without a byte-order mark.
