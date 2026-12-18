import pytest
from playwright.sync_api import APIRequestContext, Playwright
from collections.abc import Iterator
from django.contrib.auth import get_user_model
from tests.factories import UserFactory, TaskFactory

User = get_user_model()

@pytest.fixture(scope="session")
def django_db_setup(django_db_setup):
    pass   # ensures DB is ready

@pytest.fixture
def user(db):
    return UserFactory()

@pytest.fixture
def authenticated_api_context(
    playwright: Playwright,
    user,
) -> Iterator[APIRequestContext]:
    """Playwright API context with JWT token"""
    # First, get token via the API (or create directly)
    request = playwright.request.new_context(base_url="http://localhost:8000")
    
    # Login / obtain token
    resp = request.post("/api/token/", data={
        "username": user.username,
        "password": "pass123"   # from factory
    })
    token = resp.json()["access"]
    
    # Create authenticated context
    context = playwright.request.new_context(
        base_url="http://localhost:8000",
        extra_http_headers={"Authorization": f"Bearer {token}"}
    )
    yield context
    context.dispose()