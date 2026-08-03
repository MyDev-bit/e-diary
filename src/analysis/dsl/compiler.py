from datetime import UTC, datetime
from pathlib import Path

import uuid_utils as uuid


class Compiler:
    def compile(self,path,res,name) -> None:
        print(res)
        time = str(datetime.now(tz=UTC).isoformat())
        migration_id = uuid.uuid7()
        file_path =path /  Path("versions") / f"{name}.py"

        value_result = list(res.values())
        for result in value_result:
            if isinstance(result,dict):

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
                    "    return Settings",
                ]


                write_context = "\n".join(lines)
                with open(file_path,"a") as fl:
                    fl.write(write_context)

