# app.py
from flask import Flask, request, jsonify

app = Flask(__name__)

USERS = {"user@example.com": "Correct!123"}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")
    if USERS.get(email) == password:
        return jsonify({"redirect": "/dashboard", "session": "cookie123"}), 200
    return jsonify({"error": "Invalid email or password"}), 401

if __name__ == "__main__":
    app.run(debug=True)
