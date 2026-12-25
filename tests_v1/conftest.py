from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT


@pytest.fixture(scope="session")
def cadrage_dir(root: Path) -> Path:
    return root / "docs" / "cadrage"


@pytest.fixture
def isoler_rag(monkeypatch):
    from api import main

    monkeypatch.setattr(main, "RagPipeline", lambda: None)
