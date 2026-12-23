# Quickstart
<!-- agent-hint
covers: first calls, session, delay, variables
source: pyimdb/transport.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: search.md
-->

The calls in this block send requests to IMDb. The first call of `stream_ratings` downloads a large file.

```py
import pyimdb

pyimdb.search("inception")
pyimdb.get_title_detail("tt1375666")
pyimdb.get_name_detail("nm0000209")
for rating in pyimdb.stream_ratings(limit=10):
    print(rating.imdb_id, rating.average_rating)
```

## Transport

All calls share one `CloudflareSession` of [unblock_requests](https://github.com/LeMetadatarr/unblock_requests) with the prefix `PYIMDB`. The Wayback Machine fallback is always on: when a live `GET` fails, the reply can be an old archived copy.

| Call | Effect |
| :--- | :--- |
| `set_delay(seconds)` | Least time between `GET` requests, 0.5 by default. The GraphQL calls do not wait |
| `set_session(session)` | Use your own session |
| `reset_session()` | Make a new default session on the next call |

| Variable | Meaning |
| :--- | :--- |
| `PYIMDB_TRANSPORT` | Mode of `unblock_requests` |
| `PYIMDB_FLARESOLVERR_URL` | FlareSolverr server, for every `GET` request. Set it only for the [page crawl](page-crawl.md) |
| `PYIMDB_FLARESOLVERR_TIMEOUT` | Milliseconds |
| `PYIMDB_PROXY_ON_429` | `1`: try again through rotating proxies after a status 429. Needs the extra `anon` |
| `PYIMDB_CACHE_DIR` | Folder of the dataset files, `~/.cache/pyimdb` by default |

A direct request has a timeout of 30 seconds. A request through the FlareSolverr server has the time for one solve and 30 seconds more: 90 seconds at the start. The GraphQL calls are direct requests. An HTTP error status raises the error of the session.

---
[← Prev](index.md) · [Home](index.md) · [Next →](search.md)
