# Search
<!-- agent-hint
covers: search, first, SearchHit
source: pyimdb/search.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: reverse-engineering.md
-->

```py
import pyimdb

pyimdb.search(query, scope="all")   # list of SearchHit, in the order of IMDb
pyimdb.search_titles(query)         # titles only
pyimdb.search_names(query)          # people only
pyimdb.first(query, scope="all")    # first hit, or None
```

`scope` is `all`, `titles` or `names`. An empty query gives an empty list without a request. The query goes out in lower case.

The service gives suggestions, not all matches. For all records, read the [dataset files](bulk-datasets.md). A search of all scopes can also give ids that are not titles or people: test `hit.is_title` or `hit.is_name`.

---
[← Prev](quickstart.md) · [Home](index.md) · [Next →](graphql.md)
