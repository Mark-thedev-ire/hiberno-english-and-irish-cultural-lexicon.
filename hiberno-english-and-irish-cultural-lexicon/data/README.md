# Data dictionary

The canonical dataset is [`archive.json`](archive.json) (nested) and [`archive.csv`](archive.csv) (flat). Source: [Boreen](https://boreen.ie/archive), answer pages 1–68; snapshot retrieved 2026-12-20.

## Structure

`archive.json` contains a top-level `source`, `coverage`, `tier_scale_km` and `journeys` array. Each journey contains its date/theme/source URL and seven question objects. Each question contains Boreen’s category, prompt, inclusion note, source credit, editorial grouping, answer counts and ordered `tiers`. Each tier contains its displayed label, numeric km value and answer array. Every answer keeps `term`, `notes`, `display_text`, answer order and `in_collapsed_section`.

`archive.csv` is one row per answer entry. It carries the same source identifiers and answer text plus dedicated columns for `english_translation`, `county`, `location`, `ghost_lore_notes`, `dance_type`, `dance_type_basis`, `regional_context`, `regional_context_basis`, `language_tag`, `familiarity_tier_km`, `tier_label` and `in_collapsed_section`. Fields that do not apply to a row are blank.

## Focused question files

- [`hiberno-english-slang-intoxication.json`](../data/hiberno-english-slang-intoxication.json) / [`hiberno-english-slang-intoxication.csv`](../data/hiberno-english-slang-intoxication.csv): 262 records — Hiberno-English words for intoxication. Terms and Gaeilge phrases Boreen accepted for being drunk. Tiers and parenthetical notes are preserved; entries are not asserted to be unique to Ireland.
- [`river-shannon-counties.json`](../data/river-shannon-counties.json) / [`river-shannon-counties.csv`](../data/river-shannon-counties.csv): 11 records — The 11 counties along the River Shannon. The counties Boreen lists as crossed or bordered by the River Shannon, including the estuary.
- [`irish-haunted-locations-folklore.json`](../data/irish-haunted-locations-folklore.json) / [`irish-haunted-locations-folklore.csv`](../data/irish-haunted-locations-folklore.csv): 464 records — Haunted places and folklore in Ireland. Places Boreen lists as said to be haunted, with source annotations preserved and county names extracted when explicit.
- [`irish-traditional-and-ceili-dances.json`](../data/irish-traditional-and-ceili-dances.json) / [`irish-traditional-and-ceili-dances.csv`](../data/irish-traditional-and-ceili-dances.csv): 371 records — Irish traditional and céilí dances. Irish solo, couple, céilí and regional dance entries from Boreen, with source notes retained.
- [`gaeilge-toys-and-gifts-vocabulary.json`](../data/gaeilge-toys-and-gifts-vocabulary.json) / [`gaeilge-toys-and-gifts-vocabulary.csv`](../data/gaeilge-toys-and-gifts-vocabulary.csv): 466 records — Gaeilge vocabulary for toys and gifts. Irish-language nouns for toys and presents, preserving the English glosses Boreen supplied.

## Notes on structured metadata

- `notes` is the cleaned text of Boreen’s parenthetical annotation; `display_text` reconstructs the displayed answer form.
- `english_translation` is populated only for a source-provided gloss in the focused Gaeilge vocabulary file (and where applicable in the flat archive). It is not inferred from a dictionary.
- `county` is filled for the Shannon counties and when a county is explicit in a haunted-place annotation. Unknown or ambiguous counties are left blank rather than guessed.
- `ghost_lore_notes` is a conservative extraction of clearly lore-specific source annotations. The complete annotation remains in `notes`.
- `dance_type` prefers an explicit source annotation; clear answer-name forms such as “Set”, “Jig” and “Reel” receive a conservative label. `dance_type_basis` marks `source_annotation` or `answer_name`; otherwise the type is blank. `regional_context` is populated only when a region/county is stated in the note or clearly named in the answer.
- `language_tag` is a BCP 47-style tag where the source context is clear. In the intoxication guide, `en-IE` denotes Boreen’s Irish-usage context, not exclusive Irish origin.
- `in_collapsed_section` records whether the item was inside a `<details>` “more” section on the source page. All such items are included.
- Original spelling, capitalization, ordering and diacritics are preserved; the source remains authoritative for later corrections.
