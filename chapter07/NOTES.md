# Chapter 07 Notes

## 目標

- Ragasで合成テストデータを生成する
- LangSmithのDatasetへテストデータを保存する
- Ragasのメトリクスを使うカスタムEvaluatorを実装する
- LangSmithでオフライン評価を実行する
- `collect_runs`とフィードバックでオンライン評価を実装する

## 実装上の判断

- 原本の35セルと実行順を維持する。
- Colab Secretsの代わりにルートの`.env`を読む。
- Notebook内では`pip install`せず、`chapter07/pyproject.toml`と`uv.lock`で管理する。
- LangSmithのDataset名は原本どおり`agent-book`を使う。

## 原本との差

### この章だけルートと別環境にした

**これが第7章で最も重要な判断。** 原本は第7章にだけ`langchain-core==0.2.30`、
`langchain-openai==0.1.21`、`langchain-community==0.2.12`という他章より古い版を指定している。
当初これは「Colab環境の都合による指定であり、他章と同じ0.3系でも動く」と考えたが、実際は違った。

`ragas==0.1.14`はpydantic v1前提で書かれている。他章が使うlangchain-core 0.3系では
`Document`がpydantic v2モデルになるため、ragasがv1の`Field()`で宣言した
`embedding`・`keyphrases`が**実フィールドに変換されず`FieldInfo`オブジェクトのまま**になる。

```
n.embedding is None → False   # 本来 True
n.keyphrases       → FieldInfo(...)   # 本来 []
```

その結果`DocumentStore.add_nodes`が埋め込みジョブを1件も投入せず、
`results`が空のまま`ExceptionInRunner`で失敗する。importは通るため気づきにくい。

そのため`chapter07/pyproject.toml`で独立環境を持ち、原本の版指定に従う。

```bash
uv sync --project chapter07
```

これに伴い、この章だけ`agent_book.load_env()`を使えないため、
`.env`の読み込みはNotebook内に直接書いている。

### そのほかの差

- **データソースを変更した。** 原本のLangChainリポジトリの`.mdx`文書は取得できない
  （第4章・第6章と同じ理由）。第6章と同じコーパス（`langchain-ai/docs`の
  LangChain / LangGraph概念ドキュメント、118文書）を評価対象にした。
- **埋め込み前に文書を分割する。** 第6章と同じ理由で、上限8,191トークンを超える
  文書があるため`RecursiveCharacterTextSplitter`を挟んだ（3,026チャンク）。
- **モデル名を`.env`から選べるようにした。** 第5章・第6章と揃え、Chat modelと
  Embedding modelは`OPENAI_CHAT_MODEL`と`OPENAI_EMBEDDING_MODEL`で切り替える
  （既定は原本と同じ`gpt-4o-mini`と`text-embedding-3-small`）。
  合成テストデータ生成のLLMは、原本の警告に関わるため`gpt-4o`のまま固定した。
- **LangSmithのプロジェクト名の既定値が異なる。** 原本は`agent-book`固定、
  このラボは他章と同じく`LANGSMITH_PROJECT`（既定`agent-book-lab`）に従う。
  Dataset名は原本どおり`agent-book`のまま。

### この章はLangSmithが必須

他章ではLangSmithは任意だが、第7章はDatasetの作成・保存・オフライン評価・
フィードバック送信がすべてLangSmith APIを使うため、`LANGSMITH_API_KEY`が必要。
鍵とエンドポイントのリージョンは一致させること（不一致だと403になる）。

## 実行状況

全17セル（末尾の空セルを除く）をエラーなしで実行済み。所要時間は約4分20秒。

- 読み込み: 118文書
- Ragasのノード: 881件（進捗バーが示す1,762はノード数ではなく、
  ノードごとに埋め込みとキーフレーズ抽出の2ジョブが投入された合計）
- 合成テストデータ: 4件（`simple` 0.5 / `reasoning` 0.25 / `multi_context` 0.25）
- LangSmith Dataset `agent-book`: example 4件
- Chromaのチャンク: 3,026件
- オフライン評価: `context_precision`と`answer_relevancy`で完走

これらはコーパス由来の数値で、`langchain-ai/docs`の`main`を固定していないため、
clone時期によって変動する。

原本が警告する`gpt-4o`での`RateLimitError`は発生しなかった。
コーパスが118文書と原本の対象より小さいことが効いていると考えられる。

## 次に確認すること

- 合成テストデータの`evolution_type`ごとに質問の性質がどう違うか
- `context_precision`が低い例で、Retrieverが何を取ってきているか
- `answer_relevancy`と実際の回答品質の体感が一致するか
- Datasetを作り直すと評価結果がどう変わるか（生成のばらつき）
- ragas 0.2系へ移行する場合、`TestsetGenerator`のAPIと
  ナレッジグラフ生成の挙動がどう変わるか
