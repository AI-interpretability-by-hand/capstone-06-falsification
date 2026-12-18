"""Independent checks for the reference implementation or a student submission."""
import unittest
import numpy as np
from numpy.testing import assert_allclose
try:
    import solution as lab
except ModuleNotFoundError as exc:
    if exc.name != "solution":
        raise
    import starter as lab


class Checks(unittest.TestCase):
    def test_data(self):
        x = lab.load()
        self.assertTrue(np.isfinite(x).all())
        assert_allclose(x, lab.generate(), rtol=1.e-9, atol=1.e-10)

    def test_denominator(self):
        x=np.zeros(8)
        self.assertIsNone(lab.metrics(x)["ratio"])
        x[7]=.7
        m=lab.metrics(x)
        self.assertAlmostEqual(m["triple"],.7)
        self.assertAlmostEqual(m["excess"],.7)
        self.assertIsNone(m["ratio"])

    def test_mask_order_and_invariance(self):
        x=lab.load()[:8][::-1].copy()
        original=lab.analyze(x)
        x[:,3:] += np.arange(8)[:,None]
        changed=lab.analyze(x)
        for key in ("probability","gap"):
            for stat in ("pairs","triple","ratio"):
                assert_allclose(original[key][stat],changed[key][stat],atol=1.e-10)

    def test_missing_and_crossed(self):
        x=lab.load()[:8].copy()
        with self.assertRaises(ValueError):
            lab.analyze(x[:7])
        x[0,1]=1
        with self.assertRaises(ValueError):
            lab.analyze(x)

    def test_controls(self):
        control,interaction=lab.run(lab.load()).values()
        self.assertEqual(control["gap_interaction"],0)
        self.assertEqual(control["probability_over_one"],6)
        self.assertAlmostEqual(control["odds7"]["probability"]["ratio"],1.4)
        self.assertEqual(interaction["gap_interaction"],8)
        self.assertAlmostEqual(interaction["odds7"]["gap"]["pairs"][0],np.log(1.5))
        self.assertAlmostEqual(interaction["odds7"]["gap"]["triple"],0.)


if __name__ == "__main__":
    unittest.main(verbosity=2)
