from model import audit, source
import unittest


class TestModel(unittest.TestCase):
    def test_coverage(self):
        d = source()
        rows = audit(d)
        assert len(rows) == rows.index.nunique() == 4406
        assert rows.actual.sum() == d.visits.sum()
        assert (rows.estimate > 0).all()

    def test_leakage(self):
        d = source()
        first = audit(d)
        d.loc[d.region == 'west','visits'] += 1
        assert first.query("region == 'west'").estimate.equals(audit(d).query("region == 'west'").estimate)

    def test_contract(self):
        d = source()
        d.loc[0,'visits'] = -1
        with self.assertRaises(ValueError):
            audit(d)
