"""API tests for direct-pythonapp."""

import importlib

import pytest
from fastapi.testclient import TestClient

pytest.importorskip("httpx")


@pytest.fixture
def client() -> TestClient:
    web = importlib.import_module("direct_pythonapp.web")
    return TestClient(web.app)


def test_healthz(client: TestClient) -> None:
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_root(client: TestClient) -> None:
    r = client.get("/")
    assert r.status_code == 200
    assert "message" in r.json()
