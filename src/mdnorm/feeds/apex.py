"""Apex feed client."""

import json
import urllib.request


class ApexFeed:
    """Thin REST client for the Apex batch export API."""

    BASE_URL = "https://feed.apex.example/v2"

    def __init__(self, api_key: str, timeout: float = 10.0) -> None:
        self._api_key = api_key
        self._timeout = timeout

    def fetch_batch(self, batch_id: str) -> list[dict]:
        req = urllib.request.Request(
            f"{self.BASE_URL}/batches/{batch_id}",
            headers={"X-Api-Key": self._api_key},
        )
        with urllib.request.urlopen(req, timeout=self._timeout) as resp:
            return json.loads(resp.read())["rows"]
