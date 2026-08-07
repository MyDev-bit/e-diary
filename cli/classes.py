import asyncio
import sys
from pathlib import Path
from typing import Annotated

import typer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
# pyrefly: ignore [missing-import]
from src.dto.classes import ClassCreateDTO

from adapters.adapters import cli_adapter

classes = typer.Typer()
@classes.command("add")
def add(class_name: Annotated[str, typer.Option()], head_teacher: Annotated[str, typer.Option()],
        school_id: Annotated[str, typer.Option()]) -> None:
    model = ClassCreateDTO(class_name=class_name, head_teacher=head_teacher,
                           school_id=school_id)
    res = asyncio.run(cli_adapter.add_class(**model.model_dump()))
    if res:

        typer.echo("Вы успешно добавили класс")
    else:
        typer.echo("Произошла ошибка при добавлении класса")


@classes.command("delete")
def delete(class_id: Annotated[str, typer.Option()]) -> None:
    res = asyncio.run(cli_adapter.delete_class(class_id=class_id))
    if res:
        typer.echo("Вы успешно удалили класс")

    else:
        typer.echo("Произошла ошибка при удалении класса")
