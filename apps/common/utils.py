from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class AIResult:
    payload: Any
    provider: str
    model: str
