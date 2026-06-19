# pydantic-v2-field-validator-vs-model-validator

Companion repository for the article at https://python.nicedx.com/pydantic-v2-field-validator-vs-model-validator/.

A practical, commit-by-commit tour of `@field_validator` vs `@model_validator` in Pydantic v2, with `mode='before'` vs `mode='after'` shown side by side. Each lesson lives in its own module so you can read the diff at every commit and see exactly which decorator changes the behaviour. The final lesson swaps a v1-style validator-as-derived-property for `@computed_field` — the v2 replacement that most v1 migrations miss.

## What this project demonstrates

1. Lesson 1 — Single-field coercion with `@field_validator(mode='before')` reshapes a comma-separated string into a real `list[str]` BEFORE Pydantic's type machinery runs.
2. Lesson 2 — Single-field invariants with `@field_validator(mode='after')` normalize an already-parsed email and reject domains outside an allowlist.
3. Lesson 3 — Cross-field invariants with `@model_validator(mode='after')` confirm `password == password_confirm` once every field has been built into a real instance.
4. Lesson 4 — Raw-payload reshape with `@model_validator(mode='before')` accepts a legacy `{"full_name": "..."}` API shape and rewrites it into the modern `{first_name, last_name}` schema before any field validation fires.
5. Lesson 5 — `@computed_field` replaces the v1 idiom of "use a validator as a derived property" with a typed, serialized-by-default computed attribute.

## Tech stack

- Python 3.11+
- Pydantic 2.x (`pydantic >= 2.5`)
- pytest 7+
- uv (Python project + dependency manager)

## Prerequisites

- Python 3.11 or newer. Check with `python3 --version`.
- `uv` installed: `curl -LsSf https://astral.sh/uv/install.sh | sh` (see https://docs.astral.sh/uv/getting-started/installation/).
- Git 2.30+ for clean rebase semantics when you check out individual lesson commits.

## Quick start

```bash
git clone https://github.com/vytharion/pydantic-v2-field-validator-vs-model-validator.git
cd pydantic-v2-field-validator-vs-model-validator
uv sync
uv run pytest -q
```

You should see all tests pass at every commit on `main`. If a lesson has 4 tests, you will see `4 passed in 0.0Xs`.

## Commit walkthrough

Step through the lessons chronologically. Each commit leaves the tree in a runnable state — `uv run pytest -q` works at every commit.

| Step | Commit | Description |
|---|---|---|
| 0 | [`7584d82`](https://github.com/vytharion/pydantic-v2-field-validator-vs-model-validator/commit/7584d82) | Project scaffold — `pyproject.toml`, package skeleton, smoke test. |
| 1 | [`d578b23`](https://github.com/vytharion/pydantic-v2-field-validator-vs-model-validator/commit/d578b23) | `@field_validator(mode='before')` — coerce CSV string into `list[str]`. |
| 2 | [`996d821`](https://github.com/vytharion/pydantic-v2-field-validator-vs-model-validator/commit/996d821) | `@field_validator(mode='after')` — normalize email + enforce domain allowlist. |
| 3 | [`6b18a31`](https://github.com/vytharion/pydantic-v2-field-validator-vs-model-validator/commit/6b18a31) | `@model_validator(mode='after')` — cross-field rule (`password == password_confirm`). |
| 4 | [`2320d26`](https://github.com/vytharion/pydantic-v2-field-validator-vs-model-validator/commit/2320d26) | `@model_validator(mode='before')` — reshape legacy `full_name` into `first_name`/`last_name`. |
| 5 | [`ab719c4`](https://github.com/vytharion/pydantic-v2-field-validator-vs-model-validator/commit/ab719c4) | `@computed_field` — v2 replacement for v1 "validator-as-derived-property". |

To replay a specific step:

```bash
git checkout d578b23
uv run pytest -q
```

## Repo layout

```
src/
  validators_demo/
    __init__.py                  — package marker, no runtime code
    lesson1_field_before.py      — @field_validator(mode='before') coercion
    lesson2_field_after.py       — @field_validator(mode='after') invariant
    lesson3_model_after.py       — @model_validator(mode='after') cross-field
    lesson4_model_before.py      — @model_validator(mode='before') reshape
    lesson5_computed_field.py    — @computed_field derived property
tests/                           — one test file per lesson, 21 tests total
```

## License

MIT.
