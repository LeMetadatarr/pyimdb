"""Live smoke test against the suggestion API (the reliable, no-key path).

A network error or a block skips a test; every other error fails it. Run
explicitly with::

    pytest tests/test_live.py -m live
"""
import pytest
import requests

import pyimdb

pytestmark = pytest.mark.live

# A test skips when the service cannot be reached or refuses the client. Anything
# else, a changed reply included, fails it.
NETWORK_ERRORS = (requests.ConnectionError, requests.Timeout)
HTTP_ERRORS = (requests.HTTPError,)
try:  # the curl_cffi transport raises its own classes
    from curl_cffi.requests import exceptions as curl_errors
    NETWORK_ERRORS += (curl_errors.ConnectionError, curl_errors.Timeout)
    HTTP_ERRORS += (curl_errors.HTTPError,)
except ImportError:
    pass
BLOCK_STATUSES = (403, 429, 503)


def _call(function, *args, **kwargs):
    try:
        return function(*args, **kwargs)
    except NETWORK_ERRORS as error:
        pytest.skip(f"network unavailable: {error}")
    except HTTP_ERRORS as error:
        if error.response.status_code not in BLOCK_STATUSES:
            raise
        pytest.skip(f"blocked: {error}")


def test_live_suggestion_search():
    hits = _call(pyimdb.search, "inception")
    assert hits, "suggestion API returned no hits"
    top = hits[0]
    assert top.imdb_id.startswith("tt")
    assert top.label
