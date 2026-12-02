# -*- coding: utf-8 -*-
"""Тесты: python -m unittest test_bot.py -v"""
import unittest
import bot


class TestBot(unittest.TestCase):
    def test_greeting(self):
        self.assertIn("Привет", bot.answer("Привет"))

    def test_help(self):
        self.assertIn("помощь", bot.answer("help").lower())

    def test_calc(self):
        self.assertEqual(bot.answer("посчитай 2+2*10"), "Результат: 22")

    def test_calc_division_by_zero(self):
        self.assertIn("нельзя", bot.answer("посчитай 5/0"))

    def test_fallback(self):
        self.assertIn("помощь", bot.answer("абракадабра"))


if __name__ == "__main__":
    unittest.main()
