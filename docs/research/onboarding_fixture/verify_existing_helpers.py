"""Run source-level CUSP helpers without registering a hypothetical source.

Run from the repository root using the existing CUSP environment. This is not
a canonical/build validation: the fixture source is intentionally unregistered.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

import pandas as pd
from cusp import data_utils
from cusp.build import load_quality_flag_definitions, validate_data_df, validate_quality_flags

frame = pd.read_csv(HERE / "processed_fixture.csv")
data_utils.check_columns(frame)  # informational; does not raise for omissions
validate_data_df(frame, "onboarding_fixture")
validate_quality_flags(frame, load_quality_flag_definitions())
assert frame["fixture_row"].tolist() == ["A", "C", "G"]
print("Source-level helpers passed; canonical source registration and build NOT tested.")
