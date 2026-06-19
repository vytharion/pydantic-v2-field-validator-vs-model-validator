"""Tests for Lesson 5 — @computed_field as v1 derived-property replacement."""

import pytest
from pydantic import ValidationError

from validators_demo.lesson5_computed_field import LineItem


def test_subtotal_is_derived() -> None:
    item = LineItem(sku="WIDGET-1", quantity=3, unit_price_cents=199)
    assert item.subtotal_cents == 597
    assert item.subtotal_display == "$5.97"


def test_computed_field_appears_in_model_dump() -> None:
    item = LineItem(sku="WIDGET-1", quantity=2, unit_price_cents=500)
    dumped = item.model_dump()
    assert dumped["subtotal_cents"] == 1000
    assert dumped["subtotal_display"] == "$10.00"


def test_caller_cannot_set_computed_field() -> None:
    """Computed fields are read-only — passing them as a kwarg is a
    no-op, never an override. The derived value still wins."""
    item = LineItem(
        sku="WIDGET-1",
        quantity=4,
        unit_price_cents=100,
        subtotal_cents=99999,  # type: ignore[call-arg]
    )
    assert item.subtotal_cents == 400


def test_quantity_constraint_still_fires() -> None:
    with pytest.raises(ValidationError) as excinfo:
        LineItem(sku="WIDGET-1", quantity=0, unit_price_cents=100)
    assert "quantity" in str(excinfo.value)
