import pytest, json, jsonschema, pathlib
from src.api.endpoints.users import UsersAPI
from src.data.factories import fake_user_payload

pytestmark = [pytest.mark.api, pytest.mark.contract]

SCHEMA_PATH = pathlib.Path(__file__).parents[2] / "src" / "api" / "schemas" / "users_create_response.json"

def test_create_user_and_validate_schema(api_client):
    users = UsersAPI(api_client)
    payload = fake_user_payload()
    resp = users.create_user(payload)
    assert resp.status_code == 201

    body = resp.json()
    # Contract check
    schema = json.loads(SCHEMA_PATH.read_text())
    jsonschema.validate(instance=body, schema=schema)

    assert body["name"] == payload["name"]
    assert body["job"] == payload["job"]
    assert "id" in body and len(body["id"]) > 0
