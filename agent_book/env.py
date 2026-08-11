"""Environment bootstrap shared by the chapter notebooks.

The book's notebooks read secrets from Google Colab's ``userdata``. This lab runs
locally, so every notebook starts by loading the repository-root ``.env`` instead.
Keeping that adaptation here means it is the only deviation from the original
notebooks that every chapter shares.
"""

from __future__ import annotations

import os
from collections.abc import Sequence
from pathlib import Path

from dotenv import load_dotenv

ENV_FILENAME = ".env"


def find_repo_root(start: Path | None = None) -> Path:
    """Return the directory that holds the repository's ``.env`` file.

    Walks up from ``start`` (the current directory by default) so a notebook can be
    run from either its chapter directory or the repository root.
    """

    base = (start or Path.cwd()).resolve()
    candidates = [base, *base.parents, Path(__file__).resolve().parent.parent]
    for directory in candidates:
        if (directory / ENV_FILENAME).exists():
            return directory

    raise FileNotFoundError(
        f"{ENV_FILENAME} が見つかりません。.env.example を参考にリポジトリ直下へ作成してください。"
    )


def load_env(require: Sequence[str] = ("OPENAI_API_KEY",), *, tracing: bool = True) -> Path:
    """Load ``.env``, verify the required keys, and configure LangSmith tracing.

    Returns the repository root so notebooks can resolve paths such as ``tmp/``.
    Key values are never printed—only whether each key is present.
    """

    repo_root = find_repo_root()
    load_dotenv(repo_root / ENV_FILENAME)

    missing = [key for key in require if not os.getenv(key)]
    if missing:
        raise RuntimeError(f".env に {', '.join(missing)} を設定してください。")
    if require:
        print(f"API keys configured: {', '.join(require)}")

    # langchain-core 0.3系は LANGCHAIN_*、langsmith SDKは LANGSMITH_* を優先して読むため、
    # 両方を揃えて設定する。エンドポイントは.envの指定（リージョン）をそのまま尊重する。
    langsmith_api_key = os.getenv("LANGSMITH_API_KEY") if tracing else None
    if langsmith_api_key:
        endpoint = os.getenv("LANGSMITH_ENDPOINT", "https://api.smith.langchain.com")
        project = os.getenv("LANGSMITH_PROJECT", "agent-book-lab")
        os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "true"
        os.environ["LANGSMITH_ENDPOINT"] = os.environ["LANGCHAIN_ENDPOINT"] = endpoint
        os.environ["LANGCHAIN_API_KEY"] = langsmith_api_key
        os.environ["LANGSMITH_PROJECT"] = os.environ["LANGCHAIN_PROJECT"] = project
        print(f"LangSmith tracing: enabled ({endpoint})")
    else:
        os.environ["LANGSMITH_TRACING"] = os.environ["LANGCHAIN_TRACING_V2"] = "false"
        print("LangSmith tracing: disabled")

    return repo_root
