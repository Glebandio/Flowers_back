from __future__ import annotations

import logging
import time
from typing import Any, Iterator
from urllib.parse import urlencode, urljoin

import requests
from django.conf import settings

logger = logging.getLogger(__name__)


class PosifloraError(Exception):
    """Базовая ошибка интеграции."""


class PosifloraAuthError(PosifloraError):
    """401: ключ невалиден/отозван/истёк — повторять бессмысленно."""


class PosifloraClient:
    """Тонкий клиент над Posiflora API (JSON:API, авторизация X-Api-Key).

    Сервер Posiflora отдаёт данные в формате JSON:API:
    `{"data": [...], "meta": {"page": {"number": 1, "size": 50}, "total": N}}`.

    Пагинация: `page[size]` + `page[number]`.
    """

    DEFAULT_PAGE_SIZE = 100

    def __init__(
        self,
        domain: str | None = None,
        api_key: str | None = None,
        timeout: int | None = None,
        max_retries: int | None = None,
        retry_backoff: float = 1.5,
    ):
        self.domain = (domain or settings.POSIFLORA_DOMAIN).rstrip("/")
        self.api_key = api_key or settings.POSIFLORA_API_KEY
        self.timeout = timeout or settings.POSIFLORA_TIMEOUT
        self.max_retries = max_retries if max_retries is not None else settings.POSIFLORA_MAX_RETRIES
        self.retry_backoff = retry_backoff

        if not self.domain:
            raise PosifloraError("Не задан POSIFLORA_DOMAIN")
        if not self.api_key:
            raise PosifloraError("Не задан POSIFLORA_API_KEY")

        self.base_url = self._build_base_url(self.domain)
        self.session = requests.Session()
        self.session.headers.update(
            {
                "X-Api-Key": self.api_key,
                "Accept": "application/vnd.api+json",
                "Content-Type": "application/vnd.api+json",
            }
        )

    @staticmethod
    def _build_base_url(domain: str) -> str:
        domain = domain.rstrip("/")
        if not domain.startswith(("http://", "https://")):
            domain = f"https://{domain}"
        if domain.endswith("/api"):
            return domain + "/"
        return domain + "/api/"

    def _url(self, path: str) -> str:
        return urljoin(self.base_url, path.lstrip("/"))

    def _request(self, method: str, path: str, **kwargs: Any) -> dict:
        url = self._url(path)
        last_error: Exception | None = None

        for attempt in range(1, self.max_retries + 1):
            try:
                response = self.session.request(method, url, timeout=self.timeout, **kwargs)
            except requests.RequestException as exc:
                last_error = exc
                logger.warning("Posiflora request error (%s %s), attempt %s: %s", method, url, attempt, exc)
            else:
                if response.status_code == 401:
                    # Повторять 401 бессмысленно — ключ отозван/истёк/неверен.
                    raise PosifloraAuthError(f"401 Unauthorized для {url}: {response.text[:500]}")
                if response.status_code == 403:
                    raise PosifloraError(f"403 Forbidden для {url}: {response.text[:500]}")
                if response.status_code == 503 or response.status_code >= 500:
                    last_error = PosifloraError(
                        f"{response.status_code} для {url}: {response.text[:500]}"
                    )
                    logger.warning("Posiflora temporary error, attempt %s: %s", attempt, last_error)
                elif response.status_code == 429:
                    last_error = PosifloraError(f"429 Rate limit для {url}")
                    logger.warning("Posiflora rate limit, attempt %s", attempt)
                elif not response.ok:
                    raise PosifloraError(
                        f"{response.status_code} для {url}: {response.text[:1000]}"
                    )
                else:
                    if not response.content:
                        return {}
                    try:
                        return response.json()
                    except ValueError:
                        return {"raw": response.text}

            if attempt < self.max_retries:
                time.sleep(self.retry_backoff ** attempt)

        raise PosifloraError(f"Не удалось выполнить {method} {url}: {last_error}")

    def get(self, path: str, params: dict | None = None) -> dict:
        return self._request("GET", path, params=params)

    def iter_collection(
        self,
        path: str,
        params: dict | None = None,
        page_size: int | None = None,
        max_pages: int | None = None,
    ) -> Iterator[list[dict]]:
        """Постранично обходит коллекцию и отдаёт списки `data` постранично."""
        page_size = page_size or self.DEFAULT_PAGE_SIZE
        page_number = 1
        pages_fetched = 0

        while True:
            query = dict(params or {})
            query["page[size]"] = page_size
            query["page[number]"] = page_number

            payload = self.get(path, params=query)
            data = payload.get("data") or []
            if data:
                yield data

            pages_fetched += 1
            meta = payload.get("meta") or {}
            total = meta.get("total")

            if not data:
                break
            if total is not None and pages_fetched * page_size >= total:
                break
            if len(data) < page_size:
                break
            if max_pages is not None and pages_fetched >= max_pages:
                break

            page_number += 1

    @staticmethod
    def build_query(base: dict | None = None, extra: dict | None = None) -> dict:
        """Хелпер для сборки query-параметров (удобен для urlencode в логах)."""
        result: dict = {}
        for source in (base or {}, extra or {}):
            for key, value in source.items():
                if value is None:
                    continue
                result[key] = value
        return result

    @staticmethod
    def to_query_string(params: dict) -> str:
        return urlencode(params, doseq=True)
