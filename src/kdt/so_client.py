from __future__ import annotations

import time
import math
import logging
from typing import Iterable, Dict, Any, List, Optional
import requests
from urllib.parse import urlencode
from .config import settings

log = logging.getLogger(__name__)

class SOClient:
    """Minimal Stack Exchange API client for Stack Overflow.
    Handles pagination, backoff, and rate limits politely.
    """
    def __init__(self, api_key: Optional[str] = None, site: str | None = None, sleep: float | None = None):
        self.api_key = api_key or settings.api_key
        self.site = site or settings.site
        self.base_url = settings.base_url
        self.sleep = settings.default_sleep if sleep is None else sleep
        self.session = requests.Session()

    def _get(self, path: str, params: Dict[str, Any]) -> Dict[str, Any]:
        params = dict(params)  # shallow copy
        params.setdefault("site", self.site)
        params.setdefault("pagesize", settings.pagesize)
        params.setdefault("order", "desc")
        params.setdefault("sort", "creation")
        if self.api_key:
            params["key"] = self.api_key

        url = f"{self.base_url}{path}?{urlencode(params, doseq=True)}"
        resp = self.session.get(url, timeout=30)
        if resp.status_code != 200:
            log.warning("Non-200 status %s for %s", resp.status_code, url)
            resp.raise_for_status()
        data = resp.json()

        # Respect 'backoff' if provided by API
        backoff = data.get("backoff", 0)
        if backoff:
            log.info("API requested backoff: sleeping %s seconds", backoff)
            time.sleep(backoff)

        # Polite default sleep
        if self.sleep:
            time.sleep(self.sleep)

        return data

    def iter_answers(self, tag=None, fromdate=None, todate=None, max_pages=None):
        page = 1
        while True:
            params = {
                "tagged": tag,
                "site": self.site,
                "pagesize": 100,
                "page": page,
                "order": "desc",
                "sort": "creation",
            }
            params["todate"] = todate
            data = self._get("/questions", params)
            for question in data['items']:
                qid = question["question_id"]
                answers = self.fetch_answers_for_question(qid)
                for ans in answers:
                    yield ans
            if not data.get("has_more") or (max_pages and page >= max_pages):
                break
            page += 1

    def fetch_answers_for_question(self, question_id):
        data = self._get(f"/questions/{question_id}/answers", {"filter": "withbody"})
        return data.get("items", [])


    def fetch_comments(self, answer_id: int) -> List[Dict[str, Any]]:
        data = self._get(f"/answers/{answer_id}/comments", {"filter": "withbody"})
        return data.get("items", [])

    def fetch_revisions(self, answer_id: int) -> List[Dict[str, Any]]:
        data = self._get(f"/posts/{answer_id}/revisions", {"filter": "withbody"})
        return data.get("items", [])
