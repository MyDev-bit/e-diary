from pathlib import Path


def get_item_of_config(migrations_path,obj_name,**kwargs):
    with open(migrations_path,"r") as f:
        context = f.read()
        item = {}
        exec(context,item)
        if kwargs is not None:
            res = item.get(obj_name)(**kwargs)
        else:
            res = item.get(obj_name)()

        return res