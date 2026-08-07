from dataclasses import dataclass


class MetaData:
    def __init__(self,client) -> None:
        self.client = client


    def __call__(self, key,value):
        setattr(self,key,value)

    def run(self,stmt) -> None:
        self.client.command(stmt)
    def items(self):
        return self.__dict__
@dataclass
class CreateTableContextBuilder:
    sql:str
    table_name:str
    metadata:MetaData

class CreateTableBuilder:
    def __call__(self,
                 database,
                 table_name,
                 columns:list[str],
                 primary_key:str,
                 metadata:MetaData,
                 merge="MergeTree()",
                 ) -> CreateTableContextBuilder:

        sql = f"CREATE TABLE {database}.{table_name}"
        params = "(" + ",\n".join(columns) + ")"
        engine = f"\nENGINE = {merge}\n"

        metadata(table_name,{"table_name":f"{database}.{table_name}",
                                    "params":params.replace("\n",""),
                                    "engine":engine.replace("\n",""),
                             "primary_key":primary_key,
                             "merge":merge})

        return CreateTableContextBuilder(sql=str(sql+params+engine+primary_key),
                                         metadata=metadata,table_name=f"{database}.{table_name}")

class CreateTableMigrationBuilder:
    def __call__(self,
                 table_name:str,
                 params:str,
                 engine:str,
                 primary_key:str):
        return "CREATE TABLE " + str(table_name)  + params  + "\n" + engine + "\n" +primary_key


CreateTable = CreateTableBuilder()
CreateMigrationTable = CreateTableMigrationBuilder()
