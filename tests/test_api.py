import unittest
from fastapi.testclient import TestClient
from app.main import app
from app.physics import rf_model

class APITest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
    def test_health(self):
        self.assertEqual(self.client.get("/api/health").json()["status"], "ok")
    def test_evidence(self):
        self.assertEqual(len(self.client.get("/api/evidence").json()), 8)
        self.assertEqual(len(self.client.get("/api/evidence?status=unverified").json()), 2)
        self.assertEqual(self.client.get("/api/evidence?q=MKULTRA").json()[0]["id"], "mkultra")
        self.assertEqual(self.client.get("/api/evidence/mkultra").status_code, 200)
        self.assertEqual(self.client.get("/api/evidence/missing").status_code, 404)
    def test_claims(self):
        self.assertEqual(len(self.client.get("/api/claims").json()), 4)
        self.assertEqual(self.client.get("/api/claims/satellite-v2k-system").json()["status"], "unverified")
        self.assertEqual(self.client.get("/api/claims/missing").status_code, 404)
    def test_graph(self):
        g = self.client.get("/api/graph").json()
        ids = {n["id"] for n in g["nodes"]}
        self.assertEqual(len(ids), 12)
        self.assertTrue(all(x["source"] in ids and x["target"] in ids for x in g["edges"]))
    def test_summary(self):
        data = self.client.get("/api/summary").json()
        self.assertEqual(data["evidence_count"], 8)
        self.assertEqual(data["claim_count"], 4)
    def test_rf(self):
        r = self.client.post("/api/models/rf", json={"frequency_mhz": 1000, "distance_km": 1})
        self.assertEqual(r.status_code, 200)
        self.assertAlmostEqual(r.json()["free_space_path_loss_db"], 92.44)
        self.assertAlmostEqual(r.json()["wavelength_m"], 0.299792458)
        self.assertEqual(self.client.post("/api/models/rf", json={"frequency_mhz": 0, "distance_km": 1}).status_code, 422)
        with self.assertRaises(ValueError):
            rf_model(float("inf"), 1)

if __name__ == "__main__":
    unittest.main()
