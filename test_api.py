import importlib.util
import tempfile
import unittest
from pathlib import Path

available = all(importlib.util.find_spec(p) for p in ("fastapi","httpx"))


@unittest.skipUnless(available, "Install requirements.txt for API checks")
class ApiTests(unittest.TestCase):
    def test_round_trip(self):
        import api
        from unittest.mock import patch
        from fastapi.testclient import TestClient
        with tempfile.TemporaryDirectory() as tmp, patch.object(api, "DB", str(Path(tmp)/"test.db")):
            with TestClient(api.app) as client:
                result = client.post("/decisions", json={"role":"reader","action":"send"})
                self.assertEqual(result.status_code, 200)
                self.assertFalse(result.json()["allowed"])
                self.assertEqual(client.post("/decisions", json={}).status_code, 422)
                self.assertEqual(client.get("/decisions?limit=0").status_code, 422)
                self.assertEqual(len(client.get("/decisions").json()), 1)
