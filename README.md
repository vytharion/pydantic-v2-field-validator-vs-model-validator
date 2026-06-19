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

## License

MIT.
