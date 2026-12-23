# Ids
<!-- agent-hint
covers: canonical id and flat dicts
source: pyimdb/ids.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: models.md
-->

The id of IMDb starts with `tt` for a title and `nm` for a person.

```python
import pyimdb

print(pyimdb.canonical_imdb_id(" tt0000001 "))
print(pyimdb.is_title_id("tt0000001"), pyimdb.is_name_id("nm0000001"))
```

```text
tt0000001
True True
```

`title_to_extra`, `name_to_extra` and `hit_to_extra` give a flat `dict` of text values. A key without a value is left out.

| Call | Keys |
| :--- | :--- |
| `title_to_extra` | `imdb_id`, `imdb_url`, `imdb_title_type`, `imdb_primary_title`, `imdb_original_title`, `imdb_year`, `imdb_end_year`, `imdb_runtime_minutes`, `imdb_genres`, `imdb_rating`, `imdb_votes`, `imdb_is_adult`, `imdb_image_url` |
| `name_to_extra` | `imdb_id`, `imdb_url`, `imdb_name`, `imdb_birth_year`, `imdb_death_year`, `imdb_professions`, `imdb_known_for`, `imdb_image_url` |
| `hit_to_extra` | `imdb_id`, `imdb_url`, `imdb_primary_title` or `imdb_name`, `imdb_title_type`, `imdb_year`, `imdb_end_year`, `imdb_image_url`, `imdb_stars` |

`imdb_genres`, `imdb_professions`, `imdb_known_for` and `imdb_stars` hold a JSON array. In `title_to_extra`, `imdb_title_type` is `unknown` when there is no type. In `hit_to_extra` it is the text of the service, such as `feature`.

---
[← Prev](models.md) · [Home](index.md) · [Next →](dataset.md)
