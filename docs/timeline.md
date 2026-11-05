# 時系列記録：Matt Pocock

Matt Pocock の AI エンジニアリングに関する投稿・発言・出来事を、日付順（古いものから新しいものへ）に記録する台帳。本調査と月次追跡・前方キャッチアップでここへ追記していく。

## 記録形式

各項目は次の形で書く。

```markdown
### YYYY-MM-DD: <出来事／発言の短い見出し>

- 要約: <何が起きたか・何を言ったかを日本語で簡潔に>
- 原文引用: "<本人の言葉の短い引用（原語のまま）>"（引用できない場合は「引用なし」とし、理由を書く）
- 情報源: <data/sources.json の id>（複数可）
- 出所の確かさ: 高／中／低（根拠を一言添える）
- 内容の裏付け: あり（裏付けの情報源 id）／なし／対象外（発言の存在自体が主題の場合など）
- 主張の状態: 新規／再確認された／改訂された／触れられていない（対象の主張が既出の場合に使う）
- メモ: <文脈、未確認点、関連する未解決の問い（docs/open-questions.md の id）など>
```

規則:

- 日付はユーザーの現地時間（Asia/Tokyo）の日付。時刻まで書く場合は ISO 8601 形式でタイムゾーンのオフセットを必ず付ける（日付・時刻規則の正は muse-workspace README「ファイル名と配置」であり、ここには複写しない）。
- 情報源は `data/sources.json` に登録済みのものだけを使う。新しい情報源が要るときは先に登録する。
- 格付け3の情報源だけを根拠に項目を作らない。手がかりとして使った場合は、一次情報で確認できるまで「内容の裏付け: なし」とし、その旨をメモに残す。
- 記録単位は5要素（内容、日時、出所＝情報源 id、参照先リンク、裏付け状態）を必須とする。参照先リンクは情報源エントリの URL と、項目が依拠する個別資料の URL で示す。
- 動画については README の動画の格付けに従う。第三者アップロードで音声確認をした場合は、編集・完全性・イベント特定の留保をメモに必ず書く。
- 数字や固有名詞は情報源の表記のまま写し、食い違いがあれば両方を記録して未解決の問いに送る（勝手に丸めない）。

## 記録

以下は土台構築（2026-11-04）の棚卸しでプラットフォームのメタデータから確定した公開の事実のみであり、内容の精読は深掘り調査の段階で行う。

### 2017-05-02: GitHub アカウント mattpocock を作成した

- 要約: GitHub のプラットフォームメタデータによれば、本人のアカウント mattpocock は 2017-05-02 に作成された。
- 原文引用: 引用なし（プラットフォームメタデータの記録であり、本人の発言ではない）
- 情報源: github-mattpocock
- 出所の確かさ: 高（GitHub API のメタデータ）
- 内容の裏付け: 対象外（アカウントの存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://github.com/mattpocock

### 2024-11-18: 記事「Your App Is Only As Good As Its Evals」を公開した

- 要約: 確率的な LLM システムでは小さな変更でも出力全体が変わりうるため、eval が AI エンジニアにとっての単体テストになると論じた長文解説。決定的 eval、人間評価、LLM-as-a-judge の3種と、利用者のフィードバックから eval を増やすデータフライホイールを説明した。後の Evalite や AI エンジニア論につながる初期の評価論である。
- 原文引用: 引用なし（要旨のみを記録する。原文は参照先で確認できる）
- 情報源: aihero-what-are-evals
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の表明自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/what-are-evals

### 2025-01-02: AI SDK の採用方針を記事で明言した

- 要約: プロバイダごとに異なる API へ直接組むとラッパーコードが膨らみベンダーロックインに陥るという問題を論じ、統一 API を持つ Vercel AI SDK を「AI 機能を作る際に最初に手にする道具の1つ」であり AI Hero の基盤部品にする計画だと、著者自身の採用方針を明言した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-vercel-ai-sdk
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方針表明自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/vercel-ai-sdk

### 2025-11-28: Evalite v1 プレビューを公開した

- 要約: Evalite v1（ベータ）は、毎回自作していた scorer を10種の本番向け組み込み（決定的 scorer、RAG 向け LLM-as-judge、toolCallAccuracy 等）で置き換えるリリースだと紹介した。Vercel AI SDK モデルを wrap してトレースとキャッシュを自動化し、watch を高速化したとする。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-evalite-v1-preview
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: なし（リリース内容は本人の告知であり、独立した裏付けはない）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/evalite-v1-preview

### 2026-01-02: Ralph ループの試行を始め、設計の要旨を X で相次いで述べた

- 要約: 2026-01-01 の夜から Ralph Wiggum ループ（bash ループで Claude を繰り返し起動し、タスクを反復させる手法）の試行を始め、自身の返信を引用する形で、アーキテクチャが要る作業は HITL、定型作業は AFK Ralph を新しい既定にしたいという HITL と AFK の使い分けを述べた。1月2日には設計の要旨を相次いで投稿した。自身の1月1日の投稿を引用し、Geoffrey Huntley の当初の構想への自分の改変として、成功に足る文脈の与え方、AFK Ralph と HOTL Ralph の区別、PRD 形式が重要な理由、多段階計画は終わったという点を挙げた。ループの入力は3つ（コードベースの git status、前回までの progress.txt、ユーザーストーリーのリストで表した TODO リスト）で、各ループで Claude を新たに起動する。TODO が完了したら特殊トークンを出力させるか、最大反復回数（10回程度）で制約する。機能ごとに新しいコンテキストウィンドウを使い、機能は小さく保ち、各エージェントが claude-progress.txt へ追記する。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-modifications-2026-01-02、x-ralph-loop-inputs-2026-01-02、x-ralph-completion-token-2026-01-02、x-ralph-fresh-context-2026-01-02
- 出所の確かさ: 高（本人の投稿を個別ページで全文確認、2026-11-05。X 遡行の再開実行）
- 内容の裏付け: なし（手法の設計と有効性は現時点では本人の発言のみであり、Huntley の当初の構想との差分も原典未確認）
- 主張の状態: 新規
- メモ: 試行開始の表明は 2026-01-01 23:03 の引用投稿（ID 2006727879464198168。台帳に記録。投稿自身の本文は @BrianVia への言及と t.co リンクのみで、リンク先は未確認）。同日の関連発言として、タスクはフラットな配列であり jq で未通過タスクを探せるという返信（ID 2006983684050792833。Anthropic の記事『Effective harnesses for long-running agents』のカード付きだが、完全な展開 URL は未確認）も台帳に記録した。参照先: https://x.com/mattpocockuk/status/2006807098076881312 、 https://x.com/mattpocockuk/status/2006984348025892948 、 https://x.com/mattpocockuk/status/2006984581615145347 、 https://x.com/mattpocockuk/status/2006983274795774355

### 2026-01-08: Ralph の入門記事を公開した

- 要約: 同じプロンプトをループで回し、エージェントが PRD から次のタスクを自ら選んで1件だけ実装・コミットし progress を更新する手法 Ralph の初回構築を手順化した。まず human-in-the-loop で慣れてから、反復上限と完了の合言葉を持つ AFK ループへ進む進め方を示した。同日に11の実践 tips の記事も公開した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-getting-started-with-ralph、aihero-tips-for-ai-coding-with-ralph-wiggum
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の提示自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/getting-started-with-ralph

### 2026-01-15: Ralph の HITL／AFK 実践を報告した

- 要約: 前日（1月14日）は HITL Ralph の一日で、見張りながらプロンプトを改善した。当日はほぼ AFK で、長く放置して戻ると良いコードができていた。プロンプトとセットアップはきれいに整い、ほぼ公開できる状態だと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の投稿で確認できる）
- 情報源: x-ralph-hitl-afk-practice-2026-01-15
- 出所の確かさ: 高（本人の投稿を個別ページで全文確認、2026-11-05）
- 内容の裏付け: なし（実践の成果（良いコードができていた）は本人の自己評価であり、成果物の独立した確認は未実施）
- 主張の状態: 再確認された（HITL と AFK の使い分けは 2026-01-01〜02 の発言で示されており、ここでは実践報告として継続が確認された）
- メモ: 「ほぼ公開できる状態」の後に公開された成果物（mattpocock/skills は 2026-02-03 作成）との対応は、2026 年 2 月分の遡行で確認する。同じ 1月15日の HITL スレッド内の返信数件は、表示日と本文は確認済みだが ID 未取得のため、未確認として状態ファイルに残す。参照先: https://x.com/mattpocockuk/status/2011803399591690438

### 2026-01-18: AGENTS.md の完全ガイドを公開した

- 要約: AGENTS.md は可能な限り小さいことが理想だと説いた。ルートに残すのはプロジェクトの一文説明、パッケージマネージャ、非標準なビルド／型チェックコマンド程度とし、残りは別ファイルや入れ子の AGENTS.md、skills への progressive disclosure で逃がすべきだとした。失敗のたびに規則を足す循環と自動生成による肥大化（instruction budget と鮮度の問題）を批判した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-a-complete-guide-to-agents-md
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の表明自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/a-complete-guide-to-agents-md

### 2026-02-03: mattpocock/skills を公開した

- 要約: エージェントスキル集のリポジトリを GitHub に作成した（2026-11-04 時点でスター 312,103）。説明文は『Skills for Real Engineers. Straight from my .agents directory.』。
- 原文引用: "Skills for Real Engineers"（リポジトリの説明文）
- 情報源: github-mattpocock-skills
- 出所の確かさ: 高（GitHub API のメタデータ）
- 内容の裏付け: 対象外（リポジトリ自体のメタデータと記述）
- 主張の状態: 新規
- メモ: スキルの件数の数え方（リポジトリの SKILL.md 39件と AI Hero 表示の27件の差）は oq-006。参照先: https://github.com/mattpocock/skills

### 2026-02-10: TDD スキルの紹介記事を公開した

- 要約: LLM は水平スライスでテストを一括生成しがちで不誠実なテストになると指摘し、TDD スキルで「1テスト→1実装」の縦切り（vertical slice）を強制すると紹介した。良いテストは公開インターフェース越しに観測可能な振る舞いを仕様のように記述し、リファクタに耐えるものだとする。同日に、危険な git コマンドをフックで遮断する git-guardrails スキルの記事も公開した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skill-test-driven-development-claude-code
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の提示自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skill-test-driven-development-claude-code

### 2026-03-16: 「毎日使う5つのスキル」で主フローを提示した

- 要約: 記憶を持たないエージェント群に良い仕事をさせる鍵は厳密なプロセスの符号化だと主張し、自身のワークフローの骨格を提示した。grill-me で合意形成し、to-spec で仕様化し、to-tickets で tracer bullet 的な縦切りチケットに分解し、TDD スキルで red-green-refactor を強制し、improve-codebase-architecture で深いモジュール化を進める流れである。同日に AI 開発の7フェーズ（Idea から QA まで）の記事も公開した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-5-agent-skills-i-use-every-day、aihero-my-7-phases-of-ai-development
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の提示自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/5-agent-skills-i-use-every-day

### 2026-03-17: mattpocock/sandcastle を公開した

- 要約: サンドボックス化したコーディングエージェントを TypeScript で編成するライブラリのリポジトリを作成した（2026-11-04 時点でスター 8,829）。
- 原文引用: 引用なし（ここでは公開の事実のみを記録し、内容の精読は未実施）
- 情報源: github-mattpocock-sandcastle
- 出所の確かさ: 高（GitHub API のメタデータ）
- 内容の裏付け: 対象外（リポジトリ自体のメタデータ）
- 主張の状態: 新規
- メモ: 参照先: https://github.com/mattpocock/sandcastle

### 2026-03-23: /grill-me スキルの拡散を記事で報告した

- 要約: 計画のあらゆる側面を relentlessly インタビューし設計木の分岐を1つずつ解消する数行のスキル /grill-me が広く拡散したことを報告した。コードで答えられる問いはコードベース探索で代替し、各問いに推奨回答を添えることで「yes」で進められるよう高速化したとする。初期の要件発見＝ラバーダッキングとして有効で、コーディング以外にも転用できるとした。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-my-grill-me-skill-has-gone-viral
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: なし（拡散の規模は本人の報告であり、独立した裏付けはない）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/my-grill-me-skill-has-gone-viral

### 2026-04-30: スキル変更履歴でユビキタス言語と grill-with-docs の導入を告知した

- 要約: 版番号なしの変更履歴で、ドメインのユビキタス言語を整備し、それをその場で書き出す grill-with-docs の方式を導入したことを告知した。当時リポジトリは46.6k スターとページ内に記されている。変更履歴を動画形式で定期発信する旨の宣言も含む。この記録はルート版と /skills/ 配下版の2つの URL で同一内容が公開されている。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-ubiquitous-language
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題。スター数は本人の記述）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills-changelog-ubiquitous-language-grill-with-docs

### 2026-05-05: grill-with-docs の解説記事を公開した

- 要約: /grill-with-docs は計画について relentlessly インタビューしつつ、確定した用語を即座に GLOSSARY.md へ、3条件を満たす不可逆で驚きのあるトレードオフ決定のみを ADR へ書き出す stateful なスキルだと説明した。単一セッションで収まる変更向けであり、大規模なら wayfinder を使い分ける。同日に triage スキルの解説記事も公開した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-grill-with-docs、aihero-burn-through-your-backlog-with-my-triage-skill
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の提示自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/grill-with-docs

### 2026-06-18: スキル v1 を告知した（63%トークン削減）

- 要約: スキル集の v1 を告知する変更履歴。63%のトークン削減、ask-matt と writing-great-skills の追加を掲げた。当時のダウンロード数420万超・GitHub スター13.5万超はページ内の本人の記述である。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: なし（削減率やダウンロード数は本人の記述であり、独立した裏付けはない）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills/skills-changelog-v1-announcement

### 2026-07-08: スキル v1.1 を告知した（wayfinder 新設と改名）

- 要約: v1.1 の変更履歴。wayfinder の新設、to-prd から to-spec・to-tickets への改名、grilling の改善を告知した。改名・統合を含むため、インストーラ任せにせず再インストールと旧スキルの残存確認が必要と案内した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1-1
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills/skills-changelog-v1-1-wayfinder-to-spec-to-tickets-grilling-improvements

### 2026-08-05: スキル v1.2 を告知した（プラグイン配布の開始）

- 要約: v1.2 の変更履歴。スキル群を Claude Code プラグインとして配布開始し、全スキルに Codex 用メタデータを付けた。wait-what の新設、writing-great-skills から writing-for-agents への改名、wizard と to-questionnaire の卒業、6件の削除、grilling のラウンド制への移行を告知した。ドキュメントサイト aihero.dev/skills の開設もこの版である。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1-2
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills/skills-changelog-v12-wait-what-writing-for-agents-claude-code-plugin-and-more

### 2026-09-24: AI Coding Dictionary の現行版（71項目）を確認した

- 要約: 本人の AI コーディング用語集 AI Coding Dictionary は71項目からなり、各項目に 2026-09-24 の更新日が表示される現行版を精読で確認した。grilling、handoff、spec、smart zone、software factory 等、彼の方法論の中核語を本人の定義で収録する一方、ubiquitous language、feedback loop、ralph の項目は存在しない。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-ai-coding-dictionary
- 出所の確かさ: 高（本人の公式サイトの用語集を索引と個別ページで直接確認、2026-11-05）
- 内容の裏付け: 対象外（用語集の存在と構成自体が主題）
- 主張の状態: 新規
- メモ: 日付は項目ページの更新日表示によるもので、初回の公開日ではない。参照先: https://www.aihero.dev/ai-coding-dictionary

### 2026-10-05: スキル v1.3 を告知した（3スキルの卒業と1件の削除）

- 要約: v1.3 の変更履歴。implement-spec、pr、retro の3スキルが in-progress から engineering へ卒業し、CONTEXT.md から GLOSSARY.md（CONTEXT-MAP.md から GLOSSARY-MAP.md）へのファイル改名、resolving-merge-conflicts の削除（後継なし。プラグイン・README・ask-matt から除外し、docs ページはアーカイブとして残置）を告知した。本文は完全な変更一覧は v1.3.1 リリースへの案内である。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1-3
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md

### 2026-10-29: X の固定投稿で新コホート「Software Factories for Real Engineers」の開始を告知した

- 要約: これまでで最も野心的なコースの撮影を終え、11月9日開始・2週間の新コホート「Software Factories for Real Engineers」を開くと告知した。主題は会社のソフトウェアファクトリー構築であり、エージェントを速くすること自体は簡単だが歯止めなく回すと低品質な成果物の量産になるため、まずブレーキ（自動レビュー、コードベース設計、DDD とユビキタス言語、ミューテーションテスト、フィードバックループ等の基礎）で品質を担保して初めて、信頼できて速くなるという主張。販売は開始済みで、過去最大規模になるとの見込みは本人の自己申告を含む。
- 原文引用: 引用なし（固定投稿の全文は転記せず、要旨のみを記録する。原文は参照先の投稿で確認できる）
- 情報源: x-mattpocockuk-pinned-software-factories、x-mattpocockuk
- 出所の確かさ: 高（本人の固定投稿をログイン済みブラウザで直接確認、2026-11-04）
- 内容の裏付け: なし（告知の存在自体は直接確認したが、コースの規模見込み等は本人の自己申告であり、独立した裏付けはない）
- 主張の状態: 新規
- メモ: 投稿時刻は個別ページの表示で 2026-10-29 05:18（タイムゾーンの明記なし。項目の日付はこの表示日による）。カードリンク「Software Factories for Real Engineers」の完全な展開 URL は https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m と確定した（2026-11-05、oq-008 は解決済み）。AI Hero 側のコース資料との対応付けは oq-002 の照合と該当月の遡行で扱う。参照先: https://x.com/mattpocockuk/status/2115538750147023323
