from pathlib import Path
from src.analysis.dsl.compiler import Compiler
from src.analysis.dsl.migrations.config import get_item_of_config


def run(migrations_path:str,name:str):
        res = get_item_of_config(migrations_path,"autogenerate")
        Compiler().compile(path=migrations_path ,res=res,name=name)



