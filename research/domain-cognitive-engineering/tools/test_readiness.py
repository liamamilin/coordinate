import copy, json, unittest
from pathlib import Path
from validate_readiness import evaluate

class GateTests(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((Path(__file__).parent/"sqlite-readiness.json").read_text())
    def test_scopes(self):
        r=evaluate(self.d)
        self.assertTrue(r["valid"])
        self.assertEqual(r["profiles"]["lab-demo"]["status"],"verified_for_declared_scope")
        self.assertEqual(r["profiles"]["production-candidate"]["status"],"blocked")
    def test_missing_evidence_rejected(self):
        self.d["mappings"][0]["evidence"]=[]
        self.assertFalse(evaluate(self.d)["valid"])
    def test_doc_cannot_be_test(self):
        self.d["mappings"][0]["evidence"]=["E2"]
        self.assertFalse(evaluate(self.d)["valid"])
    def test_duplicate_slot(self):
        self.d["slots"].append(copy.deepcopy(self.d["slots"][0]))
        self.assertFalse(evaluate(self.d)["valid"])
    def test_excluded_resource_not_coverage(self):
        self.d["profiles"][0]["selected_resources"]=["R2"]
        self.assertEqual(evaluate(self.d)["profiles"]["lab-demo"]["status"],"blocked")
    def test_pending_acceptance(self):
        self.d["profiles"][0]["acceptance"][0]["status"]="pending"
        self.assertEqual(evaluate(self.d)["profiles"]["lab-demo"]["status"],"candidate")
    def test_failed_acceptance(self):
        self.d["profiles"][0]["acceptance"][0]["status"]="failed"
        self.assertEqual(evaluate(self.d)["profiles"]["lab-demo"]["status"],"blocked")
    def test_unknown_resource_reference(self):
        self.d["profiles"][0]["selected_resources"]=["missing"]
        self.assertFalse(evaluate(self.d)["valid"])
    def test_compatibility_pending(self):
        self.d["profiles"][0]["compatibility"]["status"]="unknown"
        self.assertEqual(evaluate(self.d)["profiles"]["lab-demo"]["status"],"candidate")
    def test_compatibility_conflict(self):
        self.d["profiles"][0]["compatibility"]["status"]="conflict"
        self.assertEqual(evaluate(self.d)["profiles"]["lab-demo"]["status"],"blocked")
if __name__=="__main__":
    unittest.main()
