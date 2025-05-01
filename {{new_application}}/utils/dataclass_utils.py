from dataclasses import fields
from typing import Any, Optional

import pydash


def filter_dict(klass: Any, value: Optional[dict]) -> Optional[dict]:
    """Filters a dictionary to only those keys found in the given dataclass.

    Raises TypeError if the indicated class is not a dataclass."""
    if value is None:
        return None

    field_names = [f.name for f in fields(klass)]
    return pydash.pick(value, *field_names)



