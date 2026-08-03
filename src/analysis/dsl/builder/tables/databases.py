class AddDataBase:
    def __call__(self, db_name:str):
        return f"CREATE DATABASE {db_name};"

add_database = AddDataBase()

__all__ = ["add_database"]
