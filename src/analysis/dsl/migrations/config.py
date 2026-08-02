from pathlib import Path


def get_item_of_config(migrations_path,obj_name,**kwargs):
    with open(Path(migrations_path)/"config.py") as f:
        context = f.read()
        item = {}
        exec(context,item)
        # pyrefly: ignore [not-callable]
        print(obj_name)
        res = item.get(obj_name)(**kwargs) if kwargs is not None else item.get(obj_name)()

        return res
