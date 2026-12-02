# -*- coding: utf-8 -*-
"""Веб-версия чат-бота на Flask. Запуск: python app.py"""
from flask import Flask, jsonify, render_template, request

from bot import answer

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"reply": "Напишите что-нибудь — и я отвечу :)"})
    return jsonify({"reply": answer(message)})


if __name__ == "__main__":
    app.run(debug=True)
