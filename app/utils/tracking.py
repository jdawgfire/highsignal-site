import json
import os
from datetime import datetime

DATA_DIR = "app/data"

def update_tracking(signals):
    # TODO: Implement logic to track signals over time
    return signals

def save_output_files(signals):
    output = {
        "active_signals": signals,
        "validated_signals": [],
        "invalid_signals": []
    }
    for key, value in output.items():
        with open(os.path.join(DATA_DIR, f"{key}.json"), "w") as f:
            json.dump(value, f, indent=2)