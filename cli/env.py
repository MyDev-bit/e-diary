import os
from pathlib import Path

base_path = Path(__file__).parent
env_item = os.environ.copy()
env_item["PYTHONPATH"] = str(base_path)

__all__ = ["env_item"]

