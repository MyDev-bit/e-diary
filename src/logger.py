import json
import logging
import traceback
from datetime import UTC, datetime
from pathlib import Path


path = Path(__file__).parent.parent / "storage/app.log"
print(path)

logging.basicConfig(
    filename=path,
    level=logging.DEBUG,
    encoding="utf-8",
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)


class JsonFormatter(logging.Formatter):
    def format(self, record):
        log = {
            "timestamp": datetime.now(tz=UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "status_log": getattr(record, "status_log", None),
        }
        if record.exc_info:
            log["exception"] = "".join(traceback.format_exception(*record.exc_info))
        return json.dumps(log)


handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger = logging.getLogger(__file__)
