import pytest
from app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client


def valid_payload():
    return {
        "name": "Alex Morgan",
        "bio": "Designer, curious thinker, and coffee enthusiast.",
        "image_url": "https://example.com/alex.jpg"
    }


def test_valid_profile_returns_server_profile(client):
    response = client.post("/profile", json=valid_payload())
    assert response.status_code == 200
    assert response.get_json()["profile"]["name"] == "Alex Morgan"


def test_missing_required_field_returns_400(client):
    payload = valid_payload()
    payload["name"] = " "
    response = client.post("/profile", json=payload)
    assert response.status_code == 400
    assert "name" in response.get_json()["fields"]


def test_bio_over_300_characters_returns_400(client):
    payload = valid_payload()
    payload["bio"] = "x" * 301
    response = client.post("/profile", json=payload)
    assert response.status_code == 400
    assert "bio" in response.get_json()["fields"]


def test_non_https_image_url_returns_400(client):
    payload = valid_payload()
    payload["image_url"] = "http://example.com/photo.jpg"
    response = client.post("/profile", json=payload)
    assert response.status_code == 400
    assert "image_url" in response.get_json()["fields"]


def test_invalid_json_returns_400(client):
    response = client.post(
        "/profile",
        data="{not-json",
        content_type="application/json"
    )
    assert response.status_code == 400


def test_html_is_returned_as_plain_text_data(client):
    payload = valid_payload()
    payload["bio"] = "<b>hi</b>"
    response = client.post("/profile", json=payload)
    assert response.status_code == 200
    assert response.get_json()["profile"]["bio"] == "<b>hi</b>"
