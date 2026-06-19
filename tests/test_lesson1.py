"""Tests for Lesson 1 — @field_validator(mode='before') coercion."""

import pytest
from pydantic import ValidationError

from validators_demo.lesson1_field_before import ArticleDraft


def test_csv_string_becomes_list() -> None:
    draft = ArticleDraft(title="Hello", tags="python, pydantic, validators")
    assert draft.tags == ["python", "pydantic", "validators"]


def test_real_list_passes_through_unchanged() -> None:
    draft = ArticleDraft(title="Hello", tags=["a", "b"])
    assert draft.tags == ["a", "b"]


def test_empty_csv_yields_empty_list() -> None:
    draft = ArticleDraft(title="Hello", tags=",,,")
    assert draft.tags == []


def test_garbage_type_still_raises_typed_error() -> None:
    """A 'before' validator does NOT swallow type errors. Pydantic's
    normal list[str] validator runs AFTER and rejects integers."""
    with pytest.raises(ValidationError) as excinfo:
        ArticleDraft(title="Hello", tags=42)
    assert "tags" in str(excinfo.value)
