# pyrefly: ignore [missing-import]
from src.analysis.dsl.compiler import Compiler

# pyrefly: ignore [missing-import]
from src.analysis.dsl.migrations.config import get_item_of_config


def run(migrations_path:str,name:str) -> None:
        res = get_item_of_config(migrations_path,"autogenerate")
        Compiler().compile(path=migrations_path ,res=res,name=name)



