"""Retrieve a bounded set of pages from a public catalog search endpoint."""

import argparse
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from urllib.request import Request, urlopen


MAX_PAGE_BYTES = 8 * 1024 * 1024


def page_url(url, kind, page, size, offset):
    parts = urlsplit(url)
    if kind == "datacite":
        pagination = {"page[number]": page, "page[size]": size}
    elif kind == "ckan":
        pagination = {"start": offset, "rows": size}
    else:
        pagination = {"page": page, "itemsPerPage": size}
    query = [(key, value) for key, value in parse_qsl(parts.query) if key not in pagination]
    return urlunsplit(parts._replace(query=urlencode(query + list(pagination.items())), fragment=""))


def fetch_json(url):
    request = Request(url, headers={"Accept": "application/json"})
    with urlopen(request, timeout=25) as response:
        body = response.read(MAX_PAGE_BYTES + 1)
    if len(body) > MAX_PAGE_BYTES:
        raise ValueError("Response exceeded 8 MiB. Narrow the query or reduce page size.")
    return json.loads(body)


def page_records(kind, payload):
    if kind == "datacite":
        records, total = payload["data"], payload["meta"]["total"]
    elif kind == "ckan":
        if not payload["success"]:
            raise ValueError("CKAN reported an unsuccessful search.")
        result = payload["result"]
        records, total = result["results"], result["count"]
    else:
        table = payload["table"]
        records = [dict(zip(table["columnNames"], row, strict=True)) for row in table["rows"]]
        total = None
    if not isinstance(records, list) or (
        kind != "erddap" and (not isinstance(total, int) or total < 0)
    ):
        raise ValueError("Unexpected catalog record or count format.")
    return records, total


def search(kind, url, size, max_pages, fetch=fetch_json):
    results = {"kind": kind, "pages": [], "coverage": "page_limit"}
    offset = 0
    for page in range(1, max_pages + 1):
        target = page_url(url, kind, page, size, offset)
        entry = {"page": page, "url": target}
        results["pages"].append(entry)
        try:
            records, total = page_records(kind, fetch(target))
        except HTTPError as error:
            entry.update(error=f"HTTP {error.code}", retry_after=error.headers.get("Retry-After"))
            results["coverage"] = "request_error"
            break
        except (URLError, TimeoutError, ValueError, KeyError, TypeError) as error:
            entry["error"] = str(error)
            results["coverage"] = "request_error"
            break
        entry.update(records=records, reported_total=total)
        offset += len(records)
        if (total is None and len(records) < size) or (
            total is not None and offset >= total
        ):
            results["coverage"] = "exhausted"
            break
        if not records or (kind == "datacite" and len(records) < size):
            entry["error"] = "The page was short but the reported total indicates more results."
            results["coverage"] = "pagination_uncertain"
            break
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("datacite", "ckan", "erddap"))
    parser.add_argument("url", help="Public HTTPS JSON search URL including query terms")
    parser.add_argument("--page-size", type=int, default=15)
    parser.add_argument("--max-pages", type=int, default=2)
    args = parser.parse_args()
    parts = urlsplit(args.url)
    query_keys = {"datacite": "query", "ckan": "q", "erddap": "searchFor"}
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
        parser.error("provide a public HTTPS URL without credentials")
    if not dict(parse_qsl(parts.query)).get(query_keys[args.kind]):
        parser.error(f"the URL needs a {query_keys[args.kind]} parameter with search terms")
    if not 1 <= args.page_size <= 100 or not 1 <= args.max_pages <= 20:
        parser.error("use page size 1–100 and max pages 1–20")

    results = search(args.kind, args.url, args.page_size, args.max_pages)
    print(json.dumps(results, ensure_ascii=True, indent=2))
    return 1 if results["coverage"] in ("request_error", "pagination_uncertain") else 0


if __name__ == "__main__":
    sys.exit(main())
