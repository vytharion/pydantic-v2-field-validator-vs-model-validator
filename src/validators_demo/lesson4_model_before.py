"""Lesson 4: @model_validator(mode='before') for raw-payload reshape.

mode='before' on the MODEL receives the raw input dict (or whatever the caller
passed) BEFORE any field validation runs. Use it to:

- Accept legacy payload shapes from older API consumers and rewrite them into
  the modern schema. The model's fields then validate the rewritten dict.
- Strip noise keys an upstream proxy adds.
- Compute a default from sibling values that the user didn't send.

The handler receives `cls` and `data`; `data` is typically a dict but can be
anything depending on the caller. Return the reshaped dict — Pydantic will
feed it through the normal field-level pipeline next.

Compared to v1's `@root_validator(pre=True)`, mode='before' is a classmethod
and the signature is `data: Any` instead of `values: dict`. The behaviour is
otherwise the same.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, model_validator


class Profile(BaseModel):
    """A user profile that accepts BOTH the new schema and the legacy one.

    New shape:    {"first_name": "Ada", "last_name": "Lovelace", "age": 28}
    Legacy shape: {"full_name": "Ada Lovelace", "age": 28}
    """

    first_name: str
    last_name: str
    age: int

    @model_validator(mode="before")
    @classmethod
    def split_legacy_full_name(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        if "full_name" in data and "first_name" not in data:
            full = str(data.pop("full_name")).strip()
            parts = full.split(" ", 1)
            data["first_name"] = parts[0]
            data["last_name"] = parts[1] if len(parts) == 2 else ""
        return data
