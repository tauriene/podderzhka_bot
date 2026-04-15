import json

from src.config import settings


def get_admins_list() -> list[int]:
    with open(settings.base_dir / "admins.json", "r") as f:
        return list(json.load(f))
