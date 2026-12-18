# tests/test_auth.py

from uuid import uuid4

import pytest
from playwright.sync_api import Playwright


BASE_URL = "http://127.0.0.1:8000"
TEST_PASSWORD = "StrongPass123!"


@pytest.mark.api
def test_register_user(playwright: Playwright):
    # A unique username makes repeated test runs independent.
    username = f"test_{uuid4().hex[:16]}"

    api = playwright.request.new_context(base_url=BASE_URL)

    try:
        response = api.post(
            "/api/register/",
            data={
                "username": username,
                "password": TEST_PASSWORD,
            },
        )

        assert response.status == 201, (
            f"Registration failed: "
            f"{response.status} — {response.text()}"
        )

        body = response.json()
        assert "password" not in body

    finally:
        api.dispose()


@pytest.mark.api
def test_login_returns_jwt(playwright: Playwright):
    # Create this test's own user through the same server API.
    username = f"test_{uuid4().hex[:16]}"

    api = playwright.request.new_context(base_url=BASE_URL)

    try:
        registration = api.post(
            "/api/register/",
            data={
                "username": username,
                "password": TEST_PASSWORD,
            },
        )

        assert registration.status == 201, (
            f"Login setup failed: "
            f"{registration.status} — {registration.text()}"
        )

        response = api.post(
            "/api/token/",
            data={
                "username": username,
                "password": TEST_PASSWORD,
            },
        )

        assert response.status == 200, (
            f"Login failed: "
            f"{response.status} — {response.text()}"
        )

        body = response.json()
        assert body.get("access")
        assert body.get("refresh")

    finally:
        api.dispose()