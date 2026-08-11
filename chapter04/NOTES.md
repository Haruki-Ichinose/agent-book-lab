# Chapter 04 Notes

## 目標

- LangChainのLLMとChat modelを使い分ける
- PromptTemplateとChatPromptTemplateを理解する
- Output parserでモデル出力をPythonオブジェクトへ変換する
- LCELでPrompt・Model・Parserを連鎖する
- Document loader、text splitter、Embedding、Vector storeを使う
- LCELで小さなRAG Chainを組み立てる

## 学んだこと

- `OpenAI`のLLMインターフェースは文字列を返し、`ChatOpenAI`はmessage履歴を扱う。
- `PromptTemplate`は文字列、`ChatPromptTemplate`はrole付きmessageを生成する。
- `MessagesPlaceholder`を使うと、会話履歴をPromptへ差し込める。

## 実装上の判断

- 原本の73セルと実行順を維持する。
- Colab Secretsの代わりに`agent_book.load_env()`でルートの`.env`を読む。
- LangSmithのトレースは`load_env()`が`LANGSMITH_API_KEY`の有無で切り替える。
  原本のLangSmith設定セルは、その状態を確認するだけのセルに置き換えた。
- Notebook内では`pip install`せず、`pyproject.toml`と`uv.lock`の環境を使用する。
- Vision用の画像は原本と同じリモートURLを参照する。

## 原本との差

- **Document loaderの対象を変更した。** 原本はLangChainリポジトリの`.mdx`文書を
  読み込むが、ドキュメントは`langchain-ai/docs`へ移管され、現在のlangchain本体に
  `.mdx`は1件も存在しない（実測: master 3,029ファイル中0件）。
  移管先にもS3 Document loaderの解説は無いため、原本の質問
  「AWSのS3からデータを読み込むためのDocument loaderはありますか？」を成立させるよう、
  `s3_directory.py`と`s3_file.py`の実装2ファイルを対象にした。
- **cloneの方法を変更した。** 原本は`GitLoader`に`clone_url`を渡して全履歴を
  cloneするが重いため、`--depth 1 --filter=blob:none --sparse`で必要なディレクトリ
  だけを取得し、`GitLoader`には`repo_path`だけを渡す（実測: 2.1秒 / 3.1MB）。
- clone先は`tmp/langchain`。`tmp/`は`.gitignore`済み。

## 実行状況

未実行。APIキー設定後に全セルを実行して結果をここへ記録する。
Document loaderは2文書を読み込むところまで動作を確認済み。

## 次に確認すること

- LLMとChat modelで同じ入力を与え、応答品質とメタデータを比較する。
- chunk sizeとRetrieverの`k`を変え、検索結果を比較する。
- RAGの回答が文脈外の情報を加えていないか確認する。
- `with_structured_output`と`PydanticOutputParser`の出力を比較する。

## 参考: LM Studio検証時の記録（2026-08-04以前）

クラウドAPIへ移行する前に、ローカルのLM Studioで実行したときの記録です。
現在のNotebookとは対応しません。

- `OpenAI`のLLMインターフェースでは「こんにちは」が反復された。Chat modelでは自然な応答になった。
- `PydanticOutputParser`とJSON Schemaのどちらでも、モデル出力を`Recipe`へ変換できた。
- 原本の`json_object`をLM Studioが受け付けず、JSON Schemaを使った。
- `with_structured_output`の既定Function callingは、LangChain 0.2.0がオブジェクト形式の
  `tool_choice`を送るためLM Studioで失敗した。`method="json_schema"`で同じ目的を実現した。
- EmbeddingにはLM Studioの`LM_STUDIO_EMBEDDING_MODEL`（EmbeddingGemma、768次元）を使った。
- 2文書は2チャンクになり、Retrieverは`S3DirectoryLoader`と`S3FileLoader`を取得した。
