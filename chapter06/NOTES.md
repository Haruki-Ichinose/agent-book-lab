# Chapter 06 Notes

## 目標

- Advanced RAGの全体像を理解する
- HyDEで仮想文書を生成し、検索クエリとして利用する
- 複数クエリによって検索観点を広げる
- Reciprocal Rank Fusion（RRF）で複数の検索結果を統合する
- Cohere Rerankで検索後の文書順位を改善する
- 質問に応じてRetrieverをルーティングする
- ベクトル検索とBM25を組み合わせたハイブリッド検索を実装する

## 実装上の判断

- 原本の38セルと実行順を維持する。
- 原本は`references/chapter06/`から参照する。
- Colab Secretsの代わりに`agent_book.load_env()`でルートの`.env`を読む。
- Notebook内では`pip install`せず、`pyproject.toml`と`uv.lock`の環境を使用する。
- Chat modelとEmbedding modelは`.env`で選択できるようにする。
- LangSmithは`LANGSMITH_API_KEY`が設定されている場合だけ有効にする。
- Rerankを実行する直前のセルで`load_env(["COHERE_API_KEY"])`を呼び、鍵の有無を確認する。
- numpyは原本と同じ1.26.4を`pyproject.toml`で固定する（原本はNotebook内で
  `pip install`してセッションを再起動する）。

## 原本との差

原本の6.2は「LangChainリポジトリの全`.mdx`文書をそのまま埋め込む」構成だが、
刊行後のリポジトリ再編により、そのままでは動作しない。以下を変更した。

- **データソースを`langchain-ai/docs`へ変更した。**
  langchain本体からドキュメントが分離され、現在のmasterに`.mdx`は1件も無い
  （実測: 3,029ファイル中0件、`docs/`ディレクトリ自体が存在しない）。
  移管先の`langchain-ai/docs`には`.mdx`が2,265件ある。
- **対象を`src/oss/langchain`と`src/oss/langgraph`に絞った。**
  `src/oss`全体は741件・7,548,062トークンあり、そのうち
  `src/oss/python/integrations`が6,318,739トークンを占める。
  最大の`google_imagen.mdx`は単独で4,765,734トークン（Base64画像の埋め込み）で、
  検索対象としてノイズになるうえ取得も遅い。
  絞り込み後は118文書・590,431トークン（Embedding概算 $0.012）。
- **cloneの方法を変更した。**
  原本は`GitLoader`に`clone_url`を渡して全履歴をcloneするが、`langchain-ai/docs`は
  画像を含み`--depth 1`でも144MB以上・5分以上かかる。
  `--depth 1 --filter=blob:none --sparse`で必要なディレクトリだけを取得し、
  `GitLoader`には`repo_path`だけを渡す（実測: 2.8秒 / 6.9MB）。
- **埋め込み前に文書を分割するようにした。**
  原本は`Chroma.from_documents(documents, ...)`で文書をそのまま埋め込むが、
  現在のドキュメントには`text-embedding-3-small`の上限8,191トークンを超えるファイルが
  ある（`src/oss`全体で54件、絞り込み後も複数）。第4章と同じ方針で
  `RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=0)`を挟んだ。
  分割後は3,026チャンク・最大381トークンで、上限超過はゼロ。
- clone先は`tmp/langchain-docs`。`tmp/`は`.gitignore`済み。

## 実行状況

未実行。文書の読み込みと分割までは実測で確認済み（118文書 → 3,026チャンク）。
APIキー設定後に全セルを実行して結果をここへ記録する。

## 次に確認すること

- 通常のRAGとHyDEで検索される文書の違い
- Multi QueryとRAG Fusionで検索結果の多様性と順位がどう変わるか
- Rerank前後の上位文書の違い
- LangChainの質問と一般的な質問が正しいRetrieverへルーティングされること
- ベクトル検索とBM25が互いの弱点を補完すること
- Chromaがインメモリのためカーネル再起動のたびに再構築される。
  反復するなら`persist_directory`の利用を検討する。
