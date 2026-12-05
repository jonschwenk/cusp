"""Protect measured frost depths and limits from the source's synthetic values."""
import csv
import importlib.util
from pathlib import Path
import shutil
import tempfile
import tomllib
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parents[1] / 'data/Errington_2024'
SPEC = importlib.util.spec_from_file_location("errington", HERE / "process_errington_2024.py")
errington = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(errington)


class ErringtonSemanticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (HERE / errington.EVIDENCE_FILENAME).open(encoding='utf-8', newline='') as f:
            cls.rows = {r['upstream_quadrat_id']: r for r in csv.DictReader(f)}
        with (HERE / 'processing_audit.csv').open(encoding='utf-8', newline='') as f:
            cls.audit = {r['quadratID']: r for r in csv.DictReader(f)}

    def test_ice_depth_uses_measurement_not_synthetic_peat_zero(self):
        row = self.rows['T1.F2.Q4.1']
        self.assertEqual(float(row['pf_depth']), 29)
        self.assertEqual(float(row['thaw_depth']), 29)
        self.assertEqual(row['pf_observed'], '1')
        self.assertEqual(row['obs_limit'], '')

    def test_mineral_limit_is_not_the_200_cm_placeholder(self):
        row = self.rows['T1.F2.Q1.1']
        self.assertEqual(float(row['obs_limit']), 188.5)
        self.assertEqual(row['pf_observed'], '0')
        self.assertEqual(row['pf_depth'], '')
        self.assertEqual(row['thaw_depth'], '')
        self.assertEqual(row['quality_flag_lower_bound_absence'], 'True')

    def test_inferred_later_limit_and_mixed_endpoints_are_audited(self):
        for key in ['T2.F3.Q8.1', 'T2.F5.Q7.1', 'T2.W7.Q1.1', 'T2.W7.Q2.1']:
            self.assertNotIn(key, self.rows)
            self.assertTrue(self.audit[key]['decision'].startswith('excluded'))
        self.assertEqual(float(self.audit['T2.F3.Q8.1']['probed']), 355.2857143)

    def test_imputed_date_and_coarse_coordinates_remain_flagged(self):
        row = self.rows['T1.F2.Q4.1']
        self.assertEqual(row['date'], '2007-09-01')
        for flag in ['date_assigned', 'date_source_approximate', 'coord_site_level', 'coord_source_flagged']:
            self.assertEqual(row['quality_flag_' + flag], 'True')
        self.assertAlmostEqual(float(row['lat']), 61.64141667)
        self.assertAlmostEqual(float(row['lon']), -121.40672)

    def test_rerun_preserves_evidence_without_reenabling_unsupported_quadrats(self):
        self.assertEqual(tomllib.loads(errington.__doc__)["release_clearance"], "deferred")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            for name in errington.HASHES:
                shutil.copyfile(HERE / name, target / name)
            (target / 'processed_errington_2024.csv').write_text('obsolete canonical input')
            with patch.object(errington, 'HERE', target):
                errington.main()
                first = (target / errington.EVIDENCE_FILENAME).read_bytes()
                errington.main()
                self.assertEqual(first, (target / errington.EVIDENCE_FILENAME).read_bytes())
            self.assertEqual(list(target.glob('processed_*.csv')), [])
            with (target / errington.EVIDENCE_FILENAME).open(encoding='utf-8', newline='') as stream:
                evidence = list(csv.DictReader(stream))
            self.assertEqual(len(evidence), 157)
            self.assertEqual(sum(r['pf_observed'] == '0' for r in evidence), 63)


if __name__ == '__main__':
    unittest.main()
