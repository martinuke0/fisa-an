import json
from pathlib import Path


def load_config(explicit=None):
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    candidates.append(Path.cwd() / "config" / "default.json")
    candidates.append(Path(__file__).resolve().parents[2] / "config" / "default.json")
    for path in candidates:
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    raise SystemExit("Lipsește config/default.json")

def run(data, config):
    annual = float(data["kwp"]) * float(data["specific_yield"])
    months = [{"id": m["id"], "kwh": round(annual * m["share"])} for m in config["months"]]
    return {"annual_kwh": round(annual, 1), "months": months}
