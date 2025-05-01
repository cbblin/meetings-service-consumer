import json
from dataclasses import is_dataclass, asdict
from datetime import datetime, date
from decimal import Decimal
from functools import partial
from json import JSONEncoder
from typing import Any
from uuid import UUID


class PerchJSONEncoder(JSONEncoder):
    def default(self, o: Any) -> Any:  # pylint: disable=E0202
        if is_dataclass(o):
            return asdict(o)
        if isinstance(o, datetime):
            return o.isoformat()
        elif isinstance(o, date):
            return o.strftime('%Y-%m-%d')
        elif isinstance(o, Decimal):
            return float(o)
        elif isinstance(o, Exception):
            return str(o)
        elif isinstance(o, UUID):
            return str(o)
        elif isinstance(o, set):
            return list(o)
        else:
            return JSONEncoder.default(self, o)


perch_json_dumps = partial(json.dumps, cls=PerchJSONEncoder)
