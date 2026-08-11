# Chapter 02 Notes

## 目標

- 通常のチャット
- 会話履歴
- ストリーミング
- JSON出力
- 画像入力
- Function calling

## 学んだこと

- 原本の学習順は、トークン、通常の応答、会話履歴、ストリーミング、JSON、
  Vision、Completions API、Function calling。
- `tiktoken.encoding_for_model("gpt-4o")` では `ChatGPT` は2トークンに分かれ、
  原本の日本語サンプルは37トークンになる。

## 実装上の判断

- 原本の36セルと実行順を維持する。
- Colab Secretsの代わりに`agent_book.load_env()`でルートの`.env`を読む。
- Notebook内では`pip install`せず、`pyproject.toml`と`uv.lock`の環境を使用する。

## 原本との差

- 冒頭の鍵読み込みだけが異なる。それ以外のセルは原本と同じコードを使う。
- Vision用の画像は原本と同じリモートURLを参照する。

## 実行状況

未実行。APIキー設定後に全セルを実行して結果をここへ記録する。

## 次に確認すること

- 2.3のトークンと文字数の違いを、自分で例文を変えて確認する。
- Completions APIで同じ文が反復される理由をChat Completions APIとの違いから考える。
- Function callingで`unit`が省略されると`null`になる実装を改善する。

## 参考: LM Studio検証時の記録（2026-08-04以前）

クラウドAPIへ移行する前に、ローカルのLM Studioで実行したときの記録です。
現在のNotebookとは対応しません。

- `tiktoken`の結果はOpenAIモデル向けであり、Gemmaの実際のトークン数とは一致しなかった。
- `response_format={"type": "json_object"}`をLM Studioが受け付けず、JSON Schemaを使った。
- リモート画像URLの直接指定をLM Studioが受け付けず、Base64エンコード画像を使った。
