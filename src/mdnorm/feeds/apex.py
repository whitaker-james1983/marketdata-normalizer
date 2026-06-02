"""Apex feed client."""

import json
import time
import urllib.error
import urllib.request


class ApexFeed:
    """Thin REST client for the Apex batch export API."""

    BASE_URL = "https://feed.apex.example/v2"
    MAX_RETRIES = 3

    def __init__(self, api_key: str, timeout: float = 10.0) -> None:
        self._api_key = api_key
        self._timeout = timeout

    def fetch_batch(self, batch_id: str, cursor: str | None = None) -> list[dict]:
        url = f"{self.BASE_URL}/batches/{batch_id}"
        if cursor:
            url += f"?cursor={cursor}"
        req = urllib.request.Request(url, headers={"X-Api-Key": self._api_key})
        for attempt in range(self.MAX_RETRIES):
            try:
                with urllib.request.urlopen(req, timeout=self._timeout) as resp:
                    body = json.loads(resp.read())
                    rows = body["rows"]
                    next_cursor = body.get("next_cursor")
                    if next_cursor:
                        rows += self.fetch_batch(batch_id, cursor=next_cursor)
                    return rows
            except urllib.error.HTTPError as exc:
                if exc.code < 500 or attempt == self.MAX_RETRIES - 1:
                    raise
                time.sleep(2**attempt)
        raise AssertionError("unreachable")
