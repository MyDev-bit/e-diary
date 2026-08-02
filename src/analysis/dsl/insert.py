from pathlib import Path

# pyrefly: ignore [missing-import]
from src.analysis.dsl.migrations.config import get_item_of_config


class ReadMigrations:
    def read(self,file_name:str,m_path) -> None:
        path= Path(__file__).parent.parent.parent.parent
        migrations_dir = path / m_path
        versions_dir= migrations_dir/ Path("versions")
        with open(versions_dir / file_name) as f:
            items ={}
            exec(f.read(),items)


        # pyrefly: ignore [not-callable]
        InsertMigrations(migrations_dir).insert(items.get("up")())


class InsertMigrations:
    def __init__(self,m_path) -> None:
        path = m_path / "config.py"
        self.client = get_item_of_config(path,"get_client")

    def insert(self,sql) -> None:
        self.client.command(sql)





if __name__ == "__main__":

    ReadMigrations().read("add_users.py","src/analysis/migrations")
