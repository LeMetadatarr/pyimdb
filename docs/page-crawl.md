# Page crawl
<!-- agent-hint
covers: get_title, get_name, parsers
source: pyimdb/title.py, pyimdb/name.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: reverse-engineering.md
-->

`get_title(id)` and `get_name(id)` read a page of `www.imdb.com` and parse its `ld+json` data.

IMDb answers many automatic requests with a bot check (HTTP 202) in place of the page. When the reply looks like that, both calls raise `RuntimeError`. A FlareSolverr server can pass the check:

```bash
export PYIMDB_FLARESOLVERR_URL=http://localhost:8191
```

This variable sends every `GET` request through the server, also those of `search` and of the dataset files, and these need the reply without a browser. Set it only in a process that reads pages. If a dataset file was downloaded with it, remove the variable and get the file again with `bulk.download(name, force=True)`. The GraphQL calls do not use the server.

## The parsers

The parsers follow the schema.org shapes. The tests use made-up pages, not pages of the site: check the result. For details of a title or a person, use the [GraphQL calls](graphql.md).

## Parse a page that you have

```python
from pyimdb import parse_title

PAGE = """<script type="application/ld+json">
{"@type": "Movie", "name": "A made-up film", "duration": "PT1H30M", "datePublished": "2000-01-02"}
</script>"""

title = parse_title(PAGE, imdb_id="tt0000001")
print(title.primary_title, title.runtime_minutes, title.start_year)
```

```text
A made-up film 90 2000
```

---
[← Prev](bulk-datasets.md) · [Home](index.md) · [Next →](models.md)
