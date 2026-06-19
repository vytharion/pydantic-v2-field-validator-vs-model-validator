"""Tests for Lesson 4 — @model_validator(mode='before') payload reshape."""

import pytest
from pydantic import ValidationError

from validators_demo.lesson4_model_before import Profile


def test_modern_shape_passes_unchanged() -> None:
    profile = Profile(first_name="Ada", last_name="Lovelace", age=28)
    assert profile.first_name == "Ada"
    assert profile.last_name == "Lovelace"


def test_legacy_full_name_gets_split() -> None:
    profile = Profile.model_validate({"full_name": "Grace Hopper", "age": 76})
    assert profile.first_name == "Grace"
    assert profile.last_name == "Hopper"


def test_legacy_single_word_name_gets_empty_last_name() -> None:
    profile = Profile.model_validate({"full_name": "Cleopatra", "age": 39})
    assert profile.first_name == "Cleopatra"
    assert profile.last_name == ""


def test_missing_required_field_still_raises_after_reshape() -> None:
    """The reshape removes 'full_name' but does not invent an age. Field
    validation still rejects the missing required field."""
    with pytest.raises(ValidationError) as excinfo:
        Profile.model_validate({"full_name": "Linus Torvalds"})
    assert "age" in str(excinfo.value)
