"""The LITMUS vertical safe box, one home: pipeline/analysis/safe-areas/profiles.json "house_box" (Max 2026-12-16,
measured TikTok overlays). SAFE_BOX = (x0, x1, y0, y1) for gates written in Python."""
import json, os

_P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "analysis", "safe-areas", "profiles.json")
with open(_P) as _f:
    HOUSE = json.load(_f)["house_box"]
SAFE_BOX = (HOUSE["x0"], HOUSE["x1"], HOUSE["y0"], HOUSE["y1"])
