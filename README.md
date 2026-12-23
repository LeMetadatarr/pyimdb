# pyimdb
<!-- agent-hint
covers: what the package does, install, one example, links
source: pyimdb/__init__.py, pyimdb/transport.py, pyproject.toml
generated: no
verify: python ../.github/scripts/check_examples.py
see: docs/index.md
-->

pyimdb reads data about titles and people of IMDb. It needs no API key.

| Source | Gives | Calls |
| :--- | :--- | :--- |
| Suggestion service | Search by text | `search`, `first` |
| GraphQL service of the site | Details of a title or a person | `get_title_detail`, `get_name_detail` |
| Dataset files of IMDb | All titles, names, ratings | `stream_titles`, `stream_ratings` |
| Pages of the site | A title or a name, behind a bot check | `get_title`, `get_name` |

## Install

Python 3.11 or later. Install from a clone. Do not install `pyimdb` from PyPI: that is another project.

```bash
git clone https://github.com/LeMetadatarr/pyimdb
cd pyimdb
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow .
```

The extra `stealth` adds `curl_cffi`, for the TLS fingerprint of a browser.

## Use

This code sends requests to IMDb.

```py
import pyimdb

hit = pyimdb.first("inception")
print(pyimdb.get_title_detail(hit.imdb_id).plot)
```

## Without the network

A session of your own gives the reply. This reply is made up.

```python
import pyimdb


class Reply:
    def raise_for_status(self):
        pass

    def json(self):
        return {"d": [{"id": "tt0000001", "l": "A made-up film", "qid": "movie", "y": 2000}]}


class MadeUp:
    def get(self, url, **kwargs):
        return Reply()


pyimdb.set_session(MadeUp())
hit = pyimdb.first("made up")
print(hit.imdb_id, hit.kind.value, hit.year, hit.label)
print(pyimdb.hit_to_extra(hit)["imdb_url"])
```

```text
tt0000001 movie 2000 A made-up film
https://www.imdb.com/title/tt0000001/
```

## Documentation

| Page | Content |
| :--- | :--- |
| [Index](docs/index.md) | The reading order |
| [Quickstart](docs/quickstart.md) | First calls and settings |
| [Search](docs/search.md) | The suggestion service |
| [Details](docs/graphql.md) | GraphQL calls and fields |
| [Dataset files](docs/bulk-datasets.md) | Download, stream, look up |
| [Page crawl](docs/page-crawl.md) | Pages and the bot check |
| [Models](docs/models.md) | Records |
| [Ids](docs/ids.md) | Ids for other systems |
| [Export](docs/dataset.md) | JSON Lines |
| [Endpoints](docs/reverse-engineering.md) | Addresses and reply fields |

[`examples/`](examples/) has numbered scripts.

## Licence and terms

The code is Apache-2.0. The dataset files of IMDb are for personal and non-commercial use only, see [PROVENANCE.md](PROVENANCE.md). You are responsible for the terms of IMDb.
