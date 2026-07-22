import asyncio
import os
import subprocess
import sys
from pathlib import Path
from typing import Annotated
import typer
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from env import env_item
from classes import classes
from users import user
from migrations import migration




app = typer.Typer()

app.add_typer(migration, name="migration")
app.add_typer(user, name="user")
app.add_typer(classes, name="classes")



@app.command()
def info() -> None:
    typer.echo("Админка для управления e_diary")

@app.command()
def run() -> None:
    subprocess.run(["python", "main.py"], cwd="src", env=env_item)

@app.command()
def tests(status: Annotated[str, typer.Argument()]) -> None:
    if status == "run":
        subprocess.run(["pytest", "-v"], cwd="tests", env=env_item)

@app.command()
def install(what_install: Annotated[str, typer.Argument()]) -> None:
    if what_install == 'reqs':
        subprocess.run(
            ["python", "-m", "pip", "install", "-r", "deps.txt"],
            env=env_item,
            check=True,
        )

if __name__ == '__main__':
    app()