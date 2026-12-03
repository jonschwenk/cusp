# Direct catalog retrieval

Choose catalog types that could contain the requested records. DOI indexes are useful for cross-publisher discovery. Specialist and regional catalogs often provide finer-grained records and fields, including records without DOIs. Prefer a public structured endpoint, a site search form, or a supplied downloadable index. Endpoint availability and search grammar vary by deployment.

## Public search patterns

| Catalog | Direct query pattern | What to check |
|---|---|---|
| DataCite | `https://api.datacite.org/dois?query=SEARCH&resource-type-id=dataset` | Search titles, descriptions and identifiers. Version and concept DOIs may refer to one dataset. [Query documentation](https://support.datacite.org/docs/queries) |
| CKAN | `https://HOST/api/3/action/package_search?q=SEARCH` | Use the catalog's actual base path. If a compound query returns zero, try a distinctive term or known title, then filters. Inspect resource entries for downloads and formats. [CKAN API](https://docs.ckan.org/en/latest/api/#ckan.logic.action.get.package_search) |
| ERDDAP | `https://HOST/erddap/search/index.json?searchFor=SEARCH` | Follow dataset metadata and column definitions. Retrieve a small sample through the dataset's tabledap or griddap interface. Some searches return HTTP 404, so inspect the response or try a known term before interpreting it. [ERDDAP search and access](https://erddap.gml.noaa.gov/erddap/rest.html) |
| Other portals | Read the provider's documentation or use its search form. | Follow the provider's cursor or next link. Data.gov's current catalog uses a v4 API and an `after` cursor. Zenodo offers record search and DataONE exposes a Solr query interface. [Data.gov](https://resources.data.gov/catalog-api/) · [Zenodo](https://developers.zenodo.org/) · [DataONE](https://dataoneorg.github.io/api-documentation/design/SearchMetadata.html) |

## Bounded pagination

The optional [catalog helper](../scripts/search_catalog.py) runs on Python 3.10+ with the standard library. It supports public DataCite, CKAN and ERDDAP search URLs. Supply URL-encoded terms and any provider-specific filters. Quote the URL as one shell argument.

```text
python path/to/search_catalog.py datacite "https://api.datacite.org/dois?query=survey%20microdata&resource-type-id=dataset" --page-size 15 --max-pages 2
```

The helper prints JSON with request URLs, catalog counts when available, records, and coverage. If a later request fails or pagination becomes uncertain, the output retains the pages retrieved and the process exits with status 1. Save output to a working file if it is too large to inspect inline. Use the available host tools for providers outside these three formats. Keep credentials out of search URLs and logs.

Compare catalog records using dataset IDs, DOIs, versions, titles and provenance. Record a capped search as capped. Verify material claims through the canonical data record, file inventory, documentation, or a small data sample when feasible.
