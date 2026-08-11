# Chapter 03 Notes

## 目標

- プロンプトエンジニアリングの役割を説明できる
- プロンプトをテンプレート化できる
- 出力形式を指示できる
- Zero-shotとFew-shotを使い分けられる
- Zero-shot Chain-of-Thoughtの効果を比較できる

## 実装上の判断

- 原本の26セルと実行順を維持する。
- Colab Secretsの代わりに`agent_book.load_env()`でルートの`.env`を読む。
- Notebook内では`pip install`せず、`pyproject.toml`と`uv.lock`の環境を使用する。

## 原本との差

- 冒頭の鍵読み込みだけが異なる。それ以外のセルは原本と同じコードを使う。

## 実行状況

未実行。APIキー設定後に全セルを実行して結果をここへ記録する。

## 次に確認すること

- systemメッセージによる文字数制約が、別の質問でも守られるか確認する。
- Few-shotの例を増減し、出力形式の安定性を比較する。
- Zero-shotでは間違えやすい問題を使い、Chain-of-Thoughtの効果を比較する。

## 参考: LM Studio検証時の記録（2026-08-04以前）

クラウドAPIへ移行する前に、ローカルのLM Studioで実行したときの記録です。
現在のNotebookとは対応しません。

- 指示なしの回答は約2,100文字まで広がったが、systemメッセージで「100文字程度」と
  指定すると約100文字に収まった。
- 出力形式をJSONとして例示すると、指定した`材料`と`手順`の構造で回答した。
  ただしMarkdownコードフェンス付きだった。
- Zero-shotの感情分類では`ポジティブ`、通常のFew-shot分類では`true`を返した。
- Completions APIの分類結果は`true`だけではなく`A: true`になった。
- `system`メッセージの`name`に`example_user`と`example_assistant`を指定する
  Few-shot形式では、Gemmaは`true`ではなく説明文を返した。
- 単純な計算では、直接回答とZero-shot Chain-of-Thoughtのどちらも正解は`8`だった。
  Zero-shotでも正解したため、正答率の改善までは比較できなかった。
- Completions APIの分類例は、反復を防ぐため出力を1行・10トークン以内に制限していた。
