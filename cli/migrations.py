import asyncio
import subprocess
import sys
from pathlib import Path
from typing import Annotated

import typer

# pyrefly: ignore [missing-import]
from env import env_item

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
# pyrefly: ignore [missing-import]
from adapters.adapters import cli_adapter

migration = typer.Typer()




@migration.command("create")
def create(path: Annotated[str, typer.Argument()]) -> None:
    asyncio.run(cli_adapter.create_migration_config(path))


@migration.command("autogenerate")
def autogenerate(path: Annotated[str, typer.Argument()],
                 name: Annotated[str, typer.Argument()]) -> None:
    asyncio.run(cli_adapter.autogenerate(path, name))


@migration.command("alembic")
def alembic(type: Annotated[str, typer.Argument()],
            status_upgrade: Annotated[str, typer.Argument()]) -> None:
    subprocess.run(["python", "-m", "alembic", type, status_upgrade], env=env_item)
