"""Deferred sources stay out of normal builds, including stale old outputs."""
import tempfile
from pathlib import Path

import pytest

from cusp.build import list_included_sources, load_processed_source


def source(root, name, clearance, *, stale_output=False):
    directory=root/name
    directory.mkdir()
    header=f'''"""
metadata_schema_version = 1
source_key = "{name}"
release_clearance = "{clearance}"
permission_basis = "public_repository_terms"
original_author = "test"
last_substantive_update = "2026-12-05"
source_dataset = "Synthetic source-selection fixture"
processing_assumptions = []
manual_steps = []
known_limitations = []
external_dependencies = []
"""
raise RuntimeError("Source selection must not execute processors")
'''
    (directory/f'process_{name.lower()}.py').write_text(header,encoding='utf8')
    if stale_output:
        (directory/f'processed_{name.lower()}.csv').write_text('stale\n1\n')
    return directory


def test_explicit_deferral_excludes_even_stale_processed_rows():
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        source(root,'Ready','approved')
        source(root,'Review','needs_review')
        source(root,'Held','deferred',stale_output=True)
        assert list_included_sources(root)==['Ready','Review']
        assert list_included_sources(root,skipped_sources=['Ready'])==['Review']


def test_missing_nondeferred_output_is_not_silently_ignored():
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        source(root,'Missing','needs_review')
        assert list_included_sources(root)==['Missing']
        with pytest.raises(FileNotFoundError):
            load_processed_source('Missing',data_dir=root)


def test_invalid_structured_metadata_does_not_silently_hide_a_source():
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        source(root,'Invalid','not_a_clearance')
        with pytest.raises(ValueError,match='Invalid processing metadata'):
            list_included_sources(root)
