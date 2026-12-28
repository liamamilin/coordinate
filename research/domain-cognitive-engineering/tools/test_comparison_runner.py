import tempfile
import unittest
import json
from pathlib import Path
from comparison_runner import prepare, blind, score, DIMENSIONS, digest

class TestComparison(unittest.TestCase):
    def test_prepare_separates_holdout(self):
        task = dict(intent="test", scope="test", evidence=["public"], holdout=["secret"], budget=1000, model="same")
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)/"pack"
            prepare(task, out)
            b = json.loads((out/"B-input.json").read_text())
            s = json.loads((out/"S-input.json").read_text())
            self.assertNotIn("holdout", b)
            self.assertNotIn("secret", json.dumps(s))
            b.pop("method"); s.pop("method")
            self.assertEqual(b,s)
            with self.assertRaises(FileExistsError):
                prepare(task,out)

    def test_blind_preserves_originals(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"blind"
            blind(out,"baseline","seed")
            key=json.loads((out/"PRIVATE-key.json").read_text())
            for label,arm in key.items():
                r=json.loads((out/(label+".json")).read_text())
                self.assertEqual(r["output"], {"B":"baseline","S":"seed"}[arm])
                self.assertEqual(r["sha256"],digest(r["output"]))

    def test_score_unknown(self):
        r={a:{k:{"score":3,"reason":"example"} for k in DIMENSIONS} for a in ("X","Y")}
        r["X"]["transfer"]["score"]=None
        self.assertIsNone(score(r)["X"]["total"])
        self.assertEqual(score(r)["Y"]["total"],15)
        r["Y"]["transfer"]["score"]=5
        with self.assertRaises(ValueError):
            score(r)

if __name__=="__main__":
    unittest.main()
