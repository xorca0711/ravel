"""Small display fixtures for the Ravel D defaults. No study data required."""
from importlib.util import find_spec
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FigureConfigTest(unittest.TestCase):
    def test_colour_and_shape_keys(self):
        data = json.loads((ROOT / "config" / "figure_style_v1.json").read_bytes())
        self.assertEqual(data["series"][:2], ["#004488", "#BB5566"])
        self.assertEqual(data["markers"][:2], ["o", "s"])
        self.assertEqual(data["dpi"], 300)
        self.assertEqual(data["diverging"], [data["series"][0], data["surface"], data["series"][1]])


@unittest.skipUnless(find_spec("matplotlib") and find_spec("numpy"), "requires the plotting environment")
class FigureStyleTest(unittest.TestCase):
    def setUp(self):
        from matplotlib.figure import Figure
        from analysis.lib import figure_style_v1
        self.style = figure_style_v1
        self.ax = Figure().subplots()

    def test_default_points_preserve_measured_values(self):
        self.style.group_points(self.ax, 1, [1, 4, 2], 0, unit="library")
        self.assertEqual(len(self.ax.collections), 1)
        self.assertEqual(list(self.ax.collections[0].get_offsets()[:, 1]), [1, 4, 2])
        self.assertFalse(self.ax.containers)

    def test_sem_requires_supported_unit_or_reproduced_value(self):
        for values, kwargs in (([1], {"independent": True}), ([1, 3], {}), ([1, 3], {"source_sem": .4})):
            with self.assertRaises(ValueError):
                self.style.group_points(self.ax, 1, values, 0, unit="value", summary="mean_sem", **kwargs)
        self.assertFalse(self.ax.collections)
        self.style.group_points(self.ax, 1, [1, 3], 0, unit="value", summary="mean_sem", source_sem=1.)
        caps = self.ax.containers[0].lines[1]
        self.assertEqual([cap.get_ydata()[0] for cap in caps], [1., 3.])

    def test_matched_rows_stay_together(self):
        self.style.paired_points(self.ax, [[1, 8], [4, 2]])
        self.assertEqual([list(line.get_ydata()) for line in self.ax.lines], [[1, 8], [4, 2]])
