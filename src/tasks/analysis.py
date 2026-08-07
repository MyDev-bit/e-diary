import asyncio
import json
import pathlib
from datetime import datetime

import aiofiles

# pyrefly: ignore [missing-import]
from src.models.clickhouse.models import model_1

# pyrefly: ignore [missing-import]
from adapters.init import bot_adapter

# pyrefly: ignore [missing-import]
from src.analysis.dsl.clauses.insert import insert

path = pathlib.Path(__file__).parent.parent.parent.parent / "storage" / "analysis.jsonl"
async def update_analysis_data() -> None:
    while True:
        all_people_in_day = []
        async with aiofiles.open(path) as fl:
            async for line in fl:
                if line.strip():
                    user_id = json.loads(line)
                    all_people_in_day.append(user_id)
                    max_people_in_day = len(all_people_in_day)
                    insert(model_1,count_people_of_day=f"{max_people_in_day}", analysis_data="Аналитка данных за день",
                           actual_date=datetime.date(datetime.now()).strftime("%Y-%m-%d"))

                    await bot_adapter.send_some_document(
                        path, caption="Данные о пользователях за день",
                    )
                    async with aiofiles.open(path, "w") as fl:
                        pass

        await asyncio.sleep(3600 * 24)
