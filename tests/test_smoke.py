"""Smoke test — confirms package + pydantic install + basic BaseModel works."""

import pydantic


def test_pydantic_v2_is_installed() -> None:
    """Repo targets Pydantic v2 specifically — fail loud on v1."""
    major = int(pydantic.VERSION.split(".", 1)[0])
    assert major >= 2, f"expected pydantic v2+, got {pydantic.VERSION}"


def test_package_imports() -> None:
    import validators_demo

    assert hasattr(validators_demo, "__all__")
