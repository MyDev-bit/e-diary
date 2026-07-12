import asyncio
import os
import subprocess
import sys
from pathlib import Path
from typing import Annotated
from src.analysis.models.users import model_1
import typer

sys.path.insert(0, str(Path(__file__).parent))
from adapters.adapters import cli_adapter
from src.dto.classes import ClassCreateDTO

app = typer.Typer()
base_path = Path(__file__).parent
env_item = os.environ.copy()
env_item["PYTHONPATH"] = str(base_path)
@app.command()
def info() -> None:
    typer.echo("Админка для управления e_diary")

@app.command()
def add_user( name:Annotated[str,typer.Option()],
              password:Annotated[str,typer.Option()],
        status:Annotated[str,typer.Option()]) -> None:
    data = asyncio.run(cli_adapter.add_user(name, password,status=status))
    typer.echo(f"Вы успешно добавили нового администратора.\nАйди нового администратора:{data.u_id}")

@app.command()
def delete_user(user_id:Annotated[str,typer.Option()]) -> None:
    res = asyncio.run(cli_adapter.delete_user(u_id=user_id))
    if res:
        typer.echo("Вы успешно удалили  администратора с базы данных.")
    typer.echo("Произошла ошибка при удалении пользователя")

@app.command()
def add_class(class_name: Annotated[str,typer.Option()],head_teacher: Annotated[str,typer.Option()],
              school_id:Annotated[str,typer.Option()]) -> None:
    model = ClassCreateDTO(class_name=class_name,head_teacher=head_teacher,
                           school_id=school_id)
    res = asyncio.run(cli_adapter.add_class(**model.model_dump()))
    if res:
        typer.echo("Вы успешно добавили класс")
    else:
        typer.echo("Произошла ошибка при добавлении класса")

@app.command()
def delete_class(class_id:Annotated[str,typer.Option()]) -> None:
    res = asyncio.run(cli_adapter.delete_class(class_id=class_id))
    if res:
        typer.echo("Вы успешно удалили класс")

    else:
        typer.echo("Произошла ошибка при удалении класса")

@app.command()
def run() -> None:
    subprocess.run(["python", "main.py"],cwd="src",env=env_item)
    
@app.command()
def tests(status:Annotated[str,typer.Argument()]) -> None:
    if status == "run":
        subprocess.run(["pytest", "-v"], cwd="tests", env=env_item)

@app.command()
def migrate() -> None:
    subprocess.run(["python", "-m", "alembic", "upgrade", "head"],env=env_item)
@app.command()
def install(what_install:Annotated[str,typer.Argument()]) -> None:
    if what_install == 'reqs':
        subprocess.run(
            ["python", "-m", "pip", "install", "-r", "deps.txt"],
            env=env_item,
            check=True,
    )

@app.command()
def migration_create(path:Annotated[str,typer.Argument()]) -> None:
        asyncio.run(cli_adapter.create_migration_config(path))


@app.command()
def migration_autogenerate(path:Annotated[str,typer.Argument()],
                           name:Annotated[str,typer.Argument()]) -> None:
        asyncio.run(cli_adapter.autogenerate(path,name))



if __name__ == '__main__':
    app()