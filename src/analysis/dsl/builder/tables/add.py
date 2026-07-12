import inspect
from src.analysis.dsl.builder.columns import ColumnBuilder
from src.analysis.dsl.insert import InsertMigrations


class MetaData:
    def __init__(self,client):
        self.client = client


    def __call__(self, key,value):
        setattr(self,key,value)

    def items(self):
        return self.__dict__

class CreateTableBuilder:
    def __call__(self,
                 database,
                 table_name,
                 columns:list[ColumnBuilder],
                 primary_key:str,
                 metadata:MetaData,
                 merge="MergeTree()",
                 ) -> str:

        sql = f"CREATE TABLE {database}.{table_name}"
        params = "(" + ",\n".join(columns) + ")"
        engine = f"\nENGINE = {merge}\n"

        metadata(table_name,{"table_name":f"{database}.{table_name}",
                                    "params":params.replace("\n",""),
                                    "engine":engine.replace("\n",""),
                             "primary_key":primary_key,
                             "merge":merge,})

        return str(sql+params+engine+primary_key)

class CreateTableMigrationBuilder:
    def __call__(self,
                 table_name:str,
                 params:str,
                 engine:str,
                 primary_key:str):
        return "CREATE TABLE " + str(table_name)  + params  + "\n" + engine + "\n" +primary_key


CreateTable = CreateTableBuilder()
CreateMigrationTable = CreateTableMigrationBuilder()