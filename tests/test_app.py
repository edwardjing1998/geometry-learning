from app import create_app


def test_pages_and_health():
    client = create_app().test_client()
    assert client.get("/").status_code == 200
    assert client.get("/lesson").status_code == 200
    assert client.get("/healthz").get_json() == {"status": "ok"}


def test_diagram_is_png():
    response = create_app().test_client().get("/diagram/5.png")
    assert response.status_code == 200
    assert response.content_type == "image/png"
    assert response.data.startswith(b"\x89PNG")


def test_answer_check():
    client = create_app().test_client()
    assert client.post("/api/check-answer", json={"answer": 60}).get_json()["correct"]
    assert not client.post("/api/check-answer", json={"answer": 70}).get_json()["correct"]
