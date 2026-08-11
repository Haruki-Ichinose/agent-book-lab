# agent-book-lab

『LangChainとLangGraphによるRAG・AIエージェント［実践］入門』を教材に、
LangChain・LangGraph・RAG・AIエージェントをクラウドAPIで学ぶための個人用リポジトリです。

書籍の配布コードは含めません。原本は`references/`へGit管理外で保管しています。

## 方針

各章のNotebookは原本のコードと実行順に忠実な移植です。
原本のままでは動かない箇所だけを変更し、理由を各章の`NOTES.md`へ記録します。

```text
chapterXX/
├── notebook.ipynb  # 原本に忠実な移植
└── NOTES.md        # 学んだこと、原本との差、実行状況
```

現在、第2〜7章は全セルがエラーなしで実行できます。

## Setup

```bash
uv sync
```

```bash
cp .env.example .env
```

`.env`へAPIキーを設定します（`.env`はGit管理対象外）。
`TAVILY_API_KEY`は第5章以降、`COHERE_API_KEY`は第6章のRerankで必要です。
LangSmithは第2〜6章では任意で、`LANGSMITH_API_KEY`が空ならトレースを無効にして実行します。
ただし**第7章はLangSmithが必須**です（Datasetの作成と評価がAPIを使うため）。
`LANGSMITH_ENDPOINT`はワークスペースのリージョンに合わせます。鍵と不一致だと403になります。

Notebookの冒頭では`.env`の読み込みを共通化しています。

```python
from agent_book import load_env

repo_root = load_env()
```

## 実行結果はコミットしない

出力にはAPIキー、トレースURL、ローカルパスが混入し得るため、
`nbstripout`のGitフィルタでコミット時に除去します。作業ツリーの出力は残ります。
学習の記録は各章の`NOTES.md`に残します。

クローン直後に一度だけ設定してください。

```bash
uv run nbstripout --install --attributes .gitattributes
```

## Checks

```bash
uv run ruff check .
```

```bash
uv run pytest
```

## Dependency policy

ルートの`pyproject.toml`と`uv.lock`で依存関係を共有します。
Notebook内では`pip install`を実行しません。

例外は第7章です。`ragas==0.1.14`がpydantic v1前提で書かれており、
他章のlangchain-core 0.3系では実行時に壊れるため、原本の版指定に従って別環境を持ちます。
理由の詳細は[chapter07/NOTES.md](chapter07/NOTES.md)にあります。

```bash
uv sync --project chapter07
```

**第7章はその環境からJupyterを起動してください。** ルートの環境で開くと、
分離した意味がなくなりRagasが失敗します。

```bash
uv run --project chapter07 jupyter lab
```
