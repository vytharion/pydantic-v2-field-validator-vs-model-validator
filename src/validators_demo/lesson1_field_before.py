"""Lesson 1: @field_validator(mode='before') for single-field coercion.

mode='before' runs BEFORE Pydantic's type machinery has a chance to coerce or
reject the input. Use it when the inbound value is in a foreign shape (CSV
string, ISO date string, comma-joined tags) and you want to reshape it into
something the declared annotation already understands.

Once mode='before' returns, Pydantic still runs its normal type validator.
That means returning the WRONG type from a 'before' validator still raises a
ValidationError — but with a clear message anchored on the declared type, not
on the messy raw input.
"""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator


class ArticleDraft(BaseModel):
    """An article draft as it comes off a textarea form submission."""

    title: str
    tags: list[str] = Field(default_factory=list)

    @field_validator("tags", mode="before")
    @classmethod
    def split_csv_into_list(cls, raw: object) -> object:
        """Accept either a real list or a comma-separated string.

        Returning the raw object unchanged lets Pydantic raise its own typed
        error if the caller passed something weird (int, dict, None).
        """
        if isinstance(raw, str):
            return [tag.strip() for tag in raw.split(",") if tag.strip()]
        return raw
