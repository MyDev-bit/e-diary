import subprocess
import sys
from pathlib import Path
from typing import Annotated

import typer

# pyrefly: ignore [missing-import]
from servers import servers

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
# pyrefly: ignore [missing-import]
from classes import classes
from databases import database

# pyrefly: ignore [missing-import]
from users import user

# pyrefly: ignore [missing-module-attribute]
from migrations import migration

app = typer.Typer()

app.add_typer(migration, name="migration")
app.add_typer(user, name="user")
app.add_typer(classes, name="classes")
app.add_typer(servers,name="servers")
app.add_typer(database,name="database")

@app.command()
def info() -> None:
    typer.echo("Админка для управления e_diary")



@app.command()
def tests(status: Annotated[str, typer.Argument()]) -> None:
    if status == "run":
        subprocess.run(["pytest", "-v"], cwd="tests")

@app.command()
def install(what_install: Annotated[str, typer.Argument()]) -> None:
    if what_install == "reqs":
        subprocess.run(
            ["python", "-m", "pip", "install", "-r", "deps.txt"],
            check=True,
        )

