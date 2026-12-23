# Details
<!-- agent-hint
covers: get_title_detail, get_name_detail, get_technical_specs
source: pyimdb/graphql.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: reverse-engineering.md
-->

```py
import pyimdb

title = pyimdb.get_title_detail("tt1375666")
name = pyimdb.get_name_detail("nm0000093")
specs = pyimdb.get_technical_specs("tt1375666")
```

A reply without the title or name raises `ValueError`. An HTTP error status raises the error of the session.

## `TitleDetail`

`imdb_id`, `title_type`, `title_type_text`, `primary_title`, `start_year`, `end_year`, `runtime_seconds`, `average_rating`, `num_votes`, `plot`, `genres`, `image_url`, `image_width`, `image_height`, `is_adult`, `release_day`, `release_month`, `release_year`, `release_country`, `credits`, `akas`, `certificates`.

- `credits` holds the principal credits only: `CreditEntry(name_id, name, category, characters)`.
- `akas` holds 20 titles at most: `AkaEntry(text, country_id, country, language_id, language)`.
- `certificates` holds 10 at most: `CertificateEntry(rating, country_id, country, rating_reason)`.
- Properties: `runtime_minutes`, `directors`, `writers`, `cast`, `url`.
- `to_title()` gives a [`Title`](models.md), with `original_title` equal to `primary_title`.

## `NameDetail`

`imdb_id`, `primary_name`, `birth_year`, `birth_month`, `birth_day`, `death_year`, `death_month`, `death_day`, `primary_professions`, `image_url`, `image_width`, `image_height`, `known_for` (5 at most, `KnownForEntry(imdb_id, title, year)`), `bio`. It has `url` and `to_name()`.

## `TechnicalSpecs`

`imdb_id`, `colorations`, `coloration_concept_ids`, `sound_mixes`, `sound_mix_ids`, `aspect_ratios`, `cameras`, `negative_formats`, `printed_formats`, `processes`, `laboratories`, `film_lengths`. The properties `is_color` and `is_silent` are `None` when IMDb gives no value. A title with colour and black and white has `is_color` `True`.

All three records have `to_dict()`.

---
[← Prev](search.md) · [Home](index.md) · [Next →](bulk-datasets.md)
