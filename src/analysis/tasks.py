import asyncio
import json

import aiofiles
import pathlib
from adapters.init import bot_adapter
from src.api.dependens import get_unit_of_work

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
                    async for uow in get_unit_of_work():
                        await uow.analysis.add_data(count_people_of_day=max_people_in_day)
                        await uow.commit()

                    await bot_adapter.send_some_document(
                        path, caption="Данные о пользователях за день",
                    )
                    async with aiofiles.open("analysis.jsonl", "w") as fl:
                        pass

        await asyncio.sleep(3600 * 24)
