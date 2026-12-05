"""Native copy proof, original interval bounds, dates and geographic support."""
import csv
import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'data/Palmtag_2022/process_palmtag_2022.py'
spec=importlib.util.spec_from_file_location('palmtag',SCRIPT)
palmtag=importlib.util.module_from_spec(spec);spec.loader.exec_module(palmtag)

class PalmtagTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.audit,cls.proof=palmtag.process()
        cls.by_id={r['site_id']:r for r in cls.rows}

    def test_original_inventory_and_proven_native_copies(self):
        self.assertEqual(len(self.audit),651)
        self.assertEqual(len(self.rows),270)
        self.assertEqual(len(self.proof),50)
        self.assertNotIn('KU-T1-07',self.by_id)
        row=next(r for r in self.proof if r['pedon_id']=='KU-T1-07')
        self.assertEqual(float(row['native_thaw_cm']),37)
        self.assertEqual(float(row['palmtag_pf_column_1']),64)
        self.assertEqual(row['native_nobs'],'1')
        self.assertIn('862959',row['original_provider'])
        self.assertIn('KU-EXP1-1',self.by_id)  # distinct original exposure, not a nearby-copy deletion

    def test_seasonal_front_is_not_permafrost_boundary(self):
        row=self.by_id['AD T 1 - 3']
        self.assertEqual(row['thaw_depth'],28)
        self.assertEqual(row['pf_depth'],80)
        self.assertEqual(row['date'],'2013-06-30')
        self.assertEqual(row['source_date_earliest'],'2013-06-24')
        self.assertEqual(row['source_date_latest'],'2013-07-06')
        missing=next(r for r in self.audit if r['site_id']=='AD T 1 - 1')
        self.assertEqual(missing['decision'],'no_explicit_permafrost_state_or_boundary_in_field_pedon_or_original_unit_labels')

    def test_observed_bedrock_and_greater_than_are_non_detections(self):
        for name,limit in [('AB-T3-03',3.5)]:
            row=self.by_id[name]
            self.assertEqual((row['pf_observed'],row['pf_depth'],row['thaw_depth']),(0,'',''))
            self.assertEqual(row['obs_limit'],limit)
            self.assertTrue(row['quality_flag_lower_bound_absence'])
        self.assertTrue(self.by_id['AB-T3-03']['quality_flag_refusal_or_obstruction_note'])

    def test_original_pf_sample_is_only_a_presence_bound(self):
        row=self.by_id['SP-T1-01']
        self.assertEqual((row['pf_observed'],row['pf_depth'],row['thaw_depth']),(1,'',''))
        self.assertEqual(row['obs_limit'],140)
        self.assertTrue(row['quality_flag_upper_bound_presence'])
        self.assertTrue(row['source_selected_pf_sample_rawrow'])
        for name,limit in [('HE-T3-4',38),('HE-T3-5',39)]:
            row=self.by_id[name]
            self.assertEqual((row['pf_observed'],row['pf_depth'],row['thaw_depth']),(1,'',''))
            self.assertEqual(row['obs_limit'],limit)
            self.assertTrue(row['quality_flag_upper_bound_presence'])
            self.assertEqual(row['source_original_pf_bounds_doi'],'10.1594/PANGAEA.927861')

    def test_coordinate_recovery_and_honest_area_support(self):
        row=self.by_id['AM T1-2']
        self.assertTrue(72<float(row['lat'])<73 and 101<float(row['lon'])<103)
        self.assertTrue(row['quality_flag_coord_source_flagged'])  # source UTM datum unspecified
        row=self.by_id['AK T1-3']
        self.assertAlmostEqual(row['lat'],50+5.015/60,10)
        self.assertAlmostEqual(row['lon'],87+46.976/60,10)
        row=self.by_id['HE-T1-5']  # compilation easting has an extra digit; recover original exact pedon
        self.assertTrue(69.58<row['lat']<69.59 and -138.93<row['lon']<-138.91)
        self.assertTrue(row['quality_flag_coord_lookup_or_interpolated'])
        held=[r for r in self.audit if r['decision']=='held_missing_individual_pedon_coordinate']
        self.assertEqual(len(held),30)
        self.assertNotIn('AB-T11-02',self.by_id)
        self.assertNotIn('AB-T12-01',self.by_id)
        self.assertNotIn('TL 1-5',self.by_id)
        self.assertFalse(any(r['source_study_area']=='Tulemalu lake, Canada' for r in self.rows))

    def test_campaign_year_recovery_does_not_hide_precision(self):
        row=self.by_id['HE-T1-5']
        self.assertEqual((row['source_date_earliest'],row['source_date_latest']),('2015-07-15','2015-08-23'))
        self.assertTrue(row['quality_flag_date_assigned'])
        self.assertIn('not a field day',row['source_date_basis'])
        self.assertEqual(palmtag.date_bounds('24-Jul','HE')[0].isoformat(),'2015-07-24')
        self.assertEqual(self.by_id['ZK12-12']['source_date_earliest'],'2012-09-01')
        self.assertEqual(self.by_id['ZK12-12']['source_date_latest'],'2012-09-30')
        self.assertTrue(self.by_id['ZK12-12']['quality_flag_date_assigned'])
        self.assertNotIn('ZK12-5',self.by_id)
        held=next(r for r in self.audit if r['site_id']=='ZK12-5')
        self.assertEqual(held['decision'],'held_year_only_or_year_range_after_date_recovery')
        self.assertEqual(held['source_date_earliest'],'2012-01-01')
        for retained in self.rows:
            first,last=retained['source_date_earliest'],retained['source_date_latest']
            self.assertFalse(first.endswith('-01-01') and last.endswith('-12-31'))

    def test_all_retained_rows_obey_censoring_contract(self):
        for row in self.rows:
            if row['pf_observed']==0:
                self.assertEqual(row['pf_depth'],'');self.assertEqual(row['thaw_depth'],'')
                self.assertGreater(row['obs_limit'],0)
            elif not row['pf_depth']:
                self.assertGreater(row['obs_limit'],0)
                self.assertTrue(row['quality_flag_upper_bound_presence'])
        decisions={r['site_id']:r['decision'] for r in self.audit}
        self.assertEqual(decisions['AB-T1-02'],'review_conflicting_no_pf_and_original_PF_evidence')

if __name__=='__main__':unittest.main()
