import json
import unittest
from pathlib import Path
from audit import audit


class RetentionTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).resolve().parents[1] / "examples/shelf.json").read_text())

    def test_sample(self):
        report = audit(self.data)
        self.assertEqual(report["counts"], dict(full=1, partial=1, outside=1))
        self.assertEqual(report["objects"][1]["visible_fraction"], 0.5)
        self.assertEqual(report["objects"][1]["crop_box"], [0, 10, 10, 20])

    def test_edge_touch(self):
        self.assertIsNone(audit(self.data)["objects"][2]["crop_box"])

    def test_entire_image(self):
        self.data["crop"] = [0, 0, 100, 80]
        self.assertEqual(audit(self.data)["counts"]["full"], 3)

    def test_duplicate_id(self):
        self.data["objects"].append(self.data["objects"][0])
        with self.assertRaises(ValueError):
            audit(self.data)

    def test_invalid_crop(self):
        for box in ([0, 0, 101, 5], [3, 2, 3, 4], [False, 0, 2, 2]):
            self.data["crop"] = box
            with self.assertRaises(ValueError):
                audit(self.data)

    def test_empty(self):
        self.data["objects"] = []
        self.assertEqual(audit(self.data)["objects"], [])
