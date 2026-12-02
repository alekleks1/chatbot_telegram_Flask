# -*- coding: utf-8 -*-
"""Тесты веб-версии: python -m unittest test_app.py -v"""
import unittest

from app import app


class TestWebApp(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_index_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Чат-бот".encode(), response.data)

    def test_api_greeting(self):
        response = self.client.post(
            "/api/chat", json={"message": "Привет"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("Привет", response.get_json()["reply"])

    def test_api_calc(self):
        response = self.client.post(
            "/api/chat", json={"message": "посчитай 2+2*10"}
        )
        self.assertEqual(response.get_json()["reply"], "Результат: 22")

    def test_api_empty(self):
        response = self.client.post("/api/chat", json={"message": ""})
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
