from pathlib import Path
from src.analysis.dsl.compiler import Compiler

def run(migrations_path:str,name:str):
    path = migrations_path/ "config.py"
    with open(path,"r") as f:
        context = f.read()
        item = {}
        exec(context,item)
        print(item.get("autogenerate"))
        Compiler().compile(path=migrations_path ,res=item.get("autogenerate")(),name=name)



if __name__ == '__main__':
    path = Path(__file__).parent.parent.parent.parent.parent
    run(path/"src/analysis/migrations","add_users")