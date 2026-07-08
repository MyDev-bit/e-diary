import uuid
from datetime import datetime, timezone
from textwrap import dedent

from src.analysis.dsl import builder as clickhouse



class Compiler:
    def compile(self,path,res,name):
        print(res)
        time = str(datetime.now(tz=timezone.utc).isoformat())
        migration_id = uuid.uuid7()
        file_path =path / "versions" / f"{name}.py"

        value_result = [value for value in res.values()]
        for result in value_result:
            raw_params = result["params"].strip("()")
            params_formatted = raw_params.replace(",", ",\n              ")

            lines = [
                "from src.analysis.dsl import builder as clickhouse",
                "",
                f'time = "{time}"',
                f'name = "{name}"',
                f'uuid = "{migration_id}"',
                "",
                "",
                "def up():",
                "    clickhouse.CreateMigrationTable(",
                f'        table_name="{result["table_name"]}",',
                f'        params="""({params_formatted})""",',
                f'        engine="{result["engine"]}",',
                f'        primary_key="{result["primary_key"]}",',
                "    )",
                "",
                "",
                "def down():",
                f'    clickhouse.DropTable("{result["table_name"]}")',
            ]

            # Объединяем строки в готовый текст для записи
            write_context = "\n".join(lines)
            with open(file_path,"a") as fl:
                fl.write(write_context)

