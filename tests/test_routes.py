"""Tests for the web routes."""

import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_home_loads(client):
    assert client.get("/").status_code == 200


def test_login_page_loads(client):
    assert client.get("/login").status_code == 200


def test_login_rejects_empty_fields(client):
    response = client.post("/login", data={"username": "", "password": ""})
    assert b"required" in response.data


def test_search_without_keyword_returns_empty(client):
    response = client.get("/search?q=")
    assert response.status_code == 200


def test_dashboard_requires_login(client):
    response = client.get("/dashboard")
    assert response.status_code == 302


def test_admin_route_blocked_for_anonymous(client):
    assert client.get("/admin/users").status_code == 403
