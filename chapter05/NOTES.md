# Chapter 05 Notes

## 目標

- RunnableとRunnableSequenceを理解する
- `invoke`、`stream`、`batch`を使い分ける
- RunnableLambdaでPython関数をChainへ組み込む
- RunnableParallelで複数のChainを並列実行する
- RunnablePassthroughで入力を後段へ引き渡す
- `astream_events`でChain内部のイベントを観察する
- SQLChatMessageHistoryで会話履歴を保持する

## 実装上の判断

- 原本の65セルと実行順を維持する。
- Colab Secretsの代わりに`agent_book.load_env()`でルートの`.env`を読む。
- Tavilyを使う直前のセルでは`load_env(["TAVILY_API_KEY"])`で鍵の有無だけを確認する。
- Notebook内では`pip install`せず、`pyproject.toml`と`uv.lock`の環境を使用する。
- Chat modelは第6章と揃えて`OPENAI_CHAT_MODEL`で選べるようにする（既定は`gpt-4o-mini`）。
- 検索は原本どおりTavily APIを使用する。

## 原本との差

- 冒頭の鍵読み込みと、Tavilyの鍵確認セル。
- モデル名を`os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini")`で指定する（6箇所）。

## 実行状況

5.3までは実行して期待どおりの出力を確認した（出力はコミットしない方針のため、
観察結果のみここへ残す）。5.4以降のTavilyを使うセルは未実行。

## 次に確認すること

- `invoke`、`stream`、`batch`の出力と実行時間の違い
- RunnableParallelの並列実行結果
- Tavily Retrieverから最終回答までのデータフロー
- `astream_events`で取得できるイベントの順序
- セッションIDごとに会話履歴が分離されること
- `sqlite.db`が`.gitignore`の`*.db`で除外されていること
