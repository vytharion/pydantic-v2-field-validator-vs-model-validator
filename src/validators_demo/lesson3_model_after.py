"""Lesson 3: @model_validator(mode='after') for cross-field invariants.

When the rule spans more than one field — "password matches confirm",
"end_date is after start_date", "discount cannot exceed price" — a
field-level validator cannot see the other fields cleanly. Use a model
validator instead.

mode='after' runs once every field has been validated and the model
instance exists. The validator receives `self` (a fully-built instance)
and returns either `self` (good) or raises `ValueError`. NEVER return a
NEW instance from mode='after' — Pydantic expects you to mutate-and-return
or raise.

Compared to v1's `@root_validator(pre=False)`, mode='after' gives you a real
typed instance instead of a dict. Autocompletion works. Refactors are safe.
"""

from __future__ import annotations

from pydantic import BaseModel, Field, SecretStr, model_validator
from typing_extensions import Self


class PasswordReset(BaseModel):
    """A password reset where the user must type the new password twice."""

    user_id: int = Field(gt=0)
    password: SecretStr
    password_confirm: SecretStr

    @model_validator(mode="after")
    def passwords_must_match(self) -> Self:
        if self.password.get_secret_value() != self.password_confirm.get_secret_value():
            raise ValueError("password and password_confirm do not match")
        return self
