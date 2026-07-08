from src.analysis.dsl import builder as clickhouse


metadata = clickhouse.MetaData()

model_1 = clickhouse.CreateTable(
        database="e_diary",
        table_name="users_statis",
        columns=[
            clickhouse.Column("id","Int256"),
            clickhouse.Column("count_people_of_day","Int256"),
            clickhouse.Column("actual_date","Date"),
            clickhouse.Column("analysis_data","Text"),
        ],
        primary_key="PRIMARY_KEY(id,Int256)",
        metadata=metadata)


