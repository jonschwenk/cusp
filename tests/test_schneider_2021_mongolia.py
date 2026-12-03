"""Checks on published profile semantics and recovered date uncertainty."""
import csv
from datetime import date
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]

class MongoliaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT/'data/Schneider_2021_Mongolia/processed_schneider_2021_mongolia.csv').open(encoding='utf-8') as stream:
            cls.rows=list(csv.DictReader(stream))
        cls.by_id={r['site_id']:r for r in cls.rows}

    def test_complete_published_inventory_and_states(self):
        self.assertEqual(len(self.rows),54)
        self.assertEqual(len(self.by_id),54)
        self.assertEqual(sum(r['pf_observed']=='1' for r in self.rows),22)
        for row in self.rows:
            self.assertEqual(row['pf_observed']=='1',row['source_permafrost_label']=='Yes')

    def test_measured_boundary_and_bedrock_non_detection(self):
        positive=self.by_id['FOR_01'];negative=self.by_id['STE_03']
        self.assertEqual(float(positive['pf_depth']),165)
        self.assertEqual(float(positive['thaw_depth']),165)
        self.assertEqual(negative['pf_depth'],'')
        self.assertEqual(negative['thaw_depth'],'')
        self.assertEqual(float(negative['obs_limit']),90)
        self.assertEqual(negative['quality_flag_refusal_or_obstruction_note'],'True')
        for row in self.rows:
            if row['pf_observed']=='0':
                self.assertGreater(float(row['obs_limit']),0)
                self.assertEqual(row['pf_depth']+row['thaw_depth'],'')

    def test_assigned_index_preserves_two_campaigns(self):
        for row in self.rows:
            a=date.fromisoformat(row['source_date_earliest']);b=date.fromisoformat(row['source_date_latest'])
            self.assertEqual((a.isoformat(),b.isoformat()),('2017-07-01','2018-08-31'))
            self.assertEqual(date.fromisoformat(row['date']),a+(b-a)/2)
            self.assertEqual(row['source_possible_campaign_years'],'2017;2018')
            self.assertEqual(row['source_field_season'],'July;August')
            self.assertEqual(row['quality_flag_date_assigned'],'True')
            self.assertEqual(row['quality_flag_date_source_approximate'],'True')

    def test_decimal_minute_units(self):
        first=self.by_id['FOR_01']
        self.assertAlmostEqual(float(first['lat']),48+38.681/60,10)
        self.assertAlmostEqual(float(first['lon']),98+22.141/60,10)
        for row in self.rows:
            self.assertTrue(48<float(row['lat'])<49 and 98<float(row['lon'])<99)

if __name__=='__main__':unittest.main()
