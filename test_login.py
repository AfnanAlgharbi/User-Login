import requests

BASE = "http://127.0.0.1:5000"

def test_success_login():
    r = requests.post(f"{BASE}/login", json={"email":"user@example.com","password":"Correct!123"})
    assert r.status_code == 200
    assert r.json()["redirect"] == "/dashboard"

def test_invalid_password():
    r = requests.post(f"{BASE}/login", json={"email":"user@example.com","password":"Wrong"})
    assert r.status_code == 401
    assert "error" in r.json()
