"""Lesson 2: @field_validator(mode='after') for single-field invariants.

mode='after' (the default in v2) runs AFTER Pydantic has confirmed the value
matches the declared type. Use it when the value is already typed correctly
but you want to:

- Normalize (lowercase, strip, sort, dedupe)
- Reject values that pass the type check but violate a business rule
- Convert the validated value into a richer domain object

Because the value is already typed, you can declare the parameter with its
real annotation (here, `str`) and skip the isinstance guards a 'before'
validator needs.
"""

from __future__ import annotations

from pydantic import BaseModel, field_validator

ALLOWED_DOMAINS = frozenset({"nicedx.com", "example.com"})


class Signup(BaseModel):
    """A user signup that constrains email to a known domain."""

    email: str

    @field_validator("email", mode="after")
    @classmethod
    def normalize_and_allowlist(cls, value: str) -> str:
        normalized = value.strip().lower()
        domain = normalized.rsplit("@", 1)[-1] if "@" in normalized else ""
        if domain not in ALLOWED_DOMAINS:
            raise ValueError(
                f"email domain {domain!r} is not in the allowlist"
            )
        return normalized
