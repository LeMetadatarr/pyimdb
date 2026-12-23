# Endpoints
<!-- agent-hint
covers: addresses, headers, reply fields
source: pyimdb/search.py, pyimdb/graphql.py, pyimdb/title.py, pyimdb/bulk.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: search.md
-->

IMDb does not document the suggestion and GraphQL services. They can change at any time.

## Suggestion service

```text
https://v3.sg.media-imdb.com/suggestion/x/<query>.json
https://v3.sg.media-imdb.com/suggestion/titles/x/<query>.json
https://v3.sg.media-imdb.com/suggestion/names/x/<query>.json
```

The hits are in the list `d`. A hit without `id` is left out.

| Field | `SearchHit` |
| :--- | :--- |
| `id` | `imdb_id` |
| `l` | `label` |
| `q` | `title_type` |
| `qid` | `kind` |
| `yr`, a range such as `2011-2019`, else `y` | `year`, `end_year` |
| `i`, an object or a list | `image_url` |
| `s`, a text with commas or a list | `stars` |

## GraphQL

`POST https://caching.graphql.imdb.com/` with the body `{"query": ..., "variables": {"id": ...}}` and no token. The client sends these headers:

```text
accept: application/graphql+json, application/json
content-type: application/json
origin: https://www.imdb.com
referer: https://www.imdb.com/
x-imdb-client-name: imdb-web-next
x-imdb-user-language: en-US
x-imdb-user-country: US
```

The queries are in `pyimdb/graphql.py`. Saved replies are in `tests/fixtures/`.

## Pages

`https://www.imdb.com/title/<tt>/` and `https://www.imdb.com/name/<nm>/`.

A reply counts as a bot check when it is empty, when its first 2,000 characters hold `just a moment`, `challenge-platform`, `cf-mitigated` or `/errors/`, or when it has no `ld+json` and its first 2,000 characters have no `__NEXT_DATA__`.

| Page | Fields of `ld+json` that are read |
| :--- | :--- |
| Title | `@type`, `name`, `alternateName`, `duration`, `genre`, `image`, `aggregateRating`, `datePublished`, `url` |
| Name | `name`, `birthDate`, `deathDate`, `jobTitle`, `image`, `url`, `knownFor`, `performerIn`, `sameAs` |

`extract_next_data` of `pyimdb.title` gives the `__NEXT_DATA__` object. The parsers take no field from it.

## Dataset files

`https://datasets.imdbws.com/<name>.tsv.gz` for `title.basics`, `title.ratings`, `title.akas`, `title.crew`, `title.episode`, `title.principals` and `name.basics`. See [Dataset files](bulk-datasets.md).

---
[← Prev](dataset.md) · [Home](index.md)
