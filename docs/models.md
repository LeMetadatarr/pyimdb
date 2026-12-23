# Models
<!-- agent-hint
covers: dataclasses and enums
source: pyimdb/models.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: reverse-engineering.md
-->

| Record | Fields |
| :--- | :--- |
| `SearchHit` | `imdb_id`, `label`, `kind`, `title_type`, `year`, `end_year`, `image_url`, `stars`, `rank`. Properties `is_title`, `is_name`, `url` |
| `Title` | `imdb_id`, `title_type`, `primary_title`, `original_title`, `is_adult`, `start_year`, `end_year`, `runtime_minutes`, `genres`, `average_rating`, `num_votes`, `directors`, `writers`, `image_url`, `url` |
| `Name` | `imdb_id`, `primary_name`, `birth_year`, `death_year`, `primary_professions`, `known_for_titles`, `image_url`, `url` |
| `Rating` | `imdb_id`, `average_rating`, `num_votes` |
| `Aka` | `imdb_id`, `ordering`, `title`, `region`, `language`, `types`, `attributes`, `is_original_title` |
| `Principal` | `imdb_id`, `name_id`, `ordering`, `category`, `job`, `characters` |
| `Episode` | `imdb_id`, `series_id`, `season_number`, `episode_number` |

All have `to_dict()`, which leaves out empty values. A rating is in `Title` only after `bulk_find_title`, a page crawl or `to_title()`.

## Enums

`TitleType`: `movie`, `short`, `tvSeries`, `tvEpisode`, `tvMiniSeries`, `tvMovie`, `tvSpecial`, `tvShort`, `tvPilot`, `video`, `videoGame`, `musicVideo`, `audiobook`, `podcastSeries`, `podcastEpisode`, `unknown`.

`HitType`: `movie`, `tvSeries`, `tvMiniSeries`, `tvEpisode`, `short`, `video`, `videoGame`, `name`, `unknown`.

`coerce(value)` of both gives `unknown` for another value.

---
[← Prev](page-crawl.md) · [Home](index.md) · [Next →](ids.md)
