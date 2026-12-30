import json
from pathlib import Path


def save_state(state: dict, filename: str):

    path = Path(filename)
    json_data = json.dumps(state)
    path.write_text(json_data)


def load_state(filename: str) -> dict:

    path = Path(filename)
    dict_data = json.loads(path.read_text())
    dict_data["position"] = tuple(dict_data["position"])
    
    return dict_data
    