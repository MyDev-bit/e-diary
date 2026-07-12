import uuid
from datetime import datetime, timezone
from pathlib import Path
from textwrap import dedent

from src.analysis.dsl import builder as clickhouse



class Compiler:
    def compile(self,path,res,name):
        print(res)
        time = str(datetime.now(tz=timezone.utc).isoformat())
        migration_id = uuid.uuid7()
        file_path =path / Path("migrations")/ Path("versions") / f"{name}.py"

        value_result = [value for value in res.values()]
        for result in value_result:
            raw_params = result["params"].strip("()")
            params_formatted = raw_params.replace(",", ",\n              ")

            lines = [
                "from src.analysis.dsl import builder as clickhouse",
                "",
                "",
                "class Settings:",
                f'  time:str = "{time}"',
                f'  name:str = "{name}"',
                f'  uuid:str = "{migration_id}"',
                "",
                "",
                "def up()->str:",
                "    return clickhouse.CreateMigrationTable(",
                f'        table_name="{result["table_name"]}",',
                f'        params="""({params_formatted})""",',
                f'        engine="{result["engine"]}",',
                f'        primary_key="{result["primary_key"]}",',
                "    )",
                "",
                "",
                "def down()->str:",
                f'    return clickhouse.DropTable("{result["table_name"]}")',
                " ",
                "def settings()->type[Settings]:",
                '    return Settings'
            ]


            write_context = "\n".join(lines)
            with open(file_path,"a") as fl:
                fl.write(write_context)

