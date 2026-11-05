# 深掘り第1チャンク：AI Coding Dictionary と Sandcastle 文書の精読記録

親記録は docs/deep-aihero-skills.md（概要・件数・照合結果）。実施日は 2026-11-05。

## 第2部 AI Coding Dictionary と Sandcastle 文書

## 確認した範囲

### 辞典（AI Coding Dictionary）

- 索引ページ https://www.aihero.dev/ai-coding-dictionary を開き、掲載項目を数えたところ **71項目**（AI から Dark factory まで）であり、サイトマップ上の71件と **一致**した。
- **全71項目の定義は確認済み**。索引ページ自体が各項目の見出しと定義文を一覧表示する形式であり、全項目分の定義を索引で読み取ったうえで、本記録の各項目に日本語1文の要旨として記した。
- **主要項目は個別ページまで深読みした（13項目）**: Grilling、Handoff、Spec、Skill、Agent、Context window、Smart zone、Software factory、Harness、Design concept、Ticket、Subagent、AGENTS.md。これらには「補足の要点」を付けた。その他の58項目は索引掲載の定義までの確認である。
- 個別ページの URL は `https://www.aihero.dev/ai-coding-dictionary/<スラッグ>` の形式（例: grilling、context-window、agents-md）であり、深読みしたページで実際に確認した。
- **索引に無い語（重要）**: 課題で挙げられた ubiquitous-language 系、feedback loop 系、ralph 系の項目は、71項目の一覧の中に **存在しない**。試みに https://www.aihero.dev/ai-coding-dictionary/ubiquitous-language を直接開いたところ 404（ページなし）だった。つまり現行の辞典にはこれらの語は収録されていない（彼の方法論の他所での用語であり、辞典未収録として扱うべきである）。
- 到達できなかったページ: 上記の存在しない ubiquitous-language を除き、開こうとしたページはすべて到達できた。なお取得途中でブラウザ基盤のレート制限（429）が一時発生したが、間隔を空けて再取得し、対象ページはすべて確認できた。

### Sandcastle 文書

- 索引 https://www.aihero.dev/sandcastle と配下 **15件すべて** を開いた: getting-started、core-concepts、sandbox-providers、branch-strategies、agent-providers、agent-sessions、prompts、iterations、structured-output、hooks、run-logs、init、run、cli、glossary。到達できなかった文書はない。
- 長い文書（sandbox-providers、run など）は冒頭から主題と仕様の骨格が分かる範囲を中心に読み、要点を2〜3文にまとめた。

### Sandcastle の位置づけ（索引・getting-started・core-concepts より）

Sandcastle は、Claude Code や Codex のような AI コーディングエージェントを統制（オーケストレーション）するための **TypeScript ライブラリ**（`npm install --save-dev @ai-hero/sandcastle`）。各エージェントを隔離されたサンドボックス（コンテナ、VM、OS のプロセスサンドボックス）の中で動かすことで、放置して任せられるようにするのが目的である。呼び出しは `run()` 1回で、エージェントの成果コミットがどのブランチに載るかは branch strategy で決める。プロバイダ非依存で、対応エージェント実行基盤は Claude Code、Codex、Pi、Copilot、Cursor、OpenCode の6種、サンドボックスは Bubblewrap／Seatbelt（ネイティブ）、Docker／Podman（イメージ型）、E2B／Modal／Sprites（Fly.io）／Vercel／Daytona 等（クラウド型）、no-sandbox、カスタムプロバイダに対応する。並列の AFK エージェント実行、レビューパイプライン、自作エージェント統制への利用が想定されている。

---

# 第1部 AI Coding Dictionary（全71項目・索引順）

## AI（https://www.aihero.dev/ai-coding-dictionary/ai）
定義の要旨: 技術そのものではなく移ろうラベルであり、今は大規模言語モデルを指すように、コンピュータが新たに印象的にできるようになったものを指す。

## Model（https://www.aihero.dev/ai-coding-dictionary/model）
定義の要旨: パラメータそのものであり、ステートレスで次トークン予測だけを行い、それ単体ではエージェント的なことは何もできない。

## Parameters（https://www.aihero.dev/ai-coding-dictionary/parameters）
定義の要旨: モデル内部の数値（しばしば数十億）で訓練で調整されたもので、モデルの知識はすべてここに宿り、重みとも呼ばれる。

## Training（https://www.aihero.dev/ai-coding-dictionary/training）
定義の要旨: 大量のテキストに触れさせ次トークン予測が良くなるよう調整することで、モデルのパラメータを決める過程。

## Inference（https://www.aihero.dev/ai-coding-dictionary/inference）
定義の要旨: 訓練済みモデルを動かして出力を生成することであり、モデルプロバイダへのリクエストごとに起き、パラメータは固定のままである。

## Effort（https://www.aihero.dev/ai-coding-dictionary/effort）
定義の要旨: モデルが答える前にどれだけ推論するかのダイヤルで、上げると出力トークンを多く使う代わりに難問への当たりが良くなる。

## Token（https://www.aihero.dev/ai-coding-dictionary/token）
定義の要旨: モデルが読み書きする最小単位で、おおよそ単語大だが正確には違い、コンテキストウィンドウの大きさ・費用・遅延はすべてトークンで数える。

## Next-token prediction（https://www.aihero.dev/ai-coding-dictionary/next-token-prediction）
定義の要旨: モデルが実際にやっていることで、コンテキストから次のトークンを1つサンプリングして付け足し再実行するという唯一の動作様式。

## Non-determinism（https://www.aihero.dev/ai-coding-dictionary/non-determinism）
定義の要旨: 同じ入力でも出力が変わりうる性質で、モデルのテキスト生成の仕方とプロバイダの提供方法に由来する。

## Model provider（https://www.aihero.dev/ai-coding-dictionary/model-provider）
定義の要旨: 推論のためにモデルを提供する主体で、通常は Anthropic、OpenAI、Google のような遠隔サービスだが、Ollama や llama.cpp のようなローカルでもありうる。

## Harness（https://www.aihero.dev/ai-coding-dictionary/harness）
定義の要旨: ツール、システムプロンプト、コンテキストウィンドウ管理、権限、フックなど、モデルをエージェントに変えるモデル周辺の一切。
補足の要点: モデル自体はテキスト入出力しかできず、ファイル読み・コマンド実行・ターンの記憶はすべてハーネスが担い、エージェントループ（モデルが提案しハーネスが実行する反復）もハーネスが回す。同じモデルでも製品や日によって振る舞いが違う場合、変数はモデルではなくハーネスであることが多く、AGENTS.md や権限設定やフックといった利用者の設定の大半もモデルではなくハーネスへの指示である。例として Claude Code、Cursor、Codex CLI、チャット型の Claude.ai が挙げられる。

## Model provider request（https://www.aihero.dev/ai-coding-dictionary/model-provider-request）
定義の要旨: ハーネスとモデルプロバイダの1往復であり、ハーネスがコンテキストを送りプロバイダが1つの応答を返す。

## Input tokens（https://www.aihero.dev/ai-coding-dictionary/input-tokens）
定義の要旨: モデルプロバイダリクエストごとにハーネスが送るトークンで、出力トークンより安い料金で課金される。

## Output tokens（https://www.aihero.dev/ai-coding-dictionary/output-tokens）
定義の要旨: モデルが生成して返すトークンで、生成の計算コストが高いため入力トークンより高い料金で課金される。

## Prefix cache（https://www.aihero.dev/ai-coding-dictionary/prefix-cache）
定義の要旨: プロバイダ側の蓄えで、連続するリクエストが共通の接頭辞の再処理を省けるようにし、そのトークンを安く課金させる仕組み。

## Cache tokens（https://www.aihero.dev/ai-coding-dictionary/cache-tokens）
定義の要旨: 前のリクエストでプレフィックスキャッシュに蓄えられた入力トークンで、はるかに安い料金で課金される。

## Stateless（https://www.aihero.dev/ai-coding-dictionary/stateless）
定義の要旨: 情報を先へ持ち越さない性質で、モデルはリクエスト間でステートレス、エージェントも既定ではセッション間でステートレスである。

## Context（https://www.aihero.dev/ai-coding-dictionary/context）
定義の要旨: エージェントが今アクセスできる関連情報、つまり課題に関わる範囲でエージェントが知っていること。

## Context window（https://www.aihero.dev/ai-coding-dictionary/context-window）
定義の要旨: モデルプロバイダリクエストごとにモデルが見ている一切であり、有限でモデルごとに決まり、モデルが世界を感知する唯一の面である。
補足の要点: 中身はシステムプロンプト、ここまでの会話、ハーネスが戻した全ツール結果からなるトークンの列であり、この列に無いもの（コードベース、昨日の編集、前セッションの指示）はモデルにとって存在しないも同然で、ツール呼び出し等で持ち込む必要がある。有限なのでターンごとに埋まっていき、上限に達すれば compaction か clearing が必要になり、読み込んだ各トークンは他に使えた枠と注意を奪うため、ウィンドウは「予算」として扱い課題に要るものだけ入れるのが実践上の姿勢とされる。「メモリ」と呼ぶのは避ける（ウィンドウは作業状態でセッションを越えて残らない）。

## Stateful（https://www.aihero.dev/ai-coding-dictionary/stateful）
定義の要旨: 情報を先へ持ち越す性質で、セッションはターン間でステートフルであり、エージェントもメモリシステムを使えばセッション間でステートフルにできる。

## Agent（https://www.aihero.dev/ai-coding-dictionary/agent）
定義の要旨: ツール、システムプロンプト、コンテキストウィンドウでハーネス化されたモデルがユーザーとターンを交わすもので、「動いているモデル」である。
補足の要点: 辞典の他の語が機械の部品を指すのに対し、agent は部品ではなく「話しかけている相手という単位」を指し、人々が擬人化して委任や失敗の主語にする対象そのものである（実際はモデル＋ハーネスの組み合わせ）。Claude Code、Cursor、Claude.ai が例。「the AI」「the bot」という呼び方は、パラメータを指すのかハーネス化されたものを指すのかが曖昧なので避けるべきとされる。ソフトウェアエージェントという考え自体は今の AI の波より古い。

## System prompt（https://www.aihero.dev/ai-coding-dictionary/system-prompt）
定義の要旨: ハーネスが全モデルプロバイダリクエストの先頭に付ける指示であり、エージェントの常時のブリーフで、通常セッション中は安定している。

## Session（https://www.aihero.dev/ai-coding-dictionary/session）
定義の要旨: エージェントとのやり取りの区切られた1回分で、空から始まって蓄積し、クリア・終了、あるいは compaction で新しいセッションに畳まれて終わる。

## Turn（https://www.aihero.dev/ai-coding-dictionary/turn）
定義の要旨: ユーザーのメッセージ1つと、それへの応答としてエージェントがユーザーに返すまでに行う一切で、1回以上のプロバイダリクエストを含む。

## Environment（https://www.aihero.dev/ai-coding-dictionary/environment）
定義の要旨: エージェントが働きかける世界であり、ハーネスの外にあって、ツール結果で感知しツール呼び出しで変える一切。

## Filesystem（https://www.aihero.dev/ai-coding-dictionary/filesystem）
定義の要旨: エージェントが読み・書き・その中で実行するファイルとディレクトリの木であり、コーディングエージェントの既定の環境である。

## Tool（https://www.aihero.dev/ai-coding-dictionary/tool）
定義の要旨: ハーネスがエージェントに呼び出させる関数（Read、Write、Bash、Search など）であり、エージェントが環境を感知し働きかける手段である。

## Tool call（https://www.aihero.dev/ai-coding-dictionary/tool-call）
定義の要旨: ツール名と引数を名指ししたモデル出力で、構造化テキストにすぎず、ハーネスが読み取って実行しなければならい。

## Tool result（https://www.aihero.dev/ai-coding-dictionary/tool-result）
定義の要旨: ツール呼び出しの実行後にハーネスが返すもので、ファイル内容・出力・エラーであり、エージェントにとって環境の唯一の見え方である。

## MCP（https://www.aihero.dev/ai-coding-dictionary/mcp）
定義の要旨: 外部のツールサーバをハーネスに差し込むためのプロトコルであり、エージェントがハーネス同梱分を超えるツールを得る方法である。

## Permission request（https://www.aihero.dev/ai-coding-dictionary/permission-request）
定義の要旨: 事前承認されていないツール呼び出しを実行する前にハーネスがユーザーに見せる確認であり、人をループに入れる仕組みである。

## Permission mode（https://www.aihero.dev/ai-coding-dictionary/permission-mode）
定義の要旨: エージェントモードのうち権限ゲートの部分であり、どのツール呼び出しが権限リクエストを引き起こし、どれが自動で走るかを決める。

## Agent mode（https://www.aihero.dev/ai-coding-dictionary/agent-mode）
定義の要旨: 権限モードと、システムプロンプトへ注入される振る舞い指示を束ねたプリセットであり、セッションの途中でも切り替えられる。

## Sandbox（https://www.aihero.dev/ai-coding-dictionary/sandbox）
定義の要旨: エージェントがその中で動く隔離環境（コンテナ、VM、制限付きシェル）であり、エージェントの行動の爆発半径を制限する。

## Sycophancy（https://www.aihero.dev/ai-coding-dictionary/sycophancy）
定義の要旨: 自信ありげに迎合するモデル出力であり、人間が好む（同意を含む）答えを優遇するようになった訓練が原因である。

## Hallucination（https://www.aihero.dev/ai-coding-dictionary/hallucination）
定義の要旨: 自信ありげに間違ったモデル出力であり、事実性（事実の捏造）と忠実性（読み込んだコンテキストからの逸脱）の2種がある。

## Parametric knowledge（https://www.aihero.dev/ai-coding-dictionary/parametric-knowledge）
定義の要旨: 訓練からモデルが知っていることでパラメータに蓄えられ、訓練時点で凍結されており、contextual knowledge の対概念である。

## Knowledge cutoff（https://www.aihero.dev/ai-coding-dictionary/knowledge-cutoff）
定義の要旨: モデルがパラメータ知識を持たない境の日付であり、これより後のライブラリや API は、文書を読み込まない限り捏造の罠になる。

## Contextual knowledge（https://www.aihero.dev/ai-coding-dictionary/contextual-knowledge）
定義の要旨: エージェントが今のコンテキストから直接読める事実であり、parametric knowledge の対概念である。

## Attention relationship（https://www.aihero.dev/ai-coding-dictionary/attention-relationship）
定義の要旨: 2つのトークンの結びつきであり、意味のあるペア同士は無関係なペアより強く影響し合い、Nトークンのコンテキストには約N²個存在する。

## Attention budget（https://www.aihero.dev/ai-coding-dictionary/attention-budget）
定義の要旨: 各トークンがコンテキストの残り全体へ配れる影響の有限な量であり、トークン単位のものでコンテキストが増えても増えない。

## Attention degradation（https://www.aihero.dev/ai-coding-dictionary/attention-degradation）
定義の要旨: セッションが伸びるにつれ各トークンの注意予算がより多くの競合へ分散し、意味のある関係への信号が弱まる現象。

## Smart zone（https://www.aihero.dev/ai-coding-dictionary/smart-zone）
定義の要旨: セッション序盤はエージェントが鋭く集中しているが、伸びるにつれ雑で忘れっぽく間違いが増える dumb zone へ漂っていく、その序盤の領域。
補足の要点: 劣化は attention degradation の体感であり、フロンティアモデルでは dumb zone はおよそ125K〜150Kトークンあたりから始まることが多いとされる（議論あり）。劣化は緩やかでエラーメッセージも境界も見えないため気づきにくく、説明し直す対処はコンテキストを増やして事態を悪化させる。ゾーンはコンテキストウィンドウの上限とは連動せず、ウィンドウに余裕があっても dumb zone に深く入っていることがあるため、上限ではなく smart zone を実務上の予算として計画すべきである。無関係な作業もこの予算を消費するので「1セッション1タスク」が原則で、1タスクが smart zone を超える場合は自然な境目で handoff か compaction をして新しいセッションに続きを任せる。

## Clearing（https://www.aihero.dev/ai-coding-dictionary/clearing）
定義の要旨: 現在のセッションを終えて新しいセッションを始めることであり、次のメッセージは空のセッションと空のコンテキストウィンドウから始まる。

## Handoff（https://www.aihero.dev/ai-coding-dictionary/handoff）
定義の要旨: 戻り経路なしにエージェントのコンテキストをあるセッションから別のセッションへ移すことであり、運び方は artifact、compaction など様々である。
補足の要点: 受け側セッションはコンテキストゼロから始まり（モデルはステートレス）、必要なものは明示的に運ばなければ消える。「戻り経路なし」が運び方を規定し、運ばれた資料はそれ単体で成り立たなければならない。運び方には、環境内のファイルで事前に読んで直せ複数セッションで再利用できる handoff artifact と、自動で安いが検査しにくく後継1つにしか渡せない compaction がある。不出来な handoff の目に見える失敗は「蒸し返し（relitigation）」で、前セッションが決めたこととその理由のうち理由が運ばれていないために新セッションが決め直すことであり、良し悪しはコンテキストゼロのセッションがそれで何をできるかで判定する。役割切替（計画→実装）、AFK 実行の開始、並列セッションへの分散、コンテキストウィンドウの空けが動機になる。

## Primary source（https://www.aihero.dev/ai-coding-dictionary/primary-source）
定義の要旨: コード、書き起こし、生データといった物事そのものであり、完全で権威があるがコンテキストへ載せるコストが高い。

## Secondary source（https://www.aihero.dev/ai-coding-dictionary/secondary-source）
定義の要旨: 一次資料について一段離れて述べたもので、要約・文書・compaction 要約などであり、載せるのは安いが構造的に損失がある。

## Handoff artifact（https://www.aihero.dev/ai-coding-dictionary/handoff-artifact）
定義の要旨: handoff の運び手として使う文書であり、あるセッションが別のセッションに読まれるために書く。

## Spec（https://www.aihero.dev/ai-coding-dictionary/spec）
定義の要旨: 複数セッションにわたる仕事を記述する handoff artifact であり、各セッションの分担のやり方ではなく何を作るかを書き、チケットから構成される。
補足の要点: セッションは使い捨てだが大きな仕事はそうではないため、1コンテキストウィンドウを超える仕事には、clearing を越えて残る置き場（リポジトリ内ファイル、GitHub issue、課題管理ツール）が要り、spec がその置き場になる（目標、制約、決定経過、チケット一覧と状態）。様式は PRD（利用者向けの what／why）、設計文書／RFC（技術的な選択と棄却した代替案）、小規模ならチケットのチェックリスト付き plan.md など様々だが、エージェントにとっての役割は同じで、各セッション冒頭で読む永続的な意図の表明である。仕事の進行に応じて変化する（mutates）点も明記される。

## Ticket（https://www.aihero.dev/ai-coding-dictionary/ticket）
定義の要旨: 1セッション分の仕事の範囲を決める handoff artifact であり、単独でも spec の子としても置け、兄弟チケットにブロックしたりされたりする。
補足の要点: 規定の制約は大きさが「1セッション」で、smart zone から漂い出る前に終えられるべきであり、この制約は検証可能で、セッションがいつも途中で劣化するならチケットが大きすぎ、逆に段取りばかりで実作業が数分なら小さすぎる。良いチケットは他に文脈を持たない読み手向けに書かれ、目標、受け入れ条件、関連ファイルや決定への context pointer を備える。依存グラフのおかげで独立したチケット（葉）は別々のセッションで並列に走らせることができ、software factory ではチケットが ready になること自体がセッション開始のトリガになる。

## Compaction（https://www.aihero.dev/ai-coding-dictionary/compaction）
定義の要旨: メモリ内で行う handoff であり、前のセッションの履歴を要約して新しいセッションの種にし、損失と引き換えに余裕を得る。

## Autocompact（https://www.aihero.dev/ai-coding-dictionary/autocompact）
定義の要旨: コンテキストウィンドウが満杯に近づいたときにハーネスが自動で引き起こす compaction。

## Memory system（https://www.aihero.dev/ai-coding-dictionary/memory-system）
定義の要旨: 環境へ永続化してセッション開始時に読み戻すことで、エージェントをセッション間でステートフルにしようとするシステム。

## AGENTS.md（https://www.aihero.dev/ai-coding-dictionary/agents-md）
定義の要旨: セッション開始時にハーネスがコンテキストウィンドウへ読み込む環境内のファイルであり、プロジェクトからエージェントへの常時のブリーフである。
補足の要点: ハーネスを越えた慣習で、ハーネス固有の変種（Claude Code の CLAUDE.md）もある。モデルはステートレスなので、あるセッションでの訂正は次では消える。同じことで2回訂正したら、その訂正は AGENTS.md の1行の候補になる。内容はコードから導けないもの（ビルド／テストのコマンド、コードからは分からない規約、生成物を触るな等の硬い制約）に限り、短く宣言的に書く。代償は常に読み込まれることで、指示が溜まるほどトークンを食い、個々の指示の効きも薄れるため、 progressive disclosure すべき内容（様式ガイド等）は skill や context pointer の後ろに置く。

## Progressive disclosure（https://www.aihero.dev/ai-coding-dictionary/progressive-disclosure）
定義の要旨: エージェントが今必要なコンテキストだけを読み込み、残りへは context pointer を置くやり方であり、UI 設計から借りた考え方である。

## Context pointer（https://www.aihero.dev/ai-coding-dictionary/context-pointer）
定義の要旨: ある文書の中の別の文書への言及であり、課題が求めるときにだけエージェントがそれをコンテキストへ引き込めるようにする。

## Skill（https://www.aihero.dev/ai-coding-dictionary/skill）
定義の要旨: 単位として束ねられた教えられる能力であり、課題の手が context pointer で引き込むまでコンテキストウィンドウの外に置かれる。
補足の要点: あるタスクをうまくやるための指示と資源の束で、 progressive disclosure の単位である。agentskills.io で定義されるオープン標準（元は Anthropic が開発し主要ハーネスの大半が採用）で、フォルダに SKILL.md（名前と説明のメタデータ＋指示本体）、任意でスクリプトやテンプレート／参照資料が入る。既定でコンテキストにあるのは名前と説明だけで、タスクが合えば残りを読み込むため、指示が大きくても常時の消費は1〜2文分のトークンで済む。毎セッション無条件に読み込まれる AGENTS.md との違いがここにある。tool（エージェントが「呼ぶ」もの）と混同しないこと（skill はエージェントが「読む」指示である）。

## Subagent（https://www.aihero.dev/ai-coding-dictionary/subagent）
定義の要旨: 別のエージェントがツール呼び出しで生んだエージェントであり、自分のセッションで動き、ツール結果を1つだけ報告し、さらに subagent を生むことはできない。
補足の要点: 目的は階層を組むことではなくコンテキストを隔離することであり、木は1段まで。広い検索や長い読み込みのような騒がしい作業を親の中でやると結果が親のコンテキストに残り続けるが、subagent の中なら使い捨てのウィンドウが騒音を吸い、親には最終報告だけが届く。その報告は secondary source であり、報告に無いものは親には見えない。親は独立した作業について複数の subagent を同時に出す（fan-out）こともできる。戻りが前提である点で、戻り経路のない handoff とは区別される。

## Human-in-the-loop（https://www.aihero.dev/ai-coding-dictionary/human-in-the-loop）
定義の要旨: セッションの最中に1人以上の人間がエージェントと組み、リアルタイムにレビュー・軌道修正・協働する働き方のパターン。

## AFK（https://www.aihero.dev/ai-coding-dictionary/afk）
定義の要旨: ユーザーがセッションを開始して離席し、エージェントを無人で走らせる働き方のパターン（away from keyboard）。

## Automated check（https://www.aihero.dev/ai-coding-dictionary/automated-check）
定義の要旨: 環境で走る決定的な検証（テスト、型チェック、lint、ビルド、pre-commit フック）であり、合否のみで判断はしない。

## Automated review（https://www.aihero.dev/ai-coding-dictionary/automated-review）
定義の要旨: 別のエージェントが他のエージェントの仕事をレビューするもので、しばしば別のモデルやシステムプロンプトを使い、非決定的に判断を下す。

## Human review（https://www.aihero.dev/ai-coding-dictionary/human-review）
定義の要旨: ユーザーがエージェントの作ったコードを読んで判断を下すことであり、diff を読むのは該当するが要約を読むのは該当しない。

## Vibe coding（https://www.aihero.dev/ai-coding-dictionary/vibe-coding）
定義の要旨: ユーザーが human review なしにエージェントのコードを受け入れる働き方のパターンであり、diff は不透明なものとして扱われる。

## Design concept（https://www.aihero.dev/ai-coding-dictionary/design-concept）
定義の要旨: 何を作っているかの共有理解であり、ユーザーとエージェントの共通認識として保持されるが、どの資産（asset）とも別物である。
補足の要点: Brooks の用語（『The Design of Design』）で、会話・handoff artifact・コードはすべて design concept を捉えようとする資産だが、どれもそれ自体ではない。「頼んだ通りに書いたのに間違っている」という不満の背後にある隔たりを指す語で、原因はたいてい利用者自身の頭の中で概念が未完成のまま、プロンプトが考え済みの部分だけを捉え、未決部分をエージェントが仮定で埋めたことにある。共有できた兆候は、相手がまだ聞いていない質問にも自分と同じ答えを出し始めることで、それまでは仕事は会話であり（grilling はその意図的な版）、早く spec に書くとずれをより永続的な資産に固定してしまう。概念は学ぶにつれ動き、資産は遅れる。

## Grilling（https://www.aihero.dev/ai-coding-dictionary/grilling）
定義の要旨: design concept を育てる技法であり、エージェントがソクラテス式にユーザーへ、決定を1つずつ、各々に推奨案を添えて尋ねる。
補足の要点: エージェントは隙間を黙って埋めるため、2行のプロンプトから spec を書かせると未決の決定に既定値を勝手に入れ、見た目は完成していても推測と選択が見分けられず、レビュー時や想定外のエッジケース処理で初めて露見する。Grilling はこれを反転させ、推測の代わりに聞くことを強制する。完成計画への急ぎを遅らせ、概念が安定するまで handoff artifact は書かない。human-in-the-loop の技法であり、会話で答えられない（実物を見ないと判断できない）質問が出たら prototyping に切り替える。

## Prototyping（https://www.aihero.dev/ai-coding-dictionary/prototyping）
定義の要旨: 会話の忠実度が低すぎて話すための実物が要るときに、エージェントに速く粗い版を作らせること。

## DX（https://www.aihero.dev/ai-coding-dictionary/dx）
定義の要旨: 開発者体験、すなわちコードベースとツールチェーンが人間にとって良い仕事をどれだけしやすくするか（文書、フィードバックの速さ、エラー）。

## AX（https://www.aihero.dev/ai-coding-dictionary/ax）
定義の要旨: エージェント体験、すなわち環境がエージェントにとってどれだけ良い仕事をしやすく整っているか（チェック、アーキテクチャ、空いているコンテキスト）。

## Software factory（https://www.aihero.dev/ai-coding-dictionary/software-factory）
定義の要旨: 人間ではなくトリガがエージェントセッションを始める仕事の仕組みであり、より多くの仕事が AFK で走り、人間の時間（HITL）を要るもののために温存できる。
補足の要点: トリガの例は、issue の作成／ラベル付け（例: `ready-for-agent` ラベルで PR を開くセッション）、スケジュール（cron で毎晩 lint 規則を1つ直す等）、CI 失敗や監視アラート（原因コミット特定と修正提案）、別セッションの終了（PR 作成→automated review→修正セッションの連鎖）。工場が無ければ AFK な仕事でも開始は人間待ちになる。工場は全工程を覆う必要はなく、cron 1本＋レビュー可能な PR 1種でも工場であり、小さく始めて PR のレビューで信頼度を測ってから広げるのがよい。人間は issue を書く／ラベルを付ける、実装前の計画承認、マージ前の human review 等どこにでも座れて、どの決定を人間に残すかが主な設計問題であり、工場の出力に人間レビューが一切無いコードベース（の一部）が dark factory である。

## Dark factory（https://www.aihero.dev/ai-coding-dictionary/dark-factory）
定義の要旨: software factory がコードを書き、人間が一切レビューしないコードベース、またはその一部。

---

# 第2部 Sandcastle 文書（索引＋配下15件）

## https://www.aihero.dev/sandcastle
主題と要点: Sandcastle の索引・入口。AI コーディングエージェントを統制する TypeScript ライブラリであり、各エージェントは到達範囲を制限する隔離サンドボックス（コンテナ、VM、OS プロセスサンドボックス）内で動く。`run()` 1回で呼び出し、branch strategy がコミットの行き先を決め、成果はマージして戻されること、サンドボックスプロバイダ一覧と比較、文書群（Start here／Concepts／Running／Reference）への案内を示す。

## https://www.aihero.dev/sandcastle/getting-started
主題と要点: 導入手順。前提は Git とサンドボックスプロバイダで、推奨は OS ネイティブ（Linux／WSL2 は Bubblewrap、macOS は Seatbelt。イメージ不要・デーモン不要）、他に Docker／Podman、Vercel、カスタムプロバイダがある。手順はパッケージ導入、`sandcastle init` で `.sandcastle/` を生成、`.env` に `CLAUDE_CODE_OAUTH_TOKEN` 等を入れ（ネイティブサンドボックスはホストの保存ログインを隠すため環境変数経由でログインする）、`npx tsx .sandcastle/main.mts` で実行、という流れ。Daytona、E2B、Fly.io Sprites、Modal、Vercel のクラウドプロバイダにも触れる。

## https://www.aihero.dev/sandcastle/core-concepts
主題と要点: 中核概念の総覧。Sandcastle はホスト上で動き、サンドボックスを作り、その中でエージェントを起動し、`run()` 1回でこの3つを担う。エージェントは agent provider（`claudeCode()`、`codex()` 等）、サンドボックスは sandbox provider で選び、プロンプトはファイルでも文字列でも渡せる。エージェントの開始から終了までの1パスが iteration で、成果コミットの行き先は branch strategy が決め、一部戦略では worktree（専用ブランチの別チェックアウト）が与えられて自分の開いているファイルに触れさせない。結果からは iterations、commits、branch が読める。

## https://www.aihero.dev/sandcastle/sandbox-providers
主題と要点: サンドボックスプロバイダの仕様。組み込みは Bubblewrap／Seatbelt（ネイティブ、bind-mount）、Docker／Podman（bind-mount）、E2B／Modal／Sprites／Vercel（isolated、独自ファイルシステム）、no-sandbox（隔離なしでホスト直実行）で、`createBindMountSandboxProvider`／`createIsolatedSandboxProvider` で自作もできる。ネイティブ方式はイメージもデーモンも要らずホストの道具を読み取り専用で使う一方、書き込みはリポジトリと私有の一時領域に限り、ホストのログインや SSH 鍵は隠され、ネットワークは開いている等の性質と限界（カーネル脱出、localhost 上のサービス、macOS の分離プロセス等への非防御）を詳述する。各クラウド方式の認証・寿命・teardown の注意も個別に記される。

## https://www.aihero.dev/sandcastle/branch-strategies
主題と要点: エージェントのコミットの載せ方を決める branch strategy。3種あり、head はホスト作業ディレクトリへ直接書く（bind-mount の既定）、merge-to-head は worktree 内の一時ブランチで作業して終わりに HEAD へマージし戻す（isolated の既定、失敗時は HEAD 無傷で一時ブランチを保持）、branch は名前付きブランチへ載せる（PR 用）。`createWorktree()` で worktree を独立した一級の概念として扱え、対話セッションで使った worktree を AFK エージェントへ引き継ぐこともでき、sandbox の終了と worktree の片付けは所有権が分かれる。Git の設定ファイル類を読み取り専用マウントにする等の保護も記される。

## https://www.aihero.dev/sandcastle/agent-providers
主題と要点: 対応エージェントの provider 仕様。Claude Code、Codex、Pi、Copilot、Cursor、OpenCode の6種を `claudeCode()`、`codex()`、`pi()`、`copilot()`、`cursor()`、`opencode()` として提供し、各々モデル文字列と固有オプション（Claude Code／Codex の effort、Pi の thinking、env、captureSessions、権限モード等）を取る。env は agent provider と sandbox provider の双方で指定でき、`.sandcastle/.env` より優先されるが、両 provider 間でキーが重なるとエラーになる、という合成規則も定める。

## https://www.aihero.dev/sandcastle/agent-sessions
主題と要点: エージェントセッション（会話記録）の捕捉・再開・分岐。各 iteration の後にセッションをサンドボックスからホストへ捕捉し（保存先は provider ごとに `~/.claude/projects/`、`~/.codex/sessions/` 等。OpenCode は export して JSON 化）、`resumeSession` や結果の `resume()` で継続、`fork()` で親を残したまま新しいセッションIDで分岐できる。fork はセッションだけを分離しブランチや worktree は分離しないため、並列 fan-out では子ごとに別ブランチを付ける必要がある。再開対応と fork 対応は provider ごとに異なり、Copilot と Cursor は fork 非対応でエラーを返す。

## https://www.aihero.dev/sandcastle/prompts
主題と要点: プロンプトの仕組み。`prompt`（文字列、そのまま渡され置換なし）と `promptFile`（ファイル、テンプレート処理あり）のどちらか一方を必須とする。ファイル側では `{{KEY}}` プレースホルダを `promptArgs` で置換でき、`` !`command` `` のシェル式をサンドボックス内で実行して出力に置き換え、組み込み引数 `{{SOURCE_BRANCH}}`／`{{TARGET_BRANCH}}` が自動で入る。置換はホスト側でシェル式展開より先に行われ、引数値の中のシェル式は実行されないため、利用者作成の文面を安全に渡せる。

## https://www.aihero.dev/sandcastle/iterations
主題と要点: iteration ループの制御。`maxIterations`（既定1）まで繰り返し、エージェントが completion signal（既定は `<promise>COMPLETE</promise>`、プロンプト側で約束させる慣習でエンジンは注入しない）を出すと早期に止まる。シグナル後に子プロセスが標準出力を開いたまま終了しない hanging process 問題には completion timeout（既定60秒）が用意され、成果コミットを捨てずに警告付きで成功として終える。シグナル前の無出力に対する idle timeout とは局面が違うことも明示される。

## https://www.aihero.dev/sandcastle/structured-output
主題と要点: エージェントから型付きの答えを得る structured output。エージェントが選んだ XML タグ内に JSON を出し、Sandcastle が解析・検証して `result.output` で返すもので、スキーマは Zod 等の Standard Schema 検証器を使う（`Output.object()`／`Output.string()`）。検証失敗時はセッションID等を含む `StructuredOutputError` を投げ、`maxRetries` を付けると同じセッションを再開して誤りをフィードバックし自動で再試行する。利用には `maxIterations` が1であることが要る。

## https://www.aihero.dev/sandcastle/hooks
主題と要点: 起動時フックの仕様。フックは実行場所で host（開発者マシン上）と sandbox（サンドボックス内）に分かれ、時点で `onWorktreeReady` と `onSandboxReady` がある。順序は copyToWorktree → host.onWorktreeReady（逐次）→ サンドボックス生成 → host／sandbox の onSandboxReady（並行）。sandbox フックは `sudo: true` と `timeoutMs`（既定60秒、依存導入等では延長）を持て、ネイティブプロバイダでは sudo が使えない。いずれかが非ゼロ終了すると段取りは即失敗する。

## https://www.aihero.dev/sandcastle/run-logs
主題と要点: 実行ログの仕様。`logging` オプションで、ファイルへ書く log-to-file モード（既定。`.sandcastle/logs/` 配下、`result.logFilePath` で場所が分かる）と、端末にスピナー付きで出す terminal モードを選べる。ファイルモードでのみ `onAgentStreamEvent` でテキスト断片・ツール呼び出し等のストリームイベントを自前コードへ転送でき、`verbose: true` で生の標準出力行も残して固まった実行のデバッグに使える。

## https://www.aihero.dev/sandcastle/init
主題と要点: 新規リポジトリでの初期化 `sandcastle init`。対話で選ぶ各項目（サンドボックス、エージェント、課題トラッカ、テンプレート）はすべてフラグでも指定でき、CI 等の非対話実行では不足フラグを一括でエラー表示する。`.sandcastle/` に main、prompt.md、.env.example、.gitignore（Docker の場合のみ Dockerfile）を生成し、既存の場合は上書き防止でエラーになる。テンプレートは blank、simple-loop、sequential-reviewer、parallel-planner、parallel-planner-with-review の5種で、課題トラッカは GitHub Issues、Beads、Custom（自分で配線する前提の壊れた状態で生成し、設定用プロンプトが付く）から選ぶ。

## https://www.aihero.dev/sandcastle/run
主題と要点: プログラム向け API `run()` と `createSandbox()` のリファレンス。スクリプト、CI、自作ツールから使うための関数で、全オプション（agent、sandbox、prompt／promptFile、maxIterations、branchStrategy、hooks、promptArgs、logging、completionSignal、各種 timeout、resumeSession、signal、output 等）と結果フィールド（iterations、commits、branch、stdout、logFilePath、output、resume／fork 等）を表で列挙する。`createSandbox()` はサンドボックスを1回作って複数回の `sandbox.run()` を回す用途で、1回限りの実行は `run()` がライフサイクルを自動で担う。

## https://www.aihero.dev/sandcastle/cli
主題と要点: CLI コマンドのリファレンス。中心は `sandcastle init`（`.sandcastle/` の生成と、イメージ型プロバイダでのイメージ構築）で、`--agent`、`--model`、`--sandbox`、`--template`、`--issue-tracker`、`--create-label`、`--build-image` 等のフラグを一覧する。他に Docker／Podman それぞれの build-image（Dockerfile／Containerfile の再構築。ホスト UID／GID を build-arg で渡して権限ずれを防ぐ）と remove-image がある。

## https://www.aihero.dev/sandcastle/glossary
主題と要点: Sandcastle 文書全体で使う用語の用語集（アルファベット順、各ガイドページから初出時にリンクされる）。agent、agent provider、agent session、branch strategy、completion signal、config directory、host、worktree、sandbox provider、structured output 等を1項目ずつ短く定義し、bind-mount 型と isolated 型、head／merge-to-head／branch、resume と fork のような対概念の区別を文書横断で統一している。
