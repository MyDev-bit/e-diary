from src.analysis.dsl import builder as clickhouse


class Settings:
  time:str = "2026-07-08T17:53:04.525791+00:00"
  name:str = "add_users"
  uuid:str = "019f42dc-a60d-7057-b02c-7df27b1bbcdd"


def up()->str:
    return clickhouse.CreateMigrationTable(
        table_name="e_diary.users_statis",
        params="""(id Int256,
              count_people_of_day Int256,
              actual_date Date,
              analysis_data Text)""",
        engine="ENGINE = MergeTree()",
        primary_key="PRIMARY KEY id",
    )


def down()->str:
    return clickhouse.DropTable("e_diary.users_statis")
 
def settings()->type[Settings]:
    return Settings