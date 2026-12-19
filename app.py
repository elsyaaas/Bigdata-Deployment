"""Aplikasi Flask untuk menyajikan dasbor Analisis US Accidents.

Seluruh pengolahan CSV berjalan di browser (JavaScript), jadi server hanya
menyajikan index.html. File CSV pengguna tidak pernah dikirim ke server.
"""
import os
from flask import Flask, jsonify, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)


@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
