from sqlalchemy.testing.fixtures import sql

from analysis.dsl.builder.tables import CreateTableContextBuilder


class InsertClause:
    def __call__(self,table:CreateTableContextBuilder,**kwargs):
        sql = f"INSERT INTO {table.table_name} "
        sql_values =  "(" + ",".join([k for k in kwargs.keys()]) + ")"
        result_sql = sql+sql_values
        holders_values = "VALUES" +"(" +",".join(["%s" for _ in kwargs.keys()]) + ");"
        result_sql = result_sql+holders_values
        values = tuple(kwargs.values())
        print(result_sql,values)
        table.metadata.client.command(result_sql,parameters=values)



insert = InsertClause()

__all__ = ["insert"]