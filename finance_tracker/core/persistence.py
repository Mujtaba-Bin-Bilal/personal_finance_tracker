import json
import os
from core.state import FinanceState

DATA_FILE = "data/state.json"

def save_state(state):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(state.__dict__, f, indent=2)


def load_state():
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError("No saved state found")

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

    state = FinanceState(data["month"], data["income"])
    state.__dict__.update(data)
    return state
