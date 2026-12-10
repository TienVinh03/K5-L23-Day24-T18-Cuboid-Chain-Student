"""Synthetic geometry only; not a substitute for real audit evaluation."""
import importlib.util
import math
from pathlib import Path
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("dung_axis", ROOT / "ket-qua/dung_rule_axis.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class AxisTest(unittest.TestCase):
    def run_case(self, angle, yaw=0, occluded=False, count=101, cls="Car"):
        # This stub isolates the axis rule from the starter's spatial cropping.
        t = np.linspace(-2, 2, count)
        points = np.column_stack((t * math.cos(angle), t * math.sin(angle), np.ones(count)))
        class Context:
            def points_in_box(self, box):
                return points
        box = dict(cls=cls, l=5, w=2, h=2, z=1, yaw=yaw, occluded=occluded)
        return module.rule_axis(box, Context())

    def test_axis_disagreement(self):
        self.assertEqual(self.run_case(math.radians(45)), ["E1"])
        self.assertEqual(self.run_case(math.radians(30)), [])
        self.assertEqual(self.run_case(0), [])

    def test_axial_wrap_and_front_back(self):
        self.assertEqual(self.run_case(math.pi), [])
        self.assertEqual(self.run_case(math.radians(-179), math.radians(179)), [])

    def test_abstention(self):
        self.assertEqual(self.run_case(1, occluded=True), [])
        self.assertEqual(self.run_case(1, count=10), [])
        self.assertEqual(self.run_case(1, cls="Pedestrian"), [])


if __name__ == "__main__":
    unittest.main()
