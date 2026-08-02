import os
from pathlib import Path
from textwrap import dedent


def generate_config(path) -> None:
    base_path = Path(__file__).parent.parent.parent.parent
    path = base_path / path
    migrations = os.path.join(path,"migrations")

    base_format = dedent("""
    metadata = None

    
    def autogenerate():
        return metadata.items()
        
    def get_client():
        return metadata.client
    """)

    os.makedirs(f"{migrations}", exist_ok=True)
    os.makedirs(f"{os.path.join(migrations,"versions")}", exist_ok=True)
    with open(f"{os.path.join(migrations,"config.py")}","w") as f:
        f.write(base_format)


