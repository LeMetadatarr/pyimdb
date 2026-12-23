# AGENTS.md

pyimdb reads data of IMDb from four sources.

| Path | Content |
| :--- | :--- |
| `pyimdb/search.py` | Suggestion service |
| `pyimdb/graphql.py` | Details |
| `pyimdb/bulk.py`, `dataset.py` | Dataset files and export |
| `pyimdb/title.py`, `name.py` | Page crawl |
| `pyimdb/transport.py` | Session |
| `tests/fixtures/` | Saved and made-up replies |

Setup and tests:

```bash
uv venv
uv pip install --prerelease=allow -e ".[test]"
.venv/bin/pytest
```

The default run leaves out the tests with the marker `live`, which send requests to IMDb.

Rules:

- Never edit `pyimdb/version.py`.
- A dataset file of IMDb, or a part of it, never goes into the repository.
