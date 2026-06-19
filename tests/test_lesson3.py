"""Tests for Lesson 3 — @model_validator(mode='after') cross-field rule."""

import pytest
from pydantic import ValidationError

from validators_demo.lesson3_model_after import PasswordReset


def test_matching_passwords_pass() -> None:
    reset = PasswordReset(
        user_id=42,
        password="hunter2-very-long",
        password_confirm="hunter2-very-long",
    )
    assert reset.password.get_secret_value() == "hunter2-very-long"


def test_mismatched_passwords_rejected() -> None:
    with pytest.raises(ValidationError) as excinfo:
        PasswordReset(
            user_id=42,
            password="hunter2-very-long",
            password_confirm="hunter3-different",
        )
    assert "do not match" in str(excinfo.value)


def test_field_level_validation_runs_first() -> None:
    """The model validator only fires AFTER every field has been validated.
    A negative user_id is rejected at the field layer, so the password
    matcher never executes."""
    with pytest.raises(ValidationError) as excinfo:
        PasswordReset(
            user_id=0,
            password="a",
            password_confirm="b",
        )
    msg = str(excinfo.value)
    assert "user_id" in msg
    assert "do not match" not in msg
