import os
import tempfile
import unittest
from unittest import mock

from fastapi.testclient import TestClient

from app import config, server


class SecurityHardeningTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(server.app)

    def test_security_headers_present_on_health(self):
        res = self.client.get("/api/health")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.headers.get("x-content-type-options"), "nosniff")
        self.assertEqual(res.headers.get("x-frame-options"), "DENY")
        self.assertEqual(res.headers.get("referrer-policy"), "strict-origin-when-cross-origin")
        self.assertIn("camera=()", res.headers.get("permissions-policy", ""))

    def test_meaning_check_rejects_oversized_payload(self):
        res = self.client.post(
            "/api/meaning-check",
            json={"original": "x" * 20001, "rewrite": "ok"},
        )
        self.assertEqual(res.status_code, 422)

    def test_load_env_does_not_override_existing_env_var(self):
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".env", encoding="utf-8") as tmp:
            tmp.write("BS_TEST_PRECEDENCE=from_file\n")
            tmp_path = tmp.name
        try:
            with mock.patch.dict(os.environ, {"BS_TEST_PRECEDENCE": "from_terminal"}):
                config.load_env(tmp_path)
                self.assertEqual(os.environ["BS_TEST_PRECEDENCE"], "from_terminal")
        finally:
            os.unlink(tmp_path)
