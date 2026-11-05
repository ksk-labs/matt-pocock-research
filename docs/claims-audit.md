# 主張の監査：Matt Pocock 調査

作成日: 2026-11-04（材料は `docs/timeline.md` と `data/sources.json`、棚卸し `docs/non-x-inventory.md`。この監査では新規の裏付け取得は行っていない。材料が増えたら再分類する。2026-11-05 に X 遡行 2026 年 1 月分の統合で #6〜#9 を追加し、同日の深掘り第1チャンク（AI Hero とスキルの精読）で #3 を解決し #10〜#16 を追加し、同日の統合バッチ2（X 遡行の第3・第4パスと第三者出演の情報源統合）で #17〜#21 を追加し、同日の統合バッチ3（X 遡行 1 月分の最終パス）で #22〜#30 を追加した）

## 目的

時系列記録（timeline）に含まれる検証可能な事実の主張（所属・役職・在籍時期、日付、件数などの数字、公開物の存在と内容）を抽出し、主張ごとに裏付けの状態を分類する。意見・教育観などの価値判断は対象外とする。材料の中に無いことは裏付けとして数えない。

## 分類の定義

- **独立裏付けあり**: 本人以外の独立した情報源（番組・会議・媒体の公式記録、プラットフォームのメタデータ、原典リポジトリの実物など）でも確認できる。
- **本人申告のみ**: 根拠が本人の発言・自己紹介・本人のリポジトリ記述だけであり、独立した確認が材料内に無い。
- **第三者情報のみ**: 根拠が番組側の要約・説明文や第三者の記述だけであり、本人の一次発言も独立した公式記録も材料内に無い。
- **矛盾・揺れあり**: 材料の中で、同じ対象について食い違う数字・日付・時期が併存する。
- **検証不能**: 材料だけでは真偽を判定できない（未取得・未確認であることが材料自体に明記されている場合を含む）。

## 監査表

| # | 主張の要約 | timeline の日付・見出し | 根拠の情報源 id | 裏付けの状態 | 判定理由 | 今後検証するなら何を確認するか |
|---|---|---|---|---|---|---|
| 1 | AI Hero の前に Total TypeScript を作り、XState コアチームと Vercel の developer advocate を務めた | （timeline 未掲載。経歴の背景として棚卸し段階で確認） | aihero-site | 本人申告のみ | 根拠は AI Hero の本人の自己紹介のみ | Vercel／XState 側の公式記録や当時の媒体記事（格付け2）で確認する |
| 2 | mattpocock/skills は 2026-02-03 に作成され、スター 312,103（2026-11-04 時点） | 2026-02-03: mattpocock/skills を公開した | github-mattpocock-skills | 独立裏付けあり | 作成日とスター数は GitHub のプラットフォームメタデータで確認できる | 時点が変われば GitHub API で再取得する |
| 3 | 公開スキルの件数は27件である | （timeline 未掲載） | aihero-site、github-mattpocock-skills、aihero-skills-index | 独立裏付けあり | 2026-11-05 の精読で確定。リポジトリのルート README の Reference 節の掲載27件（engineering 20＋productivity 7）と .claude-plugin/plugin.json の skills 配列27件が完全一致し、/skills 索引の表示「27 skills」と掲載実数27件も一致した。39件はリポジトリ内の SKILL.md 総数であり、27は安定版として配布・掲載される集合の数である（oq-006 解決。詳細は docs/deep-aihero-skills.md の照合結果） | 時点が変われば、README の Reference 節と plugin.json の配列で再照合する |
| 4 | YouTube 本人チャンネルの動画は144件である | （timeline 未掲載。棚卸しの件数） | youtube-mattpocockuk | 独立裏付けあり | チャンネルページと youtubei 継続取得で videoId の重複なし件数を実測した（動画タブのみ。Shorts／ライブは oq-001） | 深掘りでタブ別に再実測する |
| 5 | Total TypeScript のコース売上は250万ドル超である | （timeline 未掲載） | pragmatic-engineer-ai-skills | 第三者情報のみ | Pragmatic Engineer 側の紹介文の記述であり、本人の一次発言の確認は未実施。timeline には載せない | 本人の発言（インタビュー音声・記事）で確認する |
| 6 | AFK で回すための自分の改変は、成功に足る文脈の与え方、AFK Ralph と HOTL Ralph の区別、PRD 形式であり、多段階計画は終わった | 2026-01-02: Ralph ループの試行を始め、設計の要旨を X で相次いで述べた | x-ralph-modifications-2026-01-02 | 本人申告のみ | 根拠は本人の投稿のみであり、Geoffrey Huntley の当初の構想（原典）は材料内に無い | Huntley 側の Ralph の原典（記事・リポジトリ）を取得し、改変点の差分を確認する |
| 7 | Ralph ループの入力は git status、progress.txt、ユーザーストーリー形式の TODO リストの3つであり、完了時は特殊トークンを出力させるか最大反復回数（10回程度）で制約する | 2026-01-02: Ralph ループの試行を始め、設計の要旨を X で相次いで述べた | x-ralph-loop-inputs-2026-01-02、x-ralph-completion-token-2026-01-02 | 本人申告のみ | 本人の返信のみが根拠。実際の設定・プロンプトの公開物は材料内に無い | 後日公開されたプロンプトとセットアップ（AI Hero の記事・動画、リポジトリ）で照合する |
| 8 | 機能ごとに新しいコンテキストウィンドウを使い、各エージェントが追記する claude-progress.txt を保つ運用をしている | 2026-01-02: Ralph ループの試行を始め、設計の要旨を X で相次いで述べた | x-ralph-fresh-context-2026-01-02 | 本人申告のみ | 本人の返信のみが根拠。同日の別の返信で Anthropic の記事『Effective harnesses for long-running agents』を出典として挙げており（台帳 ID 2006983684050792833、展開 URL は未確認）、方法の一部は第三者資料に由来する可能性がある | Anthropic の当該記事を取得し、進捗ファイル方式との対応を確認する |
| 9 | 2026-01-14 は HITL Ralph、1月15日はほぼ AFK で回し、良いコードが得られた。プロンプトとセットアップはほぼ公開できる状態になった | 2026-01-15: Ralph の HITL／AFK 実践を報告した | x-ralph-hitl-afk-practice-2026-01-15 | 本人申告のみ | 実践報告と成果の評価は本人の投稿のみであり、成果物そのものは材料内に無い | 公開されたセットアップ（記事・リポジトリ）と成果物で照合する |
| 10 | 合意形成の方法論の中核は grilling であり、設計木の分岐を1つずつ質問で解消し、コードで答えられる問いはコードベース探索で代替する | 2026-03-16: 「毎日使う5つのスキル」で主フローを提示した／2026-03-23: /grill-me スキルの拡散を記事で報告した／2026-05-05: grill-with-docs の解説記事を公開した | github-skills-grilling、github-skills-grill-me、github-skills-grill-with-docs、aihero-grill-with-docs、aihero-my-grill-me-skill-has-gone-viral | 独立裏付けあり | 方法論の実体はリポジトリの SKILL.md 実物で確認でき、記事側の説明と一致する（方法論の表明自体が主題であり、効果の主張とは区別する） | 効果の主張（生産性等）として扱う場合は、第三者の実践報告で別途照合する |
| 11 | TDD の規則は、水平スライスでテストを一括生成せず「1テスト→1実装」の縦切りで進め、良いテストは公開インターフェース越しの振る舞いを記述する、ことである | 2026-02-10: TDD スキルの紹介記事を公開した | github-skills-tdd、aihero-skill-test-driven-development-claude-code | 独立裏付けあり | SKILL.md 実物の手順（red→green、tracer bullet、1サイクル1テスト）と記事の説明が一致する | 効果の主張として扱う場合は第三者の実践報告で照合する |
| 12 | コードベース設計の主張は、深いモジュール（deep modules）を目指し、浅いモジュールを統合・削除・インターフェース背後への隠蔽で改善することである | 2026-03-16: 「毎日使う5つのスキル」で主フローを提示した | github-skills-improve-codebase-architecture、github-skills-codebase-design、aihero-5-agent-skills-i-use-every-day | 独立裏付けあり | 2つの SKILL.md 実物（診断と用語集）と記事のフロー説明が一致する。基盤概念は John Ousterhout『A Philosophy of Software Design』の deep modules であり、スキル側も出典として明記している | 概念の原典側の定義との差異を精読する場合は Ousterhout の原典で照合する |
| 13 | Sandcastle は、AI コーディングエージェントを隔離サンドボックス内で自律実行させるための TypeScript ライブラリであり、複数プロバイダ（bwrap／Seatbelt、Docker／Podman、E2B／Modal 等）と複数エージェント（Claude Code、Codex、Pi、Copilot、Cursor、OpenCode）に対応する | 2026-03-17: mattpocock/sandcastle を公開した | aihero-sandcastle-docs、github-mattpocock-sandcastle | 独立裏付けあり | 位置づけと対応範囲は公式ドキュメント15件と README の実物で確認できる（機能の存在自体が主題） | 実際の動作（実行可否・制限）までは未検証。必要なら導入して実測する |
| 14 | AI Coding Dictionary は71項目からなり、ubiquitous language、feedback loop、ralph の項目は存在しない | 2026-09-24: AI Coding Dictionary の現行版（71項目）を確認した | aihero-ai-coding-dictionary | 独立裏付けあり | 索引ページの掲載71件を全件確認し、サイトマップの辞典 URL 71件と一致。不在の3語は索引に無く、想定 URL への直接アクセスも 404 であった | 項目の追加・削除は月次の確認で再実測する |
| 15 | AI Hero ニュースレターの購読者数は135,400超である | （timeline 未掲載） | aihero-newsletter | 本人申告のみ | 根拠は /newsletter ページの表示のみであり、配信基盤側の公開記録等の独立した確認は無い | 購読者数の第三者記録は通常得られないため、表示の変化を月次で追うにとどめる |
| 16 | Discord コミュニティは有料コース／コホートの付帯特典である | （timeline 未掲載） | aihero-newsletter、aihero-cohort-software-factories | 本人申告のみ | 複数の販売ページが「private AI Hero Discord」や専用チャンネルを特典として掲げているが、コミュニティの内部は未確認であり、無料登録での参加可否も未確認（oq-010 へ分離） | コース受講者等の第三者の公開記述が得られれば照合する |
| 17 | 「11 Tips For AI Coding With Ralph Wiggum」の記事が 2026-01-08 に AI Hero で公開され、同日に X で完成が告知された | 2026-01-08: X で 11 Tips の完成を告知し、X 記事「Getting Started With Ralph」を公開した | x-ralph-11-tips-announce-2026-01-08、aihero-tips-for-ai-coding-with-ralph-wiggum | 独立裏付けあり | 記事の実物は AI Hero に存在し 2026-11-05 に精読済みで、X の告知と対応する。ただし「3,000語」という分量は本人の申告であり、語数は実測していない | 語数まで裏付ける場合は記事本文の語数を実測する |
| 18 | Plan Mode は AI コーディングを本当に機能させる基礎である | 2026-01-09: X 記事「Why You Think AI Coding Sucks (just use plan mode)」を公開した | x-article-plan-mode-2026-01-09、x-plan-mode-quote-2026-01-09 | 本人申告のみ | 根拠は本人の X 記事と自己引用のみであり、方法論の効果の独立した検証は材料内に無い | plan mode スキルの実物（mattpocock/skills）と第三者の実践報告で照合する |
| 19 | 全てを先に計画して仕様を LLM に渡す進め方はウォーターフォールの罠であり、一部の問いはコードの中でしか答えが出ない | 2026-01-10: ウォーターフォールの罠への戒めと JIT Documentation の着想を述べた | x-waterfall-warning-2026-01-10、x-jit-documentation-2026-01-10 | 本人申告のみ | 方法論上の立場表明であり、根拠は本人の投稿のみ。PRD を先に用意する進め方（#7）との使い分けの説明は、この時点の材料には無い | 後日の記事・スキルで、計画先行の進め方との使い分けがどう説明されるか確認する |
| 20 | 進捗の受け渡しは progress.txt を廃し、直近10件のコミットメッセージをエージェントへ流す方式へ移せる | 2026-01-23: progress.txt をやめる実験案と、エージェント CLI の比較を尋ねる投稿をした | x-progress-txt-commits-experiment-2026-01-23 | 本人申告のみ | 実験案の表明段階であり、実験の結果や方式の確定は材料内に無い。従来方式（#7、#8 の progress.txt／claude-progress.txt）への変更候補である | 後の投稿・記事で実験結果と方式の確定を確認する |
| 21 | 発信は「数秒でダウンロードして使える有用な小ネタ」中心に再編する | 2026-01-14: 発信の再編を宣言し、ソフトウェア開発の現在の姿を示した | x-content-refocus-2026-01-14 | 本人申告のみ | 方針の表明であり、根拠は本人の投稿（編集済み）のみ | 後の発信実績（スキルの公開、記事の形式）で表明どおりか照合する |
| 22 | Anthropic の Ralph プラグインは使うべきでない（単一セッションで文脈が蓄積し再固定されず、タスクごとに文脈ウィンドウを消去して LLM を smart zone に保つという Ralph の目的を損なう） | 2026-01-11: Anthropic の Ralph プラグインへの疑念を示した／2026-01-23: Anthropic の Ralph プラグインを批判し、上位スキルの重要性を論じた | x-ralph-plugin-skepticism-quote-2026-01-11、x-ralph-plugin-criticism-2026-01-23 | 本人申告のみ | 根拠は本人の投稿（1月23日は記事へのリンク付き）のみであり、プラグインの実物との照合は材料内に無い | プラグインの実物（Anthropic の公開物）と、リンク先の記事（aihero.dev/s/9tdgRM の遷移先）を取得して照合する |
| 23 | 悪い AGENTS.md はエージェントを悪化させトークンを浪費する。整理用のプロンプトで保守できる | 2026-01-19: AGENTS.md の保守を説き、Cursor を離れる理由を述べ、ニュースレター再設計を告知した | x-bad-agents-md-2026-01-19 | 本人申告のみ | 投稿が根拠。リンク先として示された完全ガイドの記事自体は精読済み（aihero-a-complete-guide-to-agents-md）だが、効果（悪化・浪費）の検証は材料内に無い | 第三者の実践報告や、ガイドのプロンプトの実物で照合する |
| 24 | PRD にはユーザーストーリーを極めて詳細な番号付きリストで書き（JSON から markdown へ移行）、プロンプトで Ralph に最小の tracer bullet を選ばせる | 2026-01-21: Ralph の Q&A を開き、PRD の書き方、pre-commit フック、HITL／AFK の受け渡しを述べた | x-prd-markdown-tracer-bullet-2026-01-21 | 本人申告のみ | Q&A スレッド内の本人の返信のみが根拠。PRD スキルの実物へのリンクは同スレッドで示されたが（x-ralph-qa-skill-link-2026-01-21）、内容の照合は未実施 | リンク先の SKILL.md 実物を取得し、PRD の形式指定と照合する |
| 25 | progress.txt を消す事故の再発防止には pre-commit フックでスクリプトを置くのが有効であり、2026年は pre-commit フックの年になる | 2026-01-21: Ralph の Q&A を開き、PRD の書き方、pre-commit フック、HITL／AFK の受け渡しを述べた | x-precommit-hooks-year-2026-01-21 | 本人申告のみ | 自身の返信を引用した本人の表明のみであり、フックの実物は材料内に無い | 後の公開物（リポジトリ・記事）でフックの実例を確認する |
| 26 | 完了マーカー（promise COMPLETE）は作業の後ではなく前に出力させると一貫した緩和が得られる | 2026-01-25: 完了マーカーを前に出す工夫を述べた | x-completion-marker-first-2026-01-25 | 本人申告のみ | 返信での工夫の表明のみで、効果の測定は材料内に無い。従来方式（#7 の完了時の特殊トークン）への変更である | 後のセットアップ公開物で、この方式の採用が続いているか確認する |
| 27 | サブエージェントの使いすぎはトークンを浪費する。主エージェントに文脈が足りるなら主エージェントを使い、特化が要るならスキルを使い、タスクごとの特化サブエージェントの乱立は避ける（Explore は例外的に有用） | 2026-01-27: サブエージェントの使い分けと node_modules/.skills 構想を述べた | x-subagent-overuse-2026-01-27、x-subagent-specialization-reply-2026-01-27 | 本人申告のみ | 本人の投稿・返信のみが根拠であり、トークン消費の実測は材料内に無い | 彼のスキル群（mattpocock/skills）の設計と、第三者の実践報告で照合する |
| 28 | Cursor を離れる理由は WSL での90秒の読み込み、多行編集の不具合、不要なサイドバー等であり、Claude が全部の仕事をするならエディタの良し悪しは重要でない | 2026-01-19: AGENTS.md の保守を説き、Cursor を離れる理由を述べ、ニュースレター再設計を告知した | x-leaving-cursor-2026-01-19 | 本人申告のみ | 理由の列挙は本人の投稿のみであり、不具合の再現確認は材料内に無い | Cursor 側の公開情報（既知の問題・修正履歴）で照合する |
| 29 | node_modules/.skills（各パッケージが、そのパッケージと版に対応する文書を .skills に追加する仕組み）は実現すべき構想であり、攻撃経路だという指摘には「自分のマシンでコードを実行するほうが遥かに危険で、そちらは既に対策済みだ」と反論した | 2026-01-27: サブエージェントの使い分けと node_modules/.skills 構想を述べた／2026-01-29: AI SDK 速習コースの v6 更新とフラッシュセールを告知し、.skills 構想への指摘に反論した | x-node-modules-skills-idea-2026-01-27、x-node-modules-skills-security-reply-2026-01-29 | 本人申告のみ | 構想の表明と反論は本人の投稿のみであり、実装の実在は材料内に無い | npm やパッケージ側の動向、実装の公開があれば確認する |
| 30 | TDD を上手くやるのはほぼ趣味の良さの問題であり、人間は実装にも、どのテストを実行するかの判断にも関与すべきである。テストを書く前提なら、所要時間が延びるとは限らない | 2026-01-28: TDD とテストをめぐる見解を相次いで述べた | x-tdd-taste-2026-01-28、x-testing-time-reply-2026-01-28 | 本人申告のみ | 返信での見解表明のみ。TDD スキルの規則（#11）とは別に、運用上の判断基準を示したもの | TDD スキルの改訂や後の記事で、この判断基準がどう扱われるか確認する |
