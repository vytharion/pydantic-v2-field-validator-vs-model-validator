"""Lesson 5: @computed_field — the v2 replacement for "validator-as-property".

In Pydantic v1, a common trick was to declare an Optional field, then attach a
`@validator(..., always=True, pre=False)` that derived its value from sibling
fields. It worked, but it was confusing — the field looked like an input even
though callers were never supposed to set it, and JSON Schema generation got
weird because the field claimed to be optional.

In v2, the correct tool is `@computed_field`. It marks a `@property` as part
of the model. The result:

- The attribute is NOT an input — callers cannot set it.
- It IS serialized by default (`model_dump()` includes it).
- It appears in JSON Schema as a read-only property.
- Type checkers see a real typed property, no Optional hack.

Pair `@computed_field` with `@property` (or `@cached_property`) and Pydantic
handles the rest.
"""

from __future__ import annotations

from pydantic import BaseModel, Field, computed_field


class LineItem(BaseModel):
    """An invoice line. Subtotal is derived — callers do not pass it."""

    sku: str
    quantity: int = Field(gt=0)
    unit_price_cents: int = Field(ge=0)

    @computed_field  # type: ignore[prop-decorator]
    @property
    def subtotal_cents(self) -> int:
        return self.quantity * self.unit_price_cents

    @computed_field  # type: ignore[prop-decorator]
    @property
    def subtotal_display(self) -> str:
        dollars = self.subtotal_cents // 100
        cents = self.subtotal_cents % 100
        return f"${dollars}.{cents:02d}"
