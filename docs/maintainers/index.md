# For Maintainers

!!! warning
    This section is still undergoing construction.

This section collects the more technical material behind a CUSP release. Most
new users should start with [Get CUSP](../getting-started/index.md) or browse the
[CUSP tools](../user/index.md).

Maintainer pages are useful when you need to:

- rebuild CUSP from its processed source tables
- identify external inputs needed for a reproducible build
- ingest an accepted source into the canonical dataset
- document processing decisions and source metadata
- prepare or check a release
- understand versioned export rules
- inspect QA gates and validation records
- decide whether a source or workflow is ready for public release

## Maintainer Pages

- [Reproducibility](../reproducibility/index.md)
- [Rebuild CUSP](../reproducibility/rebuild-cusp.md)
- [External data sources](../reproducibility/external-data-sources.md)
- [Data ingestion](adding-data.md)
- [Process script headers](process-script-header-guidelines.md)
- [Release process](../release/index.md)
- [Source release clearance](source-release-clearance-guidelines.md)
- [Versioning and exports](../release/versioning-and-exports.md)
- [Zenodo release archive](zenodo-releases.md)
- [QA validation](../release/qa-validation.md)
- [Observation build validation](../release/observation-build-validation.md)
- [Aggregation validation](../release/aggregation-validation.md)

## Line Endings And CI Dependencies

Maintained code, documentation, workflows, and generated metadata use LF line
endings through `.gitattributes`. `.editorconfig` applies the same settings in
supporting editors. Pinned provider tables and historical release snapshots
have explicit exceptions for their recorded checksum bytes. A checkout test
exercises these rules with both Windows-style and Unix-style Git settings.

CI lists pandas 2.2.3 and 3.1.1 explicitly and runs the complete build and test
sequence with each version. This covers both supported pandas generations
and makes dependency upgrades visible in the workflow diff.
