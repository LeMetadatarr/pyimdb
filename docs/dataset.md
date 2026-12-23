# Export
<!-- agent-hint
covers: row configs and JSON Lines
source: pyimdb/dataset.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: bulk-datasets.md
-->

`pyimdb.dataset` writes flat rows. The dataset files are for personal and non-commercial use only, see [PROVENANCE.md](../PROVENANCE.md). This also applies to what you make from them.

| Config | Source | Columns besides `imdb_id` |
| :--- | :--- | :--- |
| `titles` | `title.basics` | `title_type`, `primary_title`, `original_title`, `is_adult`, `start_year`, `end_year`, `runtime_minutes`, `genres` |
| `names` | `name.basics` | `primary_name`, `birth_year`, `death_year`, `primary_professions`, `known_for_titles` |
| `ratings` | `title.ratings` | `average_rating`, `num_votes` |
| `principals` | `title.principals` | `name_id`, `ordering`, `category`, `job`, `characters` |
| `akas` | `title.akas` | `ordering`, `title`, `region`, `language`, `types`, `attributes`, `is_original_title` |
| `crew` | `title.crew` | `directors`, `writers` |
| `episodes` | `title.episode` | `series_id`, `season_number`, `episode_number` |
| `technical_specs` | GraphQL, one request for each title | the fields of [`TechnicalSpecs`](graphql.md), with `is_color` and `is_silent` |

```py
from pyimdb import dataset

for row in dataset.rows("ratings", limit=100):
    print(row)

dataset.export_jsonl("ratings", "ratings.jsonl")
dataset.export_all("imdb_dataset", configs=("titles", "ratings"), limit=1000)
```

Give `configs=` to `export_all`. Without it, it also makes `technical_specs`, which sends one request to IMDb for each film.

- `export_jsonl` overwrites the file and returns the number of rows.
- `technical_specs` takes `title_types` (by default `movie`, `short`, `tvMovie`, `tvSpecial`) and `seen_ids`, a set of ids to leave out. It leaves out a title whose request fails, without a message. It does not wait between requests.
- There are also `title_rows`, `name_rows`, `rating_rows`, `principal_rows`, `aka_rows`, `crew_rows`, `episode_rows` and `technical_specs_rows`.

With the package `datasets`, a config becomes a dataset:

```py
from datasets import Dataset
from pyimdb import dataset

Dataset.from_generator(lambda: dataset.rows("ratings"))
```

---
[← Prev](ids.md) · [Home](index.md) · [Next →](reverse-engineering.md)
