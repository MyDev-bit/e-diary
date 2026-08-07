import asyncio
import sys
from pathlib import Path
from typing import Annotated

import typer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from adapters.adapters import cli_adapter

database = typer.Typer()
@database.command("add")
def add_database(db_name:Annotated[str,typer.Argument()]) -> str:
    asyncio.run(cli_adapter.add_database(db_name))
    return "Database Added"
