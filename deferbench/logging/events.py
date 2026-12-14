"""Structured event records for reproducible experiment runs."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any
import json


@dataclass
class Event:
    run_id: str
    scenario_id: str
    condition: str
    event_type: str
    details: dict[str, Any]
    timestamp: str

    @classmethod
    def create(cls, run_id: str, scenario_id: str, condition: str,
               event_type: str, **details: Any) -> "Event":
        return cls(
            run_id=run_id,
            scenario_id=scenario_id,
            condition=condition,
            event_type=event_type,
            details=details,
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def events_to_json(events: list[Event]) -> str:
    return json.dumps([event.to_dict() for event in events], indent=2)
