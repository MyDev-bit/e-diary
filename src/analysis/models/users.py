
# pyrefly: ignore [missing-import]
from src.analysis.database import client

# pyrefly: ignore [missing-import]
from src.analysis.dsl import builder as clickhouse

metadata = clickhouse.MetaData(client)


model_1 = clickhouse.CreateTable(
        database="e_diary",
        table_name="users_statis",
        columns=[
            clickhouse.Column("id","Int256"),
            clickhouse.Column("count_people_of_day","Int256"),
            clickhouse.Column("actual_date","Date"),
            clickhouse.Column("analysis_data","Text"),
        ],
        primary_key="PRIMARY KEY id",
        metadata=metadata)

