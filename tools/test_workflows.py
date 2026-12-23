import json
import unittest
from validate import ROOT, validate


class Regression(unittest.TestCase):
    def setUp(self):
        self.graph = json.loads((ROOT / "workflows/03_first_last_frame.json").read_bytes())
        self.weights = json.loads((ROOT / "models-manifest.json").read_bytes())
        self.nodes = {n["id"]: n for n in self.graph["nodes"]}

    def rejects(self, error):
        with self.assertRaisesRegex(ValueError, error):
            validate(self.graph, "fl2v", self.weights)

    def test_broken_link(self):
        self.nodes[24]["outputs"][0]["links"].clear()
        self.rejects("broken link")

    def test_stretch(self):
        self.nodes[50]["widgets_values"][3] = "stretch"
        self.rejects("aspect ratio")

    def test_no_output(self):
        self.nodes[17]["mode"] = 2
        self.rejects("default output")

    def test_wrong_adapter(self):
        self.nodes[37]["widgets_values"][0] = self.weights[-1]["filename"]
        self.rejects("wrong weights")
