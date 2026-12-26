import importlib
import app

def test_home_route(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    
    importlib.reload(app)

    client = app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to Python Application!" in response.data
