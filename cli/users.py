import asyncio
import sys
from pathlib import Path
from typing import Annotated

import typer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
# pyrefly: ignore [missing-import]
from adapters.adapters import cli_adapter

user = typer.Typer()

@user.command("add")
def add(name: Annotated[str, typer.Option()],
        password: Annotated[str, typer.Option()],
        status: Annotated[str, typer.Option()]) -> None:
    data = asyncio.run(cli_adapter.add_user(name, password, status=status))
    typer.echo(f"Вы успешно добавили нового администратора.\nАйди нового администратора:{data.u_id}")


@user.command("delete")
def delete(user_id: Annotated[str, typer.Option()]) -> None:
    res = asyncio.run(cli_adapter.delete_user(u_id=user_id))
    if res:
        typer.echo("Вы успешно удалили  администратора с базы данных.")
    typer.echo("Произошла ошибка при удалении пользователя")
