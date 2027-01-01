import unittest
from fractions import Fraction as F

import deccuav_lab as d


class TestDeccUav(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(d.remaining(d.COLLISION_CUT), F(309, 1000))
        self.assertEqual(d.remaining(d.ENERGY_CUT), F(831, 1000))
        self.assertEqual(d.remaining(d.SENSING_CUT), F(973, 1000))

    def test_absolute_empty(self):
        self.assertEqual(d.absolute_after(10, d.COLLISION_CUT), F(309, 100))
        self.assertEqual(d.absolute_after(10000, d.COLLISION_CUT), 3090)

    def test_tradeoff(self):
        c, e = d.tradeoff_per_sensing_point()
        self.assertEqual(c, F(691, 27))
        self.assertEqual(e, F(169, 27))

    def test_per_energy(self):
        s, c = d.per_energy_ratios()
        self.assertEqual(s, F(973, 831))
        self.assertEqual(c, F(309, 831))

    def test_sensing_two_readings(self):
        rel, pts = d.sensing_two_readings(50)
        self.assertEqual(rel, F(973, 20))
        self.assertEqual(pts, F(473, 10))

    def test_total_sensing_per_energy_reading(self):
        self.assertEqual(
            d.total_sensing_if_efficiency_is_per_energy(),
            F(973 * 831, 1000000),
        )

    def test_reinvest(self):
        t, s = d.reinvest_saved_energy()
        self.assertEqual(t, F(1000, 831))
        self.assertEqual(s, F(973, 831))

    def test_pairs(self):
        self.assertEqual(d.pairs(128), 8128)
        self.assertEqual(d.pairs(4), 6)
        self.assertEqual(d.pair_ratio(), F(8128, 6))

    def test_smallest_integer_baseline(self):
        b, r = d.smallest_integer_baseline(d.COLLISION_CUT)
        # kiểm chứng độc lập: tỉ lệ giảm làm tròn 1 thập phân = 69,1%
        cut_pct = float(F(b - r, b) * 100)
        self.assertAlmostEqual(round(cut_pct, 1), 69.1)
        self.assertLessEqual(b, 200)

    def test_stronger_baseline_breakeven(self):
        self.assertEqual(d.vs_stronger_baseline(F(309, 1000), d.COLLISION_CUT), 1)
        self.assertEqual(d.vs_stronger_baseline(F(1, 2), d.COLLISION_CUT), F(309, 500))
        self.assertGreater(d.vs_stronger_baseline(F(1, 5), d.COLLISION_CUT), 1)

    def test_poisson_z_scales_sqrt(self):
        self.assertAlmostEqual(d.poisson_z(400) / d.poisson_z(100), 2.0, places=9)

    def test_pooled_vs_mean(self):
        mean_ratio, pooled_a, pooled_b = d.pooled_vs_mean_of_ratios()
        self.assertEqual(mean_ratio, F(691, 1000))
        self.assertNotEqual(pooled_a, pooled_b)
        self.assertGreater(pooled_a, mean_ratio)
        self.assertLess(pooled_b, mean_ratio)


if __name__ == "__main__":
    unittest.main()
