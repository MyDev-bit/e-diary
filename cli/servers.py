import os
from pathlib import Path

import aiofiles
import typer

servers = typer.Typer()

@servers.command("open")
async def open() -> None:
    base_path = Path(__file__).parent.parent
    async with aiofiles.open(str(base_path / "maintenance.lock"), mode="w"):
        pass

@servers.command("close")
async def close() -> None:
    base_path = Path(__file__).parent.parent
    os.remove(str(base_path / "maintenance.lock"))
