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

### 2021-09-01: React Finland 2021 で statecharts の講演をした

- 要約: カンファレンス React Finland 2021 に登壇し、「Make legacy code delightful with statecharts」と題して講演した。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-react-finland-2021-statecharts
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: XState 期の登壇。カンファレンス公式の登壇者ページと GitNation の人物ページで確認。参照先: https://react-finland.fi/2021/speakers/

### 2022-05-04: PodRocket に出演し XState と Stately を語った

- 要約: LogRocket のポッドキャスト PodRocket に出演し、XState と Stately について語った。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-podrocket-xstate-stately
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 個別エピソードの URL は未取得のため、番組公式のタグ別アーカイブを参照先とする。参照先: https://podrocket.logrocket.com/tags/typescript?page=2

### 2023-01-11: This Month in React の Office Hours に出演した

- 要約: Reactiflux のポッドキャスト This Month in React の「Office Hours with Matt Pocock and MapleLeaf」に出演した。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-tmir-office-hours
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: MapleLeaf との共演回。参照先: https://tmir.transistor.fm/episodes/office-hours-with-matt-pocock-and-mapleleaf

### 2023-01-17: PodRocket に出演し Zod を語った

- 要約: PodRocket に出演し、Zod について語った。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-podrocket-zod
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 2023-07-04 に再放送回（Repeat）として再配信された同一回を含む。参照先: https://podrocket.logrocket.com/tags/typescript?page=1

### 2023-02-06: Unfiltered Build 第19回に出演した

- 要約: ポッドキャスト Unfiltered Build の第19回に出演し、TypeScript について語った。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-unfiltered-build-ep19
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://podcast.unfilteredbuild.com/episodes/ep19-typescript-wizardry-matt-pocock/

### 2023-04-04: This Month in React の2023年3月号に代役として参加した

- 要約: This Month in React の「This Month In React – March 2023」に、通常ホストの代役として参加した。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-tmir-march-2023
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先は番組公式のエピソード一覧。参照先: https://tmir.transistor.fm/episodes?page=2&per=20

### 2023-07-31: PodRocket で TypeScript の質問に答えた

- 要約: PodRocket の「Matt Pocock answers your TypeScript questions」に出演し、TypeScript の質問に答えた。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-podrocket-typescript-questions
- 出所の確かさ: 高（書き起こしの公開ファイルで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 書き起こしが公開されている（参照先は書き起こしの公開ファイル）。発言内容の記録は書き起こしの精読を待つ。参照先: https://assets.fireside.fm/file/fireside-images-2024/podcasts/transcripts/3/3911462c-bca2-48c2-9103-610ba304c673/episodes/5/5ad0d6a2-8f2a-40c6-80ca-01aa48508f1a/transcript.txt

### 2023-08-02: Whiskey Web and Whatnot 第102回に出演した

- 要約: ポッドキャスト Whiskey Web and Whatnot の第102回に出演し、TypeScript、React、API の問題について語った。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-whiskey-web-ep102
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 日付は配信サービス側の表示が8月2〜3日で揺れるため、8月2日を採用し留保とする。番組公式エピソードページと書き起こしで確認。参照先: https://whiskey.fm/typescript-react-and-api-issues-with-matt-pocock

### 2023-08-11: PodRocket の roundup 回で発言の抜粋が再利用された

- 要約: 複数ゲストの発言を再編集した PodRocket の roundup 回「Matt Pocock, Minko Gechev, and next-gen React」が配信され、Pocock の発言は 2023-07-31 回の抜粋の再利用だった。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-podrocket-nextgen-react-roundup
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 新規の発言源としては扱わない。参照先: https://podrocket.logrocket.com/tags/typescript?page=1

### 2023-12-12: React Day Berlin 2023 で React の型についてリモート登壇した

- 要約: React Day Berlin 2023 にリモートで登壇し、「React's Most Useful Types」と題して講演した。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-react-day-berlin-2023-useful-types
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: GitNation の講演ページで確認（同ページに Vimeo 888245373 の録画への言及がある。録画の音声確認は未了）。参照先: https://gitnation.com/contents/typescript-tricks-for-building-better-react-apps

### 2024-11-18: 記事「Your App Is Only As Good As Its Evals」を公開した

- 要約: 確率的な LLM システムでは小さな変更でも出力全体が変わりうるため、eval が AI エンジニアにとっての単体テストになると論じた長文解説。決定的 eval、人間評価、LLM-as-a-judge の3種と、利用者のフィードバックから eval を増やすデータフライホイールを説明した。後の Evalite や AI エンジニア論につながる初期の評価論である。
- 原文引用: 引用なし（要旨のみを記録する。原文は参照先で確認できる）
- 情報源: aihero-what-are-evals
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の表明自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/what-are-evals

### 2024-11-18: ConTejas Code に出演し TypeScript とキャリアを語った

- 要約: Tejas Kumar のポッドキャスト ConTejas Code に出演し、TypeScript の活かし方とキャリアについて語った。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-contejas-code
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 同日付の AI Hero 記事（evals 論）とは別の出演記録である。参照先: https://shows.acast.com/contejas-code/episodes/matt-pocock-total-typescript

### 2024-12-03: JavaScript Jabber 第660回に出演した

- 要約: ポッドキャスト JavaScript Jabber の第660回「TypeScript Success: Integration, Type Checking, and Generics」に出演した。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-javascript-jabber-660
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: URL は運営元 Top End Devs の公式エピソード一覧ページ。参照先: https://topenddevs.com/podcasts/javascript-jabber?p=489&page=5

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

### 2026-01-07: Ralph でテストカバレッジを回す試行を報告した

- 要約: テストカバレッジ改善のスレッド内の自分宛ての返信で、Effect.ts のリポジトリで Ralph を20回反復させながら様子を見ると述べた。続く返信では、反復要約のターミナル画面（テスト追加とカバレッジの微増）の画像を添えて好感触を示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-effect-iterations-2026-01-07
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の残穴パス）
- 内容の裏付け: なし（試行の報告は本人の発言のみであり、成果物の確認は材料内に無い）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2008623115996164320

### 2026-01-08: Ralph の入門記事を公開した

- 要約: 同じプロンプトをループで回し、エージェントが PRD から次のタスクを自ら選んで1件だけ実装・コミットし progress を更新する手法 Ralph の初回構築を手順化した。まず human-in-the-loop で慣れてから、反復上限と完了の合言葉を持つ AFK ループへ進む進め方を示した。同日に11の実践 tips の記事も公開した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-getting-started-with-ralph、aihero-tips-for-ai-coding-with-ralph-wiggum
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の提示自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/getting-started-with-ralph

### 2026-01-08: X で 11 Tips の完成を告知し、X 記事「Getting Started With Ralph」を公開した

- 要約: AI Hero 記事「11 Tips For AI Coding With Ralph Wiggum」について、Ralph を最大限活かす11のヒントとして3,000語を書き上げたと X で告知し（同スレッドで記事へのリンクを続けた）、同日に X 上の長文記事「Getting Started With Ralph」も公開した（構成は、PRD の作成、Ralph をあらゆることに使う、プロンプトの取得、導入、ループの記述、プロンプト改善）。AI Hero に同名の入門記事も同日公開されており、X 記事はそれとは別の公開である。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-11-tips-announce-2026-01-08、x-article-getting-started-with-ralph-2026-01-08、aihero-tips-for-ai-coding-with-ralph-wiggum、aihero-getting-started-with-ralph
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の第4パス）
- 内容の裏付け: あり（aihero-tips-for-ai-coding-with-ralph-wiggum、aihero-getting-started-with-ralph。両記事の実物は AI Hero に存在し、2026-11-05 に精読済み。ただし「3,000語」という分量は本人の申告であり、語数の実測はしていない）
- 主張の状態: 新規
- メモ: 告知投稿のカードの完全な展開 URL は投稿からは未確認であり（ドメイン aihero.dev とカードのタイトルを確認）、台帳のリンク先には当該記事の URL を記録した。参照先: https://x.com/mattpocockuk/status/2009243550446469143 、 https://x.com/mattpocockuk/status/2009276031622918474

### 2026-01-09: X 記事「Why You Think AI Coding Sucks (just use plan mode)」を公開した

- 要約: AI コーディングがうまくいかないと感じる原因を論じ、Plan Mode による解決を説く長文の X 記事を公開した。同日に自記事を引用し、Plan Mode は AI コーディングを本当に機能させる基礎であり、新しい世界は shift-tab の先にある、と補足した。
- 原文引用: 引用なし（長文記事のため冒頭のみ確認し、全文は転記しない。原文は参照先で確認できる）
- 情報源: x-article-plan-mode-2026-01-09、x-plan-mode-quote-2026-01-09
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の第4パス）
- 内容の裏付け: なし（Plan Mode の有効性は本人の主張であり、独立した裏付けはない。主張監査 #18）
- 主張の状態: 新規
- メモ: X 記事の投稿時刻は未取得であり、項目の日付は表示日1月9日による。参照先: https://x.com/mattpocockuk/status/2009611147389829555 、 https://x.com/mattpocockuk/status/2009611502173704325

### 2026-01-10: ウォーターフォールの罠への戒めと JIT Documentation の着想を述べた

- 要約: 全てを先に計画して仕様を LLM に渡す進め方は、50年前の罠（ウォーターフォール）に陥ることだと戒めた。仕様からコードへの変換はコンパイラとは違い、一部の問いはコードの中でしか答えが出ないため、危険な部分を先に検証せよ、という立場である。同スレッドの返信で、Ralph のスプリント開始前に必要になりそうな文書を全部生成し、終わったらすぐ削除する「JIT Documentation」の着想も述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-waterfall-warning-2026-01-10、x-jit-documentation-2026-01-10
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の第4パス）
- 内容の裏付け: なし（方法論上の立場表明であり、根拠は本人の発言のみ。主張監査 #19）
- 主張の状態: 新規
- メモ: PRD を先に用意する従来の進め方（2026-01-02 の各発言）との使い分けの説明は、この時点では材料内に無い。参照先: https://x.com/mattpocockuk/status/2009963848078594184 、 https://x.com/mattpocockuk/status/2009976847564734836

### 2026-01-11: Anthropic の Ralph プラグインへの疑念を示した

- 要約: Gordon Mickel の投稿を引用し、Claude Code の Ralph プラグインには疑念があると示した。bash ループに留まるほうが良い結果が得られるという立場であり、引用文の骨子は、Anthropic のプラグインは単一セッションで文脈が蓄積し再固定されず、反復ごとに新しい文脈を持ちファイル入出力で状態を渡す本来の構想を損なう、というもの
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-plugin-skepticism-quote-2026-01-11
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（プラグインへの評価は本人の見解であり、プラグインの実物との照合は材料内に無い。主張監査 #22）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2010330604123144389

### 2026-01-11: Playwright MCP と Ralph の組み合わせを高く評価した

- 要約: Playwright MCP と Ralph の組み合わせは素晴らしいと述べ、記事が近日公開予定だとした
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の投稿で確認できる）
- 情報源: x-playwright-mcp-ralph-2026-01-11
- 出所の確かさ: 高（本人の投稿を窓表示で全文確認、2026-11-05。X 遡行の残穴パス。個別ページ未開封のため時刻は未取得）
- 内容の裏付け: なし（評価は本人の見解であり、予告された記事の公開は後の月で確認する。主張監査 #36）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2010298867947073968

### 2026-01-12: dumb zone は文脈使用率40%あたりから始まると述べた

- 要約: 自身の1月10日のウォーターフォールの戒めの投稿を引用し、dumb zone は使用率40%あたりから始まると考える。小さいタスクにし、トークンを少なくし、smart zone に留まるべきだと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の投稿で確認できる）
- 情報源: x-dumb-zone-40-percent-2026-01-12
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の残穴パス）
- 内容の裏付け: なし（使用率の目安の表明は本人の発言のみであり、実測は材料内に無い。主張監査 #31）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2010388114167202210

### 2026-01-12: Ralph の頭字語（Relentless Agentic Looping Programming Helper）を示した

- 要約: Ralph を企業に忍び込ませるなら頭字語にせよ、と述べ、Ralph の展開として Relentless Agentic Looping Programming Helper を示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-acronym-2026-01-12
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の第4パス）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2010636784116601226

### 2026-01-13: Ralph のライブワークショップ開催を検討していると述べた

- 要約: Ralph のライブワークショップ（オンライン）の開催を検討中だと述べ、勤め先が費用を出すか聞きたいと問いかけた。開催は後に 1月22日に、2月11日開催のワークショップとして正式に告知された
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-live-workshop-considering-2026-01-13
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: あり（x-ralph-live-workshop-announce-2026-01-22。1月22日の告知で開催の具体化が確認できる）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2010798424564830509

### 2026-01-14: 発信の再編を宣言し、ソフトウェア開発の現在の姿を示した

- 要約: 発信を「数秒でダウンロードして使える有用な小ネタ」中心に再編すると宣言した（編集済み投稿）。進行中のものとして、優れた PRD を作るスキル、GitHub issue を処理する Ralph スクリプト、AI にインタビューさせる plan mode スキルを挙げ、他に何を作るべきか募集した。同日、ソフトウェア開発の現在は「GitHub issue を追加し、ローカルで Ralph を実行し、繰り返すこと」だという現状認識も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-content-refocus-2026-01-14、x-state-of-software-development-2026-01-14
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の第4パス）
- 内容の裏付け: なし（方針表明と現状認識は本人の発言のみ。主張監査 #21）
- 主張の状態: 新規
- メモ: 再編宣言の投稿は編集済みであり（X の表示では最終更新 21:04）、編集前の文面は未確認。参照先: https://x.com/mattpocockuk/status/2011409093739635015 、 https://x.com/mattpocockuk/status/2011428939810357628

### 2026-01-15: Ralph の HITL／AFK 実践を報告した

- 要約: 前日（1月14日）は HITL Ralph の一日で、見張りながらプロンプトを改善した。当日はほぼ AFK で、長く放置して戻ると良いコードができていた。プロンプトとセットアップはきれいに整い、ほぼ公開できる状態だと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の投稿で確認できる）
- 情報源: x-ralph-hitl-afk-practice-2026-01-15
- 出所の確かさ: 高（本人の投稿を個別ページで全文確認、2026-11-05）
- 内容の裏付け: なし（実践の成果（良いコードができていた）は本人の自己評価であり、成果物の独立した確認は未実施）
- 主張の状態: 再確認された（HITL と AFK の使い分けは 2026-01-01〜02 の発言で示されており、ここでは実践報告として継続が確認された）
- メモ: 「ほぼ公開できる状態」の後に公開された成果物（mattpocock/skills は 2026-02-03 作成）との対応は、2026 年 2 月分の遡行で確認する。同じ 1月15日の HITL スレッド内の返信数件は、表示日と本文は確認済みだが ID 未取得のため、未確認として状態ファイルに残す。参照先: https://x.com/mattpocockuk/status/2011803399591690438

### 2026-01-16: brownfield での Ralph 実践と反復速度の考え方を相次いで述べた

- 要約: @Jayphen とのスレッドで、brownfield でも大きな機能単位を切り出して PRD で記述できること、反復速度が非常に速いため main の現状に固執しなくてよいこと、機能フラグで小さな利用者群へ素早く出してフィードバックを極めて速く取り込めること、リファクタは計画を反復して改善し続けることを述べた。別の返信では、強力なモデルが自律実行を可能にし、安いモデルでは悪いコードができ、放置すれば伝播してコードベースが壊れると述べた。さらに、Ralph ループではエージェントがテストを書くという見方（本格的な TDD ループは未実験）、プロンプトから要素を取り出してフィードバックループへ移す手法、lint-staged の推奨も示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-brownfield-prd-reply-2026-01-16、x-ralph-main-not-precious-2026-01-16、x-feature-flags-iteration-speed-2026-01-16、x-iterate-refactor-plan-2026-01-16、x-powerful-models-bad-code-2026-01-16、x-ralph-loop-agent-tests-2026-01-16、x-prompts-to-feedback-loops-2026-01-16、x-lint-staged-recommendation-2026-01-16
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の残穴パス）
- 内容の裏付け: なし（見解の表明であり、根拠は本人の発言のみ。主張監査 #32〜#35）
- 主張の状態: 新規
- メモ: 同日の @LesneBenjamin 宛て返信（ID 2012072100862054659）は表示日と本文は確認済みだが個別ページの時刻は未取得であり、台帳には未統合で状態ファイルに残す。参照先: https://x.com/mattpocockuk/status/2012101352781213782 、 https://x.com/mattpocockuk/status/2012101755215937605 、 https://x.com/mattpocockuk/status/2012101876271984650 、 https://x.com/mattpocockuk/status/2012102476930167053 、 https://x.com/mattpocockuk/status/2012074779747271046 、 https://x.com/mattpocockuk/status/2012133534220337343 、 https://x.com/mattpocockuk/status/2012139069665648990 、 https://x.com/mattpocockuk/status/2012139562429284741

### 2026-01-18: AGENTS.md の完全ガイドを公開した

- 要約: AGENTS.md は可能な限り小さいことが理想だと説いた。ルートに残すのはプロジェクトの一文説明、パッケージマネージャ、非標準なビルド／型チェックコマンド程度とし、残りは別ファイルや入れ子の AGENTS.md、skills への progressive disclosure で逃がすべきだとした。失敗のたびに規則を足す循環と自動生成による肥大化（instruction budget と鮮度の問題）を批判した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-a-complete-guide-to-agents-md
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方法論の表明自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/a-complete-guide-to-agents-md

### 2026-01-18: ローカル LLM の使い方を問い、コーディング用途のファインチューニングに否定的な見解を示した

- 要約: コードベース探索にローカル LLM を使った人はいるかと尋ねた（コードを書かせるには信頼できないが、探索なら無料・低遅延で向いているという見方）。同日の返信では、自分のコーディング用途にモデルをファインチューニングするのは良い考えとは思わないと述べた（分類・要約・アンサンブルならともかく、コーディングには向かない）
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-local-llm-codebase-exploration-2026-01-18、x-fine-tuning-coding-reply-2026-01-18
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（見解の表明であり、根拠は本人の発言のみ）
- 主張の状態: 新規
- メモ: 同日のローカル LLM スレッド内の返信の一部（窓で目視したが ID 未取得）は未確認として状態ファイルに残す。参照先: https://x.com/mattpocockuk/status/2012836511662723144 、 https://x.com/mattpocockuk/status/2012874284876628453

### 2026-01-19: AGENTS.md の保守を説き、Cursor を離れる理由を述べ、ニュースレター再設計を告知した

- 要約: 悪い AGENTS.md はエージェントを悪化させトークンを浪費すると述べ、整理用プロンプトと完全ガイドへの短縮リンク（展開済み）を付けた。同日、Cursor をしばらく離れると表明した（WSL での90秒の読み込み、多行編集の不具合、不要なサイドバーが理由。Claude が全部の仕事をするならエディタの良し悪しは重要でないとし、VSCode へ移る）。このほか、plan mode の振る舞いは AGENTS ファイルで調整できるという返信、ローカル LLM を自分の構成に入れる思考実験は意味がないという返信、自作の AI ライティングアシスタントの紹介を投稿し、翌日のニュースレター再設計（Ralph と AI コーディング中心）も告知した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-bad-agents-md-2026-01-19、x-leaving-cursor-2026-01-19、x-plan-mode-agents-file-reply-2026-01-19、x-local-llm-thought-experiment-2026-01-19、x-personal-software-2026-01-19、x-newsletter-redesign-2026-01-19
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（見解と表明は本人の発言のみ。AGENTS.md の完全ガイド自体は記事として精読済みである（aihero-a-complete-guide-to-agents-md）が、投稿の短縮リンクの遷移先が当該ガイドであることまでは確定していない。主張監査 #23、#28）
- 主張の状態: 新規
- メモ: AGENTS.md の警告の投稿には画像あり。ニュースレター再設計の告知と plan mode 返信のカードは、完全な展開 URL が投稿からは未確認であり、台帳ではリンク先として各ページの URL を記録した。参照先: https://x.com/mattpocockuk/status/2012906065856270504 、 https://x.com/mattpocockuk/status/2013196846357762128 、 https://x.com/mattpocockuk/status/2013245460140470741 、 https://x.com/mattpocockuk/status/2013256560554762333 、 https://x.com/mattpocockuk/status/2013177983515676696 、 https://x.com/mattpocockuk/status/2013181692240904643

### 2026-01-20: AI とのプロトタイピングの進め方を述べた

- 要約: AI とのプロトタイピングは最高だと述べた。普段は AFK コーディングだが、趣味嗜好が要る部分では AI と密なループに入り、使い捨てルートに複数の試作を出させる、という進め方である。同日、Jon Kaplan の投稿を引用し、Ralph を知った後では定番の助言が少し古めかしく感じる（bash ループの数行で自動化できる）とも述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-prototyping-2026-01-20、x-ralph-quote-kaplan-2026-01-20
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（進め方の表明は本人の発言のみ）
- 主張の状態: 再確認された（AFK 中心の進め方は 2026-01-15 の実践報告と同方向であり、密なループとの使い分けが補われた）
- メモ: 引用投稿の引用文は途中で切れており全文未確認。参照先: https://x.com/mattpocockuk/status/2013581318639034714 、 https://x.com/mattpocockuk/status/2013543591126196378

### 2026-01-21: Ralph の Q&A を開き、PRD の書き方、pre-commit フック、HITL／AFK の受け渡しを述べた

- 要約: 「Ralph についてまだ答えのない質問は何か」と問いかけ、125件の返信を集める Q&A を開いた。その返信の中で、PRD にはユーザーストーリーを極めて詳細な番号付きリストで書く（JSON から markdown へ移行した）、プロンプトで Ralph に最小の tracer bullet を選ばせる、HITL と AFK を相互に受け渡せる点が良い、コードベースの再走査とジャストインタイムの文書生成が自律動作に要る、Ralph が処理した issue は OSS のものだ、等を述べた。同日、自身の返信を引用して「2026年は pre-commit フックの年」とも述べた（progress.txt を消す事故の再発防止に、pre-commit フックでスクリプトを置く提案）。型なし JavaScript とエージェントの併用を問う投稿と、Ralph と有限状態機械の組み合わせを Chief Wiggum と呼ぶ短い投稿も同日のものである
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-open-questions-2026-01-21、x-prd-markdown-tracer-bullet-2026-01-21、x-precommit-hooks-year-2026-01-21、x-hitl-afk-handover-2026-01-21、x-codebase-rescan-jit-docs-2026-01-21、x-ralph-oss-issues-2026-01-21、x-ralph-qa-skill-link-2026-01-21、x-untyped-js-agents-2026-01-21、x-chief-wiggum-2026-01-21
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（Q&A スレッド内の発言は本人の表明のみ。主張監査 #24、#25）
- 主張の状態: 新規（ジャストインタイムの文書生成は 2026-01-10 の JIT Documentation の着想の再確認でもある）
- メモ: Q&A の返信には、作業中の PRD を書くスキルへのリンク（mattpocock/course-video-manager の .claude/skills/write-a-prd/SKILL.md、展開済み）が含まれる。Ralph が処理した issue へのリンクは、完全な URL が証拠メモに残っていないため、台帳ではリポジトリの URL で記録した。参照先: https://x.com/mattpocockuk/status/2013930000198541476 、 https://x.com/mattpocockuk/status/2013930825058791840 、 https://x.com/mattpocockuk/status/2013935844403376560 、 https://x.com/mattpocockuk/status/2013936648451436823 、 https://x.com/mattpocockuk/status/2013911745279012947 、 https://x.com/mattpocockuk/status/2013911456274632869 、 https://x.com/mattpocockuk/status/2013936917134389313 、 https://x.com/mattpocockuk/status/2013922977486631419 、 https://x.com/mattpocockuk/status/2013676643315753025

### 2026-01-22: Ralph の構成の進化を報告し、ライブワークショップの開催を告知した

- 要約: Ralph の構成は大きく進化したと報告した。完全 AFK で、コース制作の傍ら GitHub issue を閉じている。学びの内訳を述べ、GitHub issue に Ralph を接続する内容の動画（10分26秒）を付けた。同スレッドでライブワークショップの開催を告知した（2月11日 9時〜13時（PST）、最大40人）。別の返信では、温めてきた教材（PRD を書くスキル、タスク優先順位付けのプロンプト、RGR のフィードバックループ／スキル等）を生の聴衆で試したいと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-setup-evolved-2026-01-22、x-ralph-live-workshop-announce-2026-01-22、x-workshop-materials-test-2026-01-22
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（構成の進化と成果は本人の報告のみ）
- 主張の状態: 再確認された（AFK 運用は 2026-01-15 の実践報告から継続している）
- メモ: 動画の完全な URL は未確認（link unconfirmed）。ワークショップ告知のカードの完全な展開 URL も未確認（ドメイン aihero.dev）。1月22日窓で目視した長文返信群（ID 未取得）は未確認として状態ファイルに残す。参照先: https://x.com/mattpocockuk/status/2014336302120923513 、 https://x.com/mattpocockuk/status/2014336562255835607 、 https://x.com/mattpocockuk/status/2014343213931167831

### 2026-01-23: progress.txt をやめる実験案と、エージェント CLI の比較を尋ねる投稿をした

- 要約: Ralph の実験案として、progress.txt をやめ、直近10件のコミットメッセージをエージェントへ流し、進捗情報をコミットメッセージに書かせる案を示した（progress.txt の手作業での間引き問題への対処）。同日、Ralph のセットアップで OpenCode、Codex、Gemini CLI、Copilot CLI を使っている人に、実際どう機能しているか教わりたい、と尋ねる投稿もした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-progress-txt-commits-experiment-2026-01-23、x-agent-cli-comparison-ask-2026-01-23
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の第4パス）
- 内容の裏付け: なし（実験案は表明段階であり、結果の報告は材料内に無い。主張監査 #20）
- 主張の状態: 改訂された（進捗ファイルで状態を外部化する従来方式（2026-01-02 の各発言）への変更候補として提示された）
- メモ: 参照先: https://x.com/mattpocockuk/status/2014676492538565085 、 https://x.com/mattpocockuk/status/2014659495817838985

### 2026-01-23: Anthropic の Ralph プラグインを批判し、上位スキルの重要性を論じた

- 要約: Anthropic の Ralph プラグインは駄目で使うべきでないと批判した。タスクごとに文脈ウィンドウを積極的に消去して LLM を smart zone に保つという Ralph の目的を損なうためであり、記事へのリンクと Smart/Dumb zone の比較図を付けた。同日、将来はプロジェクト管理・アーキテクチャ・プロダクト設計・計画といった上位スキルがコード知識より重要になるという問いへの回答として、プログラミングは追加工程つきのカスタマーサービスであり、顧客に尽くすことでしか学べず、仮説上の人物ではなく実在の人物のために作れ、顧客が自分の道具を理解できない屈辱的な経験を積極的に求めよ、と論じた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-plugin-criticism-2026-01-23、x-future-skills-customer-service-2026-01-23
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（批判と持論は本人の発言のみ。主張監査 #22）
- 主張の状態: 新規（プラグインへの疑念は 2026-01-11 の引用投稿で示されており、ここで強い批判として表明された）
- メモ: 参照先: https://x.com/mattpocockuk/status/2014627397241282564 、 https://x.com/mattpocockuk/status/2014401806713995696

### 2026-01-25: 完了マーカーを前に出す工夫を述べた

- 要約: 返信の中で、一貫した緩和策を見つけたとして、完了マーカー（promise COMPLETE）は作業の後ではなく前に出力させる工夫を述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-completion-marker-first-2026-01-25
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（工夫の表明は本人の発言のみ。主張監査 #26）
- 主張の状態: 改訂された（完了時に特殊トークンを出力させる従来方式（2026-01-02 の発言）への変更）
- メモ: 参照先: https://x.com/mattpocockuk/status/2015340144773959712

### 2026-01-27: サブエージェントの使い分けと node_modules/.skills 構想を述べた

- 要約: サブエージェントの使いすぎはトークンを浪費すると述べた。主エージェントに十分な文脈があるなら主エージェントを使い、特化が要るならスキルを使うという使い分けであり、別の返信で、サブエージェント全般への反対ではなくタスクごとの特化サブエージェントの乱立への反対だと補足し、Explore は素晴らしいサブエージェントで手放せないとした。同日、各パッケージがそのパッケージと版に対応する文書を追加する node_modules/.skills という構想も示した。また、その日の実験は Ralph で TDD だと報告した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-subagent-overuse-2026-01-27、x-subagent-specialization-reply-2026-01-27、x-node-modules-skills-idea-2026-01-27、x-ralph-tdd-experiment-2026-01-27
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（使い分けと構想は本人の表明のみ。主張監査 #27、#29）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2016114866105241780 、 https://x.com/mattpocockuk/status/2016162227598884982 、 https://x.com/mattpocockuk/status/2016157404388302876 、 https://x.com/mattpocockuk/status/2016088752616050766

### 2026-01-28: TDD とテストをめぐる見解を相次いで述べた

- 要約: Reducer＋単体テスト＋AI はフロントエンドの状態管理に素晴らしい組み合わせだと述べ、自分の use-effect-reducer は今も良いが誰も使っていないとした（パッケージへのリンク付き）。返信では、テストを書く前提なら書く予定だったコードを書くだけで時間が延びるとは限らないこと、人間は実装にもどのテストを実行するかの判断にも関与すべきで、TDD を上手くやるのはほぼ趣味の良さの問題だということ、ライブラリを詳しく調べる場面は直し方の分からない TS エラーやライブラリの奇妙な振る舞い、ベストプラクティスの確認を明示的に求められたときだということを述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-reducer-unit-tests-ai-2026-01-28、x-use-effect-reducer-2026-01-28、x-testing-time-reply-2026-01-28、x-tdd-taste-2026-01-28、x-library-deep-dive-reply-2026-01-28
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: なし（見解は本人の発言のみ。主張監査 #30）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2016456872362934672 、 https://x.com/mattpocockuk/status/2016456936212799829 、 https://x.com/mattpocockuk/status/2016166373978714425 、 https://x.com/mattpocockuk/status/2016229089519030442 、 https://x.com/mattpocockuk/status/2016451413979566109

### 2026-01-29: AI SDK 速習コースの v6 更新とフラッシュセールを告知し、.skills 構想への指摘に反論した

- 要約: AI SDK 速習コースが v6 に更新されたと告知し（購入者は無料で利用可能）、同日に期間限定25%引きのフラッシュセールも告知した。また、node_modules/.skills 構想のスレッドで、攻撃経路だという指摘に対し、自分のマシンでコードを実行するほうがプロンプトインジェクションより遥かに危険で、そちらは既に対策済みだと反論した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-sdk-v6-update-2026-01-29、x-ai-sdk-flash-sale-2026-01-29、x-node-modules-skills-security-reply-2026-01-29
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行の最終パス）
- 内容の裏付け: あり（aihero-workshop-ai-sdk-v6-crash-course。コースページの実在は精読で確認済み。ただし v6 更新とセールの内容は本人の告知のみ。主張監査 #29）
- 主張の状態: 新規
- メモ: 両告知のカードの完全な展開 URL は投稿からは未確認であり、台帳ではリンク先としてコースページの URL を記録した。参照先: https://x.com/mattpocockuk/status/2016612469578314123 、 https://x.com/mattpocockuk/status/2016836177534267449 、 https://x.com/mattpocockuk/status/2016806934465163374

### 2026-02-01: AI には趣味がなく、重要な判断には人間が必要だと述べた

- 要約: どうプロンプトし、自動化し、Ralph 化しても、AI には依然として趣味（taste）が全くないと述べた。続く自分宛ての返信で、設計、ソフトウェアアーキテクチャ、単体テスト、ライブラリ選定など重要なものについては、依然として人間がループ内に必要だとした。また別の返信では、AI はテストを書けるが、苦手なのはリポジトリの最初のテスト、すなわちテストすべき抽象の選択だと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-no-taste-2026-02-01、x-human-in-loop-critical-2026-02-01、x-first-test-abstraction-2026-02-01
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（本人の見解の表明のみ。主張監査 #37、#38）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2017944093720989969 、 https://x.com/mattpocockuk/status/2017944286071763384 、 https://x.com/mattpocockuk/status/2017949996797116891

### 2026-02-02: AI 入門の手順を示す引用に賛同し、スキルは目的別であるべきだと述べた

- 要約: 圧倒されている開発者への1時間の AI 入門手順（Anthropic Pro の契約、Claude Code と Opus 4.5 の用意、plan mode で小さな機能を計画して自動承認で実行し、文脈を消して次へ進む練習）を示す Dmitrii Kovanikov の投稿を引用し、自分宛ての返信で、人間がループ内に入るコーディングでは当面 Plan → Execute のままだろうと述べた。TypeScript スキルの要望には、「ベストプラクティス」のようなスキルにはせず、スキルは目的のために使うものだとして、移行・型の修正・性能改善・型の抽出といった目的別の例を挙げた。ほかに、道具は1つ選んで上手くなるべきだということ、課金が遅すぎることが多くの人の間違いだということ、LLM の知識はナプキンの裏書きを一度見たようなものだという比喩を返信で述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-plan-execute-hitl-2026-02-02、x-typescript-skills-purpose-2026-02-02、x-pick-one-tool-2026-02-02、x-pay-early-2026-02-02、x-llm-napkin-metaphor-2026-02-02
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（本人の見解と方針の表明のみ。主張監査 #39）
- 主張の状態: 新規
- メモ: 引用投稿そのもの（ID 2018085282743284004）は台帳のみに記録した。参照先: https://x.com/mattpocockuk/status/2018086756940161229 、 https://x.com/mattpocockuk/status/2018306028702416972 、 https://x.com/mattpocockuk/status/2018280443049652306 、 https://x.com/mattpocockuk/status/2018303144879349828 、 https://x.com/mattpocockuk/status/2018327688725885068

### 2026-02-03: 運用中のスキル一覧を示し、Plan Mode は JIT ドキュメントだと述べた

- 要約: 現在運用中のスキルとして write-a-prd、make-refactor-request、tdd、design-an-interface、write-a-skill の5件を挙げ、まずニュースレターで共有する予定だとした（翌日にはスキルリポジトリが作成された。下記 2026-02-03 の項目）。返信では、/plans や /architecture のフォルダを維持するのは良くないとし、Plan Mode はコードの状態に基づく JIT ドキュメントのようなものだと述べた。あわせて、JIT ドキュメントは古い文書の危険を消すだけでなく、Claude Code が次に必要な分だけの文書を作ること、探索サブエージェントには Haiku 4.5 を使っていることを説明した。ほかに、JavaScript のパッケージ定義の道具の弱さ、AI は実装に密結合したテストを書いて「テスト済み」と言いがちだという批判、Claude Code を全てに使っていること、サイトに LLM 向けの sitemap.md を追加したことを述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-currently-running-2026-02-03、x-plan-mode-jit-docs-2026-02-03、x-jit-docs-haiku-explore-2026-02-03、x-js-packages-tooling-2026-02-03、x-tests-coupled-implementation-2026-02-03、x-cc-for-everything-2026-02-03、x-aihero-sitemap-md-2026-02-03
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（本人の発言のみ。運用中スキルの実物との照合は未実施。主張監査 #40、#41）
- 主張の状態: 再確認された（JIT Documentation の着想（2026-01-10、主張監査 #19）を、Plan Mode の仕組みとして具体化した）
- メモ: 参照先: https://x.com/mattpocockuk/status/2018651995830362324 、 https://x.com/mattpocockuk/status/2018620473886572556 、 https://x.com/mattpocockuk/status/2018624908402606399 、 https://x.com/mattpocockuk/status/2018636629095702992 、 https://x.com/mattpocockuk/status/2018637171742118228 、 https://x.com/mattpocockuk/status/2018600408378118188 、 https://x.com/mattpocockuk/status/2018433549435613278

### 2026-02-04: AI は悪いコードベースで悪いのであり、規模の問題ではないと述べた

- 要約: AI は大きなコードベースで悪いのではなく、悪いコードベースで悪いと述べた。AI には記憶がなく、人間のように頭をぶつけ続けて理解を蓄積できないためであり、良く構造化されたコードベース（関連コードの集約、深いモジュールの単純なインターフェース、型とテストのフィードバックループ）では新しい開発者がすぐ貢献できる。問題は AI ではなく、あなたのコードかもしれない、というのが趣旨である。一連の返信で、問題は規模ではなく質（新しい開発者がどれだけ速く立ち上がって貢献できるか）であること、20年前の本が AI 向けのコードベース構造を正確に述べていること、文書は必要最小限でよく Plan mode が JIT ドキュメントを生成すること、人間は記憶を蓄積できるが LLM は映画『メメント』の主人公のようだということ、文脈を毎回ゼロから構築するのは古いキャッシュを心配しなくてよい強みだということを補足した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-bad-codebases-2026-02-04、x-quality-not-size-2026-02-04、x-old-books-codebase-structure-2026-02-04、x-minimal-docs-jit-2026-02-04、x-llm-memento-2026-02-04、x-fresh-context-strength-2026-02-04
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（本人の投稿と返信のみ。主張監査 #42）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2019042507871429104 、 https://x.com/mattpocockuk/status/2019045280436687166 、 https://x.com/mattpocockuk/status/2019051485321904597 、 https://x.com/mattpocockuk/status/2019058549649703331 、 https://x.com/mattpocockuk/status/2019061350899548393 、 https://x.com/mattpocockuk/status/2019063291117502507

### 2026-02-05: PRD はスプリント後に捨て、進捗はコミットメッセージで受け渡すと述べた。あわせて AI コーディングコースの構成案を示した

- 要約: @TomasJansson とのやり取りで、PRD はいずれ古くなるので捨てるべきだが、スプリントの間は範囲決めの文脈として残すこと、計画の成果物は即座にアーカイブしコードとテストが最終的な証明であることを述べた。進捗の受け渡しについては、1月23日の実験案（progress.txt をやめる）から進み、コミットメッセージへ移行したと述べた。進捗記録は進捗報告ではなく、タスク選択の平滑化関数（比較的一定のタスク量にするため）だという位置づけも示した。同日、AI コーディングコースの構成案（Day 1 基礎、Day 2 ステアリング、Day 3 計画、Day 4 フィードバックループ、Day 5 Ralph、Day 6 高度なパターン）と制作中であることを示した。実践面では、ai-interviewer の PRD で Ralph を AFK 実行すること、Ralph プロンプトの優先順位（重大なバグ修正、開発基盤、新機能の tracer bullet、仕上げ、リファクタ）、タスクリストは作らない実験、プロンプトで「起きにくく」せずリントルールで「不可能」にすること、PRD を行ごとにレビューしないこと（対話の質で信頼する）などを相次いで述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prd-kill-after-sprint-2026-02-05、x-prd-scoping-context-2026-02-05、x-archive-plan-code-is-proof-2026-02-05、x-progress-commit-messages-2026-02-05、x-ai-coding-course-outline-2026-02-05、x-ralph-afk-ai-interviewer-2026-02-05、x-ralph-prompt-priorities-2026-02-05、x-no-task-list-2026-02-05、x-not-tracking-tasks-2026-02-05、x-course-patterns-2026-02-05、x-prd-no-line-review-2026-02-05、x-lint-rules-impossible-2026-02-05、x-always-read-code-lint-2026-02-05、x-custom-eslint-rule-2026-02-05、x-specify-outcomes-loop-decides-2026-02-05、x-ralph-match-engineer-behavior-2026-02-05、x-main-branch-protection-stance-2026-02-05、x-sandbox-vs-playwright-mcp-2026-02-05
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #43〜#48）
- 主張の状態: 改訂された（進捗の受け渡しは、2026-01-23 の実験案（主張監査 #20）からコミットメッセージ方式へ移行したと本人が述べた）
- メモ: 参照先: https://x.com/mattpocockuk/status/2019138067807006774 、 https://x.com/mattpocockuk/status/2019138137709273522 、 https://x.com/mattpocockuk/status/2019132883261354463 、 https://x.com/mattpocockuk/status/2019151154064564449 、 https://x.com/mattpocockuk/status/2019347035733033267 、 https://x.com/mattpocockuk/status/2019371109951721661 、 https://x.com/mattpocockuk/status/2019373096873169196 、 https://x.com/mattpocockuk/status/2019378279640129981 、 https://x.com/mattpocockuk/status/2019392767328416099 、 https://x.com/mattpocockuk/status/2019386855620251767

### 2026-02-06: Anthropic の記事と自分の実験の結論が一致すると述べ、並列エージェントの問いを立てた

- 要約: Anthropic のエンジニアリング記事に Ralph ループが取り上げられ、自分の実験と同じ結論（フィードバックループの重要性、重要なコードでの HITL と AFK のバランス）に達しているのが嬉しいと述べた（記事は並列 Claude で C コンパイラを構築するもの）。ほかに、Claude Code のフックは端末を見る必要があるときに音を鳴らすためだけに使っていること、バイパス権限で回しつつ Git への破壊力は持たせない妥協として承認フックが良いこと、タスクロックつきで複数のエージェントを並列実行する実験（git をロック機構にする）を問いかけたこと、AI によるマージ競合の解決は非常に安いためタスクの分散は事前に計画しなくてよいことを述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-anthropic-ralph-convergence-2026-02-06、x-claude-code-hooks-ding-2026-02-06、x-bypass-permissions-compromise-2026-02-06、x-parallel-agents-git-lock-2026-02-06、x-merge-conflict-cheap-2026-02-06
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（Anthropic の記事自体は材料内に未取得であり、カードのタイトルとドメインのみ確認した。主張監査 #49）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2019525724453921004 、 https://x.com/mattpocockuk/status/2019460237237813571 、 https://x.com/mattpocockuk/status/2019694577117196761 、 https://x.com/mattpocockuk/status/2019755891419931067 、 https://x.com/mattpocockuk/status/2019772667742568727

### 2026-02-07: フォロワーの急増を受けて自己紹介し、ワークショップの定員超過を伝えた

- 要約: 一夜でのフォロワーの急増を受けて自己紹介の投稿をした。開発者であり、上位1%の開発者になるためのコースを作っていること、TypeScript の魔法使いだったが AI に移ったこと、AI のノイズと VC 資金の戯言が嫌いであり、自分が見て効果のあったことだけを教えることを述べ、最良のものはニュースレターで提供するとした。カードの表示ではニュースレターの購読者は5万人超とされていた（主張監査 #15 の表示とは時点が異なる）。また返信で、2月11日のライブ Ralph ワークショップは既に定員超過で追加の枠は出せず、教材は後日コース化される予定だと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-self-introduction-2026-02-07、x-ralph-workshop-oversubscribed-2026-02-07
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（自己紹介と購読者数の表示は本人申告のみ。主張監査 #52）
- 主張の状態: 新規
- メモ: ワークショップの開催告知自体は 2026-01-22 の項目に記録済み。参照先: https://x.com/mattpocockuk/status/2019797030080537071 、 https://x.com/mattpocockuk/status/2019877415028420818

### 2026-02-08: ソフトウェアのエントロピーは必然ではないと述べた

- 要約: 返信で、ソフトウェアのエントロピーの原因は多くあるが、必然ではないと述べた。続く自分宛ての返信で、エントロピーについて考え、制御することは必然だが、エントロピーが発生すること自体は必然ではないと補足した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-software-entropy-not-inevitable-2026-02-08、x-entropy-control-inevitable-2026-02-08
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（本人の見解の表明のみ）
- 主張の状態: 新規
- メモ: 2月4日の「悪いコードベース」論（上記項目）と接続する返信群の中で述べられた。参照先: https://x.com/mattpocockuk/status/2020221436304953650 、 https://x.com/mattpocockuk/status/2020221529619845251

### 2026-02-09: 計画を読むのをやめ、設計概念の共有と grilling を重視すると述べた

- 要約: Claude が作る計画を読むのをやめたと述べた。Frederick P. Brooks のいう設計概念（design concept）は全ての設計者の間で共有され、全ての資産とは別にあるものであり、計画に先立つ対話の質から、自分と AI が同じ設計概念を共有しているかが分かる。AI に、自分の本能をはるかに超えて長く grilling させ、予想できる設計木の分岐を全て降りる。計画はその対話の圧縮版にすぎず、読む必要はない、というのが趣旨である。準備ができたら、自分を grill して PRD を書くスキルを共有する予定だともした。一連の返信では、情報は文書ではなくコードに置くべきだということ、コードはそれ自身に対して古くならないが文書は有用に保つための継続的な負荷だということ、文書をめぐる議論は30年続く同じ議論だということ、仕様からコードはきれいに導けないとして『達人プログラマー』の文言を引用したことを述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-stopped-reading-plans-2026-02-09、x-info-in-code-not-docs-2026-02-09、x-code-never-stale-2026-02-09、x-docs-debate-thirty-years-2026-02-09、x-specs-to-code-pragmatic-2026-02-09
- 出所の確かさ: 高（本人の投稿を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第1部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #50、#51）
- 主張の状態: 再確認された（grilling の方法論（主張監査 #10）の運用面を、本人の実践として表明した）
- メモ: 参照先: https://x.com/mattpocockuk/status/2020828724740923456 、 https://x.com/mattpocockuk/status/2020845540658053378 、 https://x.com/mattpocockuk/status/2020855912286548001 、 https://x.com/mattpocockuk/status/2020856030549127645 、 https://x.com/mattpocockuk/status/2020874547919020214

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

### 2026-04-24: AI Engineer のワークショップ解説「Full Walkthrough: Workflow for AI Coding」の動画が公開された

- 要約: AI Engineer 公式の講演ページで、AI コーディングのワークフローを歩行解説する96分の動画が公開された（2026-04-24 は動画の公開日）。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-aie-workshop-ai-coding-walkthrough
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: どの回（edition）のワークショップかは未特定。音声での発言確認は未了であり、格付けは2のままである。参照先: https://ai.engineer/talks/-QFHIoCo-Ko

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

### 2026-06-18: David Ondrej の動画でエージェント的エンジニアリングのワークフローを語った

- 要約: David Ondrej の YouTube 動画「Matt Pocock's Agentic Engineering Workflow (just copy him)」に出演し、エージェント的エンジニアリングのワークフローを語った。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-david-ondrej-agentic-workflow
- 出所の確かさ: 中（動画ページは直接確認したが、公開日は第三者の書き起こしリポジトリ由来、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 公開日 2026-06-18 は第三者の書き起こしリポジトリ由来であり、留保とする。音声での発言確認は未了。参照先: https://www.youtube.com/watch?v=nQwJVHCtDDY

### 2026-06-30: AI Engineer World's Fair 2026 でエージェントスキルの講演（収録）が使われた

- 要約: AI Engineer World's Fair 2026 で「Building Great Agent Skills: The Missing Manual」と題して講演した。本人は家庭の事情で現地に参加できず、収録した講演が使われた。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-aie-worlds-fair-2026-agent-skills
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 音声での発言確認は未了であり、格付けは2のままである。参照先: https://ai.engineer/talks/UNzCG3lw6O0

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

### 2026-09-26: AI Engineer Paris 2026 の講演ページ「Fixing the PR Bottleneck」が公開された

- 要約: AI Engineer Paris 2026 の公式講演ページに「Fixing the PR Bottleneck」が掲載された（Coding Agents & Software Factories トラック）。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-aie-paris-2026-pr-bottleneck
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 日付 2026-09-26 は公式講演ページの公開日表示によるもので、講演当日の日付とは限らない。音声での発言確認は未了。参照先: https://ai.engineer/talks/LlgiOCmFG_w

### 2026-10-05: スキル v1.3 を告知した（3スキルの卒業と1件の削除）

- 要約: v1.3 の変更履歴。implement-spec、pr、retro の3スキルが in-progress から engineering へ卒業し、CONTEXT.md から GLOSSARY.md（CONTEXT-MAP.md から GLOSSARY-MAP.md）へのファイル改名、resolving-merge-conflicts の削除（後継なし。プラグイン・README・ask-matt から除外し、docs ページはアーカイブとして残置）を告知した。本文は完全な変更一覧は v1.3.1 リリースへの案内である。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1-3
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md

### 2026-10-23: React Advanced London 2026 で講演と Q&A を行った

- 要約: React Advanced London 2026 に現地で登壇し、「Why Software Fundamentals Still Matter」の講演と Q&A の2枠を行った。
- 原文引用: 引用なし（出演の事実のみを記録する。発言内容の精読は未実施）
- 情報源: third-party-react-advanced-london-2026-fundamentals
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 同一枠は併催の TechLead Conf 2026 側にも掲載されるが、出演としては1件と数える。参照先: https://reactadvanced.com/schedule-offline

### 2026-10-29: X の固定投稿で新コホート「Software Factories for Real Engineers」の開始を告知した

- 要約: これまでで最も野心的なコースの撮影を終え、11月9日開始・2週間の新コホート「Software Factories for Real Engineers」を開くと告知した。主題は会社のソフトウェアファクトリー構築であり、エージェントを速くすること自体は簡単だが歯止めなく回すと低品質な成果物の量産になるため、まずブレーキ（自動レビュー、コードベース設計、DDD とユビキタス言語、ミューテーションテスト、フィードバックループ等の基礎）で品質を担保して初めて、信頼できて速くなるという主張。販売は開始済みで、過去最大規模になるとの見込みは本人の自己申告を含む。
- 原文引用: 引用なし（固定投稿の全文は転記せず、要旨のみを記録する。原文は参照先の投稿で確認できる）
- 情報源: x-mattpocockuk-pinned-software-factories、x-mattpocockuk
- 出所の確かさ: 高（本人の固定投稿をログイン済みブラウザで直接確認、2026-11-04）
- 内容の裏付け: なし（告知の存在自体は直接確認したが、コースの規模見込み等は本人の自己申告であり、独立した裏付けはない）
- 主張の状態: 新規
- メモ: 投稿時刻は個別ページの表示で 2026-10-29 05:18（タイムゾーンの明記なし。項目の日付はこの表示日による）。カードリンク「Software Factories for Real Engineers」の完全な展開 URL は https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m と確定した（2026-11-05、oq-008 は解決済み）。AI Hero 側のコース資料との対応付けは oq-002 の照合と該当月の遡行で扱う。参照先: https://x.com/mattpocockuk/status/2115538750147023323
