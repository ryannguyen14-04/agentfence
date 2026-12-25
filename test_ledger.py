import tempfile
import unittest
from pathlib import Path
from ledger import evaluate, recent


class LedgerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "audit.db"

    def test_matrix(self):
        for role in ("reader", "editor", "guest"):
            for action in ("view", "draft", "send"):
                result = evaluate(self.path, dict(role=role, action=action))
                expected = (role, action) in {("reader","view"), ("editor","view"), ("editor","draft")}
                self.assertEqual(result["allowed"], expected)
        self.assertEqual(len(recent(self.path)), 9)

    def test_unknowns_are_redacted(self):
        evaluate(self.path, {"role":"sensitive", "action":"unrecognized"})
        self.assertNotIn("sensitive", str(recent(self.path)))
        self.assertEqual(recent(self.path)[0]["action"], "unknown")

    def test_newest_first(self):
        evaluate(self.path, {})
        evaluate(self.path, {"role":"reader", "action":"view"})
        self.assertEqual(recent(self.path, 1)[0]["id"], 2)

    def test_bad_limit(self):
        with self.assertRaises(ValueError):
            recent(self.path, 101)

    def test_non_object(self):
        with self.assertRaises(TypeError):
            evaluate(self.path, [])
        self.assertEqual(recent(self.path), [])
