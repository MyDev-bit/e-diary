import os
from pathlib import Path

from src.analysis.dsl.migrations.config import get_item_of_config


class ReadMigrations:
    def read(self,file_name:str,m_path):
        path= Path(__file__).parent.parent.parent.parent
        migrations_dir = path / m_path
        versions_dir= migrations_dir/ Path("versions")
        with open(versions_dir / file_name,"r") as f:
            items ={}
            exec(f.read(),items)


        InsertMigrations(migrations_dir).insert(items.get("up")())


class InsertMigrations:
    def __init__(self,m_path):
        print(m_path)
        path = m_path / "config.py"
        self.client = get_item_of_config(path,"get_client")

    def insert(self,sql):
        self.client.command(sql)





if __name__ == '__main__':

    ReadMigrations().read("add_users.py","src/analysis/migrations")