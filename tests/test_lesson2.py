"""Tests for Lesson 2 — @field_validator(mode='after') invariants."""

import pytest
from pydantic import ValidationError

from validators_demo.lesson2_field_after import Signup


def test_email_is_lowercased_and_stripped() -> None:
    signup = Signup(email="  Alice@NiceDX.com ")
    assert signup.email == "alice@nicedx.com"


def test_allowlisted_domain_passes() -> None:
    signup = Signup(email="bob@example.com")
    assert signup.email == "bob@example.com"


def test_disallowed_domain_rejected() -> None:
    with pytest.raises(ValidationError) as excinfo:
        Signup(email="carol@gmail.com")
    assert "allowlist" in str(excinfo.value)


def test_non_string_caught_by_type_check_first() -> None:
    """Pydantic rejects the bad type BEFORE our 'after' validator runs —
    we never see a non-str value, so we don't need to defend against it."""
    with pytest.raises(ValidationError) as excinfo:
        Signup(email=42)
    msg = str(excinfo.value)
    assert "email" in msg
    assert "allowlist" not in msg
