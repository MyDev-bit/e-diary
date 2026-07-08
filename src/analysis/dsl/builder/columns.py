from typing import Self


class ColumnBuilder:
    def __init__(self,sql=None):
        self.sql = sql

    def __call__(self, column_name:str,column_type:str) ->str:
        return f"{column_name} {column_type}"


Column = ColumnBuilder()


