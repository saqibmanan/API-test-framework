from __future__ import annotations
from faker import Faker

fake = Faker()

def fake_user_payload() -> dict:
    return {
        "name": fake.name(),
        "job": fake.job()[:40]  # keep short
    }
