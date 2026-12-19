# Automatic checks that GitHub Actions runs before every deploy
from app import app

client = app.test_client()

# Test 1: the home page loads
r = client.get("/")
assert r.status_code == 200, "Home page did not load"

# Test 2: sending 3 scores gives back a predicted group
r = client.post("/predict", data={"math": "70", "reading": "80", "writing": "75"})
assert b"group" in r.data, "No prediction returned"

print("All tests passed")