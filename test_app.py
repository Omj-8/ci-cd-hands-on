from app import app

def test_hello():
    client = app.test_client()
    res = client.get("/")
    assert res.data == b"Hello, CI/CD!"
