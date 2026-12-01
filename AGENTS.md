# AGENTS.md

このファイルは AI エージェント（Codex / Claude Code / Antigravity）がこの repository を扱うときの指針である。
`CLAUDE.md` は置かない。**指針の追記・変更は本ファイルに対して行う。**

## 位置づけ

『LangChain と LangGraph による RAG・AI エージェント［実践］入門』を教材に、
LangChain / LangGraph / RAG / AI エージェントを**クラウド API で**学ぶ個人用リポジトリ。

**書籍の配布コードは含めない。** 原本は `references/` に Git 管理外で保管している。

## ⚠️ 著作物の扱い

- `references/` は `.gitignore` で除外済み。**ここを追跡対象にしない**
- 原本のコードをそのまま新しいファイルとしてコミットしない
- 各章の Notebook は「原本のコードと実行順に忠実な移植」であり、
  **原本のままでは動かない箇所だけを変更**し、理由を `NOTES.md` に記録する

## 構成

```
chapterXX/
├── notebook.ipynb   原本に忠実な移植
└── NOTES.md         学んだこと、原本との差、実行状況
agent_book/          共通ユーティリティ（load_env 等）
```

第 2〜7 章は全セルがエラーなしで実行できる状態。

## Setup

```bash
uv sync
cp .env.example .env
```

`.env` に API キーを設定する（**`.env` は Git 管理対象外**）。

| 変数 | 必要な範囲 |
|---|---|
| `TAVILY_API_KEY` | 第 5 章以降 |
| `COHERE_API_KEY` | 第 6 章の Rerank |
| `LANGSMITH_API_KEY` | 第 2〜6 章は任意（空ならトレース無効）／**第 7 章は必須** |
| `LANGSMITH_ENDPOINT` | ワークスペースのリージョンに合わせる。**鍵と不一致だと 403** |

Notebook 冒頭では `.env` の読み込みを共通化している。

```python
from agent_book import load_env

repo_root = load_env()
```

## 実行結果をコミットしない

Notebook の出力セルは差分ノイズや機密混入の原因になるため、`nbstripout` の Git フィルタでコミット時に除去する（クローン直後に一度だけ設定）。学んだことは `NOTES.md` にテキストで残す。

```bash
uv run nbstripout --install --attributes .gitattributes
```

`.chroma/` `chroma/` `*.db` `tmp/` も除外済み（ベクトルストアの実体は追跡しない）。

## Checks

```bash
uv run ruff check .
uv run pytest
```

## 第 7 章について

Ragas 用に**独立した環境**を持つ。他章と依存が衝突するため、
第 7 章の依存を root の環境に混ぜず、専用プロジェクトで同期・起動する。

```bash
uv sync --project chapter07
uv run --project chapter07 jupyter lab
```
