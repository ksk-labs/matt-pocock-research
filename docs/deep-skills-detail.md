# 深掘り第1チャンク：mattpocock/skills と AI Hero スキルカタログの精読記録

親記録は docs/deep-aihero-skills.md（概要・件数・照合結果）。実施日は 2026-11-05。

## 第3部 mattpocock/skills の精読記録

## 1. ツリーの実測

### 1.1 SKILL.md の総数とカテゴリ別内訳

ツリー総エントリ数 282 件（ファイル＋ディレクトリ）のうち、`SKILL.md` は **実測 39 件**。棚卸し時の数（39 件）と一致した。内訳は次のとおり。

| カテゴリ（`skills/` 配下） | 件数 | スキル名 |
|---|---|---|
| engineering | 20 | ask-matt、code-review、codebase-design、diagnosing-bugs、domain-modeling、grill-with-docs、implement、implement-spec、improve-codebase-architecture、pr、prototype、research、retro、setup-matt-pocock-skills、tdd、to-spec、to-tickets、triage、wayfinder、wizard |
| productivity | 7 | grill-me、grilling、handoff、teach、to-questionnaire、wait-what、writing-for-agents |
| in-progress | 8 | chief-of-staff、claude-handoff、loop-me、setup-ts-deep-modules、software-factory、writing-beats、writing-fragments、writing-shape |
| misc | 4 | git-guardrails-claude-code、migrate-to-shoehorn、scaffold-exercises、setup-pre-commit |
| deprecated | 0 | `skills/deprecated/README.md` のみ。「現在は空。引退したスキルは削除され、置き換え先は削除時の changeset に記す」と明記 |
| **合計** | **39** | |

### 1.2 docs/ 等の実質ファイルの一覧

- `docs/` 配下（Markdown 29 件）
  - `docs/engineering/` 21 件: ask-matt、code-review、codebase-design、diagnosing-bugs、domain-modeling、grill-with-docs、implement、implement-spec、improve-codebase-architecture、pr、prototype、research、**resolving-merge-conflicts**、retro、setup-matt-pocock-skills、tdd、to-spec、to-tickets、triage、wayfinder、wizard（各 `.md`）。このうち `resolving-merge-conflicts.md` は対応する `SKILL.md` が存在しない、docs 側だけのページである（engineering の SKILL.md 20 件に対し docs は 21 件）。
  - `docs/productivity/` 7 件: grill-me、grilling、handoff、teach、to-questionnaire、wait-what、writing-for-agents（各 `.md`）。productivity の SKILL.md 7 件と 1 対 1 対応。
  - `docs/agents/triage-labels.md` 1 件。
  - in-progress と misc には docs ページがない（in-progress の README に「they get no docs pages」と明記）。
- ルートの実質ファイル: `README.md`、`CHANGELOG.md`（changesets による版履歴。取得時点で 1.3.x 系の記録まで確認）、`CONTRIBUTING.md`、`GLOSSARY.md`（リポジトリ自身の用語集）、`AGENTS.md`、`CLAUDE.md`、`SCOPE.md`（後述）、`LICENSE`、`package.json`。
- カテゴリ別 README: `skills/engineering/README.md`、`skills/productivity/README.md`、`skills/in-progress/README.md`、`skills/misc/README.md`、`skills/deprecated/README.md`。内容はルート README の Reference 節とほぼ同じ棚卸しだが、in-progress の README は 7 件しか挙げておらず、**chief-of-staff が載っていない**（SKILL.md 実測 8 件との差異として記録する）。
- 運用・方針系ファイル: `.agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies.md`、`.agents/adr/0002-ship-as-a-claude-code-plugin.md`、`.agents/install-block.md`、`.agents/invocation.md`、`.agents/writing-docs.md`、`.out-of-scope/` 配下 9 件（却下済み概念の記録。`SCOPE.md` から参照される）、`.changeset/`（未リリース変更 3 件＋ README）、`.claude-plugin/plugin.json` と `.claude-plugin/marketplace.json`、`.github/workflows/`（release、triage-label、needs-info）、`scripts/list-skills.sh`、`scripts/link-skills.sh`、`scripts/sync-plugin-version.mjs`。
- スキル付属ファイル（SKILL.md 以外の同梱物）の例: `codebase-design/DEEPENING.md`・`DESIGN-IT-TWICE.md`、`domain-modeling/ADR-FORMAT.md`・`GLOSSARY-FORMAT.md`、`tdd/tests.md`・`mocking.md`、`triage/AGENT-BRIEF.md`・`OUT-OF-SCOPE.md`、`setup-matt-pocock-skills/` の issue-tracker 別テンプレート（github／gitlab／local）と `domain.md`・`triage-labels.md`、`prototype/LOGIC.md`・`UI.md`、`ask-matt/PHASE-BOUNDARIES.md`、`improve-codebase-architecture/HTML-REPORT.md`、`wizard/template.sh`、`diagnosing-bugs/scripts/hitl-loop.template.sh`、`teach/` の各種 FORMAT ファイル、`writing-for-agents/SKILL-MECHANICS.md`、`software-factory/` の EXAMPLE-TASKS／GIT-HOSTS／RUNNERS／TICKET-TRACKERS／OBSERVABILITY-PLATFORMS、`setup-ts-deep-modules/dependency-cruiser.config.cjs`、`git-guardrails-claude-code/scripts/block-dangerous-git.sh`、各スキルの `agents/openai.yaml`（Codex 用の呼び出しポリシー）。

### 1.3 SCOPE.md の要点

- このリポジトリは「毎日使うスキルのキュレーションされた集合」であり、Issue はスキルの変更追跡用、質問・議論は GitHub Discussions 行き。
- 提案が残る条件は2つとも満たすこと: (1) 実際のセッションで起きた観測済みの失敗があること（仮説的な改善案は不可）、(2) 哲学に合うこと（`.out-of-scope/` の却下済み概念に当たらず、設定オプション・ハーネス固有分岐・個人の流儀への調整ではないこと）。
- バケット別: `misc/` は凍結・無保守で Issue は全て閉じる。新規スキルの提案・コントリビューションは閉じる（既存スキルの組み合わせで実現できる振る舞いに新スキルは作らない）。

## 2. README の要点とカテゴリ構成

### 2.1 リポジトリの位置づけ

- タイトルは「Skills For Real Engineers」。「vibe coding ではなく、実務のエンジニアリングのために毎日使うエージェントスキル集」と位置づける。
- GSD、BMAD、Spec-Kit のような工程全体を所有する方式への批判が明記されている: それらは制御を奪い、工程自体のバグを直しにくくする。これに対し本リポジトリのスキルは「小さく、適応しやすく、組み合わせ可能（small, easy to adapt, composable）」「どのモデルでも動く」「数十年のエンジニアリング経験に基づく」ことを掲げる。
- 変更を追う手段として AI Hero のニュースレター（購読者約 60,000 人と記載）へのリンクがある。
- 「Why These Skills Exist」節では、コーディングエージェント（Claude Code、Codex 等）の4つの失敗様式への処方箋としてスキルを説明する。
  1. **エージェントが意図と違うものを作る**（要求のずれ）→ grilling（徹底した聞き取り）で事前に整合する。`/grill-me`（コード以外）、`/grill-with-docs`（コード用）。
  2. **エージェントが冗長すぎる**（ドメイン用語の不一致）→ 共有言語（`GLOSSARY.md`）を作る。`/grill-with-docs` に組み込み。効果として命名の一貫性、コードベースの探索容易化、思考トークンの削減も挙げる。
  3. **コードが動かない**（フィードバックループの欠如）→ 静的型・ブラウザ・自動テストのフィードバックループ。テストは `/tdd`（red-green-refactor）、デバッグは `/diagnosing-bugs`（段階ゲート付きの規律あるループ）。
  4. **泥団子（ball of mud）になる**（設計への無関心）→ 深いモジュール（deep modules）への設計配慮を全層に組み込む。`/to-spec` は触るモジュールを事前に問い、`/improve-codebase-architecture` は深掘り候補を調査提示する（数日おきの実行を推奨。これは救済ではなく調査だと明記）。

### 2.2 インストール方法

- 前提として2方式の対比がある: プラグイン方式は自動更新される。skills.sh 方式は編集可能なファイルをプロジェクトへコピーし、更新は手作業。**両方を同じエージェントに入れると全スキルが二重になるので、エージェントごとに一方だけ選ぶ**よう注意書きがある。
- エージェント別の取得方法:
  - Claude Code: `claude plugin install mattpocock-skills@claude-plugins-official`（デフォルトで自動更新）
  - Codex: `codex plugin marketplace add mattpocock/skills` の後 `codex plugin add mattpocock-skills@mattpocock`（起動時に自動更新）
  - GitHub Copilot（CLI／VS Code）: `copilot plugin marketplace add mattpocock/skills` と `copilot plugin install mattpocock-skills@mattpocock`、加えて `~/.copilot/settings.json` への autoUpdate 設定。VS Code では Chat: Install Plugin From Source にリポジトリ URL を入れる（毎日更新）
  - Gemini CLI: `gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering` と `--path skills/productivity` の2コマンド（手動更新。再実行で更新）
  - その他のエージェント／編集可能ファイルが欲しい場合: `npx skills@latest add mattpocock/skills -a <agent>`（cursor、opencode、devin、windsurf、amp、pi 等。`-a` 省略で選択）。インストーラでスキルを選ぶ際は `setup-matt-pocock-skills` を必ず含めること。更新は `npx skills@latest update`、新スキルの取り込みは `add` の再実行。
- 取得後の初期設定: 対象リポジトリで一度だけ `/setup-matt-pocock-skills` を実行する。聞かれるのは (a) 使う Issue トラッカー（GitHub、GitLab、ローカルファイル、その他）、(b) トリアージ時に付けるラベル、(c) 作成するドキュメントの保存先。

### 2.3 カテゴリ構成と呼び出し方式の軸

- Reference 節の分類軸は1つだけ: **誰が呼び出せるか**。
  - **User-invoked**（ユーザーが打ったときだけ到達可能。仕事はオーケストレーション）: SKILL.md の frontmatter に `disable-model-invocation: true` を持つもの。
  - **Model-invoked**（ユーザーも、タスクが合えばエージェントが自動でも呼べる。再利用可能な規律を保持する）。
  - 制約: user-invoked スキルは model-invoked スキルを呼べるが、別の user-invoked スキルは呼べない。
- ルート README の Reference 節に載るのは engineering と productivity のみで、構成は次のとおり（件数は README の掲載数＝実測と一致）。

| カテゴリ | User-invoked | Model-invoked | 計 |
|---|---|---|---|
| Engineering（日常のコード作業用） | 11: ask-matt、grill-with-docs、triage、improve-codebase-architecture、setup-matt-pocock-skills、to-spec、to-tickets、implement、implement-spec、wayfinder、retro | 9: prototype、diagnosing-bugs、research、tdd、domain-modeling、codebase-design、code-review、pr、wizard | 20 |
| Productivity（コード固有でない一般ワークフロー） | 5: grill-me、handoff、teach、to-questionnaire、wait-what | 2: grilling、writing-for-agents | 7 |
| **README 掲載合計** | **16** | **11** | **27** |

### 2.4 oq-006（AI Hero 側の「27 skills」表示）への手がかり

**強い手がかりが2件ある。27 という数は、実測でも README でも再現できる。**

1. **ルート README の Reference 節の掲載数がちょうど 27 件**（engineering 20＋productivity 7）。in-progress（8 件）と misc（4 件）は Reference 節に載らない。
2. **`.claude-plugin/plugin.json` の `skills` 配列がちょうど 27 件**で、中身は engineering 20 件＋productivity 7 件と完全に一致する。つまりプラグインとして配布される集合＝27 件である。
3. 裏づけ: in-progress の README に「they're excluded from the plugin and the top-level README until they graduate to a stable bucket（安定バケットへ卒業するまでプラグインとトップレベル README から除外される）」と明記。misc の README にも「not promoted in the plugin」と明記。
4. したがって「27 skills」表示の数え方は、**リポジトリ内の SKILL.md 総数（39）ではなく、安定版として配布・掲載される engineering＋productivity の 27 件**と解釈するのが原文に最も合う。残り 12 件（in-progress 8＋misc 4）は意図的に数に入っていない。
5. なお Gemini CLI 向けインストール手順も engineering と productivity の2パスだけを入れる形になっており、配布単位がこの 27 件であることと整合する。

## 3. スキルごとの要約

凡例: 「呼び出し」は frontmatter とカテゴリ README から判定した User（user-invoked）／Model（model-invoked）の別。

### 3.1 engineering（20 件）

| スキル（呼び出し） | 目的 | 手順の骨子 | 想定場面 | 前提・依存 |
|---|---|---|---|---|
| ask-matt（User） | どのスキル／フローが自分の状況に合うかを案内するルーター | 主フロー「idea → ship」を提示: grill-with-docs →（必要なら handoff 経由で prototype 往復）→ 複数セッション規模なら to-spec → to-tickets → implement（チケット単位）か implement-spec（全体一括）、単一セッションなら implement。締めに retro。合流路として triage（流入する Issue）と diagnosing-bugs（故障）と wayfinder（巨大で霧の中の案件）を説明し、文脈衛生（to-tickets までは1つの文脈ウィンドウを保つ、smart zone 約150kトークンへの配慮）とフェーズ境界の5択（Continue／clear／handoff／subagent／compact）を示す | スキルが多すぎて何から始めるか分からないとき | 個別スキルの説明は要約で済ませず、勧める前にその SKILL.md を読むことが義務づけられている。付属 `PHASE-BOUNDARIES.md` |
| grill-with-docs（User） | 徹底した聞き取りで計画・設計を研ぎ、同時にドメインモデル文書を作る | 本体は2つのスキル呼び出しのみ: `grilling` と `domain-modeling` を呼ぶ（7行の薄いラッパー） | リポジトリのある作業ディレクトリで変更に着手する前（主フローの起点） | grilling、domain-modeling の両スキルが前提。作業ディレクトリがない場合は grill-me を使う |
| triage（User） | Issue（条件により外部 PR も）をトリアージ役割の状態機械で進め、エージェント対応可能なブリーフを作る | カテゴリ役割2種（bug／enhancement）と状態役割5種（needs-triage、needs-info、ready-for-agent、ready-for-human、wontfix）で管理。要対応一覧（未ラベル／needs-triage／報告者の反応があった needs-info、古い順）を提示 → 個別案件では文脈収集（重複実装と `.out-of-scope/` の過去却下を照合）→ 推奨提示 → 主張の検証（バグは再現、PR はチェックアウトして確認）→ 必要なら grilling＋domain-modeling で詰める → 結果を適用（ready-for-agent ならエージェントブリーフ投稿、wontfix の却下（機能系）は `.out-of-scope/` へ記録して閉じる等）。投稿には AI 生成の免責文を冒頭に付ける | バグ報告や機能要望が流入して滞留しているとき | setup-matt-pocock-skills によるトラッカーとラベル対応表が前提。付属 `AGENT-BRIEF.md`、`OUT-OF-SCOPE.md` |
| improve-codebase-architecture（User） | コードベースを走査して「深掘り（deepening）」候補を視覚レポートで提示し、選んだ候補を聞き取りで詰める | (1) 探索: YAGNI の観点で範囲を決め（最近のコミット履歴からホットスポットを特定）、GLOSSARY.md と ADR を読み、新規文脈のサブエージェントに歩かせて摩擦（浅いモジュール、継ぎ目の漏れ、テスト困難）を記録。削除テストを適用 (2) 候補を自己完結 HTML レポート（OS の一時領域へ出力、Tailwind／Mermaid 使用、候補ごとに Files／Problem／Solution／Benefits／前後図／推奨度 Strong・Worth exploring・Speculative、最後に Top recommendation）で提示し、どれを掘るかユーザーに聞く (3) 選択後は grilling で決定木を辿り、決定の結晶化に合わせて domain-modeling で GLOSSARY.md／ADR をその場で更新 | 時間のあるときにコードベースの健全性を保つ継続的作業（README では数日おき推奨） | codebase-design の語彙を正確に使うことが必須。付属 `HTML-REPORT.md` |
| setup-matt-pocock-skills（User） | engineering スキル群が前提とするリポジトリごとの設定（Issue トラッカー、トリアージラベル、ドメイン文書の配置）を足場として作る | 決定的スクリプトではなく対話型。(1) 探索: git remote、AGENTS.md／CLAUDE.md、GLOSSARY.md／旧 CONTEXT.md、docs/adr/、docs/agents/、.scratch/、triage の導入有無、モノレポ兆候を読む (2) 順に提示して確認: A トラッカー（GitHub が既定、GitLab、ローカル Markdown、その他。リモート必須の場合は接続確認まで行う）、B ラベル語彙（既定5種を推奨として提示、triage 未導入なら省略）、C ドメイン文書（単一文脈が既定、モノレポ兆候がある場合のみ複数文脈を提案） (3) ドラフトを見せて編集を受け付ける (4) CLAUDE.md か AGENTS.md の既存側へ `## Agent skills` ブロックを書き、`docs/agents/` 配下へ設定文書を種テンプレートから書く。GitHub／GitLab では不足ラベルも作成 (5) 完了報告 | 他の engineering スキルを初めて使う前に対象リポジトリで1回だけ | 同梱テンプレート（issue-tracker-github／gitlab／local、triage-labels、domain）。gh／glab CLI |
| to-spec（User） | 現在の会話を仕様書に変換して Issue トラッカーへ公開する | 聞き取りはしない（既に議論した内容の統合のみ）。(1) コードベースの現状を把握し用語集の語彙で書く (2) テストする継ぎ目（seam）を描く: 既存優先・最高位・数は最小（理想は1つ）、ユーザーと確認 (3) テンプレート（Problem Statement／Solution／User Stories（網羅的な番号付き一覧）／Implementation Decisions（ファイルパスやコード片は原則禁止、プロトタイプ由来の断片のみ例外）／Testing Decisions／Out of Scope／Further Notes）で書き、トラッカーへ公開して `ready-for-agent` ラベルを付ける | 複数セッションにまたがる構築で、grill 済みの内容を仕様に固定するとき | setup 済みのトラッカーとラベル語彙。grill 系で整合が取れていることが実質的な前提 |
| to-tickets（User） | 計画・仕様・会話を、阻害関係（blocking edges）を宣言したトレーサーバレット型チケット群に分解して公開する | (1) 文脈収集（参照が渡されれば全文とコメントを読む）(2) 必要に応じコードベース探索と事前リファクタの機会探し (3) 縦割りスライスの下書き: 各チケットは全層を貫く狭く完全な経路、単独でデモ・検証可能、1つの新規文脈に収まる大きさ。各チケットに blocked by を付ける。広範なリファクタは例外として expand–contract の順序にする (4) 番号付き一覧（Title／Blocked by／What it delivers）でユーザーに粒度と阻害辺を確認 (5) トラッカーへ公開: ローカルは `.scratch/<feature>/issues/` に1チケット1ファイル、実トラッカーはネイティブの阻害リンク＋ `ready-for-agent`。親 Issue は閉じたり変更したりしない | 仕様や計画を実装可能な作業単位に割るとき | setup 済みトラッカー。前段の to-spec と対で使うことが多い |
| implement（User） | 仕様またはチケットが記述する作業を実装する | チケット参照が渡されればトラッカーから取得しタイトルを述べてから開始。合意済みの継ぎ目で `tdd` を呼びながら実装し、型チェックと単体テストを定期的に、最後に全テストスイートを実行。完了後に `code-review` を呼んでレビューし、現在のブランチへコミットする（17行の薄いスキル） | 単一チケット、または単一セッションで収まる作業の実装 | tdd、code-review の両スキル |
| implement-spec（User） | 仕様全体を1本の統合ブランチ上で実装する（チケット単位で運転する implement の全体版） | チケット群をリストではなく阻害関係を持つタスクグラフとして読み、着手可能な frontier を並行処理する。(1) 仕様とチケットを読む (2) 任意で探索サブエージェントに調査させ、記録をリポジトリ外へ保存 (3) 統合ブランチを作成（PR 運用なら最初のマージ後にドラフト PR）(4) チケットごとに新規文脈の実装サブエージェントを自ワークツリー・自ブランチで走らせ、各々が tdd を呼ぶ (5) 完了分を merger サブエージェントが統合ブランチへマージ (6) frontier が更新されれば次の実装者を起動 (7) 全完了後に統合ブランチへ code-review を呼び、指摘は1つの新規実装者がまとめて修正 (8) PR を ready にするか各チケットを閉じる (9) ワークツリーを掃除。サブエージェントとの通信は文脈ポインタ中心に疎にする | 仕様全体を人手で1件ずつ運転するより編成（orchestration）に任せたいとき | to-spec と to-tickets の成果物、setup 済みトラッカー。tdd、code-review |
| wayfinder（User） | 1セッションに収まらない巨大な作業を、Issue トラッカー上の「決定チケットの共有地図」として計画し、道筋が見えるまで1件ずつ解く | 原則は「計画する、実行しない」。地図は `wayfinder:map` ラベルの単一 Issue で、本文は Destination／Notes／Decisions so far（索引のみ、詳細は各チケット側）／Not yet specified（霧＝範囲内だがまだチケット化できないもの）／Out of scope。チケットは子 Issue で `wayfinder:<type>` ラベル（research／prototype／grilling／task）を持ち、担当者アサインが占有の印、ネイティブ阻害関係で frontier を表す。起動は2モード: (a) 地図作成＝目的地を grilling＋domain-modeling で固定 → 幅優先で frontier を洗う（霧がなければ地図不要として止める）→ 地図とチケットを作成し2パス目で阻害辺を配線 → research チケットはサブエージェントを並行発射。作成セッションでは何も解かない (b) 地図を進める＝地図を読み、frontier の先頭（または指定）チケットを占有して型に応じて解き、解決コメント＋クローズ＋地図への索引追記。research 以外は1セッション1チケットまで | グリーンフィールドや巨大機能など、目的地までの道が見えていない案件 | setup 済みトラッカー（なければローカル Markdown が既定）。grilling、domain-modeling、research、prototype を型に応じて呼ぶ |
| retro（User） | コーディングセッションの振り返りとして、コードではなくエージェントの「環境」への改善候補を深刻度順に提案する | (1) `writing-for-agents` を呼ぶ (2) 指定セッション（既定は現在のセッション）の一次資料（セッションログ等）を読む (3) 観点別に候補を探す: ナビゲーション（ファイル探索の困難、ポインタ追加）、自動チェック（既存チェックの未配線・無言の故障も発見対象。pre-commit も CI もない状態自体が所見。機械的な違反は決定的チェック化を既定とし、CODING_STANDARDS.md は判断事項に限る）、コーディング規約（レビュアーへ渡す規則の追加・削除・明確化）、グローバル AGENTS.md の肥大、ツールの経済性（高コストなツール呼び出し）、無効な指示（no-ops）、情報アクセス (4) 深刻度順に提示。実装役とレビュー役の文脈圧の非対称（規約の強制はレビュー役の責務）も参照として明記 | 構築の後、とくに上手くいかなかったセッションの後 | writing-for-agents。対象セッションのログへアクセスできること |
| prototype（Model） | 設計上の疑問に答える使い捨てプロトタイプを作る | 疑問の種類で分岐: 「ロジック／状態モデルはしっくりくるか」→ `LOGIC.md` 分岐（単一の共有可能 HTML ファイル。自由操作ボタン＋タブ式ガイド付きウォークスルーで状態機械を駆動し、非開発者でも触れる）、「見た目はどうあるべきか」→ `UI.md` 分岐（1ルート上に根本的に異なる UI バリエーションを複数生成し、URL パラメータと浮動バーで切替）。共通規則: 使い捨てと明示し実コードの近くに置く、起動は1コマンド（またはダブルクリック）で些細にする、永続化は既定でなし（インメモリ。DB が疑問自体なら scratch DB 等に明示名で）、磨き込み禁止（テストや抽象化は省く）、操作のたびに状態全体を表示、終了時は検証済み決定を実コードへ畳み込み、プロトタイプ自体は main 外の使い捨てブランチへ一次資料としてコミットし、Issue に文脈ポインタと結論を残す | 紙の上では決められない状態モデルや UI の疑問を動かして確かめたいとき | 付属 `LOGIC.md`、`UI.md`。ask-matt の主フローでは handoff を往復に挟んで別ディレクトリで実行する |
| diagnosing-bugs（Model） | 難しいバグと性能回帰のための規律ある診断ループ | 秘密情報の墨消し（redact）を大原則として先置き。Phase 1 フィードバックループ構築: このバグで赤くなる tight な合否シグナルが全てであり、構築手段を優先順に列挙（失敗テスト、curl／HTTP スクリプト、CLI とスナップショット比較、ヘッドレスブラウザ、取得済みトレースの再生、使い捨てハーネス、プロパティ／ファズ、二分探索ハーネス、差分ループ、最後の手段として HITL bash スクリプト）。ループを高速化・鋭敏化・決定化して締め、完了条件は「赤くなりうる・決定的・高速・エージェント実行可能な1コマンドを実際に実行済みであること」。これが無ければ仮説段階へ進むことを禁止。Phase 2 再現＋最小化（残す要素は全て負荷を担うものだけ）。Phase 3 仮説: 反証可能な形で3〜5件を順位づけし、検証前にユーザーへ提示。Phase 4 計測: 予測に紐づく探査を1変数ずつ、デバッガ優先、ログは `[DEBUG-xxxx]` 接頭辞でタグ付け。性能系は計測と二分探索。Phase 5 修正＋回帰テスト（正しい継ぎ目がある場合のみ、修正前にテスト化。継ぎ目が無ければそれ自体が所見）。Phase 6 後始末（元再現の消滅確認、計測コード除去、仮説の正解をコミット／PR へ記載） | 一目で分からないバグ、断続的なフレーク、既知の正常状態の間に入り込んだ回帰 | GLOSSARY.md と対象領域の ADR を読む。付属 `scripts/hitl-loop.template.sh` |
| research（Model） | 高信頼の一次情報源に対して問いを調査し、引用付き Markdown ファイルとしてリポジトリに残す | 背景エージェントを新規文脈で起動する（本体は作業を続けられる）。調査役の仕事は (1) 一次情報源（公式ドキュメント、ソースコード、仕様、一次 API）で調べ、主張を所有者の源まで辿る (2) 主張ごとに源を引用して単一 Markdown に書く (3) リポジトリの既存慣習に沿う場所へ保存し、無ければ妥当な場所へ置いて所在を述べる（12行の薄いスキル） | ドキュメントや API の事実確認などの読み作業を委譲したいとき | 背景エージェント実行環境 |
| tdd（Model） | red-green-refactor ループによるテスト駆動開発 | 良いテストの定義（公開インターフェースを通して振る舞いを検証し、仕様のように読め、リファクタで壊れない）を通奏低音とする。継ぎ目（seam）: テストは公開境界にだけ置き、**事前に合意した継ぎ目でのみ**テストを書く（書く前に継ぎ目一覧と各々の捕捉範囲をユーザーと確認）。アンチパターン: 実装結合（内部モック、私的メソッド、副作用経由の検証）、同語反復（期待値をコードと同じ計算で作る）、水平スライス（一括でテストを先に書く）。ループの規則: 赤が先、1サイクル1スライス、リファクタはループの外（レビュー段階の仕事）。インターフェースの形自体が論点なら codebase-design を参照する | 機能構築やバグ修正をテスト先行で進めるとき | 付属 `tests.md`（例）、`mocking.md`。GLOSSARY.md の語彙でテスト名を付ける |
| domain-modeling（Model） | プロジェクトのドメインモデルを能動的に構築・研磨する（用語の統制と決定の記録） | ファイル構造: 単一文脈はルートに `GLOSSARY.md`＋`docs/adr/`。`GLOSSARY-MAP.md` があれば複数文脈（文脈ごとに GLOSSARY.md と adr/）。ファイルは書くものが生じたときに遅延作成。セッション中の振る舞い: 用語集と矛盾する用語使用を即座に指摘、曖昧・過負荷な用語へ正準形を提案、具体シナリオで概念の境界をストレステスト、ユーザーの説明とコードの矛盾を表面化、用語が確定したらその場で GLOSSARY.md を更新（用語集には実装詳細を一切入れない）、ADR は「覆しにくい・文脈なしでは驚かれる・実在のトレードオフの結果」の3条件が全て揃うときだけ控えめに提案 | 用語や概念の境界を議論・編集するとき、ADR を記録するとき | 付属 `GLOSSARY-FORMAT.md`、`ADR-FORMAT.md`。読むだけの利用は本スキルの対象外と明記 |
| codebase-design（Model） | 深いモジュール設計のための共有語彙と規律（他のスキルが参照する基層） | 語彙を厳密に固定する: Module（インターフェースと実装を持つ任意の規模のもの）、Interface（型だけでなく不変条件・順序・エラー・設定・性能まで含む、利用者が知るべき全て）、Implementation、Depth（インターフェース単位で引き出せる振る舞いの量＝てこ）、Seam（振る舞いをその場で編集せず変えられる場所）、Adapter、Leverage、Locality。「component／service／API／boundary」への言い換えを禁じる。原則: 深さはインターフェースの性質、削除テスト（消して複雑さが消えるなら通り抜け、呼び出し側に再出現するなら価値を生んでいる）、インターフェースがテスト面そのもの、アダプタ1つは仮説の継ぎ目・2つで本物の継ぎ目。テスト容易性: 依存は生成せず受け取る、副作用でなく結果を返す、表面積を小さく。却下した枠組み（行数比による深さ、TypeScript の interface キーワードへの狭化、「boundary」の語）も明記 | モジュールのインターフェース設計、継ぎ目の配置、テスト容易性や AI 探索容易性の改善を考えるとき | 付属 `DEEPENING.md`（依存カテゴリと深掘り）、`DESIGN-IT-TWICE.md`（並行サブエージェントで複数案を設計して比較） |
| code-review（Model） | 固定点からの差分を2軸（Standards と Spec）でレビューする | (1) 固定点を確定（コミット、ブランチ、タグ等。未指定なら聞く）。差分は三点記法 `git diff <fixed-point>...HEAD` を1回だけ確定し、固定点が解決できることと差分が空でないことを先に確認 (2) 仕様の源を順に探す（コミットメッセージの Issue 参照 → 引数のパス → docs/、specs/、.scratch/ の該当ファイル → 無ければ聞く。無いと言われれば Spec 軸は欠測として報告） (3) 規約の源を収集（CODING_STANDARDS.md、CONTRIBUTING.md 等）し、それに Fowler の匂いベースライン12種（Mysterious Name、Duplicated Code、Feature Envy、Data Clumps、Primitive Obsession、Repeated Switches、Shotgun Surgery、Divergent Change、Speculative Generality、Message Chains、Middle Man、Refused Bequest）を常時上乗せ。ただしリポジトリの文書化された規約が常に優先し、匂いは常に判断事項 (4) 2つのサブエージェントを新規文脈で並行起動（各400語以内、規約違反は源を引用、仕様側は未達・過剰（scope creep）・実装誤りを仕様行の引用付きで） (5) 2報告を統合せず見出しを分けて並べ、軸ごとに総件数と最悪の1件を1行で締める（軸を跨いだ順位づけは分離の趣旨に反するのでしない） | ブランチや PR、作業中変更を「X 以降でレビューして」と頼むとき。implement 系の締めにも組み込み | setup 済みのトラッカー（仕様の取得経路）。サブエージェント実行環境 |
| pr（Model） | プルリクエスト本文の形を定めるテンプレート | 本文は Summary／Evidence／Merge Danger の3節のみで前置き禁止。Summary は変更を最も明確にする最小の視覚表現を選ぶ（擬似コード、呼び出し木、コンポーネント木、ファイル木、Mermaid、diff 等から必要最小限）。Evidence は前後の対比（視覚変更ならスクリーンショットが最上位、実行系ならテスト結果や出力）。Merge Danger は扉の判定（one-way door か two-way door か）と blast radius（影響範囲の1語＋必要なら波及の説明）。文面は GLOSSARY.md のドメイン言語で短く | PR 本文を書くとき全般（モデル呼び出しなので PR 作成時に自動で参照される想定） | クレジットとして HumanLayer の Dex Horthy の `show-me` スキル由来と frontmatter に明記。GLOSSARY.md |
| wizard（Model） | 人間にしかできない手順を案内する対話型 bash ウィザードを生成する | 対象はインフラのプロビジョニング、資格情報や CI シークレットの設定、見慣れない第三者ダッシュボードの操作、一回限りの移行・切替など。UX 部分（段階表示、確認ゲート、URL 自動オープン、秘密の隠し入力、冪等な .env 追記、gh secret／variable 書き込み）は同梱 `template.sh` が解決済みで、担当は範囲決めと段階の執筆のみ。(1) 手順の範囲決め: リポジトリ（.env 系、README、compose、ワークフローの secrets／vars 参照）を先に読み、各値の入手先・書き込み先（.env／GitHub secret／両方／なし）・秘密かどうかを確定し、段階一覧をユーザーと確認 (2) 各段階の旅程を具体化（開く URL、操作、値の表示場所、対応する変数）。現行 UI や正確なコマンドが分からなければ捏造せず聞くかドキュメントを確認 (3) template.sh をコピーして段階を執筆（値は聞く前に URL を開く、秘密は ask_secret、不可逆操作の前に confirm、段階ごとに画面を消して1課題に集中） (4) 検証と引き渡し: `bash -n`、shellcheck、実行はせず静的に追跡（全ての値の着地と CI の secrets 参照との一致）、実行方法を伝える。既定は使い捨てで、反復する setup 手順のときだけコミットして README からリンクする | エージェント自身には実行できない人間必須の手順があるとき（逆に、エージェントができる手順には使うなと明記） | 付属 `template.sh`。gh CLI（secret／variable 書き込み） |


### 3.2 productivity（7 件）

| スキル（呼び出し） | 目的 | 手順の骨子 | 想定場面 | 前提・依存 |
|---|---|---|---|---|
| grill-me（User） | 計画や設計について徹底的に聞き取り、研ぐ | 本体は `grilling` を呼ぶだけの薄いラッパー（7行） | 作業ディレクトリ（リポジトリ）のない文脈で計画・設計・文章などを研ぐとき。リポジトリがある場合は grill-with-docs が上位互換とされる | grilling |
| grilling（Model） | 聞き取りそのものの再利用可能な原語（primitive）。設計木の全分枝が解けるまで relentlessly にインタビューする | 設計木（決定が下位の決定をぶら下げる木）として把握し、ラウンド制で進める。各ラウンドでは前提が確定済みの決定（frontier）だけをまとめて質問し、各問に番号と推奨回答を付け、「yes」で推奨を受け入れたことになる形式で書く。回答ごとに木を組み直して次の frontier を問う。事実の調査はユーザーの仕事ではなくエージェントの仕事（新規文脈のサブエージェントへ委任し、その結果待ちの問いだけを後回しにする）。frontier が空になったら完了だが、共有理解に達したことをユーザーが確認するまで内容を実行に移さない | 計画・決定・アイデアをストレステストしたいとき全般。grill-me、grill-with-docs、triage、wayfinder、improve-codebase-architecture が内部で使う | 単独で完結する基層スキル。サブエージェント実行環境 |
| handoff（User） | 現在の会話を、別のエージェントが引き継げる引き継ぎ文書へ圧縮する | OS の一時ディレクトリ（`$TMPDIR`、なければ `/tmp`、Windows は `%TEMP%`）へ保存し、ワークスペースには置かない。次エージェントが呼ぶべきスキルを示す「suggested skills」節を含める。既存成果物（仕様、計画、ADR、Issue、コミット、diff）に既にある内容は複写せずパスや URL で参照する。API キーや個人情報などの機密は墨消しする。引数が渡されれば次セッションの焦点として文書を寄せる | セッションを跨ぐ、別ハーネス・別ディレクトリへ移る、副次タスクへ分岐するとき | なし（引継ぎ先の焦点を示す argument-hint あり） |
| teach（User） | 新しいスキルや概念を複数セッションにわたって教える。現在のディレクトリを状態を持つ教育ワークスペースとして使う | 状態ファイル群で学習を保持する: `MISSION.md`（学ぶ理由。全ての教育の grounding）、`RESOURCES.md`（高信頼リソースの一覧）、`learning-records/`（学習記録。ADR の学習版で、最近接発達領域の算定に使う）、`lessons/*.html`（主成果物。1件1ファイル、狭く絞った1つの学びを美しい自己完結 HTML で、主たる一次情報源への推奨と後続質問の促しを含める）、`reference/*.html`（早見資料）、`assets/`（再利用部品。共有スタイルシートが最初に得る部品で、再利用が既定）、`NOTES.md`（教え方の好み）。哲学は知識・技能・知恵の3要素と、流暢さ（fluency）でなく保持強度（storage strength）を狙う望ましい困難（想起練習、間隔、交互配置）。ミッションが未確定ならまず理由を聞く。知恵が要る質問ではコミュニティへの委任を既定姿勢とする | 何かを腰を据えて学びたいとき（複数セッション前提） | 付属フォーマット4件（MISSION／RESOURCES／LEARNING-RECORD／GLOSSARY）。信頼できる外部リソースの調査が前提作業になる |
| to-questionnaire（User） | 自分だけでは答えられない決定を、答えられる1人へ渡す Markdown 質問票へ変換する | 「主題ではなく送信（send）を grill する」が核。(1) 宛先は誰か（役割、専門性、関係）を1往復で聞き、文体と必要な文脈量を決める (2) 何を持ち帰る必要があるか（この人にしか解けない決定・事実の具体的一覧）を1往復で聞く (3) その gap に向けた質問票を `to-questionnaire-<slug>.md` に書く。文書構造は発見型質問票として Purpose／From・To・回答の使われ方／Context（1段落）／How to answer（期限と概算工数、「分からない」も有用と明記）／主題別見出しごとに重要度順の質問（1問1アイデア、回答欄の stub 付き、誤読されやすい問いにだけ「なぜ重要か」の1行）／Anything else? の締め | 必要な知識が自分の頭にもコードベースにもなく、特定の他者の頭の中にあるとき | 非同期で1回しか回収できない可能性を前提に重要度順とする設計 |
| wait-what（User） | 直前のメッセージが伝わらなかった瞬間に、不足している文脈を補って平易に言い直させる是正スキル | 本体は1文の指示のみ（7行）: 立ち止まり、少しの文脈を添え、ASD-STE100 Simplified Technical English で、`GLOSSARY.md` の汎用言語（ubiquitous language）を使って再提示する。複数文脈のリポジトリでは `GLOSSARY-MAP.md` を辿って正しい用語集を使う | 会話の途中で説明が頭に入らなかったとき。どのスキルの実行中でも使える | GLOSSARY.md（あれば）。事前の共有言語づくり（grill-with-docs）が根本的な予防策という位置づけ |
| writing-for-agents（Model） | エージェントが消費する文書（スキル、AGENTS.md／CLAUDE.md、ポインタで到達する文書）の書き方の参照 | 核となる概念: コンテキストポインタ（文面の言い回しが、いつ・どれだけ確実に対象へ到達するかを決める。弱い言い回しの背後にある必須資料はばらつきのバグなので、まず言い回しを研ぎ、それでも駄目なら本文へ直書きする）、2つの負荷（context load＝常時読み込みの費用、cognitive load＝人間の側の索引費用で、消す対象ではなく判断が要る所へ払うもの）、情報階層（in-file step → in-file reference → disclosed reference の梯子。progressive disclosure と co-location で守る。失敗様式は sprawl）、ステップと完了条件（明確さと要求度。premature completion への防御はまず境界を研ぐこと）、分割の判断（系列で割る／呼び出しで割る）、leading word（事前学習に既にあるcompactな概念語を繰り返し使い、振る舞いを錨づける。否定による誘導は対象概念を活性化させる失敗様式として戒める）、剪定（意味は単一の正本へ、環境自体も正本であり文書はキャッシュ、行ごとの relevance と no-op の検査、sediment の回避） | スキルや AGENTS.md 等、エージェント向け文書を作る・編集するとき | スキルとして書く場合は付属 `SKILL-MECHANICS.md`（frontmatter、呼び出し方式の選択、ルータースキル）を併読する |

### 3.3 in-progress（8 件）

位置づけ（カテゴリ README）: ベータ。壊れる箇所のフィードバックを求めて意図的に公開されている。プラグインとルート README から除外され、docs ページもなく、予告なく変更・消滅しうる。入手は `npx skills@latest add mattpocock/skills --skill=<name>` で個別指定する。

| スキル（呼び出し） | 目的 | 手順の骨子 | 想定場面 | 前提・依存 |
|---|---|---|---|---|
| chief-of-staff（User） | 単一セッションで長期目標を追求する首席補佐官として、サブエージェントとスケジュールを編成する | 全ての作業はサブエージェントで行い文脈窓を保護する（背景エージェント、通信は文脈ポインタで疎に）。戦術（目の前のタスク）と戦略（次のタスクの成果を上げる環境改変）の2トラックで同時に考える。記憶は wiki（相互リンクする Markdown 群、`index.md` が索引）に保持し、Ingest／Query／Lint の3操作で生かす。wiki は履歴記録として書き、主張には日付を付け、コードに関する主張にはコミットを引用し、「現在」とは書かず、変更時は旧主張を superseded と mark して新しい日付つき主張を足す。手順の一部は併置スキルへの相対参照で実行する形（Retro、大きな作業は to-spec → to-tickets → implement-spec）。環境改善の観点として pit of success（制約の強い API、lint、CODING_STANDARDS.md）、データ源へのアクセス、「workaround 禁止」規則を常時適用する | 長時間走る目標追求セッション | 相対パス参照 `../retro/SKILL.md`、`../to-spec/SKILL.md` 等（注: これらは実際は engineering バケットにあり、in-progress からの相対位置とは一致しない。ベータゆえの未整備と考えられる）。**カテゴリ README の一覧に本スキルが載っていない**（3.3 冒頭および 1.2 参照） |
| claude-handoff（User） | 現在の会話を、新しい背景エージェントへ即座に引き継がせる（handoff の実行版） | 引き継ぎ要約を OS の一時ディレクトリへ書き、その内容をプロンプトとして `claude --bg --name "<説明的な名前>" -- "$(cat <要約ファイル>)"` で背景エージェントを起動する（ファイル経由で渡し、バッククォートや `$` のシェル展開を防ぐ）。名前は必ず付ける。suggested skills 節を含め、既存成果物は複写せず参照し、要約がプロンプトになるため機密は墨消しする。引数は次セッションの焦点 | 会話をその場で別エージェントに続けさせたいとき（Claude Code 固有） | Claude Code の `claude --bg` と `claude agents`。productivity の handoff と対になる |
| loop-me（User） | 構築したいワークフローの仕様について grill し、ワークフロー仕様だけを成果物とする状態持ちセッション | 状態持ちの grilling をワークフローの語彙と目標に向けて実行し、解決に応じて仕様を作成・編集・削除する。レンズ: 人生を loop（繰り返しパターン）の入れ子として見て委譲可能な loop を見つけ、workflow はその仕様化（`workflows/*.md` が正本）。語彙は Trigger（event か schedule、event が効率的とされる）、Checkpoint（人間確認点。「push right」＝人間に聞くのは最大限遅らせ、準備を整えて1回だけ）、Brief（checkpoint が提示する決定可能な要約）。構造を強制しない（AI も checkpoint も schedule も、grill で必要と分かる場合だけ）。完了条件は「実装エージェントが1つも質問せずに構築できる仕様」。`NOTES.md` にユーザーの世界（道具、処理するチャネル、用語）を記録し、薄ければ先に聞く | 生活・仕事の繰り返し作業を自動化仕様に落としたいとき | grilling の規律を流用 |
| setup-ts-deep-modules（User） | dependency-cruiser を TypeScript リポジトリへ配線し、各パッケージを深いモジュールにする（実装はサブフォルダに隠し、入口ファイルからのみ到達可能） | 形の定義: パッケージの公開面はルート直下ファイル（entry points。複数可、barrel は推奨しない）、サブフォルダ内は全て非公開。`lib/` が実装、`tests/` がテストの慣習配置。4規則（全て error）: 入口境界（外部は入口のみ import 可）、パッケージ内部は自由、テストは入口経由のみ（自パッケージ内部すら深い import 禁止）、循環禁止。手順: (1) 環境検出（パッケージマネージャ、packages ルート、既存設定の有無。既存設定は上書きせずマージ）(2) dependency-cruiser を devDependency へ (3) 同梱設定を `.dependency-cruiser.cjs` へ配置 (4) `lint:boundaries` スクリプトを作り型チェックと同じ包括コマンドへ組み込む (5) 例示パッケージ（index.ts → lib/impl.ts、tests は入口のみ参照）を足場として作る (6) **規則が噛むことの証明**: 素の状態で pass → テストへ深い import を一時追加して fail（`tests-through-entrypoints`）→ 戻して pass、の3観測が完了条件 (7) packages フォルダ内 README で慣習を文書化し、AGENTS.md／CLAUDE.md から文脈ポインタを張る | TypeScript のモノレポ／パッケージ群に深いモジュール境界を強制したいとき | codebase-design の語彙。同梱 `dependency-cruiser.config.cjs`。dependency-cruiser 本体 |
| software-factory（User） | ソフトウェアファクトリー（チケット・PR・スケジュールを統合済みコードへ変えるエージェントシステム）を設計するための共有言語 | 用語を正準形に固定する: Task（1回定義して多回実行する仕事の種類）、Trigger、Run（1回の実行。人間を待たずに終わり、人間の反応は新たな Trigger になる）、Runner（使い捨ての実行機械）、Ticket tracker（人間のインターフェースでもある）、Ticket source、Git host、Orchestrator、Observability platform（任意）。設計は2半分（サービス＝スロットに製品を入れる、タスク＝その間を仕事が流れる）で進める。「Start slow」: トリガーは加速装置であり、ブレーキ（自動チェック、自動レビュー、人間レビュー）を先に用意し、1つずつ絞って導入する。各スロットの製品選定時は同梱の調査ファイル（survey）を読み、続いて現行の選択肢を自分で調べる。タスクごとに5問（何が trigger か、何をしてどのサービスを読む／書くか、次に何を trigger するか、人間はどこで再入するか、二重実行を何が止めるか）に答え、チケット源には重複起票の防止を問う。全スロットに製品（可観測性は意図的な none も可）が入り全問に答えられたら設計完了 | 自動化された開発パイプライン（ファクトリー）を白板で設計するとき。grilling セッションと併用する想定と README にある | 付属 survey 5件（EXAMPLE-TASKS、TICKET-TRACKERS、GIT-HOSTS、RUNNERS、OBSERVABILITY-PLATFORMS） |
| writing-beats（User） | 執筆の exploit 段階: 原素材を beat の旅として組み立てる（冒険書式） | 前提概念（grounding）を先にユーザーと確定する（読者が持ち込む前提か、beat が導入するか。各 beat は grounded な概念にだけ依拠でき、新しい概念を ground する）。(1) 開始 beat の候補2〜3件を素材から提示し、各々が ground する概念と、その先に開ける道を示す (2) ユーザーが1つ選んだら、その beat だけを記事ファイルへ書いて止まる (3) ファイルをディスクから再読し、到達可能な次の beat 候補2〜3件を提示 (4) 自然な終わりまで繰り返す。beat は1つの動き（場面、要点、問い、脱線、転回）で、大きさは文1つから数段落まで。素材は採石場として言い換え・分割・再結合して使う。記事は素材が尽きたときではなく旅が完結したときに終わる | 素材集め（explore）が終わり、記事の構成を対話的に決めていきたいとき | 原素材の Markdown ファイル。対の explore 側は writing-fragments、兄弟の exploit 実装が writing-shape |
| writing-fragments（User） | 執筆の explore 段階: 構造を決めずに断片（fragment）を掘り出す | grilling セッションを回しながら、会話の双方から生まれる断片を単一 Markdown ファイルへ追記する（保存先は未指定なら1回だけ聞く。最初の発話から捕捉する）。断片とは最終記事に残りうる任意のテキスト（鋭い1文、主張と1行の正当化、ビネット、半分の思考、引用、観察の塊、leading word 等）で、基準は自己完結性ではなく「良い文章の断片か」。とくに leading word（全体を吊るす compact な比喩・造語）が最も価値ある断片とされ、会話が同じ発想を回り始めたら命名を推す。ファイル形式は H1 の作業タイトルのみ＋水平線区切りの断片列（見出し・タグ・日付なし）。書き込み前に必ずディスクから再読し、ユーザーの編集を保存して追記のみ行う | 書きたいテーマはあるが構成以前の素材出しの段階 | 保存先ファイル。exploit 側は writing-beats／writing-shape |
| writing-shape（User） | 執筆の exploit 段階: 原素材を段落ごとに記事へ整形する | 原素材ファイルは読み取り専用として全文を読む。(1) 素材を読む (2) 前提（grounding）を確定 (3) 論旨や角度の異なる書き出し候補2〜3件を示し、選択（または混成）を強制する。選ばれた書き出しが記事全体の義務を決める (4) 「この書き出しの後、読者は次に何を聞く必要があるか」を問いながら1ブロックずつ伸ばす。各ブロックは grounded な概念にのみ依拠し、形式（散文、リスト、表、callout、引用、コード）の選択を意図的に論じる (5) 合意したブロックはその場で記事ファイルへ追記（バッチしない） (6) ユーザーが完了と判断するまで繰り返す。反転した grilling として押し返し、弱い遷移を許さない問い（「この段落は前の段落にない何を読者に与えるか」「切ったら何が壊れるか」等）を使い続ける。素材に無いものが必要なら gap を明示して名指しする | 固定した素材の山から1本の記事を形にするとき | 原素材ファイル（編集禁止）。writing-fragments が前段として対になる |

### 3.4 misc（4 件）

位置づけ（カテゴリ README／SCOPE.md）: 手元に残してはいるが滅多に使わない道具で、プラグインでは推されない。さらに SCOPE.md では **misc は凍結・無保守**とされ、Issue は全て閉じられる。4 件とも model-invoked（`disable-model-invocation` の指定なし）。

| スキル（呼び出し） | 目的 | 手順の骨子 | 想定場面 | 前提・依存 |
|---|---|---|---|---|
| git-guardrails-claude-code（Model） | Claude Code のフックで危険な git コマンドを実行前に遮断する | 遮断対象は `git push`（force 含む全変種）、`git reset --hard`、`git clean -f`／`-fd`、`git branch -D`、`git checkout .`／`git restore .`。手順: (1) 導入範囲を聞く（このプロジェクトのみ `.claude/settings.json` か、全プロジェクト `~/.claude/settings.json` か）(2) 同梱スクリプト `scripts/block-dangerous-git.sh` を範囲に応じた `.claude/hooks/` へコピーして実行可能にする (3) settings の `hooks.PreToolUse`（matcher: Bash）へ登録。既存設定がある場合は上書きせずマージ (4) 遮断パターンの追加・削除希望を聞いてスクリプトを編集 (5) 検証: サンプル JSON をスクリプトへ流し、終了コード2と BLOCKED メッセージ（stderr）を確認 | Claude Code に破壊的な git 操作をさせたくないとき（Claude Code 固有） | 同梱スクリプト。Claude Code のフック機構 |
| migrate-to-shoehorn（Model） | テストファイルの `as` 型アサーションを @total-typescript/shoehorn へ移行する | shoehorn は部分データを型安全に渡すためのライブラリで、**テストコード専用**（本番コードでは使わない）。移行対応: `as Type` → `fromPartial()`（部分だが型検査を通るデータ）、`as unknown as Type` → `fromAny()`（意図的に誤ったデータ。補完は効く）、完全なオブジェクトの強制は `fromExact()`。手順: (1) 要件を聞く（問題のある `as` を含むテストファイル、大きなオブジェクトの一部だけが要るか、エラー試験用の誤データか）(2) `npm i @total-typescript/shoehorn` で導入し、`grep -r " as [A-Z]" --include="*.test.ts" --include="*.spec.ts"` で対象を探して置換、import を追加し、型チェックで検証 | テストで大きなオブジェクトの全項目を偽造させられているとき、意図的に誤ったデータを渡したいとき | TypeScript プロジェクト。@total-typescript/shoehorn（Matt Pocock の Total TypeScript 系ライブラリ） |
| scaffold-exercises（Model） | コース教材の演習ディレクトリ構造（セクション、問題、解答、解説）を lint が通る形で足場作りする | 命名: セクションは `exercises/` 内に `XX-<name>/`、演習は `XX.YY-<name>/`（dash-case）。各演習は `problem/`（TODO 入りの学習者用）、`solution/`（参照実装）、`explainer/`（TODO なしの概念教材）のうち少なくとも1つを持ち、未指定時の既定は explainer。各サブフォルダには空でない（壊れたリンクのない）`readme.md` が必須で、コードがある場合は `main.ts`（2行以上）も要る（stub は readme のみで可）。手順: (1) 計画からセクション名・演習名・種別を抽出 (2) `mkdir -p` で作成 (3) stub の readme を作成 (4) `pnpm ai-hero-cli internal lint` を実行 (5) エラーが無くなるまで直す。移動・改番は履歴保持のため `git mv` を使い、再 lint する | AI Hero 系コースの新しいセクションや演習を雛形から作るとき（用途が非常に固有） | `pnpm ai-hero-cli internal lint`（AI Hero の内部 CLI）が検証手段 |
| setup-pre-commit（Model） | Husky の pre-commit フックに lint-staged（Prettier）、型チェック、テストを配線する | 導入物: Husky、lint-staged、Prettier 設定。(1) ロックファイルからパッケージマネージャを検出（不明なら npm）(2) `husky lint-staged prettier` を devDependencies へ (3) `npx husky init`（`.husky/` 作成と `prepare: "husky"` の追加）(4) `.husky/pre-commit` を作成（内容は lint-staged、typecheck、test の3行。検出したマネージャに合わせて置換し、スクリプトが無い行は省いてユーザーへ伝える）(5) `.lintstagedrc`（全ファイルへ `prettier --ignore-unknown --write`）を作成 (6) Prettier 設定が無ければ既定値で `.prettierrc` を作成 (7) チェックリストで検証し `npx lint-staged` を実走 (8) 変更をコミットする（メッセージは `Add pre-commit hooks (husky + lint-staged + prettier)`。このコミット自体が新規フックのスモークテストになる） | Node 系リポジトリへ commit 時チェックを新規導入するとき | Node／npm 系プロジェクト。Husky v9+（フックに shebang 不要）前提 |

## 4. 全体を通じた観察

- **主フローという背骨**: ask-matt が示す「grill-with-docs →（prototype 往復）→ to-spec → to-tickets → implement／implement-spec（内部で tdd と code-review）→ retro」が全体の背骨であり、triage、diagnosing-bugs、wayfinder はそこへ合流する入口（on-ramp）として設計されている。個別スキルは単独利用もできるが、相互参照で一続きの工程になっている。
- **薄いラッパーと基層の分離**: grill-me／grill-with-docs は数行で grilling（と domain-modeling）を呼ぶだけ、implement も17行と薄い。再利用可能な規律（grilling、domain-modeling、codebase-design、writing-for-agents）は model-invoked の基層に置き、user-invoked 側は編成に徹する、という README の呼び出し軸の説明と実装が一致している。
- **状態の外部化**: 整合の結果は GLOSSARY.md と ADR（domain-modeling）、仕様はトラッカー（to-spec）、作業はチケット（to-tickets）、学習はワークスペース内ファイル（teach）、長期記憶は wiki（chief-of-staff）と、会話の中ではなくファイルやトラッカーへ残す設計が一貫している。
- **配布と実在の差**: リポジトリに実在する SKILL.md は 39 件だが、配布単位（plugin.json と README Reference と Gemini 導入手順）は 27 件で、in-progress と misc は意図的に外されている。数を数えるときはどちらの集合の話かを区別する必要がある（2.4 節）。
- **未整備の痕跡**: in-progress の README に chief-of-staff が未掲載であること、chief-of-staff のスキル間相対参照が実際のバケット配置と合わないこと、docs に SKILL.md のない resolving-merge-conflicts ページが単独で存在することは、いずれも実測で確認できた差異として記録する（解釈は加えない）。

---

## 第4部 AI Hero のスキルカタログと個別ページ

## カタログの件数表記とカテゴリ

### https://www.aihero.dev/skills （索引ページ）

- ページタイトル: "AI Skills for Real Engineers"
- 件数表記: ページ内に **「27 skills」** と2回表示される（いずれも "Claude Code · Cursor · Codex · Copilot · 27 skills · MIT" という行。冒頭のインストール案内直下と、ページ末尾のインストール案内直下）。
- GitHub stars 表示: 313,484（取得時点）。
- インストール方法: `npx skills@latest add mattpocock/skills`、更新は `npx skills update`。
- カテゴリ分け: 「Grouped by when you reach for them. Most people start with the main flow.」とあり、使う場面別のグループ分けがされている。ページ上で見出しとして確認できた区分は次のとおり。
  - 冒頭グループ（見出しなしで setup 系とメインの流れが並ぶ部分）:
    - /setup-matt-pocock-skills — "Set up one repo so the other skills know how it works."
    - /ask-matt — "Find out which skill to use for the situation you are in."
    - /grill-with-docs — "Get interviewed about a plan, and record the decisions."
    - /to-spec — "Turn an agreed conversation into a written spec."
    - /to-tickets — "Split a spec into small tickets an agent can build."
    - /implement — "Build a finished spec into code, test-first."
    - /code-review — "Review a diff against your standards and against the spec."
    - /retro — "Look back on a session and suggest repo improvements."
  - **Shaping**: "Explore an open question and produce a decision/answer that feeds the flow."（Start with /wayfinder）
    - /wayfinder — "Chart a large effort as a map of decisions, and settle them."
    - /prototype — "Answer a design question with code you then delete."
    - /research — "Get a cited answer, read from primary sources."
  - 次のグループ（Shaping の後に見出しなしで続くコード寄りの群。ページ抽出では見出し文字列を確認できなかった）:
    - /improve-codebase-architecture — "Find the modules worth refactoring, as a visual report."
    - /diagnosing-bugs — "Diagnose a hard bug, starting from a repro that fails."
    - /triage — "Sort raw issues into work someone can pick up."
    - /wizard — "Generate a script that walks a human through setup."
    - /implement-spec — "Build a whole spec at once, with parallel subagents."
  - **Productivity Skills**: "Human-facing workflows you run, not about code."（Start with /grill-me）
    - /grill-me — "Align on an idea before committing to it."
    - /handoff — "Write up a long session so another agent can continue it."
    - /to-questionnaire — "Turn open questions into a doc someone else fills in."
    - /teach — "Learn a topic across many sessions that build on each other."
    - /wait-what — "Ask the agent to say that again, in plain English."
    - /writing-for-agents — "How to write skills and other documents agents read."
  - **Reference Skills**: "The reusable layer other skills invoke or cite."（Start with /pr）
    - /pr — "The shape a pull request body should take."
    - /codebase-design — "The vocabulary for designing deep modules."
    - /domain-modeling — "Sharpen the words a project uses, and write them down."
    - /grilling — "The interview other skills run to stress-test a plan."
    - /tdd — "The rules of the red-green-refactor loop."
- **掲載件数の実数: 上記を数えると 27 件**（8 + 3 + 5 + 6 + 5 = 27）。表示の「27 skills」と一致する。
- **重要な差異: 本調査対象の28件のうち /resolving-merge-conflicts は、この索引ページの掲載一覧には含まれていない。** したがって「27 skills」表示は、resolving-merge-conflicts を数に入れない掲載27件と一致する数え方である（個別ページ自体は存在する。後掲）。理由は個別ページ側で確定した: 同スキルのページ冒頭に「v1.3.0 でプラグインから削除され保守終了、アーカイブとして残す」と明記されており、v1.3 の変更履歴でも削除が告知されている。つまり個別ページは28件あるが現行カタログの現役スキルは27件、というのが「27 skills」表示の内実である。
- 同ページの「What changed recently」欄（変更履歴へのリンクと日付）:
  1. v1.3 — Oct 5, 2026 — /implement-spec, /pr, /retro, and GLOSSARY.md
  2. v1.2 — Aug 5, 2026 — /wait-what, /writing-for-agents, Claude Code Plugin, and more
  3. v1.1 — Jul 8, 2026 — /wayfinder, /to-spec, /to-tickets, /grilling improvements, and much more
  4. v1 — Jun 18, 2026 — 63% Token Reduction, /ask-matt, /writing-great-skills
  5. May 11, 2026 — Skills Changelog: /handoff, /prototype, /review and /writing
  6. Apr 30, 2026 — Skills Changelog: Ubiquitous Language -> /grill-with-docs

### https://www.aihero.dev/skills-catalog

- ページタイトル: "AI Skills for Real Engineers"（/skills と同一タイトル）
- 内容: スキルの定義（"A skill is a focused, repeatable workflow an agent can run."）、`~/.claude` ディレクトリに置かれ公開リポジトリとして配布される旨、インストールコマンド `npx skills add mattpocock/skills -y -g`（`-g` を外すと現在のプロジェクトのみ）、個別インストールも可能な旨、カタログの置き場所が github.com/mattpocock/skills である旨を説明する導入ページ。
- **件数表記: なし**（取得したページ本文に「○○ skills」という件数表示は無い）。
- **カテゴリ分け・スキル一覧: なし**（取得したページ本文に個別スキルへの一覧・カテゴリ区分は含まれていなかった）。

### スキル個別ページ（28件の凝縮記録）

個別ページの要旨は第3部の SKILL.md 要約と対応する。ここではページ側の表示（日付・説明文）と、ページで確認した要点のみを凝縮して記す。

### implement-spec — https://www.aihero.dev/skills-implement-spec
- 日付: Published: 2026-10-05T08:28:27.923Z（Updated の表示なし）
- 説明文: "Build a whole spec at once, with parallel subagents."
- 要旨: spec とその tickets を1回の実行で丸ごと実装するスキル。統括エージェントがチケットを「タスクグラフ」として読み、ブロッキング辺で決まる frontier（着手可能なチケット群）を並列に、各実装サブエージェントへ個別の git worktree で割り当て、単一の integration branch へマージして最後に code-review を1回かける。ユーザーが `/implement-spec` と打って起動する（エージェントが自律的には選ばない）。前提は setup-matt-pocock-skills で設定された issue tracker、to-tickets が書いたブロッキング辺付きチケット、並列サブエージェント＋worktree を扱える harness。各実装者は tdd で自分のチケットを作る。PR は tracker が PR で閉じる方式の場合かユーザーが求めた場合だけ下書き PR を…

### pr — https://www.aihero.dev/skills-pr
- 日付: Published: 2026-10-05T08:28:22.543Z（Updated の表示なし）
- 説明文: "The shape a pull request body should take."
- 要旨: プルリクエスト本文の「形」を定義する参照スキル（ワークフローではない。本文を書くときの型だけを定め、ブランチ push や PR 作成自体はしない）。本文は Summary（変更の要点が分かる最小の視覚表現＝擬似コード・コールツリー・コンポーネントツリー・ファイルツリー・Mermaid 図・整形 diff のいずれか＋短い文章）、Evidence（before/after。視覚的変更ならスクリーンショット、それ以外は失敗していたテストが通るようになった記録やコンソール出力の変化）、Merge Danger（one-way door か two-way door かという不可逆性の判定と blast radius＝壊れうる範囲）の3節をこの順で置く。エージェントが PR 本文を書く場面で自動的に参照される model-invoked 型。注意点として、door 判定は変更を書いた本人の自己採点なので鵜呑みにしないこと、既存の `.…

### retro — https://www.aihero.dev/skills-retro
- 日付: Published: 2026-10-05T08:28:16.169Z（Updated の表示なし）
- 説明文: "Look back on a session and suggest repo improvements."
- 要旨: コーディングセッションを振り返り、コードではなくエージェントの「環境」への改善候補を深刻度順に提案するスキル。セッション記録（既定は現在のセッション、または session logs 内の指定したもの）を読み、エージェントが苦労した瞬間を探す。候補は分類ごとに行き先が決まる: ファイル・事実探しに時間がかかった→既に読むファイルへの navigation pointer、ツールで防げたミス→自動チェック（lint・型・テスト・pre-commit・CI）、レビュアーが見逃した判断ミス→`CODING_STANDARDS.md` の規則、AGENTS.md/CLAUDE.md が肥大→steering を外へ移す、ツール呼び出しが高コスト→ツールの効率化・置換、効果のない steering 行→no-op として削除、到達できない情報→アクセス拡大。中心思想は「標準は実装者ではなくレビュアー側に置く」「機械的な違反は文章ではなく決…

### grill-with-docs — https://www.aihero.dev/skills-grill-with-docs
- 日付: Published: 2026-07-07T13:55:51.240Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Get interviewed about a plan, and record the decisions."
- 要旨: 計画・設計についてエージェントがインタビュー（質問→回答待ち→次の質問、という往復）を続け、共有理解に到達するまで詰めると同時に、用語と重要な決定をリポジトリへ書き残す stateful なスキル。用語が確定したらその場で `GLOSSARY.md`（複数コンテキストのリポジトリでは GLOSSARY-MAP.md と各コンテキストの GLOSSARY.md）へ即時書き込みし、「覆しにくい・文脈なしでは驚く・実質的なトレードオフ」の3条件を全て満たす決定だけを `docs/adr/` の ADR として記録する。それ以外の決定は会話の中にのみ残るため、セッションはそのまま to-spec へ渡すことが推奨される。SKILL.md 自体は1行の委譲で、インタビュー本体は grilling、書き込み規律は domain-modeling に依存するため、この2つの同梱が前提。想定場面は、リポジトリ内で1セッションで決め切れる変更の開…

### teach — https://www.aihero.dev/skills-teach
- 日付: Published: 2026-07-07T13:56:46.731Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Learn a topic across many sessions that build on each other."
- 要旨: 実行したディレクトリを恒常的な学習ワークスペースに変え、1つのトピックを複数セッションにわたって短い自己完結 HTML レッスンで教えるスキル。モデルの parametric knowledge（既有知識）は信頼できないものとして扱い、教える前に高信頼のリソースを探して `RESOURCES.md` に記録し、全レッスンで引用する。状態はファイルで持つ: `MISSION.md`（学ぶ理由。無ければまずインタビューする）、`RESOURCES.md`（Knowledge と Wisdom＝コミュニティに分けた検証済み情報源）、`lessons/*.html`、`reference/*.html`（チートシート等）、`learning-records/*.md`（ADR 形式の習得記録）、`assets/*`（共有スタイルシート等の再利用コンポーネント）、`NOTES.md`。中心概念は storage strength（長期保持…

### tdd — https://www.aihero.dev/skills-tdd
- 日付: Published: 2026-04-27T18:07:40.781Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "The rules of the red-green-refactor loop."
- 要旨: 機能開発・バグ修正をテストファーストで行うための規則集（reference であり driver ではない。ループを回すセッションはユーザー本人か implement が担う）。骨子は3つ: Red-green（失敗するテストを1つ書き、通る最小コードだけを書く。refactor 段階は2026年6月に削除され code-review の担当になった。ただし説明文の "red-green-refactor" 表記は未修正のまま残り issue #589 として open）、Vertical slice（テストを一括で書く horizontal slicing を避け、seam ごとに1テスト→最小実装を繰り返す。最初は tracer bullet）、Pre-agreed seam（テストを書く公開境界＝seam は事前に合意したものだけ。合意なしの seam にはテストを書かず、単独起動時はユーザーに確認する。全チェーンでは t…

### handoff — https://www.aihero.dev/skills-handoff
- 日付: Published: 2026-05-13T20:01:04.580Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Write up a long session so another agent can continue it."
- 要旨: 現在の会話を、新しいエージェントが引き継げる1つの markdown の handoff 文書に圧縮するスキル。文書はワークスペースではなく OS の一時ディレクトリ（$TMPDIR / /tmp / %TEMP%）へ書かれ、秘密情報は書き込み前に redaction される。本質は圧縮ではなく portability（持ち運び可能性）で、起動トリガーは4つだけ: harness の交換（Claude→Codex 等）、別ディレクトリ／別リポジトリへの移動、同僚への送付、フェーズ途中で見つけたサイドタスクの fork（自分はセッションに残り、複製を第2のエージェントへ渡す。prototype との往復が典型例）。それ以外（同一 harness・同一ディレクトリでの区切り）は `/compact` が正解とされ、`/compact` は意図を、`/clear` は何も、`/handoff` は「仕事が移動できること」を保存する、と…

### grill-me — https://www.aihero.dev/skills-grill-me
- 日付: Published: 2026-04-27T18:07:36.655Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Align on an idea before committing to it."
- 要旨: 漠然としたアイデアを、コミットできる段階までインタビューで詰める stateless なスキル（ファイルは一切書かず、結果は利用者の頭の中に残るだけ）。質問はラウンド制で、各ラウンドは前提が既に決まった質問群（frontier）全体を出すため、未回答の前提に依存する質問は先に出ない。終了条件は frontier が空になること（例として46問・4ラウンドが普通のセッション）。grilling 系3スキルの使い分け: リポジトリ不要で何にでも使えるのが grill-me、コードベースに照らして GLOSSARY.md と ADR に記録するのが grill-with-docs、1セッションに収まらない大きな取り組みは wayfinder。失敗モードは受動性（"agreed" を繰り返し、エージェントの書いた計画に頷くだけになること）で、スコープの所有権は利用者側にあると強調される。話し合いでは決められない「ungrillable」…

### to-spec — https://www.aihero.dev/skills-to-spec
- 日付: Published: 2026-04-27T18:07:38.670Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Turn an agreed conversation into a written spec."
- 要旨: 直前の会話を spec（仕様書）に変換し、issue tracker へ単一 issue として発行するスキル。インタビューはしない（決定は既に終わっている前提で、スレッド・コードベース・GLOSSARY.md・ADR から既知のことを統合するだけであり、spec に書かれた「言ってもいないこと」は欠陥とされる）。想定場面は、1セッションに収まらず複数セッションに分割すべき大きなビルドのとき。1つのコンテキストに収まるなら spec を飛ばして implement へ行く。書き込み前に、機能をテストする seam（境界）をスケッチして利用者と確認する（既存 seam を優先し、最も高い seam を選び、理想は1つ）。この合意 seam が tdd と code-review の接続点になる。前提は setup-matt-pocock-skills による tracker と triage ラベル語彙の設定（GitHub 等の実…

### improve-codebase-architecture — https://www.aihero.dev/skills-improve-codebase-architecture
- 日付: Published: 2026-05-13T20:01:06.144Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Find the modules worth refactoring, as a visual report."
- 要旨: コードベースを調査し、「浅いモジュール（隠す中身とほぼ同じ複雑さのインターフェース）を深いモジュールにする機会＝deepening opportunities」を、自己完結 HTML レポート（OS の一時ディレクトリへ `<tmpdir>/architecture-review-<timestamp>.html` として出力）として提示するスキル。コードは一切変更しない（survey であってリファクタリングツールではない）。候補の絞り込みに2つのフィルターを使う: deletion test（そのモジュールを消したら複雑さがより小さいインターフェースの背後に移るか、それとも呼び出し側へ拡散するか。前者だけが候補）、および、対象を明示されない場合は直近のコミット履歴を読んで変更頻度の高いパスに集中する。各候補はカード形式（関係ファイル、摩擦、平易な解法、locality と leverage での利得、before/after…

### to-tickets — https://www.aihero.dev/skills-to-tickets
- 日付: Published: 2026-04-27T18:07:39.745Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Split a spec into small tickets an agent can build."
- 要旨: 計画・spec・現在の会話を、issue tracker 上のチケット群へ分解するスキル。各チケットは blocking edges（先に終わるべき他チケット）を宣言し、1つの新鮮なコンテキストウィンドウに収まるサイズに切られる。切り方の原則は tracer bullet＝縦割り（vertical slice）: 変更の全層（schema・API・UI・テスト）を貫く細く完全な経路で、着地直後から単体でデモ・検証できる。層ごとの横割りは、最後まで何も動かず受け入れ条件が他チケットに食い込むため最も破られやすい規則として戒められ、層別に切った26チケットの事例（クローズ1件あたり約20回のエージェント実行、その約3/4が手戻り）が紹介されている。発行前に prefactoring（「変更を易しくしてから易しい変更をする」）を探して先頭に置き、分解案を番号付きリストで提示して粒度・ブロッキング辺の真偽・統合／分割をユーザーに qui…

### prototype — https://www.aihero.dev/skills-prototype
- 日付: Published: 2026-05-13T20:01:03.053Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Answer a design question with code you then delete."（ただし本文では「削除」は現行仕様ではないことが説明されている。後述）
- 要旨: 質問に答えるための使い捨てコードを書くスキル。質問が先で、何を作るかを決める。話し合いでは決着しない質問（頭に収まらない状態機械のエッジケース、見ないと判断できない画面等）に当たった時点で使う。分岐は2つ: 「ロジック／状態モデルの感触は正しいか」→単一の共有可能な HTML ファイル（ビルド・サーバ不要、状態パネル付き、free-play ボタンとシナリオ別タブの guided walkthrough。背後のロジックは DOM 非依存の純粋モジュールで、本番コードへそのまま移せる）、「見た目はどうあるべきか」→同一ルート上で切り替えられる根本的に異なる UI バリエーション複数（色ではなく構造が違うこと。実データ・実ページ内で描く）。使い捨ては書き方の制約（テストなし、動く以上のエラー処理なし、抽象化なし、永続化なし）を指す。存続するものは2つで、答え（判定＋決着した質問）は本番側（コミットメッセージ、ADR、実装 issue）に記録し、プロトタイプ自体は証拠として `prototype/<name>` ブランチへコミットして main へは混ぜない（旧仕様の「削除」から変更された。プロトタイプは一次情報として扱われる）。旧来のターミナルアプリ形式は HTML 形式に置換された（デザイナーや PM 等、リポジトリを持たない人の意見が必要なため）。wayfinder の decision ticket の1類型でもあり、プロトタイプは別ディレクトリで大量のコンテキストを生むため handoff で別セッションへ出して答えだけ持ち帰る運用が推奨される。アプリ全体のプロトタイプや販売デモは本スキルの対象外と明記されている。

### to-questionnaire — https://www.aihero.dev/skills-to-questionnaire
- ページ内表示の日付: Published: 2026-08-05T11:22:51.621Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Turn open questions into a doc someone else fills in."
- 要旨: 自分では決着できない決定を、答えを持つ1人の相手に渡す質問票（Markdown 文書）へ変換するスキル。インタビューするのは主題ではなく「送付」についてだけ（主題を知らないことが書く理由なので、主題を聞いても無意味）で、やり取りは2回で終わる: ①宛先は誰か（役割・専門性・関係性。文書のトーンと必要な文脈量を決める）、②何を返してほしいか（自分では解決できない具体的な決定・事実。これが完成文書のチェックリストになり、全項目に質問が対応する）。成果物は現在のディレクトリへ `to-questionnaire-<slug>.md` として書かれる discovery questionnaire で、形は: 依存する決定を名指しする目的行と背景を知らない宛先向けの文脈節、重要度順・テーマ別見出しの質問群、1問1アイデア（複合質問なし）＋回答欄＋誤読されうる箇所だけの「なぜ重要か」行、「分からない」と答える明示的許可、末尾の catch…

### implement — https://www.aihero.dev/skills-implement
- 日付: Published: 2026-07-07T13:56:00.857Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Build a finished spec into code, test-first."
- 要旨: 既に決まった仕事を実装するスキル。チケット・spec・直前の会話で合意した計画を指すと、コードを書き、seam で tdd を駆動し、型チェックをしながら進め、最後に code-review を回して現在のブランチへコミットする。計画は絶対に開き直さない（インタビュー・確認ラウンド・別案提示はなし）が特徴で、`disable-model-invocation: true` のためユーザー自身が `/implement` と打つ必要があり、他スキルからも呼ばれない。実行の5ステップ: ①チケット／spec を読み seam を把握、②事前合意 seam で tdd を red-green スライスごとに、③型チェックを頻繁に・単体テストファイルを随時実行、④最後に全テストスイートを1回、⑤code-review の後に現在ブランチへコミット。1実行＝1チケットが前提で、セッション間は clear するリズムが想定される。ブランチは…

### triage — https://www.aihero.dev/skills-triage
- 日付: Published: 2026-07-07T13:56:25.660Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Sort raw issues into work someone can pick up."
- 要旨: プロジェクトの tracker 上の issue を、triage role（category role と state role の組）の小さな状態機械で処理するスキル。対象は「自分が作っていない issue」だけ（外部からのバグ報告・機能要望・予告なしの外部 PR）。to-tickets 製のチケットは最初から agent-ready なので triage にかけるのは無駄と明記される。各 item は category（`bug` / `enhancement` のいずれか1つ）と state（`needs-triage` / `needs-info` / `ready-for-agent` / `ready-for-human` / `wontfix` のいずれか1つ）をちょうど1つずつ持つ。まず主張の検証（バグは報告手順で再現試行、PR はブランチをチェックアウトして関連テスト実行）を行い、redundancy（既実装…

### codebase-design — https://www.aihero.dev/skills-codebase-design
- 日付: Published: 2026-07-07T13:55:29.113Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "The vocabulary for designing deep modules."
- 要旨: モジュール設計の語彙を固定する参照スキル（プロセスではない。ループも成果物も質問も無く、言葉を与えて終わる）。定義する7語: Module（インターフェースと実装を持つもの。関数から層を跨ぐスライスまで scale-agnostic。"unit/component/service" とは言わない）、Interface（型シグネチャに加え不変条件・順序制約・エラーモード・必須設定・性能特性まで含む呼び出し側が知るべき全て。"API/signature" とは言わない）、Depth（インターフェースにおける leverage。学ぶインターフェース量あたりに発揮できる振る舞いの多さ。なお Ousterhout 本人の「実装行数／インターフェース行数」比の定義は、実装の水増しを報いるため採用していない）、Seam（Feathers の用語。その場で編集せずに振る舞いを変えられる場所。"boundary" とは言わない）、Adapter（…

### code-review — https://www.aihero.dev/skills-code-review
- 日付: Published: 2026-07-07T13:55:21.619Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Review a diff against your standards and against the spec."
- 要旨: HEAD と利用者が名指しする固定点（コミット・ブランチ・タグ・`main`・`HEAD~5` 等）との diff を、2軸でレビューするスキル。Standards 軸（このリポジトリの書き方に沿っているか。リポジトリの文書化された標準が一次情報で常に優先し、その下に Fowler『Refactoring』第3章の12のコードスメル＝Mysterious Name, Duplicated Code, Feature Envy, Data Clumps, Primitive Obsession, Repeated Switches, Shotgun Surgery, Divergent Change, Speculative Generality, Message Chains, Middle Man, Refused Bequest のベースラインが常時判断扱いのヒューリスティックとして敷かれる）と、Spec 軸（元の issu…

### diagnosing-bugs — https://www.aihero.dev/skills-diagnosing-bugs
- 日付: Published: 2026-07-07T13:55:35.978Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Diagnose a hard bug, starting from a repro that fails."
- 要旨: 難しいバグや性能回帰を6フェーズ（再現構築→最小化→仮説の順位付け→計装→回帰テスト付き修正→後片付け）で診断するスキル。中心の門は Phase 1: このバグで赤くなり修正で緑になる「tight なフィードバックループ」（名前付きの単一コマンドで、既に1回実行済み、速く・決定的で・症状そのものを assert し、エージェントが単独で回せるもの）が存在するまで、エージェントに理論を作らせない。ループの作り方は優先順に10種が列挙される（バグに届く seam での失敗テスト、dev サーバへの curl/HTTP スクリプト、フィクスチャ入力の CLI と既知良好スナップショットの diff、ヘッドレスブラウザ、キャプチャ再生、使い捨て harness、property/fuzz、`git bisect run` 用ハーネス、旧版との differential、最後の手段として human-in-the-loop bash スク…

### setup-matt-pocock-skills — https://www.aihero.dev/skills-setup-matt-pocock-skills
- 日付: Published: 2026-07-07T13:56:18.521Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Set up one repo so the other skills know how it works."
- 要旨: 1つのリポジトリについて3つの質問（issue はどこに住むか、triage ラベルは何と呼ばれるか、ドメイン文書はどこに置かれるか）に答え、回答を `docs/agents/` 配下の markdown として記録するセットアップスキル。書くファイルは `docs/agents/issue-tracker.md`、`docs/agents/domain.md`、triage 同梱時のみ `docs/agents/triage-labels.md`、および既存の `CLAUDE.md` か `AGENTS.md` のどちらかへの `## Agent skills` ブロック。スキル群自体は全リポジトリで同一で、実行時にこの設定を読むため GitHub 固有ではなく、スキルファイルを編集して tracker を切り替えることはしない。決定的スクリプトではなく prompt 駆動で、`git remote`・`CLAUDE.md`・…

### domain-modeling — https://www.aihero.dev/skills-domain-modeling
- 日付: Published: 2026-07-07T13:55:42.826Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Sharpen the words a project uses, and write them down."
- 要旨: プロジェクトの ubiquitous language（ユビキタス言語）を設計作業の最中に能動的に作り・研ぐスキル。用語集と矛盾する用語の使い方に異議を唱え、曖昧な言葉には正確な言葉を求め、具体シナリオで関係を検証して境界を正確にする。受動的な読み取り（他スキルが `GLOSSARY.md` を借りること）ではなく、モデルを「変えている」ときの規律であり、そのため作業を中断して介入する。用語は確定した瞬間に会話の途中で `GLOSSARY.md` へ書き込む（末尾にまとめた用語集はセッションの要約にすぎない）。書き先は2つでどちらも遅延生成: ルートの `GLOSSARY.md`（GLOSSARY-MAP.md がある場合は各コンテキストのもの）と `docs/adr/`。両者で基準が違う: 用語集は「曖昧な用語が正規の用語になった」ときに1〜2文の定義＋却下した同義語を `_Avoid_` に書くもので、実装詳細・spec・下…

### wizard — https://www.aihero.dev/skills-wizard
- 日付: Published: 2026-08-05T11:23:17.314Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Generate a script that walks a human through setup."
- 要旨: 人間が手作業で行う手順（第三者サービスの設定、一度きりの移行、状態AからBへの遷移）を、段階ごとに対話的に案内する bash スクリプトを生成するスキル。スクリプトは各 URL を開き、クリック・コピーすべきものを示し、戻り値を捕捉して `.env` ファイルや GitHub Actions secrets へ書き込む。エージェントが書くのはスクリプトまでで、実行は人間のマシン上で人間が行う（プログラムであり指示リストではない、という位置づけ）。model-invoked で、エージェントが「自分には発行できないキー」「クリックできないダッシュボード」の段に当たると、チャットに手順を流す代わりに wizard を作る。生成前にスコーピングを行う: リポジトリの `.env*`・`docker-compose*`・フレームワーク設定・`.github/workflows/` 内の全 `secrets.*`／`vars.*` 参照を…

### wayfinder — https://www.aihero.dev/skills-wayfinder
- 日付: Published: 2026-07-07T13:56:32.092Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Chart a large effort as a map of decisions, and settle them."
- 要旨: 1エージェントセッションに収まらない大きな取り組み（目的地は言えるが経路が見えないもの）を、issue tracker 上の decision tickets の共有マップとして描き、チケットを1つずつ解決して経路を明らかにするスキル。計画のみで構築はしない（全チケットは質問であり、答えはスライスではなく決定。マップが片付いたら引き継いでコードには進まない）が絶対原則。セット内で最も重いフローで、発動条件は狭い（セッション数で線引き: 1セッションで決め切れるなら grill-with-docs、複数セッションに跨るなら wayfinder）。マップは `wayfinder:map` ラベル付きの単一 issue で、索引であって保存場所ではない（決定の詳細は各チケットに1か所だけ。マップは1行要約＋リンク）。マップの4節: Destination（最初に名指しする到達点）、Decisions so far（閉じたチケットの1行…

### grilling — https://www.aihero.dev/skills-grilling
- 日付: Published: 2026-07-07T13:56:39.877Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "The interview other skills run to stress-test a plan."
- 要旨: 計画・決定・アイデアを行動前に stress-test するインタビューループそのもの（プリミティブ。他スキルが使うインタビュー技法の単一の正本）。対象を design tree（決定に決定がぶら下がる木）として描き、枝ごとに質問する。質問の出し方は「1問ずつ」でも「全部一括」でもなくラウンド制: 各ラウンドでは前提が全て決着済みの決定＝frontier の全体を聞き、依存する質問は後のラウンドに回る（13問が約3ラウンドに収まるのが典型）。ラウンド内の質問形式は固定で、`❓` の後に番号とタイトル、本文、推奨回答を単独行で示す `➡️` 行が続き、番号で一括回答できる。もう半分の設計は事実と決定の分離: 環境で決着できる事実はエージェントがサブエージェントを派遣して自分で調べ（依存する質問だけが待つ）、決定は必ずユーザーが下し、エージェントが自分の決定に自分で答えたらスキルの破壊とされる。frontier が空になっても終了で…

### writing-for-agents — https://www.aihero.dev/skills-writing-for-agents
- 日付: Published: 2026-07-07T13:56:53.494Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "How to write skills and other documents agents read."
- 要旨: エージェントが読む文書（スキル、AGENTS.md／CLAUDE.md、spec、ランタイムプロンプト、README 等）の書き方の参照。形式は違っても書き方は同じで、狙いはエージェントが毎回同じプロセスを辿る予測可能性。既定の修正は「説明を足す」ではなく「削除」で、モデルが既に知っていることの説明行は no-op（コンテキストを食い振る舞いを変えない）として見つけて消す。旧名 writing-great-skills から v1.1 で改名（中身は元々スキル固有ではなかった。スキル固有の機構＝frontmatter、model-invoked／user-invoked の選択、router スキル等は連結ファイル `SKILL-MECHANICS.md` に分離）。中心概念は2つの予算: Context load（常時読み込まれる素材がエージェントのウィンドウに課すコスト）と Cognitive load（どの文書がいつ必要か…

### resolving-merge-conflicts — https://www.aihero.dev/skills-resolving-merge-conflicts
- 日付: Published: 2026-07-07T13:56:09.942Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Finish a merge or rebase conflict, hunk by hunk."
- **状態: Archived。ページ冒頭に「This skill was removed from the plugin in v1.3.0 and is no longer maintained. Nothing replaces it」と明記され、ページは参考として残されているのみ。** これが /skills 索引に掲載されず「27 skills」となる理由である（本ページを含む個別ページは28件あるが、現行カタログの現役スキルは27件）。
- 要旨: 進行中の git merge／rebase のコンフリクトを hunk ごとに処理し、プロジェクト自身のチェックを走らせてコミットで操作を完遂するスキル。コンフリクトをテキストの問題として扱うことを拒み、hunk に触る前に各側を一次情報（コミットメッセージ、PR、元の issue）まで遡って「2つのテキスト塊」ではなく「2つの意図」の間の選択として扱い、両立する場合は両方を保存する。両立しない場合は merge の明示された目的に合う側を選びトレードオフを名指しする。衝突を隠すための新挙動の捏造はせず、`--abort` は決して使わない（マージは必ず完遂したコミットで終わる）。防ぎたいのは `--ours`／`--theirs` 等の flag による解決（構文的には完璧でも意図して加えた変更を黙って落とす）である。チェック段の理由は、マージが「両ブランチを満たしどちらのテストも通らないコード」を最も生みやすい場所だから。並列作業については、ファイルをゾーニングして衝突を避ける工夫は概ね割に合わない（エージェントはコンフリクト処理が得意）が、大規模リファクタを先に着地させる規律は価値がある、とされる。依存なしの単独型で主フロー外。後継は無く、クリーンにマージされたのに壊れた場合は diagnosing-bugs の領域になる。

### wait-what — https://www.aihero.dev/skills-wait-what
- ページ内表示の日付: Published: 2026-08-05T10:17:46.869Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Ask the agent to say that again, in plain English."
- 要旨: エージェントのメッセージが理解できなかったときに打つと、直前の説明を re-pitch（言い直し）させるスキル。不足していた文脈を補い、平易な英語で、プロジェクトの `GLOSSARY.md` の語彙を使って言い直す。本体は3行のみで、それが設計そのもの（冗長さ対策のスキルが長大化するとモデルがその長さを真似て失敗する）。中心の leading word は **wait**: 「簡潔に」は出力への指示でモデルは言葉を切り詰めて余計に分かりにくくするが、「wait（待って、置いていかれた）」は聞き手の状態を名指しするため、エージェントは後戻りして説明し直す。人気の冗長対策（/tldr、/no-fluff 等）が全て出力を名指しして過剰修正を招くのに対し、聞き手を名指すことで「より短く」と「欠けた文脈の補充」を同時に得る、というのが全体の主張。言い直す対象は「直前のメッセージ」ではなく「that（置いていかれた内容全体）」で、どこ…

### ask-matt — https://www.aihero.dev/skills-ask-matt
- 日付: Published: 2026-07-07T13:55:12.918Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Find out which skill to use for the situation you are in."
- 要旨: このリポジトリのスキル群に対するルーター。置かれた状況（着手できないアイデア、流入するバグ報告の山、長くなったセッション等）を説明すると、合うスキルまたはスキルの列と、その列の中で人間の決定が座る位置を名指しして止まる。推薦するだけで、名指ししたスキルを起動したり grill したり spec を書いたりはしない（戻り値は「次に打つもの」）。インストール済みスキルの走査ではなく手書きの地図であり、自分のスキルや他作者のスキルへはルーティングしない。中心の leading word は **flow**（単一スキルではなくスキルを通る経路）で、経路は5種類: メインフロー（idea→ship。grill・spec・tickets・implement（チケットごと、または implement-spec で並列）・review・retro。分岐として prototype 迂回と、複数セッションに跨るときだけ価値がある spec-and…

### research — https://www.aihero.dev/skills-research
- 日付: Published: 2026-07-07T13:52:20.501Z / Updated: 2026-08-24T09:14:47.195Z
- 説明文: "Get a cited answer, read from primary sources."
- 要旨: 答えを所有する情報源を読んで質問に答え、引用付き Markdown ファイルをリポジトリに残すスキル。一次情報（公式文書、ソースコード、仕様、first-party API）のみから作業し、各主張をそれを所有する源まで遡るため、到達可能な公式文書があるのにブログの API 解説を繰り返すことはしない。会話内では答えず、成果物はファイル（置き場所はリポジトリ既存のノート規約に従い、無ければ適当な場所を選んで知らせる。1実行1ファイル）。読み取りは背景エージェントが走らせる（利用者は作業を続けられる。research は legwork の委譲であり思考の外注ではない、とされる）。grill-with-docs との線引きは戻り値の shelf life: research は短命な事実（今週時点のライブラリの認証方式等）を返し、ADR は保持する決定を記録する。wayfinder は直接呼ぶ唯一のスキルで、research tic…

## 変更履歴（changelog）

調査対象は8 URL。内訳は、ルート側2件と `/skills/` 配下6件で、**2組が同一内容の重複**だった（後述）。版の時系列は v1（2026-06-18）→ v1.1（2026-07-08）→ v1.2（2026-08-05）→ v1.3（2026-10-05）で、その前段に版番号なしの変更履歴が2件（2026-04-30、2026-05-11）ある。

### v1.3 — ルート側 https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md
- 版と日付: v1.3（ページ内 Published: 2026-10-05T10:57:45.922Z。本文は full changeset は v1.3.1 release と案内）。/skills 索引での表示日付は "Oct 5, 2026"。
- 変更点の骨子:
  - テーマは「コードを書くのは安くなったが読むのは安くなっていない」。3スキルが `in-progress/` から Engineering バケットへ卒業（/implement-spec、/pr、/retro＝メインフローの後半）、1スキル削除、1件のファイル改名が利用者の対応を要する。
  - **ファイル改名: `CONTEXT.md` → `GLOSSARY.md`、`CONTEXT-MAP.md` → `GLOSSARY-MAP.md`**（全スキルが新名のみを探す。`git mv` での移行手順付き。旧名は DDD の bounded context 由来だが曖昧で、ファイル実態も用語集に縮んでいたため。振る舞いの変更なし）。変更を受けるスキルとして domain-modeling、grill-with-docs、improve-codebase-architecture、setup-matt-pocock-skills、triage、tdd、diagnosing-bugs、ask-matt、codebase-design、wait-what、pr が列挙される。
  - /implement-spec: spec と tickets を task graph（blocking 関係）として読み、frontier チケットごとに実装サブエージェントを個別 worktree で起動し、merger が integration branch へ着地させ、完了後に code-review と fixer を回す。目標は PR ではなく integration branch。チケット処理の3方式（手動ループ／決定的ループ＝Sandcastle 等、推奨／エージェントループ＝本スキル）の比較付き。エージェントループは決定的ループより劣るが AFK 作業の入門として位置づけられる。
  - /pr（model-invoked）: PR 本文テンプレートの3節（Summary＝最小の視覚表現。Dex Horthy の `show-me` スキル由来で CREDITS.md に明記／Evidence＝before/after／Merge Danger＝one-way/two-way door と blast radius）。
  - /retro（user-invoked）: セッションを読み、エージェントの環境への変更を7つの観点（コードベースの navigability、自動チェック化の可否、レビュアー用コーディング標準、AGENTS.md の健全性、ツールのトークン経済、指示ファイルの no-op、情報アクセス）から深刻度順に提案。機械的違反は決定的チェック、判断事項のみ CODING_STANDARDS.md。自動化は明確に非推奨（false positive を直し続けてリポジトリを誤った方向へ運ぶため）。ask-matt ではメインフローの最終段および diagnosing-bugs の後段として案内されるようになった。
  - **削除: /resolving-merge-conflicts**。マージコンフリクト解決はスキルではなく harness の関心事であり、後継は無い。プラグイン・README・ask-matt から外れ、アーカイブ済み docs ページは残る。アップデートで消え残った場合は手動削除を案内。
  - スキル間呼び出しの文言変更: 「run the /grilling skill」ではなく `Call the Skill tool with "grilling"` と書く（散文での名前参照では確実に読み込まれないことが grill-with-docs の最も報告の多い問題の原因だった。harness 中立化も兼ねる）。user-invoked スキルは他スキルから呼べないため、setup-matt-pocock-skills が要る箇所ではユーザーに実行を促す文言に変更。
  - その他の修正: description 内の引用符なしコロンで YAML が壊れ `npx skills` に6スキル（to-spec、code-review、setup-matt-pocock-skills、writing-fragments、writing-shape、wait-what）がスキップされていた問題の修正、リポジトリ全体の em-dash 全廃（手作業で書き換え）、/grilling のラウンド内質問間の水平線、/domain-modeling の発動条件追加（コードベース用語の議論時、GLOSSARY.md・ADR 編集時）、/diagnosing-bugs が末尾で improve-codebase-architecture へ引き継ぐ段を廃止（Phase 6 は後片付けのみに）、/wait-what が GLOSSARY-MAP.md を辿るように。

### v1.3（重複） — /skills/ 配下 https://www.aihero.dev/skills/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md
- **ルート側 v1.3 と同一内容の重複であることを確認した。** タイトル、本文の全行（172行）、Description、Published（2026-10-05T10:57:45.922Z）まで一致する。内容は上記ルート側の記録を参照。

### v1.2 — /skills/ 配下 https://www.aihero.dev/skills/skills-changelog-v12-wait-what-writing-for-agents-claude-code-plugin-and-more
- 版と日付: v1.2（v1.2.0。本文 Published: 2026-08-05T15:43:10.190Z。/skills 索引での表示日付は "Aug 5, 2026"）。
- 変更点の骨子:
  - スキル群を **Claude Code プラグイン**として配布開始。全スキルに Codex 用メタデータ（各 SKILL.md の隣に `agents/openai.yaml` サイドカー。`policy.allow_implicit_invocation: false` が `disable-model-invocation: true` の Codex 相当で、user-invoked／model-invoked の分離が Codex でも成立するように）。`AGENTS.md` は `CLAUDE.md` への symlink。
  - ドキュメントサイト aihero.dev/skills が開設（各ページに Common questions と "It's working if" の節、用語の初出は AI Coding Dictionary へリンク）。
  - 新規3件（プラグインに対して新規）・改名1件・削除6件。
  - **改名: /writing-great-skills → /writing-for-agents**（alias なし。対象がスキルに限らずエージェントが消費する全ドキュメントへ広がったため）。構造変更として、GLOSSARY.md を SKILL.md へ統合、スキル固有の機構は SKILL-MECHANICS.md へ分離、本スキルは model-invoked 化。pruning 節に新概念 **cache**（環境が正である情報＝package.json のスクリプト等を文書に再記述したものはキャッシュであり、検索コストが高い場合にのみ load に値する）が追加。
  - **新規: /wait-what**（3行、user-invoked。モデルの冗長さへの1語の矯正。言い直しには ASD-STE100 と CONTEXT.md のユビキタス言語を使用）。
  - **卒業: /wizard** が `in-progress/` から Engineering バケットへ、かつ model-invoked 化（人間しかできない段に当たるとエージェントが自ら wizard を作る。発動の4分岐と「エージェントができる段では発動しない」非発動条件を description に明記）。
  - **卒業: /to-questionnaire** が `in-progress/` から Productivity バケットへ（wayfinder セッション中に、庭のオフィスについて妻へ聞く必要が生じた実話が開発動機として記されている。ask-matt では /grill-me の逆として位置づけ）。
  - **/grilling のラウンド制への移行**: 1問ずつから design tree／frontier ベースのラウンド制へ（13問が13ターン→約3ラウンド）。質問の固定形式（❓ Q番号・タイトル・本文、➡️ 推奨回答）が導入され、grill-me・grill-with-docs・triage も同じ方式に。1問ずつへの opt-out（グローバル CLAUDE.md への1行）は存続。一般化のため文言も変更（"this plan"→"this" 等）。
  - /prototype: logic 分岐の成果物がターミナルアプリから単一自己完結 HTML ファイルへ変更。使い捨ての扱いも変更され、削除ではなく `prototype/<name>` ブランチに runnable evidence として残し、実装 issue から context pointer で参照する。
  - /wayfinder: decision ticket という用語の導入と全面使用。research ticket は別セッションへ先送りせず、charting セッションが /research サブエージェントを並列起動してその場で燃焼させる方式に（1セッション1チケットの唯一の例外として明記）。
  - /ask-matt: phase boundaries の決定木を追加（continue → /clear → /handoff → subagent → /compact の5択を順序付きで。理拠は PHASE-BOUNDARIES.md に開示）。併せて /handoff の過大な売り込みの是正、/compact は既定だが木の最後であることの明記。context hygiene の逃げ道が /handoff から /compact へ変更、smart zone の目安が約120k→約150kトークンへ。/grilling と /resolving-merge-conflicts がルーターに欠けていたのを是正（当時。後者は v1.3 で削除）。
  - その他: /improve-codebase-architecture の Explore 段に YAGNI スコーピングフィルター（直近約20コミットを読み活発なパスへ偏らせる）、/setup-matt-pocock-skills の簡素化（triage ラベルは triage 同梱時のみ、外部 PR の可否は既定オフで質問自体を廃止、ローカルチケットは `.scratch/<feature>/issues/<NN>-<slug>.md` の1件1ファイル、spec ファイル名は `spec.md`）、/to-prd → /to-spec 改名の完了（出荷文面から PRD 表記を全廃）。
  - **削除6件**: うち4件は他スキルへの吸収（/ubiquitous-language → /domain-modeling、/design-an-interface → /codebase-design（design-it-twice は DESIGN-IT-TWICE.md として内包）、/qa → /triage と /to-tickets、/request-refactor-plan → /to-spec と /improve-codebase-architecture）。残り2件（/edit-article、/obsidian-vault）は作者個人用で `personal/` バケットごと削除。`skills/deprecated/` は空バケットとして残置、`skills/in-progress/` は beta channel として存続。

### v1.1 — /skills/ 配下 https://www.aihero.dev/skills/skills-changelog-v1-1-wayfinder-to-spec-to-tickets-grilling-improvements
- 版と日付: v1.1（本文 Published: 2026-07-08T14:13:51.609Z。/skills 索引での表示日付は "Jul 8, 2026"）。改名・統合を含むためインストーラ任せにせず `npx skills add mattpocock/skills` の再実行と旧スキルの残存確認が必要と案内。
- 変更点の骨子:
  - **改名: /to-prd → /to-spec**（作っていたのは PRD（製品そのものの記述）ではなく、より広い specification だったため。"spec" が全スイートの統一語に）。
  - **統合: /to-plan と /to-issues → /to-tickets**（"issues" は GitHub／Linear 寄りの用語で、概念は spec の下の tickets が一般形）。blockers を宣言する tracer-bullet 縦割りスライスという定義もこの時点で明示（ローカル版は当時ルートの `tickets.md` 単一ファイル形式だった。後の変更で1件1ファイル形式へ是正されている）。
  - grilling のバグ修正3点: ①複数質問を同時に出さない指導の明確化（理由の明示）、②確認ゲートの追加（"Do not enact the plan until I confirm we've reached a shared understanding"）、③自己 grilling の防止（Facts＝コードベース探索で得るもの／Decisions＝ユーザーが決めるもの、という leading words による区別の導入）。
  - メインフローの提示: grilling → spec 生成 → /to-tickets → /implement → /code-review という流れと、/implement スキル新設（「フローは何か」と聞かれ続けたため）、/code-review の2軸（Standards／Spec、各サブエージェント）＋Fowler のコードスメル約10種を呼び水にする手法（約10行の指導で大きな効果、との実験報告）。
  - **新規: /wayfinder**（1セッションに収まらない計画のための decision mapping。tracker 上の共有マップと blocking 関係付き decision ticket。ticket 類型は Research／Grilling／Prototype／Task。grill-with-docs を多くの場面で置き換える想定と当時は書かれている）。
  - 支援スキル2件の追加: /research（背景エージェント、一次情報、Markdown ファイル出力）、/prototype の model-invoked 化（logic／UI の2類型）。
  - /tdd の参照専用化: 段ごとの確認を求める方式をやめ参照資料に徹し、**refactor をループから外して code-review 段へ移した**（Red → Green → Refactor（ループ外））。

### v1 — /skills/ 配下 https://www.aihero.dev/skills/skills-changelog-v1-announcement
- 版と日付: v1（v1.0。本文 Published: 2026-06-18T11:43:30.135Z。/skills 索引での表示日付は "Jun 18, 2026"）。当時、ダウンロード数420万超・GitHub stars 13.5万超と記されている。
- 変更点の骨子:
  - 最大の構造変更は **`disable-model-invocation: true` の全面導入によるスキル説明文のトークンコスト63%削減**。共有部品の抽出とセットで行われ、/grilling（コアのインタビューループ）が model-invoked のまま残ることで他スキルから共有でき、/grill-with-docs は「/grilling セッションを /domain-modeling を使って実行せよ」という1行＋簡単な frontmatter に縮んだ。
  - **user-invoked／model-invoked の分類法の確立**。engineering の model-invoked は当時 /diagnosing-bugs、/tdd、/domain-modeling、/codebase-design、/grilling の5件のみと列挙される。
  - **新規: /writing-great-skills**（/write-a-skill の後継。6〜7時間をかけた作成、GLOSSARY.md 同梱。no-op、sprawl、sediment、premature completion、leading words 等の概念。後の v1.2 で /writing-for-agents へ改名）。
  - **新規: /ask-matt**（user-invoked スキルの増加による認知負荷への対処としてのルーター。メインフロー、handoff パターン、複数セッション構築に PRD が要るかの判断、context hygiene、on-ramp、/improve-codebase-architecture によるコードベース健全化までを記載）。
  - その他: /diagnose → /diagnosing-bugs への改名、/resolving-merge-conflicts の新規追加（当時。v1.3 で削除）、/codebase-design と /domain-modeling の独立スキル化、/caveman と /zoom-out の非推奨化（削除）。

### 版番号なし（2026-05-11） — /skills/ 配下 https://www.aihero.dev/skills/skills-changelog-handoff-prototype-review-and-writing
- 日付: 本文 Published: 2026-05-11T10:38:47.822Z（/skills 索引での表示は "May 11, 2026"、タイトル "Skills Changelog: /handoff, /prototype, /review and /writing"）。版番号の表記なし。
- 変更点の骨子:
  - **新規2件: /handoff と /prototype**。/handoff は現在の会話を別エージェントが引き継ぐ handoff 文書（一時ファイル、文脈の要約＋セッションの vibe／意図＋次エージェント向けのスキル提案）へ圧縮するスキルで、代表パターンは fire and forget（セッション途中でバグ修正エージェントを起動）と DIY sub-agent（計画中に渡して戻る）。生産性セクション配置。/prototype は設計決定を事前に洗い出す使い捨てプロトタイプで、当時は UI バリエーション案と、複雑な状態機械向けの対話的ターミナルアプリ（後の版で HTML 形式へ変更）の2方向。
  - /grill-with-docs の修正: 付帯情報を XML タグ（`<supporting-info>`）で包み「音量」を下げ、質問より実装を急ぐ問題を是正。
  - /to-prd と /to-issues が付けるラベルを `needs-triage` から `ready-for-agent-triage` へ変更（自作 issue は追加 triage 不要という扱い）。
  - 開発中の予告: 執筆用3部スキル（fragments／beats／shape。後の writing-fragments／writing-shape につながる系譜）と、2つの並列サブエージェント（標準遵守／元 issue・PRD への忠実度）による review スキル（後の /code-review）＋リポジトリからコーディング標準を抽出する別スキル。

### 版番号なし（2026-04-30） — ルート側 https://www.aihero.dev/skills-changelog-ubiquitous-language-grill-with-docs
- 日付: 本文 Published: 2026-04-30T10:36:43.176Z（/skills 索引での表示は "Apr 30, 2026"、タイトル "Skills Changelog: Ubiquitous Language -> /grill-with-docs"）。版番号の表記なし。当時、skills repo は 46.6k stars と記されている。本ページは変更履歴を動画形式で定期発信する旨の宣言を含む。
- 変更点の骨子:
  - リポジトリ構造のカテゴリ化: Productivity Skills／Engineering Skills／Misc Skills／Deprecated／Personal Skills（misc と deprecated は無視してよいと案内。後の版のバケット構成の前身）。
  - **/ubiquitous-language の非推奨化と /grill-with-docs への統合**: 成果物は `ubiquitous-language.md` ではなく `context.md`（当時の名称。後の v1.3 で GLOSSARY.md へ）になり、grilling とドキュメント化が1段に統合され、複数の bounded context（DDD）に対応。/grill-me は無変更で再配置のみ（Productivity フォルダ。コードベース向けが grill-with-docs、汎用が grill-me という対比表付き）。
  - /grill-with-docs への ADR 導入（作成条件の3条件＝覆しにくい・文脈なしでは驚く・実質的なトレードオフ、がこの時点で提示されている）。
  - /improve-codebase-architecture の大幅アップグレード: アーキテクチャ議論のための完全な言語定義（Module／Interface／Implementation 等の精密な用語。後の codebase-design の語彙の前身）。
  - **tracker 非依存化と /setup-matt-pocock-skills の新設**: 従来 GitHub Issues 前提だった engineering スキル（/to-issues 等）が任意の issue tracker で動くようになり、リポジトリごとの設定（tracker の場所、triage ラベル、ドメイン文書パス）は CLAUDE.md へ足場として生成される（当時の記述。現行は `docs/agents/` 配下）。
  - /diagnose（当時の名称）の紹介: フィードバックループ構築→再現→順位付き仮説→計装→修正、という手順（AI が段階を先走る問題は調整中と明記）。
  - /triage の紹介: 自分が作っていない issue のための状態機械（category: bug／enhancement、state: needs-triage／needs-info／ready-for-agent／ready-for-human／wontfix、各 issue に category と state をちょうど1つずつ）。

### 版番号なし（2026-04-30、重複） — /skills/ 配下 https://www.aihero.dev/skills/skills-changelog-ubiquitous-language-grill-with-docs
- **ルート側（2026-04-30）と同一内容の重複であることを確認した。** タイトル、本文の全行（187行）、Description、Published（2026-04-30T10:36:43.176Z）まで一致する（本文中のリンク番号付けのみレンダリング差異）。内容は上記ルート側の記録を参照。

## 重複のまとめ

- 変更履歴8 URL のうち、内容が重複する組は2組:
  1. v1.3: ルート側 `skills-changelog-v13-implement-spec-pr-retro-and-glossary-md` と `/skills/` 配下 `skills/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md` は同一内容（タイトル・本文・Published 一致）。
  2. 2026-04-30 Ubiquitous Language: ルート側 `skills-changelog-ubiquitous-language-grill-with-docs` と `/skills/` 配下 `skills/skills-changelog-ubiquitous-language-grill-with-docs` は同一内容（タイトル・本文・Published 一致）。
- よって変更履歴の実質件数は 8 URL 中 6 件（v1.3、v1.2、v1.1、v1、2026-05-11、2026-04-30）。
- /skills 索引ページの「What changed recently」欄に並ぶのは6件で、上記の実質6件と一致する（ルート側の重複 URL は索引には現れない）。
