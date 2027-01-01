"""One fixed voice per role for a complete production."""
from pathlib import Path
import json

SETTINGS = json.loads((Path(__file__).resolve().parents[1] / "settings.json").read_text())

def resolve(role="narrator", cast=None):
    profiles = {"narrator": SETTINGS["narrator"], **(cast or {})}
    if len({v["voice"] for v in profiles.values()}) != len(profiles):
        raise ValueError("Assign distinct voices to each role")
    return profiles[role].copy()
