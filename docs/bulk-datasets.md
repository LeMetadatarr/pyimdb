# Dataset files
<!-- agent-hint
covers: download, streams, lookups
source: pyimdb/bulk.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: reverse-engineering.md
-->

IMDb publishes gzip files of tab-separated values at `https://datasets.imdbws.com/`. They are for personal and non-commercial use only. pyimdb reads them row by row.

| Name | Typed stream | Record |
| :--- | :--- | :--- |
| `title.basics` | `stream_titles` | `Title` |
| `title.ratings` | `stream_ratings` | `Rating` |
| `title.akas` | `stream_akas` | `Aka` |
| `title.episode` | `stream_episodes` | `Episode` |
| `title.principals` | `stream_principals` | `Principal` |
| `name.basics` | `stream_names` | `Name` |
| `title.crew` | `stream_rows("title.crew")` | `dict` |

The files are large: `title.basics` is about 1.5 GB uncompressed, with about 10 million rows. A file is downloaded on the first use and then kept. pyimdb does not get a newer one by itself: use `bulk.download(name, force=True)`.

```py
from pyimdb import bulk

bulk.download("title.ratings")
bulk.local_path("title.ratings")
bulk.cache_dir()
```

Each stream takes `limit=`, `download_if_missing=False` (raise `FileNotFoundError` in place of a download) and `path=` (read this file).

## A made-up file

```python
import gzip

import pyimdb

with gzip.open("ratings.tsv.gz", "wt", encoding="utf-8") as file:
    file.write("tconst\taverageRating\tnumVotes\ntt0000001\t7.5\t\\N\n")

for rating in pyimdb.stream_ratings(path="ratings.tsv.gz"):
    print(rating.imdb_id, rating.average_rating, rating.num_votes)
```

```text
tt0000001 7.5 None
```

A cell `\N` is `None`, or an empty list.

## Lookups

```py
pyimdb.bulk_find_title("tt1375666")   # with rating; with_rating=False leaves it out
pyimdb.find_rating("tt1375666")
pyimdb.bulk_find_name("nm0634240")
```

Each one reads the file from the start until it finds the id. To join two files, keep the ids that you need from one stream, then read the other, as [`examples/07_top_rated_movies.py`](../examples/07_top_rated_movies.py) does.

---
[← Prev](graphql.md) · [Home](index.md) · [Next →](page-crawl.md)
