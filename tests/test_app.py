import unittest
from fastapi.testclient import TestClient
from app import app, process_request


class TestApp(unittest.TestCase):
    def setUp(self):
        self._cm = TestClient(app)
        self.client = self._cm.__enter__()

    def tearDown(self):
        self._cm.__exit__(None, None, None)

    def test_health_returns_healthy(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "healthy"})

    def test_api_info_returns_metadata(self):
        response = self.client.get("/api/info")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["service"], "sample-aws-cicd-app")
        self.assertEqual(data["status"], "running")

    def test_home_serves_gradio_ui(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers.get("content-type", ""))

    def test_process_request_text_stats(self):
        summary, payload = process_request("Manoj", "Text Stats", "hello aws ecs")
        self.assertIn("3 word(s)", summary)
        self.assertEqual(payload["mode"], "Text Stats")


if __name__ == "__main__":
    unittest.main()
