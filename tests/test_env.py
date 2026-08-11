import os
from pathlib import Path

import pytest

from agent_book.env import find_repo_root, load_env


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A fake repository root holding an empty .env, entered as the working directory."""

    (tmp_path / ".env").write_text("", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_finds_repo_root_from_chapter_directory(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    chapter = repo / "chapter02"
    chapter.mkdir()
    monkeypatch.chdir(chapter)

    assert find_repo_root() == repo


def test_reports_every_missing_key(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("COHERE_API_KEY", "")

    with pytest.raises(RuntimeError, match="OPENAI_API_KEY, COHERE_API_KEY"):
        load_env(["OPENAI_API_KEY", "COHERE_API_KEY"])


def test_returns_repo_root(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")

    assert load_env() == repo


def test_enables_tracing_only_with_a_langsmith_key(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.delenv("LANGSMITH_API_KEY", raising=False)

    load_env()
    assert os.environ["LANGCHAIN_TRACING_V2"] == "false"
    assert os.environ["LANGSMITH_TRACING"] == "false"

    monkeypatch.setenv("LANGSMITH_API_KEY", "test-langsmith-key")
    load_env()
    assert os.environ["LANGCHAIN_TRACING_V2"] == "true"
    assert os.environ["LANGSMITH_TRACING"] == "true"
    assert os.environ["LANGCHAIN_API_KEY"] == "test-langsmith-key"


def test_respects_the_endpoint_region_from_env(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """LANGSMITH_ENDPOINTのリージョン指定を上書きしない（US鍵をAPACへ送ると403になるため）。"""

    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("LANGSMITH_API_KEY", "test-langsmith-key")
    monkeypatch.setenv("LANGSMITH_ENDPOINT", "https://apac.api.smith.langchain.com")

    load_env()

    assert os.environ["LANGSMITH_ENDPOINT"] == "https://apac.api.smith.langchain.com"
    assert os.environ["LANGCHAIN_ENDPOINT"] == "https://apac.api.smith.langchain.com"


def test_defaults_to_the_us_endpoint(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("LANGSMITH_API_KEY", "test-langsmith-key")
    monkeypatch.delenv("LANGSMITH_ENDPOINT", raising=False)

    load_env()

    assert os.environ["LANGSMITH_ENDPOINT"] == "https://api.smith.langchain.com"


def test_tracing_can_be_disabled_explicitly(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("LANGSMITH_API_KEY", "test-langsmith-key")

    load_env(tracing=False)

    assert os.environ["LANGCHAIN_TRACING_V2"] == "false"
