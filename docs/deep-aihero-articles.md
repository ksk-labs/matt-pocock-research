# 深掘り第1チャンク：AI Hero 記事の精読記録

親記録は docs/deep-aihero-skills.md（概要・件数・照合結果）。実施日は 2026-11-05。日付の規則: 記事の日付はページ内に表示される公開日（Published）を正とし、表示が無いものは未確認と記録した。サイトマップの lastmod は使っていない。要旨はすべて日本語で自分の言葉で書き、記事本文の長い引用はしていない。

## 第1部 記事の精読記録

### 1-1. 2025年10月〜2026年の記事（29件）

## https://www.aihero.dev/how-to-kill-the-bloat-in-claude-codes-system-prompt
- date: 2026-07-07
- title: How To Kill The Bloat In Claude Code's System Prompt
- substantive: true
- gist: Claude Code の毎ターンのリクエストにはツール定義やスキルカタログ等の見えないペイロードが含まれ課金されるため、まず /context と HTTP プロキシで中身と大きいツールを可視化すべきだと主張する。その上で disableBundledSkills や disableWorkflows 等のフラグと permissions.deny のベアなツール名で不要な定義自体を除去し、数万トークン削減できるとする。削減対象は自分の利用実態に合わせて選ぶべきで、多エージェント等で使う機構は残すよう注意する。
- links: [https://gist.github.com]

## https://www.aihero.dev/learn-anything-with-my-teach-skill
- date: 2026-06-08
- title: Learn Anything With My /teach Skill
- substantive: true
- gist: /teach スキルは Claude を個人教師化し、学習者の使命・レベル・成功像を聞き取ってから質の高いリソースに基づく対話型レッスンを生成する仕組みだと紹介する。MISSION.md や RESOURCES.md、用語集、レッスン、学習記録をプロジェクト内に残し、進捗を踏まえて次回レッスンを作り続ける。導入手順として mattpocock/skills からスキルを入れる方法を具体的に示す。
- links: [https://github.com, https://nodejs.org]

## https://www.aihero.dev/things-people-get-wrong-with-grill-me-and-grill-with-docs
- date: 2026-05-25
- title: 9 Things People Get Wrong With /grill-me and /grill-with-docs
- substantive: true
- gist: grill 系スキルは計画力を代替せず補助するもので、低忠実度な問いはその場で詰め、高忠実度な問いはプロトタイプへハンドオフすべきだと説く。スコープが大きいとコンテキストの dumb zone に入り質が落ちるため小さく分割し、受動的にならず対話を操縦し、決定が詰まったコンテキストを捨てず PRD 等へ引き継ぐべきだとする。計画にはパラメトリック知識が要るため賢いモデルを使い、複数セッション並行も有効だとする。
- links: []

## https://www.aihero.dev/how-to-improve-your-llm-powered-app
- date: 2025-03-24
- title: 17 Techniques For Improving Your LLM-Powered App
- substantive: true
- gist: LLM アプリ改善は evals というフィードバックループ改善とシステム性能改善の二本柱であり、複雑さの階段を安く単純な手法から試すべきだと整理する。プロンプト改善、役割付与、XML タグ、構造化出力、CoT、few-shot、温度、ツール呼び出し、チェーン、RAG とチャンキング、エージェントループ、並列化、評価者最適化、ルーティング、ファインチューニングまで17手法を単純な順に解説する。新技術は evals で検証し単純さを基準に採否を決めるべきだと結ぶ。
- links: [https://docs.anthropic.com, https://platform.openai.com, https://sdk.vercel.ai, https://www.anthropic.com, https://www.pinecone.io, https://research.trychroma.com, https://help.openai.com]

## https://www.aihero.dev/grill-with-docs
- date: 2026-05-05
- title: grill-with-docs: Align Before You Build
- substantive: true
- gist: /grill-with-docs は計画について relentlessly インタビューしつつ、確定した用語を即座に GLOSSARY.md へ、3条件を満たす不可逆で驚きのあるトレードオフ決定のみを ADR へ書き出す stateful なスキルだと説明する。単一セッションで収まる変更向けであり、大規模なら wayfinder を使い分け、依存する grilling と domain-modeling が読み込まれないとファイルが書かれない等の既知の不具合も明示する。多くの決定は会話にしか残らないため to-spec へ同会話で渡す運用を推奨する。
- links: []

## https://www.aihero.dev/burn-through-your-backlog-with-my-triage-skill
- date: 2026-05-05
- title: triage: Turn Backlog Mess Into Agent-Ready Work
- substantive: true
- gist: /triage は自分が作ったチケットではなく外部から来た issue 専用の入口で、カテゴリ1つと状態1つ（needs-triage 等5状態）の状態機械で各件を agent-ready なブリーフ、報告者への質問、理由付きクローズのいずれかへ振り分けると説明する。再現確認、既実装チェック、過去の却下を記録する .out-of-scope/ チェックを grilling 前に行い、ブリーフはファイルパスでなく型や振る舞いで耐久的に書くとする。ラベル未作成等の既知の不具合や状態不足の要望も未出荷として正直に記す。
- links: [https://github.com]

## https://www.aihero.dev/my-grill-me-skill-has-gone-viral
- date: 2026-03-23
- title: My 'Grill Me' Skill Went Viral
- substantive: true
- gist: /grill-me は計画のあらゆる側面を relentlessly インタビューし設計木の分岐を1つずつ解消する数行のスキルであり、コードで答えられる問いはコードベース探索で代替し、各問いに推奨回答を添えることで「yes」で進められるよう高速化したと紹介する。初期の要件発見＝ラバーダッキングとして有効で、コーディング以外（次に作るコース決め等）にも転用でき、45分ほどのセッションで文脈豊かな合意が得られるとする。
- links: [https://github.com]

## https://www.aihero.dev/real-world-feature-build-with-claude-code
- date: 2026-03-20
- title: Real-world feature build with Claude Code: every step explained
- substantive: true
- gist: 自身のコース動画管理アプリ（React Router、1200超コミット）での実作業を無編集で見せる動画の紹介記事。grill-me での構想、PRD 作成と issue 分解、自律 Ralph ループによる実装、QA ループまで全工程を示し、ghost lesson と real lesson の扱いを効率化し ghost course にも広げる機能を題材とする。宣伝色はあるが本人の実ワークフロー提示が中心である。
- links: []

## https://www.aihero.dev/5-agent-skills-i-use-every-day
- date: 2026-03-16
- title: 5 Agent Skills I Use Every Day
- substantive: true
- gist: 記憶を持たないエージェント群に良い仕事をさせる鍵は厳密なプロセスの符号化であり、自身はスキル群でそれを実現して品質が大きく上がったと主張する。中核は grill-me で合意形成し、to-spec で仕様化し、to-tickets で tracer bullet 的な縦切りチケットに分解し、TDD スキルで red-green-refactor を強制し、improve-codebase-architecture で深いモジュール化を進める流れである。スキルは短くても正しい言葉を選べば強力だと強調する。
- links: [https://github.com]

## https://www.aihero.dev/my-7-phases-of-ai-development
- date: 2026-03-16
- title: My 7 Phases Of AI Development
- substantive: true
- gist: AI 開発の成功パターンを Idea、Research（任意）、Prototype（任意）、PRD、Kanban Board、Execution、QA の7フェーズに整理する。外部依存は research.md にキャッシュして新鮮なコンテキストのエージェントでも再探索を省き、PRD は到達状態を書き、Kanban で並列化可能なチケットに割って Ralph 等で実行し、QA で人間が検証してチケットを回し続けるとする。手法（Ralph、GSD、Spec Kit）に依らない共通骨格だと位置づける。
- links: [https://github.com, https://linear.app]

## https://www.aihero.dev/my-claude-code-cohort-a-teaser
- date: 2026-03-11
- title: My Claude Code Cohort - A Teaser
- substantive: true
- gist: 2週間コホート「Claude Code for Real Engineers」の予告で、LLM の制約とサブエージェント理解から始め、探索、steering（AGENTS.md と Skills）、多フェーズ計画と tracer bullets、フィードバックループと TDD、自律 Ralph と GitHub バックログ連携、人間参加が要る研究・試作・QA までを体系として教えると紹介する。各要素が相互に補強し合う完全なシステムとして設計したという本人のカリキュラム主張を含む。
- links: []

## https://www.aihero.dev/ways-ai-coding-has-rewired-my-brain
- date: 2026-03-11
- title: 9 Ways AI Coding Has Rewired My Brain
- substantive: true
- gist: ソフトウェアを100% AI 寄与で書くようになって思考が変わった9点を挙げる。テスト境界を引き上げて統合テストと即時フィードバック（pre-commit、CI、型）を回すこと、UI は捨てルートで複数案を試作すること、深い grey-box モジュールと Effect の services で境界を設計すること、自分の作業プロセス自体を自動化対象として捉えること、ドキュメント腐敗を避け just-in-time 生成に任せること等である。認知負荷の軽減も利点とする。
- links: [https://x.com, https://effect.website]

## https://www.aihero.dev/how-to-make-codebases-ai-agents-love
- date: 2026-02-26
- title: How To Make Codebases AI Agents Love
- substantive: true
- gist: エージェントは記憶のない新人であり、プロンプトや AGENTS.md よりコードベース自体が最大の影響を持つため、浅いモジュールの網ではなく深いモジュールで設計すべきだと主張する。単純なインターフェースの背後に実装を隠す grey box モジュールとし、インターフェースは人間が所有し実装は AI に委ね、テストで正直さを担保すれば、7〜8個の塊だけを人間が把握すれば済むとする。良い設計は人間にも AI にも効く古典だと結ぶ。
- links: []

## https://www.aihero.dev/how-to-use-claude-code-hooks-to-enforce-the-right-cli
- date: 2026-02-25
- title: How To Use Claude Code Hooks To Enforce The Right CLI
- substantive: true
- gist: pnpm を使わせる等の CLI 強制を CLAUDE.md に書くのは instruction budget の無駄で非決定的であり、PreToolUse フックで決定的に遮断すべきだと説く。フックは Bash 呼び出し前に JSON を受け取り、誤コマンドなら exit 2 でブロックして理由を Claude に返し、正しいコマンドで再試行させる。既存の CLAUDE.md の指示のうち決定的にできるものだけをフック化するよう Claude 自身に依頼するプロンプトも提示する。
- links: []

## https://www.aihero.dev/never-run-claude-init
- date: 2026-02-24
- title: Never Run Claude /init
- substantive: true
- gist: /init が自動生成する CLAUDE.md はトークンを燃やし、instruction budget（数百件程度）を浪費し、すぐ陳腐化してエージェントを誤導するので実行せず、生成物は消すべきだと強く主張する。コマンド一覧やアーキテクチャ記述はソースから発見可能であり、ファイルシステム自体が正本のドキュメントだとする。舵取りは必要な時だけ読まれる skills に置き、CLAUDE.md は発見不能かつ全体に関わる情報だけ（自身は WSL の6語のみ）に絞るべきだとする。
- links: [https://arxiv.org]

## https://www.aihero.dev/this-hook-stops-claude-code-running-dangerous-git-commands
- date: 2026-02-10
- title: This Hook Stops Claude Code Running Dangerous Git Commands
- substantive: true
- gist: Docker Sandbox は実行場所は隔離してもプロジェクト内の破壊的 git 操作は止められないため、PreToolUse フックで git push、reset --hard、clean -f、branch -D 等をデフォルトで遮断する git-guardrails スキルを紹介する。ブロックは「常に禁止」ではなく安全な初期値としてカスタマイズ可能で、フックが理由を返すことで Claude が制約を理解して適応すると説明する。mattpocock/skills から導入できる。
- links: [https://docs.docker.com]

## https://www.aihero.dev/skill-test-driven-development-claude-code
- date: 2026-02-10
- title: My Skill Makes Claude Code GREAT At TDD
- substantive: true
- gist: LLM は水平スライスでテストを一括生成しがちで、想像上の振る舞いやモックを検証する不誠実なテストになると指摘し、TDD スキルで「1テスト→1実装」の縦切りを強制すると紹介する。良いテストは公開インターフェース越しに観測可能な振る舞いを仕様のように記述しリファクタに耐えるものとし、計画段階でインターフェース変更、重要振る舞い、深いモジュール設計を問うことが品質を上げるとする。信頼できるテストができれば実装委任も信頼できると結ぶ。
- links: []

## https://www.aihero.dev/why-the-anthropic-ralph-plugin-sucks
- date: 2026-01-22
- title: Why the Anthropic Ralph plugin sucks (use a bash loop instead)
- substantive: true
- gist: Anthropic 公式 Ralph プラグインは単一セッション内で停止フックによりループするためコンテキストが蓄積し、40%付近から始まる dumb zone に入ることが保証されてしまい、Ralph が効く理由自体を壊すと批判する。本来の bash ループは反復ごとに新鮮なコンテキストで開始し、PRD と progress と git 履歴から状態を復元するため常に smart zone で働けるとする。単純な bash ループを使うべきだと結論する。
- links: []

## https://www.aihero.dev/tracer-bullets
- date: 2026-01-22
- title: Tracer Bullets: Keeping AI Slop Under Control
- substantive: true
- gist: AI は一気に完成品を作ろうとして前提検証なしに層を積み、大きな手戻り＝slop を生むため、Pragmatic Programmer の tracer bullets、すなわち全層を貫く小さな end-to-end スライスを先に作って即テストしフィードバックを得るべきだと説く。Ralph ループや build-feature スキルに入れる具体的なプロンプト文も提示する。古典的手法はコンテキスト制約のある AI では一層不可欠だと強調する。
- links: []

## https://www.aihero.dev/heres-how-to-stream-claude-code-with-afk-ralph
- date: 2026-01-22
- title: Here's How To Stream Claude Code With AFK Ralph
- substantive: true
- gist: AFK Ralph で --print を使うと出力が流れず画面が空白になる問題に対し、--output-format stream-json と jq フィルタを組み合わせて助手テキストだけをリアルタイム表示しつつ、最終結果を一時ファイルから取り出して COMPLETE 判定も両立させるスクリプトを提示する。grep で JSON 行だけを通し tee で保存するデータフローを解説し、Claude Code 本体に同機能が入れば不要になる暫定策だと明言する。OpenCode には既にあるとも述べる。
- links: []

## https://www.aihero.dev/a-complete-guide-to-agents-md
- date: 2026-01-18
- title: A Complete Guide To AGENTS.md
- substantive: true
- gist: AGENTS.md はエージェントへの常時読み込み設定であり、失敗のたびに規則を足す循環と自動生成で肥大化し、instruction budget と鮮度の問題を起こすため、理想は可能な限り小さいことだと説く。ルートに残すのはプロジェクトの一文説明、パッケージマネージャ、非標準なビルド／型チェックコマンド程度とし、残りは別ファイルや入れ子の AGENTS.md、skills への progressive disclosure で逃がすべきだとする。リファクタ用プロンプトも提示する。
- links: [https://www.humanlayer.dev, https://github.com]

## https://www.aihero.dev/essential-ai-coding-feedback-loops-for-type-script-projects
- date: 2026-01-16
- title: Essential AI Coding Feedback Loops For TypeScript Projects
- substantive: true
- gist: AFK を含む AI コーディングではエージェントが自律的に検証できるフィードバックループが必須であり、TypeScript の typecheck、Vitest のテスト、Husky の pre-commit、lint-staged＋Prettier 等を package.json とフックに組み込む具体策を示す。失敗すればコミットが止まりエラーがエージェントに返るため、反復を嫌わない AI には特に強力だとする。dev サーバーへアクセスさせてフロントエンドを確認させる方法にも触れる。
- links: [https://www.typescriptlang.org, https://vitest.dev, https://typicode.github.io, https://github.com, https://prettier.io, https://eslint.org, https://www.youtube.com]

## https://www.aihero.dev/my-agents-md-file-for-building-plans-you-actually-read
- date: 2026-01-13
- title: My AGENTS.md file for building plans you actually read
- substantive: true
- gist: コードを直接書かせず Plan→Execute→Test→Commit の計画ループを回すことが AI を信頼できる相棒に変えるとし、自身の CLAUDE.md／AGENTS.md の計画モード規則を紹介する。規則は「計画は極めて簡潔に、文法を犠牲にしてでも concision を優先する」「各計画の末尾に未解決の質問一覧を出す」の2点で、冗長な計画を読める actionable な文書に変えるという。追記用シェルスクリプトも提示する。
- links: []

## https://www.aihero.dev/plan-mode-introduction
- date: 2026-01-09
- title: An Introduction To Plan Mode
- substantive: true
- gist: plan mode はコードを書く前に要件を反復しコードベース探索でコンテキストを prime する基礎手法だと解説し、小さな修正でも使うべきだとする一方、冒頭の追記で現在は質問が少なく結論を急ぐ plan mode をやめ grill-with-docs に移行したと本人が考えの変化を明示する。音声入力の活用、計画を簡潔にし未解決質問を末尾に置く AGENTS.md の工夫、長期的な技能投資としての価値も述べる。中核の考え「書く前に合意する」は今も保持するとする。
- links: [https://docs.anthropic.com, https://wisprflow.ai, https://superwhisper.com, https://agents.md]

## https://www.aihero.dev/getting-started-with-ralph
- date: 2026-01-08
- title: Getting Started With Ralph
- substantive: true
- gist: Ralph は同じプロンプトをループで回し、エージェントが PRD から次のタスクを自ら選んで1件だけ実装・コミットし progress を更新する手法だとし、初回構築を手順化する。Claude Code と Docker Sandbox の導入、plan mode で PRD.md と progress.txt を作ること、まず human-in-the-loop の ralph-once.sh で慣れてから反復上限と COMPLETE 合言葉を持つ AFK ループへ進むことを示す。タスク源や出力形式を差し替える応用（GitHub Issues、Linear、beads、カバレッジ改善ループ等）にも触れる。
- links: [https://ghuntley.com, https://docs.anthropic.com, https://docs.docker.com, https://www.npmjs.com, https://linear.app, https://github.com]

## https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum
- date: 2026-01-08
- title: 11 Tips For AI Coding With Ralph Wiggum
- substantive: true
- gist: Ralph を実践するための11の 팁を体系化する。HITL から始めて AFK へ進むこと、完了定義と PRD（JSON の passes 形式含む）を明確にすること、progress.txt と git 履歴で記憶を外部化すること、型・テスト・lint 等のフィードバックループをコミット条件にすること、小さなステップ、リスクの高い統合やアーキテクチャを先に倒すこと、品質基準を明示しエントロピーと戦うこと、Docker Sandbox で隔離すること、費用観、タスク源やループ種別のカスタマイズである。良い工学は人間にも AI にも共通だと強調する。
- links: [https://code.claude.com, https://github.com, https://opencode.ai, https://openai.com, https://ghuntley.com, https://linear.app, https://www.anthropic.com, https://www.typescriptlang.org, https://eslint.org, https://research.trychroma.com, https://agents.md, https://docs.docker.com, https://git-scm.com]

## https://www.aihero.dev/evalite-v1-preview
- date: 2025-11-28
- title: Evalite v1 Preview: Fast Evals, Built-in Scorers
- substantive: true
- gist: Evalite v1（ベータ）は毎回自作していた scorer を10種の本番向け組み込みで置き換えるリリースだと紹介する。exactMatch 等の決定的 scorer、faithfulness 等の RAG 向け LLM-as-judge、toolCallAccuracy や noiseSensitivity を組み合わせて0〜1で集計できるとする。既定のインメモリ保存で導入摩擦を下げ、Vercel AI SDK モデルを wrap してトレースとキャッシュを自動化し watch を高速化したこと、.env 自動読み込みや UI 改善も挙げる。
- links: [https://v1.evalite.dev, https://sdk.vercel.ai, https://github.com]

## https://www.aihero.dev/personal-software-is-insane-in-the-age-of-ai-u2hx2
- date: 2025-11-17
- title: Personal software is INSANE in the age of AI
- substantive: true
- gist: 自身のコース動画管理という個人用ソフトウェアを例に、AI 時代は自分専用に最適化された bespoke な個人ソフトウェアが強力だと主張する。文字起こしやテキスト生成、形式変換といった grunt work は AI に任せ、思考や判断は絶対に委譲せず人間がレビューすべきだと線引きする。汎用 AI ツールは自分の文脈を知らないため日常では弱く、既存ワークフローに深く組み込んだシステムこそ未来だという賭けを述べる。
- links: []

## https://www.aihero.dev/creating-the-perfect-claude-code-status-line
- date: 2025-10-28
- title: Creating The Perfect Claude Code Status Line
- substantive: true
- gist: 理想の Claude Code ステータスラインとして、作業リポジトリの相対パス、ブランチ、staged／unstaged／untracked 数、そして最も重要なコンテキスト使用率（%）を常時表示する構成を提示し、設定手順を全スクリプト付きで示す。コンテキストが増えるほど AI の質が落ちるため使用率を常に見て60%程度で止める判断に使い、リポジトリと Git 状態の表示は作業場所の誤りを防ぐとする。ccstatusline と自作 wrapper の組み合わせで実現する。
- links: []

### 1-2. 2025年1月〜9月の記事（39件）

## https://www.aihero.dev/what-is-an-agent
- date: 2025-09-30
- title: What Is An Agent?
- substantive: true
- gist: Anthropic の整理を引いて、ワークフローは開発者が手順と停止条件をコードで決める方式、エージェントは LLM 自身がツール選択と停止を決める方式だと区別する。手順が明確な反復タスクでは予測可能なワークフローの方が良い結果を出すことが多く、著者はエージェントよりワークフローに期待すると明言する点で、単なる定義解説を超えた本人の立場表明になっている。
- links: [https://www.anthropic.com]

## https://www.aihero.dev/what-are-tools
- date: 2025-09-30
- title: What Are Tools?
- substantive: false
- gist: ツールはシステムプロンプト内に名前・説明・JSON Schema のパラメータとして定義され、LLM がツールコールというメッセージを返し、アプリ側が実行して結果を返すという一連の流れを説明する入門記事である。仕組みの概念解説が中心で、本人の方法論や設計判断の主張は含まれないため substantive は false とした。
- links: []

## https://www.aihero.dev/what-is-the-context-window
- date: 2025-09-30
- title: What Is The Context Window?
- substantive: true
- gist: コンテキストウィンドウは入力と出力トークンの合計であり、モデルごとに上限があることを説明する。その上で、ウィンドウが大きいほど中間の情報が注目されにくい lost in the middle が強まるため、大きな上限を額面通り評価せず、投入トークンを少なく保つ方が良い結果になると主張しており、モデル評価への本人の指針を含む。
- links: []

## https://www.aihero.dev/messages-system-prompts-and-reasoning-tokens
- date: 2025-09-30
- title: Messages, System Prompts and Reasoning Tokens
- substantive: false
- gist: ユーザー／アシスタント／システムというメッセージの種類、システムプロンプトがユーザー指示より優先されやすいこと、推論トークンやファイル、ツールコールがメッセージの部品として含まれることを概説する入門記事である。プロトコルの基礎説明に留まり、本人の主張や方法論は示されていないため false とした。
- links: []

## https://www.aihero.dev/what-are-tokens
- date: 2025-09-30
- title: What Are Tokens?
- substantive: false
- gist: トークンはテキストを数値化した単位であり、符号化と復号、語彙サイズが大きいほど分割数が減って効率が上がること、珍しい語は細かく割れることを、小さなコーパスの例で説明する。課金が入出力トークン基準である点にも触れるが、内容は基礎概念の解説で本人の方法論的主張はないため false とした。
- links: [https://tiktokenizer.vercel.app]

## https://www.aihero.dev/securing-your-ai-app-with-guardrails
- date: 2025-09-11
- title: Securing your AI App with Guardrails
- substantive: true
- gist: AI SDK を使い、高速な小モデルに会話履歴を渡して安全かどうかを 1 トークン（0/1）で判定させるガードレールの実装パターンを示す。本文処理を始める前に検証を挟む設計に加え、この高速判定を高性能モデルと高速モデルへのルーティングやコスト削減にも転用できると著者自身が用途拡張を提案しており、設計判断の主張を含むため true とした。
- links: []

## https://www.aihero.dev/streaming-in-next-question-suggestions-with-the-ai-sdk
- date: 2025-08-24
- title: Streaming In 'Next Question Suggestions' With Vercel's AI SDK
- substantive: false
- gist: AI SDK の createUIMessageStream で初回応答のストリームと、streamObject で生成する次の質問候補のストリームを 1 本に合成し、カスタムデータパートとして型安全にフロントへ流す実装手順を解説する。手順中心のチュートリアルで、設計判断に関する本人の主張は乏しいため false とした。
- links: []

## https://www.aihero.dev/what-is-an-ai-engineer
- date: 2025-03-26
- title: What Is An AI Engineer?
- substantive: true
- gist: Latent Space の記事を土台に、AI エンジニアはモデルを作る ML エンジニアではなく、API 経由で AI を使うアプリケーションを作るソフトウェア開発者だと定義する。高度な数学や基盤モデル構築は不要で、必要なのはソフトウェア工学の基礎と評価やコストを含めた本番システム構築であり、単なるプロンプト書きではないと役割の実質を主張している。
- links: [https://www.latent.space, https://x.com]

## https://www.aihero.dev/the-ai-engineer-mindset
- date: 2025-03-24
- title: The AI Engineer Mindset
- substantive: true
- gist: LLM アプリは決定的システムではなく確率的システムであり、デモが動く段階は雰囲気だけに頼る谷に過ぎないと説く。本番化には具体数値で測れる成功基準を先に定義し、ユーザーの反応をデータとして集めて評価の仕組みで継続改善する文化が必要だという、著者の方法論そのものを述べた記事である。
- links: [https://docs.anthropic.com]

## https://www.aihero.dev/implementing-anthropics-think-tool-in-typescript
- date: 2025-03-21
- title: Implementing Anthropic's "think" Tool In TypeScript
- substantive: false
- gist: Anthropic の研究に基づき、副作用を持たず思考内容をコンテキストに残すだけの think ツールを、AI SDK の streamText に数行で実装する手順を示す。複雑な推論や長いツール連鎖で有効という根拠は Anthropic 側の主張の引用であり、著者独自の方法論ではないため false とした。
- links: [https://www.anthropic.com]

## https://www.aihero.dev/what-are-llms-used-for
- date: 2025-03-18
- title: What Can You Use LLM's For?
- substantive: true
- gist: LLM の主用途を、非構造化データの構造化や分類のように人を雇うと高くつく作業と、質問応答やエージェントのように決定的システムでは複雑すぎる作業の 2 つに整理する。その上で、決定的に作れるものは決定的に作るべきであり、決定的システムを既定の選択にすべきだという強い原則を本人の判断として提示している。
- links: [https://www.reddit.com, https://devin.ai]

## https://www.aihero.dev/how-to-choose-an-llm
- date: 2025-03-17
- title: 5 Questions To Ask Before Choosing An LLM
- substantive: true
- gist: モデル選定を、オープンかクローズドか、コスト、レイテンシ、性能、コンテキストウィンドウの 5 つの観点で繰り返し行う判断だと枠組み化する。ベンチマークやリーダーボードは初期指標に過ぎず、最終的には自分のアプリと自前の評価（evals）で測るしかないこと、まずは第三者 API から始めることを著者の推奨として述べている。
- links: [https://huggingface.co, https://lmarena.ai, https://www.helicone.ai]

## https://www.aihero.dev/what-is-an-llm
- date: 2025-03-17
- title: What Is An LLM?
- substantive: false
- gist: LLM を大量テキストを圧縮したパラメータの集まりと捉え、推論、サンプリング戦略、トークン化、事前学習と事後学習の違いを初学者向けに概説する。深掘りは Karpathy の動画や Anthropic の研究へ委ねる構成の入門解説であり、本人の方法論的主張は含まれないため false とした。
- links: [https://bbycroft.net, https://tiktokenizer.vercel.app, https://www.youtube.com, https://www.anthropic.com]

## https://www.aihero.dev/connect-claude-code-to-github
- date: 2025-03-13
- title: Connect Claude Code To A GitHub MCP Server
- substantive: false
- gist: Claude Code に GitHub の MCP サーバーを claude mcp add で接続し、個人アクセストークンを環境変数で渡すまでの手順を 9 ステップで示すデモ記事である。手順のみで設計判断や本人の主張は述べられていないため false とした。
- links: [https://docs.anthropic.com, https://github.com]

## https://www.aihero.dev/publish-your-mcp-server-to-npm
- date: 2025-03-12
- title: Publish Your MCP Server To NPM
- substantive: false
- gist: 単一ファイルの MCP サーバーに shebang を付け、package.json の bin フィールドと tsconfig を整えて npm publish し、利用者が npx で即実行できる形で配布する手順を解説する。配布のしやすさは MCP の設計上の利点だと触れるものの、本文は手順チュートリアルが中心のため false とした。
- links: [https://nodejs.org, https://www.totaltypescript.com, https://docs.npmjs.com]

## https://www.aihero.dev/the-problem-with-mcp-stateful-server
- date: 2025-03-12
- title: The Problem With MCP: Stateful Servers
- substantive: true
- gist: HTTP 型 MCP サーバーがトランスポートをメモリに保持する状態あり設計だと、複数クライアントやサーバーレス環境で破綻すると問題を指摘する。状態を Redis のような外部ストアへ逃がして無状態化する方式を本番向けの推奨としつつ、そもそもクライアント側に状態を持たせる設計にできなかったのかというプロトコル設計への疑問も提示している。
- links: [https://github.com]

## https://www.aihero.dev/logging-a-huge-mcp-footgun
- date: 2025-03-12
- title: Logging: A Huge MCP Footgun
- substantive: true
- gist: stdio トランスポートでは標準出力が MCP 通信そのものに使われるため、console.log がプロトコルを壊しクライアントを落としうる落とし穴を警告する。対策として SSE を使うか、著者の推奨であるファイルへ書く専用ロガーを用いるべきだとし、stderr 利用の可能性にも触れる、実務上の設計判断を含む記事である。
- links: [https://modelcontextprotocol.io]

## https://www.aihero.dev/using-mcp-prompts
- date: 2025-03-10
- title: Using MCP Prompts
- substantive: false
- gist: MCP サーバーはツールだけでなくプロンプトも提供でき、プロンプト置き場として使えることを示す。著者自身が口述原稿の清書に使う cleanTranscription プロンプトを server.prompt で登録し、Claude Code からスラッシュコマンドとして呼ぶ手順が中心である。自身のテンプレートの紹介はあるが、方法論や設計判断の主張は中心ではないため false とした。
- links: []

## https://www.aihero.dev/how-does-the-model-context-protocol-work
- date: 2025-03-10
- title: How Does The Model Context Protocol Work?
- substantive: false
- gist: MCP の構成を、ホストが複数のクライアントを持ち、各クライアントが 1 つのサーバーと接続する形として説明する。トランスポートは stdio と HTTP の SSE であり、通信は JSON-RPC 2.0 形式の要求と応答で行われることを、ツール一覧取得とツール呼び出しの例で示す。プロトコルの基礎解説が中心で、本人の主張や方法論は含まれないため false とした。
- links: [https://modelcontextprotocol.io]

## https://www.aihero.dev/mcp-server-from-a-single-typescript-file
- date: 2025-03-07
- title: Serving MCP Servers Over stdout
- substantive: false
- gist: McpServer に getWeather ツールを定義し、StdioServerTransport で接続することで、ビルド工程なしの単一 TypeScript ファイルで MCP サーバーを作る最簡の手順を示す。Claude Code へは npx tsx でファイルを実行する形で登録する。任意の TypeScript 関数をホストへつなげる利点への言及はあるが、手順チュートリアルが中心のため false とした。
- links: []

## https://www.aihero.dev/storm-generate-high-quality-articles-based-on-real-research
- date: 2025-02-04
- title: STORM: Generate High-Quality Articles Based On Real Research
- substantive: true
- gist: 実調査に基づく高品質な記事生成を目指す論文 STORM を紹介する短い記事である。記事生成という題材自体への関心がなくても、複雑な AI ワークフローの優れた実例として読む価値があり、より良いワークフロー構築の参考になるという著者自身の評価と推薦を述べているため true とした。なおページ本文は導入部のみで、詳細は図と動画側に委ねられている。
- links: [https://arxiv.org]

## https://www.aihero.dev/google-agents-whitepaper-review
- date: 2025-01-28
- title: Google's Introduction To Agents Is GREAT
- substantive: true
- gist: Google のエージェント入門ホワイトペーパーを、用語定義の優れた入門として高く評価し、エージェント、ツール、オーケストレーション層の定義を要約する。一方で extensions と functions の区別については、一般的な語に概念をぶら下げる命名は分かりにくく、自分はその定義を採用しないだろうと批判的に述べており、本人の判断を含むため true とした。
- links: [https://www.kaggle.com]

## https://www.aihero.dev/what-is-the-ai-sdk
- date: 2025-01-17
- title: What Is Vercel's AI SDK?
- substantive: false
- gist: プロバイダごとに API が異なり、モデルを替えると接着コードの書き直しが必要になる問題に対し、AI SDK が統一 API で仲介することを概説する。Core、UI、RSC の 3 部構成、ストリーミング、構造化出力、ツール呼び出し、エージェント的流れといった基本要素を紹介する入門記事である。製品概要の説明が中心で、本人の方法論的主張は乏しいため false とした。
- links: []

## https://www.aihero.dev/agents-with-vercel-ai-sdk
- date: 2025-01-15
- title: Build Your First Agent With Vercel's AI SDK
- substantive: false
- gist: ツール結果に LLM が反応し続けるフィードバックループをエージェントと捉え、天気ツールを例に streamText で構築する手順を示す。既定では 1 ステップで止まることを steps で確認し、maxSteps を増やすことで複数ステップを回し、LLM 自身の停止と上限到達の 2 通りでループが終わることを説明する。無限大指定への注意はあるが、手順中心のチュートリアルのため false とした。
- links: []

## https://www.aihero.dev/generate-arrays-with-vercel-ai-sdk
- date: 2025-01-13
- title: Generate Arrays With Vercel's AI SDK
- substantive: false
- gist: Zod スキーマを generateObject に渡し、output を array に指定することで、スキーマに沿ったオブジェクトの配列を生成する方法を示す。例は英国風の偽ユーザー生成であり、スキーマの各項目に describe で文脈を与える点や、streamObject でも同様に流せる点に触れる。手順のみのチュートリアルのため false とした。
- links: [https://www.totaltypescript.com]

## https://www.aihero.dev/create-embeddings-with-vercel-ai-sdk
- date: 2025-01-08
- title: Create Embeddings With Vercel's AI SDK
- substantive: false
- gist: embedMany と embed で埋め込みを作り、値とベクトルの組を簡易的なベクトルデータベースとして保持する手順を示す。検索語とのコサイン類似度を cosineSimilarity で計算し類似順に並べることで、LLM へ再問い合わせせずに類似検索ができることを例証する。本番では pgvector 等を使うべき旨の注意はあるが、基礎手順の解説が中心のため false とした。
- links: []

## https://www.aihero.dev/structured-data-from-pdfs-with-vercel-ai-sdk
- date: 2025-01-08
- title: Extract Structured Data From PDF's With Vercel's AI SDK
- substantive: false
- gist: 請求書 PDF を messages 配列の file コンテンツとして渡し、Zod スキーマを指定した generateObject で合計金額や請求書番号等を構造化抽出する手順を示す。非構造化文書をデータベースに格納し検索可能にできる点が LLM の強力な用途だという導入はあるが、本文は既習のファイル渡しと構造化出力の組み合わせ手順が中心のため false とした。
- links: []

## https://www.aihero.dev/describe-images-with-vercel-ai-sdk
- date: 2025-01-08
- title: Build an Alt Text Generator With Vercel's AI SDK
- substantive: false
- gist: 画像ファイルを読み込んで Uint8Array として messages 配列の image パートで generateText に渡し、簡潔さや文字数上限を定めたシステムプロンプトで代替テキストを生成する手順を示す。ウェブ上の画像であれば URL を直接渡す近道も紹介する。手順のみのチュートリアルのため false とした。
- links: []

## https://www.aihero.dev/generate-enums-with-vercel-ai-sdk
- date: 2025-01-08
- title: Generate Enums With Vercel's AI SDK
- substantive: false
- gist: 分類は LLM の定番用途であり、generateObject に output として enum と候補値の配列を渡すことで、コメントを positive、negative、neutral のいずれか 1 つに分類する仕組みを作る手順を示す。感情分析の小さな実例の解説に留まり、本人の方法論的主張はないため false とした。
- links: []

## https://www.aihero.dev/streaming-objects-with-vercel-ai-sdk
- date: 2025-01-07
- title: Streaming Objects With Vercel's AI SDK
- substantive: false
- gist: 構造化出力を一括で待つのではなく生成途中で見せるため、generateObject を streamObject に替える手順を示す。partialObjectStream を非同期反復で受けて部分オブジェクトを逐次表示し、最終結果は object の解決を待って得る。利用者が進捗を見られる方が望ましいという所感はあるが、手順中心のため false とした。
- links: []

## https://www.aihero.dev/tool-calls-with-vercel-ai-sdk
- date: 2025-01-07
- title: Tool Calling With Vercel's AI SDK
- substantive: false
- gist: tool ヘルパーで説明、Zod による引数、execute 関数を持つ最小のツールを定義し、generateText に渡して呼び出させる手順を示す。デバッグ方法として、結果の steps から toolCalls と toolResults を取り出して呼び出し内容と結果を確認する方法も説明する。仕組みと手順の入門解説が中心のため false とした。
- links: []

## https://www.aihero.dev/structured-outputs-with-vercel-ai-sdk
- date: 2025-01-05
- title: Structured Outputs with Vercel's AI SDK
- substantive: false
- gist: テキストではなくオブジェクトを LLM から得る方法として、レシピの Zod スキーマを generateObject に渡す手順を示す。各項目への describe 付与や schemaName の指定でモデルへ意図を伝える工夫にも触れるが、内容は構造化出力の使い方のチュートリアルであり、本人の方法論的主張は含まれないため false とした。
- links: [https://www.totaltypescript.com]

## https://www.aihero.dev/use-local-models-with-vercel-ai-sdk
- date: 2025-01-05
- title: Use Local Models With Vercel's AI SDK
- substantive: false
- gist: createOpenAICompatible を使い、OpenAI 互換 API を公開する任意の URL のモデルへ AI SDK から接続する方法を示す。例は LM Studio の localhost エンドポイントであり、ローカルでは失敗時に即座に止まるよう maxRetries を 0 にする理由も説明する。接続手順のチュートリアルのため false とした。
- links: []

## https://www.aihero.dev/vercel-ai-sdk-messages-array
- date: 2025-01-05
- title: Working With Message Histories In Vercel's AI SDK
- substantive: false
- gist: CoreMessage の配列として会話履歴を表し、role と content の形、履歴が伸びていく仕組みを説明する。その上で Hono サーバーが履歴を受け取って generateText に渡し、次のメッセージを返す、サーバー側は無状態で履歴管理はクライアントが担う構成の実装例を示す。概念と手順の解説が中心のため false とした。
- links: []

## https://www.aihero.dev/swap-ai-models-with-vercel-ai-sdk
- date: 2025-01-05
- title: Hot-Swap AI Models With Vercel's AI SDK
- substantive: false
- gist: LanguageModel 型の引数としてモデルを受け取る ask 関数を作ることで、関数本体をモデルから切り離し、Anthropic でも OpenAI でも差し替えて呼べることを示す。この依存性注入の柔軟さが AI SDK の核となる売りの 1 つだという所感は述べられるが、本文は短い実演チュートリアルのため false とした。
- links: []

## https://www.aihero.dev/system-prompts-with-vercel-ai-sdk
- date: 2025-01-05
- title: Adding System Prompts With Vercel's AI SDK
- substantive: false
- gist: ユーザーの入力によらず AI の振る舞いを固定するために、generateText 等へ system プロパティを渡す方法を示す。例は要約役としての指示であり、内部的には role が system のメッセージが先頭に付くこと、messages 配列でも同じことができることを説明する。手順のみの入門記事のため false とした。
- links: []

## https://www.aihero.dev/streaming-text-with-vercel-ai-sdk
- date: 2025-01-05
- title: Streaming Text With Vercel's AI SDK
- substantive: false
- gist: テキストを一括で返す generateText に対し、streamText が返す textStream を非同期反復で受け取り、トークン単位で標準出力や UI へ流す手順を示す。全量が要る場合は text プロミスを待てばよい点にも触れる。手順のみのチュートリアルのため false とした。
- links: []

## https://www.aihero.dev/generate-text-with-vercel-ai-sdk
- date: 2025-01-03
- title: Generate Text With Vercel's AI SDK
- substantive: false
- gist: AI SDK の最も単純な構成として、ai パッケージの generateText にプロンプトとモデルを渡し、返却オブジェクトの text を得る手順を示す。モデルは Anthropic の Claude であり、別モデルへの差し替えも可能だとする。導入の最小例であり、本人の主張や方法論は含まれないため false とした。
- links: []

## https://www.aihero.dev/vercel-ai-sdk
- date: 2025-01-02
- title: Vercel's AI SDK Future-proofs Your AI Stack
- substantive: true
- gist: プロバイダごとに異なる API へ直接組むとラッパーコードが膨らみ、ベンダーロックインに陥るという問題を、ストリーミングの差異まで例示して論じる。統一 API を持つ AI SDK は AI 機能を作る際に最初に手にする道具の 1 つであり、AI Hero の基盤部品にする計画だという著者自身の採用方針を明言しており、単なる使い方解説を超えるため true とした。
- links: [https://sdk.vercel.ai, https://github.com]

### 1-3. 2024年の記事とランディングページ（14件）

注: 日付は各ページ内に表示された Published または Updated の日付を採用した。表示が無いページは「未確認」とした。サイトマップの lastmod は使用していない。

## https://www.aihero.dev/the-prompt-report
- date: 2024-12-28
- title: Here's 2024's best resource on prompt engineering
- substantive: true
- gist: プロンプトエンジニアリングの文献全体をメタ分析した The Prompt Report を、2024年最良のリソースとして紹介する短い記事である。その丁寧な分類法を評価し、Zero-Shot、Few-Shot、思考生成（Chain of Thought 系）などの技法の木構造を抜粋して示し、各節から個別論文へ辿れる点を出発点としての利点としている。
- links: [arxiv.org, x.com]

## https://www.aihero.dev/building-effective-agents
- date: 2024-12-27
- title: Anthropic thinks you should build agents like this
- substantive: true
- gist: 2024年12月に Anthropic が公開した Building Effective Agents の要約記事である。自律性の度合いでワークフローとエージェントを区別し、フレームワークを最初から使わず LLM API を直接使うことを勧める立場を紹介する。あわせてプロンプト連鎖、ルーティング、並列化、オーケストレーター・ワーカー、評価者・最適化者というワークフローの型と、環境からフィードバックを得ながらツールを使うループとしてのエージェント定義を整理している。
- links: [www.anthropic.com, langchain-ai.github.io, aws.amazon.com, rivet.ironcladapp.com, www.vellum.ai, sdk.vercel.ai]

## https://www.aihero.dev/evalite-an-early-preview
- date: 2024-12-02
- title: Evalite - an Early Preview
- substantive: false
- gist: TypeScript ネイティブでローカルファーストな LLM アプリ向けテストツールが無いという問題意識から、著者自身が Evalite を作っていることを告知する早期プレビューである。求める要件として、watch での eval 実行、トレース・スコア・入出力を見る UI、API キーのサインアップ不要を挙げ、基盤が Vitest であることを示す。本文は告知が中心で、コードやデモの詳細はテキストでは示されていない。
- links: []

## https://www.aihero.dev/three-types-of-evals
- date: 2024-11-26
- title: The Three Types Of Evals
- substantive: true
- gist: eval を決定的 eval、人間によるフィードバック、LLM-as-a-judge の3種類に整理する短い解説である。決定的 eval は合否を返す最も有用な種類とされ、Discord のボットが小文字で返信し始めるかを検査した例が挙がる。LLM による評価は autoevals のテンプレート等を例に、面白さの判定や2応答の比較、根拠文を与えた事実性チェックが可能だが、失敗は人間が見るべき合図という位置づけであり、長文生成など人間でしか評価できない領域も残るとする。
- links: [www.youtube.com, github.com]

## https://www.aihero.dev/anthropics-new-model-context-protocol-in-2-minutes~hc0tx
- date: 2024-11-25
- title: Anthropic's new Model Context Protocol In 2 Minutes
- substantive: true
- gist: Anthropic が公開した Model Context Protocol（MCP）を2分で読める分量で紹介する短い記事である。MCP は AI アシスタントをデータのあるシステムへ接続するオープン標準で、JSON-RPC を基にし、LLM が利用可能なツールを問い合わせて呼び出せる仕組みだと説明する。TypeScript と Python の SDK があり、自分のデータ源やカスタム動作のための MCP サーバーを作れるとしている。
- links: [www.anthropic.com]

## https://www.aihero.dev/2025-the-year-building-with-gen-ais-gets-boring~d53hd
- date: 2024-11-21
- title: 2025: The Year Building With GenAI's Gets Boring
- substantive: true
- gist: 生成 AI の未来は派手なユーザー向けチャットボットではなく、地味で日常的な実用性にあると論じるエッセイである。ユーザー向けは情報漏えいや評判リスクが大きいとし、バックエンドでの非構造データからの構造化抽出、要約、即時翻訳、埋め込みによる検索・推薦と再ランキングといった、利用者に AI を見せない用途を有望とする。ハイプサイクルを過ぎて通常の道具として組み込む段階に入るという見立てである。
- links: [en.wikipedia.org, www.lbc.co.uk, x.com]

## https://www.aihero.dev/what-are-evals
- date: 2024-11-18
- title: Your App Is Only As Good As Its Evals
- substantive: true
- gist: 確率的な LLM システムでは小さな変更でも全体の出力が変わりうるため、手作業の感触だけでは改善か改悪か判断できず、eval が AI エンジニアにとっての単体テストになると論じる長文解説である。事実性・文体・指示への忠実度のような質的指標はスコアで測る必要があり、決定的 eval、人間評価、LLM-as-a-judge の3種と、利用者のフィードバックから eval を増やしていくデータフライホイールを説明する。ツールとして Braintrust と、著者が保守するローカル実行型の Evalite（Vitest 基盤）を紹介し、data・task・scorers からスコアを返す eval のコード例も示す。
- links: [www.evalite.dev, v0.dev, vercel.com, braintrust.dev, vitest.dev, github.com]

## https://www.aihero.dev/llm-fundamentals
- date: 未確認
- title: LLM Fundamentals
- substantive: false
- gist: LLM の基礎を学ぶ無料の動画シリーズ（全5レッスン）のランディング／目次ページであり、ページ自体は各レッスンの題名と概要の列挙が中心である。内容は、システムプロンプトの働き、トークンと数値としての処理、コンテキストウィンドウを詰め込みすぎる弊害、ツールを増やしすぎると遅くなること、エージェントの定義と不要な場合、の5点である。ページ上部に Free と明示され、5レッスンすべてが無料シリーズとして並べられており、有料部分との切り分けは無い。
- links: []

## https://www.aihero.dev/ai-engineer-roadmap
- date: 未確認
- title: The AI Engineer Roadmap
- substantive: false
- gist: AI を使ったアプリ開発の入口となる無料シリーズ（全7レッスン）のランディング／目次ページであり、ページ自体は学習項目と各レッスンの概要の列挙が中心である。AI エンジニアの役割、LLM の用途と LLM 自体の基礎、モデル選定の5つの質問、成功指標と継続的改善を重視する AI エンジニアの考え方、eval の重要性、改善技法17種、という順序で構成される。修了後は Vercel AI SDK チュートリアルで実践へ進む導線が示され、図解 PDF への言及もある。ページ上部に Free と明示され、有料部分との切り分けは示されていない。
- links: []

## https://www.aihero.dev/model-context-protocol-tutorial
- date: 未確認
- title: Model Context Protocol Tutorial
- substantive: false
- gist: Anthropic の Model Context Protocol（MCP）のチュートリアルの導入ランディングページであり、取得できた本文は導入文のみで、レッスン一覧や本文の詳細は示されなかった。MCP を「AI の USB-C」と呼び、ユーザー向けアプリと強力な API を結ぶものとして位置づけ、Cursor と GitHub、Claude Desktop とメール等の接続例を挙げる。ゴールは MCP サーバーを出荷できるようになることとされ、コードと実行例は AI Hero の GitHub リポジトリへ誘導している。無料部分と有料部分の切り分けはページ本文からは分からない。
- links: [github.com]

## https://www.aihero.dev/vercel-ai-sdk-tutorial
- date: 未確認
- title: Vercel AI SDK Tutorial
- substantive: false
- gist: Vercel AI SDK のチュートリアルの導入ランディングページであり、取得できた本文は導入文と推薦コメントのみで、レッスン一覧や本文の詳細は示されなかった。著者が TypeScript と AI でエージェント、ワークフロー、スクリプトや CLI を作る中で AI SDK が LLM 利用時の痛点を解消するライブラリだったという経験を述べ、その全体像を案内するチュートリアルだと位置づける。AI SDK Core は JavaScript が動く場所ならどこでも使えるという汎用性が強調されている。無料部分と有料部分の切り分けはページ本文からは分からない。
- links: []

## https://www.aihero.dev/workshops/ai-coding-crash-course
- date: 未確認
- title: AI Coding Crash Course
- substantive: false
- gist: AI コーディングで制御を失う問題に対し、LLM とハーネス（Claude Code、Codex 等）の仕組みを理解して実工学の原則で使いこなすことを掲げる有料コースの販売ランディングページであり、レッスン本文そのものは含まれない。構成は約60レッスン・6セクションで、各レッスンに動画、詳細な文章ガイド、コマンドやプロンプト例、クイズが付くと説明される。扱う概念として smart zone／dumb zone、コンテキスト管理、compaction と handoff の使い分け、grilling による要件の明確化、AGENTS.md、skills、progressive disclosure、作業のセッション単位への分解、subagents などが列挙される。価格は通常299ドル、過去のコホート受講者は99ドルと明示され、自己ペースで登録直後から全編へアクセスできるとあり、無料で読める部分との切り分けはページからは分からない。
- links: [aihero.dev/faq]

## https://www.aihero.dev/workshops/ai-sdk-v6-crash-course
- date: 未確認
- title: AI SDK v6 Crash Course
- substantive: false
- gist: Vercel AI SDK v6（v5 からアップグレード）を使って TypeScript アプリへ本番品質の LLM 機能を組み込む有料系クラッシュコースの販売ランディングページであり、レッスン本文そのものは含まれない。構成は94本の動画、59のハンズオン演習、10モジュールで、学ぶ内容として LLM 基礎、エージェントやワークフロー等の設計パターン、計測やエラー処理、Eval-Driven-Development、AI SDK v6 の活用が挙がる。作る題材はチャットタイトル生成、生成・評価ワークフロー、ガードレール、安いモデルへ振り分けるルーター、ウェブ調査エージェントである。自己ペースで登録時に全10モジュールへ即時アクセスできるとあるが、価格と無料部分・有料部分の切り分けは取得したページ本文には示されていない。
- links: [fossa.com, ai-sdk.dev, langfuse.com, www.braintrust.dev]

## https://www.aihero.dev/workshops/ai-sdk-v6-crash-course/generating-objects-via-output~dkm2k
- date: 未確認
- title: Generating Objects via Output | AI SDK v6 Crash Course
- substantive: true
- gist: AI SDK v6 Crash Course の中の1レッスンページの実例で、URL はワークショップ配下にレッスンのスラッグと接尾辞（~dkm2k）を持つ形であり、この形でコース内の個別レッスンが独立ページとして公開されていることが分かる。内容は演習形式で粒度が細かく、架空の惑星の物語を streamText で流した後、generateText に Output.object と Zod スキーマを渡して事実を構造化オブジェクトとして取り出す手順を、コードブロック、TODO コメント、実行コマンド（pnpm run dev）と確認項目のチェックリストで示す。最後に generateObject を使う代替実装（任意課題）まで提示されており、レッスン本文だけで手順が完結する実質的な教材ページである。無料か有料か（受講者限定か）はページ本文からは分からない。
- links: [ai-sdk.dev, zod.dev]
