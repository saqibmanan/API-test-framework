import pytest
import jsonschema
from src.api.endpoints.users import UsersAPI

pytestmark = [pytest.mark.api, pytest.mark.smoke]

def test_get_single_user(api_client):
    users = UsersAPI(api_client)
    resp = users.get_user(2)
    assert resp.status_code == 200
    body = resp.json()
    assert body.get("data", {}).get("id") == 2
    assert "support" in body
