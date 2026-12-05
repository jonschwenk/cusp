# Golder North Slope GIS: access review for issue61

The original 2013 ASCE abstract documents a Golder GIS holding historical
borehole metadata, linked logs and field sites. It does not supply the GIS,
identify a public database download, enumerate its source reports, or present
individual usable permafrost observations. This remains an archive-discovery
lead, not an inspected measurement dataset.

Primary evidence: Garrigus,Andrew and Wilson,Susan (2013), *GIS Compilation of
Alaska North Slope Geotechnical Data*, ISCORD2013, pp271–274,
[DOI10.1061/9780784412978.027](https://ascelibrary.org/doi/10.1061/9780784412978.027).

The completion pass repeated quoted-title and DOI searches, combined both
authors with Alaska/North Slope/GIS/database/download terms, searched the
Golder/WSP successor context, public ArcGIS listings, and the DGGS publication
catalog. Exact-title PDF searching located proceedings contents and citation
records; it did not locate an underlying database or a primary downloadable
report bundle. Public agency material confirms other North Slope investigations,
but no original-hole lineage connects them to this particular compilation.
An unrelated database must not be substituted solely because it is also about
North Slope geology. No source filename or archive URL is given by the abstract,
so there is no known literal filename to search in quotes.

**Specific access gap for maintainer review:** the database itself or an original
contributing-report index is still unidentified. Zero observations are staged
because no individual measurement records have been obtained from this lead.
This does not establish that the database is unavailable elsewhere. A holder's
database export or report index would make the next extraction concrete; no
external contact has been made.

The ASCE article carries an ASCE copyright notice. The database's own reuse
terms are unknown because it has not been recovered. Neither fact was used to
exclude usable observations: there are no inspected observation rows to process.
Reuse remains the maintainer's executive decision.

## Final requested search — 5 December 2026

In response to the [maintainer's follow-up](https://github.com/jonschwenk/cusp/issues/61#issuecomment-7443068978),
the search was extended beyond the title/DOI and author queries:

- Public ArcGIS REST search for `Golder AND (Alaska OR "North Slope")`
  returned one unrelated Anchorage earthquake poster; exact compilation-title
  search returned zero items. The North Slope Borough public portal search
  for `Golder OR geotechnical OR borehole` also returned zero public items.
  These are catalog-search results, not proof that a private database is absent.
- The [Alaska DNR ASTAR strategic plan](https://dnr.alaska.gov/projects/astar/20_016_ASTARStrategicPlan%28without%20Appendices%29_June%202020.pdf)
  identifies Golder/Shell terrain-analysis mapping. The corresponding
  [road-network report's geology references](https://catalog.northslopescience.org/dataset/1581b6eb-9be2-43b4-978d-35eb85679a42/resource/0e5b4bcb-1614-4006-a834-5d889c5c64b1/download/20-001-draft-road-network-for-utq-atq-wai-study-with-appendix-a-tech-memos.pdf)
  identify a **2015 Chukchi Sea Development Corridors terrain analysis**.
  Neither establishes a download or borehole-report index for the distinct
  2013 compilation. Terrain polygons are not a substitute for its observations.
- Quoted-title, author, WSP successor and borehole-reporting-tool searches again
  located the original [ASCE abstract](https://ascelibrary.org/doi/10.1061/9780784412978.027)
  and proceedings entry but no original GIS export or report bundle. The
  North Slope Science catalog API timed out; that route remains an explicit
  agent access failure, not evidence of general data unavailability.

**Outcome:** zero observation files recovered. Close issue61 with
`dataset-not-found`, as requested. Reopen if a holder provides the original
GIS/database export or contributing-report index. This is a retrieval outcome,
not a scientific rejection or a reuse-policy veto. No author or organization
was contacted.
