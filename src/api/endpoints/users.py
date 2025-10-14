from __future__ import annotations
from typing import Dict, Any, Optional
from ..client import APIClient

# Using reqres.in as a working example
# GET single user:      GET /api/users/2
# CREATE user:          POST /api/users { name, job }

class UsersAPI:
    def __init__(self, client: APIClient):
        self.client = client

    def get_user(self, user_id: int):
        return self.client.get(f"/api/users/{user_id}")

    def list_users(self, page: int = 1):
        return self.client.get(f"/api/users", params={"page": page})

    def create_user(self, payload: Dict[str, Any]):
        return self.client.post("/api/users", json=payload)
