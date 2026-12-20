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
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-react-finland-2021-statecharts
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: XState 期の登壇。カンファレンス公式の登壇者ページと GitNation の人物ページで確認。音声で本人の単独講演であることを確認した（本人の発言では講演題は『Making legacy code delightful with state charts』）。参照先: https://react-finland.fi/2021/speakers/

### 2022-02-17: Stately 公式ブログに statechart モデリングの記事を公開した

- 要約: Stately 公式ブログに「Modelling 101: How to build a statechart from scratch」が公開され、導入部で筆者は「Stately dev Matt Pocock」と表示された。
- 原文引用: 引用なし（所属表示の記録であり、記事内容の要旨は背景範囲を超えるため記録しない）
- 情報源: stately-modelling-101-2022
- 出所の確かさ: 高（Stately 公式ページ。Published は 2022-02-17T00:00:00Z）
- 内容の裏付け: あり（vercel-monorepos-2022 が翌月に Stately の Lead Developer と表示）
- 主張の状態: 再確認された（主張監査 #1 の XState／Stately 期）
- メモ: URL 内の日付は 2022-02-14 で、ページの Published と一致しない。参照先: https://stately.ai/blog/2022-02-14-modelling-101-how-to-build-a-statechart-from-scratch

### 2022-03-03: Vercel 公式ブログで Stately の Lead Developer と表示された

- 要約: Vercel 公式ブログ「Monorepos are changing how teams build software」が本人の Turborepo に関する発言を引用し、肩書きを「Lead Developer of Stately.ai」と表示した。
- 原文引用: "Lead Developer of Stately.ai"（肩書き表示のみ）
- 情報源: vercel-monorepos-2022
- 出所の確かさ: 高（Vercel 公式ページ。Published は 2022-03-03）
- 内容の裏付け: あり（stately-modelling-101-2022 の Stately 所属表示）
- 主張の状態: 再確認された（主張監査 #1 の XState／Stately 期）
- メモ: 正式な社内職位名か対外表記かは未確認。参照先: https://vercel.com/blog/monorepos

### 2022-05-04: PodRocket に出演し XState と Stately を語った

- 要約: LogRocket のポッドキャスト PodRocket に出演し、XState と Stately について語った。本人は、2021年3〜4月頃に David Khourshid から Stately の構想を持ちかけられ、仕事を辞めて Stately に参加したこと、配信時点で数週間前に開発者から開発半分・dev advocate 半分の役割へ移ったことを述べた（2026-12-21 の経歴背景確認で公式書き起こしにより補強）。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-podrocket-xstate-stately
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: あり（Stately 参加時期は本人の発言が根拠であり、2022年2〜3月の所属は stately-modelling-101-2022 と vercel-monorepos-2022 が裏付ける）
- 主張の状態: 再確認された（主張監査 #1 の XState／Stately 期）
- メモ: 参照先: https://podrocket.logrocket.com/xstate-stately

### 2022-10-24: React Advanced 2022 で TypeScript と React の講演をした

- 要約: カンファレンス React Advanced 2022 に登壇し、「TypeScript and React: Secrets of a Happy Marriage」と題して講演した（21分。同日は同会議のリモート開催日）。
- 原文引用: 引用なし（登壇の存在と日付の記録であり、発言内容は音声で確認していない）
- 情報源: third-party-react-advanced-2022-typescript-react
- 出所の確かさ: 高（日付は主催 GitNation の公式講演ページの表示で確定、2026-11-06 の未確認棚卸し。情報源の格付けは2）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 第三者出演の棚卸し（oq-005）では「2022年（個別の日は未確認）」の日付留保付きだったため時系列へ入れていなかったが、2026-11-06 に日付が確定したため追加した。録画は Vimeo 761390679。音声での発言確認は未実施。参照先: https://gitnation.com/contents/typescript-and-react-secrets-of-a-happy-marriage

### 2022-12-20: Vercel を辞めてコンテンツ制作に専念した経緯を動画で語った

- 要約: 本人の YouTube 動画「I quit Vercel to make content」で、2022年の活動を振り返り、短い TypeScript tips 動画の反響をきっかけにフォロワーとメーリングリストが急増したこと、週3日勤務の条件で Vercel に入社してドキュメント等に携わったこと、自営で作る働き方を選んで10月に退職し Total TypeScript を発売したことを本人が語った。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: youtube-l2iVQkY6mXQ、badass-total-typescript-partner-case-study、badass-total-typescript-launch-2022、third-party-house-of-code
- 出所の確かさ: 高（本人のチャンネルの単独収録動画。音声で本人の発言を確認した。格付け1）
- 内容の裏付け: あり（勤務形態と移行自体は Badass の2資料と third-party-podrocket-zod の本人発言が裏付ける。正確な離脱月については食い違いがある）
- 主張の状態: 再確認された（主張監査 #1・#278 の Vercel 期）
- メモ: 参照先: https://www.youtube.com/watch?v=l2iVQkY6mXQ。House of Code（2024-10-23）では本人が Vercel を離れた時期を「about November, 2022」と述べた。Badass の launch 記事は2022年10月末時点で Vercel の仕事を終えつつあったと記す。正確な最終日は未解決であり、10月と11月頃の両方を併記する（oq-013）。

### 2023-01-11: This Month in React の Office Hours に出演した

- 要約: Reactiflux のポッドキャスト This Month in React の「Office Hours with Matt Pocock and MapleLeaf」に出演した。本人は2022年の経歴を振り返り、Stately の XState コアチームから DevRel を経て Vercel へ移り、Turbopack ローンチと Turborepo に関わったこと、2022年12月に Total TypeScript の最初のモジュールをローンチしたこと、この時点で XState コアチームには関与していないことを述べた（2026-12-21 の経歴背景確認で公式書き起こしにより補強）。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-tmir-office-hours
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: MapleLeaf との共演回。参照先: https://tmir.transistor.fm/episodes/office-hours-with-matt-pocock-and-mapleleaf。Reactiflux 公式書き起こし（https://reactiflux.js.org/transcripts/matt-pocock_mapleleaf）の日付は2023-01-10であり、配信日2023-01-11との差は実施日と配信日の差とみられる。

### 2023-01-17: PodRocket に出演し Zod を語った

- 要約: PodRocket に出演し、Zod について語った。本人は、Vercel に3か月・週3日勤務し、週2日をコース制作に充て、コースが伸びたため Vercel 継続ではなくコースを選んだことを述べた（2026-12-21 の経歴背景確認で公式書き起こしにより補強）。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-podrocket-zod
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 2023-07-04 に再放送回（Repeat）として再配信された同一回を含む。参照先: https://podrocket.logrocket.com/zod

### 2023-02-06: Unfiltered Build 第19回に出演した

- 要約: ポッドキャスト Unfiltered Build の第19回に出演し、TypeScript について語った。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-unfiltered-build-ep19
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 候補側の日付（2023-03-07）は、番組公式ページの公開日表示（2023-02-06）と食い違うため採用しなかった。参照先: https://podcast.unfilteredbuild.com/episodes/ep19-typescript-wizardry-matt-pocock/

### 2023-04-04: This Month in React の2023年3月号に代役として参加した

- 要約: This Month in React の「This Month In React – March 2023」に、通常ホストの代役として参加した。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-tmir-march-2023
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先は番組公式のエピソード一覧。参照先: https://tmir.transistor.fm/episodes?page=2&per=20

### 2023-05-05: ライブ配信で Total TypeScript の売上が100万ドルを超えたと述べた

- 要約: 金曜のゆるいコーディング配信（Vue の学習に取り組む回）の終盤で、Total TypeScript の近況として、売上が100万ドルを超えたことを本人が述べた。翌週に無料の新コンテンツを出す予定にも触れた。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: youtube-Ct4vOdh8ma4
- 出所の確かさ: 高（本人のチャンネルのライブ配信。音声で本人の単独発言を確認した。格付け1）
- 内容の裏付け: なし（売上額そのものに独立した裏付けは無い。本人の発言の存在が主題）
- 主張の状態: 新規
- メモ: 主張監査 #5 の一次証拠（「2023年5月時点で100万ドル超」は本人の発言として裏付けが取れた）。250万ドルという数字（第三者情報のみ）とは別の数字であり、混同しないこと。約173分の長尺配信のため、確認は冒頭・中盤・末尾のサンプリングによる（全編の書き起こし自体は存在する）。参照先: https://www.youtube.com/watch?v=Ct4vOdh8ma4

### 2023-07-31: PodRocket で TypeScript の質問に答えた

- 要約: PodRocket の「Matt Pocock answers your TypeScript questions」に出演し、TypeScript の質問に答えた。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-podrocket-typescript-questions
- 出所の確かさ: 高（書き起こしの公開ファイルで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 音声で本人の発言を確認済み。候補側の日付（2021-12-02）は、番組説明文（July mailbag）と音声内容（TypeScript 5 への質問）から 2023-07-31 が正しいと判断し、採用しなかった。参照先: https://assets.fireside.fm/file/fireside-images-2024/podcasts/transcripts/3/3911462c-bca2-48c2-9103-610ba304c673/episodes/5/5ad0d6a2-8f2a-40c6-80ca-01aa48508f1a/transcript.txt

### 2023-08-02: Whiskey Web and Whatnot 第102回に出演した

- 要約: ポッドキャスト Whiskey Web and Whatnot の第102回に出演し、TypeScript、React、API の問題について語った。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-whiskey-web-ep102
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 日付は配信サービス側の表示が8月2〜3日で揺れるため、8月2日を採用し留保とする。番組公式エピソードページと書き起こし、音声で確認（番組フィード上の公開日は8月3日）。参照先: https://whiskey.fm/typescript-react-and-api-issues-with-matt-pocock

### 2023-08-11: PodRocket の roundup 回で発言の抜粋が再利用された

- 要約: 複数ゲストの発言を再編集した PodRocket の roundup 回「Matt Pocock, Minko Gechev, and next-gen React」が配信され、Pocock の発言は 2023-07-31 回の抜粋の再利用だった。
- 原文引用: 引用なし（抜粋元の TypeScript 質問回は音声で確認済み。本項目は再利用の記録である）
- 情報源: third-party-podrocket-nextgen-react-roundup
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 新規の発言源としては扱わない。参照先: https://podrocket.logrocket.com/tags/typescript?page=1

### 2023-12-12: React Day Berlin 2023 で React の型についてリモート登壇した

- 要約: React Day Berlin 2023 にリモートで登壇し、「React's Most Useful Types」と題して講演した。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-react-day-berlin-2023-useful-types
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: GitNation の講演ページで確認（Vimeo 888245373 の録画の音声を確認済み。ただし書き起こしの中間部にスペイン語の区間があり、その区間は同時通訳音声の可能性があるため、英語原音声では確認できていない）。参照先: https://gitnation.com/contents/typescript-tricks-for-building-better-react-apps

### 2024-06-17: How About Tomorrow? に出演しボイスコーチ時代を語った

- 要約: ポッドキャスト How About Tomorrow? に出演し、歌唱講師・ボイスコーチ・アクセントコーチ・パブリックスピーキングコーチを約6年務めたこと、Guildford School of Acting で修士課程を学んだこと、ロンドンを離れたいことが開発者へ移る理由だったことを語った。
- 原文引用: 引用なし（公式書き起こしの要旨のみを記録する）
- 情報源: third-party-how-about-tomorrow-ep96
- 出所の確かさ: 中（番組公式書き起こしで内容を確認。配信日は第三者の配信一覧の表示による留保付き）
- 内容の裏付け: あり（third-party-unfiltered-build-ep19 の番組紹介が Guildford School of Acting の修士課程を記す）
- 主張の状態: 新規（主張監査 #280）
- メモ: 音声自体は未確認。参照先: https://tomorrow.fm/96/transcript

### 2024-10-23: House of Code に出演し TypeScript コース作りを語った

- 要約: Cory House のポッドキャスト House of Code に出演し、「Creating a TypeScript Course with $2.5 Million in Sales with Matt Pocock」と題して、TypeScript コースの制作について語った。
- 原文引用: 引用なし（出演の存在と日付の記録であり、発言内容は音声で確認していない）
- 情報源: third-party-house-of-code
- 出所の確かさ: 中（日付は配信プラットフォーム Podtail が表示する配信フィード（RSS）の公開日時で確定、2026-11-06 の未確認棚卸し。番組自身の書き起こしページには日付表示が無い。情報源の格付けは2）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 第三者出演の棚卸し（oq-005）では「2024年末〜2025年とみられる」の日付留保付きだったため時系列へ入れていなかったが、2026-11-06 に配信フィードの日付表示（Published: 2024-10-23）で確定したため追加した。Listen Notes の番組ページの「全6回、2024-10-23 開始」とも整合する。タイトル中の売上額は番組側のタイトル表記であり、その裏付けの扱いは主張監査 #5 に従う（本人の発言として確認できたのは2023年5月時点で100万ドル超まで）。参照先: https://podtail.com/fi/podcast/house-of-code/creating-a-typescript-course-with-2-5-million-in-s/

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
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-contejas-code
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 同日付の AI Hero 記事（evals 論）とは別の出演記録である。候補側の日付（2024-02-08）は、番組公式ページの表示（2024-11-18）と音声内容と食い違うため採用しなかった。参照先: https://shows.acast.com/contejas-code/episodes/matt-pocock-total-typescript

### 2024-12-03: JavaScript Jabber 第660回に出演した

- 要約: ポッドキャスト JavaScript Jabber の第660回「TypeScript Success: Integration, Type Checking, and Generics」に出演した。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-javascript-jabber-660
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: URL は運営元 Top End Devs の公式エピソード一覧ページ。音声確認の留保として、エピソード内に動的に挿入された広告区間があり、その区間は本人の発言ではない。参照先: https://topenddevs.com/podcasts/javascript-jabber?p=489&page=5

### 2025-01-02: AI SDK の採用方針を記事で明言した

- 要約: プロバイダごとに異なる API へ直接組むとラッパーコードが膨らみベンダーロックインに陥るという問題を論じ、統一 API を持つ Vercel AI SDK を「AI 機能を作る際に最初に手にする道具の1つ」であり AI Hero の基盤部品にする計画だと、著者自身の採用方針を明言した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-vercel-ai-sdk
- 出所の確かさ: 高（本人の公式サイトの記事、2026-11-05 精読）
- 内容の裏付け: 対象外（本人の方針表明自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/vercel-ai-sdk

### 2025-03-14: Anders Hejlsberg へインタビューした

- 要約: 本人の YouTube ライブ配信で、TypeScript のリードアーキテクトである Anders Hejlsberg（本人が自己紹介）へインタビューした。TypeScript の Go への移植（ネイティブ化）発表直後の対談で、約10倍の高速化をチームが既に体感していることや、「破壊的変更は絶対に出さない」というコンパイラ開発の哲学が語られた。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: youtube-NrEW7F2WCNA
- 出所の確かさ: 高（本人のチャンネルのライブ配信。音声でホストとゲストの話者を特定した。格付け1）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.youtube.com/watch?v=NrEW7F2WCNA

### 2025-08-04: The Developer's Journey に出演しキャリア遍歴を語った

- 要約: ポッドキャスト The Developer's Journey の回『Imposter Syndrome is Lying to You』に出演した。演劇専攻・歌唱講師という非伝統的な経歴から開発者になった経緯、インポスター症候群との付き合い方、DevRel という職種との出会い、昇進・昇給は社内で声を上げることと転職で得られるという持論を語った。AI エンジニアリング論は薄めである。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: developers-journey-ep4
- 出所の確かさ: 高（番組公式ページで確認し、2026-11-05 に音声で本人の発言と話者を確認）
- 内容の裏付け: 対象外（本人の経歴の語り自体が主題）
- 主張の状態: 新規
- メモ: ホストは Ronald Dolph と Olivia McVicker。参照先: https://shows.acast.com/the-developers-journey/episodes/developers-journey-episode-4-matt-pocock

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
- メモ: 再編宣言の投稿は編集済みであり（X 画面の表示時刻 21:04。表示時刻は snowflake 由来の生成時刻と分単位で一致し、最終更新時刻であるかは未確認）、編集前の文面は未確認。参照先: https://x.com/mattpocockuk/status/2011409093739635015 、 https://x.com/mattpocockuk/status/2011428939810357628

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

### 2026-01-16: Dex Horthy へインタビューした

- 要約: 本人の YouTube ライブ配信で、Dex Horthy（HumanLayer。本人が冒頭で名乗り自己紹介）へインタビューした。彼の AI Engineer 講演を起点に、タスクのサイズ設計（変更→テスト→修正→コミットを小さいコンテキストで回せる大きさにすること）や、エージェントが使えるコンテキストは思っているより小さいという認識、コード品質を強調する姿勢が語られた。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: youtube-NKu3T9FUjmU
- 出所の確かさ: 高（本人のチャンネルのライブ配信。音声でホストとゲストの話者を特定した。格付け1）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.youtube.com/watch?v=NKu3T9FUjmU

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

### 2026-01-15〜23: 未確認棚卸しで回収した1月分の返信群（progress.txt の平滑化関数の初出を含む）

- 要約: 2026-11-07 の未確認棚卸し（X ブラウザ便）で、1月15日の窓を全面的に掘り直し（個別検証55件）、短い返信の ID を回収し（実測101件）、1月23日窓で目撃されていた長めの返信21件をすべて個別ページで確定した。台帳へ126件を追加した（1月分は93件から219件）。中心的な回収分は、progress.txt を「プロジェクトのログではなく、エージェントが実行したタスクの種類と規模の文脈を与える平滑化関数」と位置づけた 2026-01-23 の @d4m1n 宛て返信と、直近10〜20件のコミットメッセージで作業範囲の感覚を与えるという @ramburglar 宛て返信であり、主張 #44 の初出は2月5日ではなく1月23日だったことが確定した。その他の回収分には、Ralph の定義（停止条件付きのループ）への澄清、docker sandbox → gh auth login の手順、コード品質は Ralph を健全に保つために不可欠だという表明、暗号資産への距離置き、PRD の中身（番号付きユーザーストーリーの巨大な塊）の説明などがある。
- 情報源: x-progress-txt-smoothing-function-2026-01-23、x-progress-smoothing-ten-twenty-commits-2026-01-23、x-ralph-definition-loop-with-stop-condition-2026-01-23、x-docker-sandbox-gh-auth-login-flow-2026-01-23、x-code-quality-essential-ralph-sanity-2026-01-23、x-crypto-speculation-distancing-2026-01-23、x-prd-numbered-user-stories-blob-2026-01-15（ほか回収分の情報源は data/sources.json と台帳 data/x-ledger.jsonl に記録）
- 出所の確かさ: 高（全件個別ページで ID・時刻・全文を確認、2026-11-07。snowflake 由来の JST 日時との照合で不一致なし）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 既存の主張 #44 の根拠を補強（初出の遡及）
- メモ: 項目ごとの処理結果と範囲判定は docs/x-coverage.md の各月の備考とプロジェクト記録の進捗（2026-11-07 未確認棚卸し（X 分）の統合）に記録した。1月の X 記事2本は全文確認済みに更新した（情報源 x-article-getting-started-with-ralph-2026-01-08、x-article-plan-mode-2026-01-09）。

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

### 2026-02-09: 「計画を読まない」議論で、制約は作ることで引き出されると述べた

- 要約: 上記の「計画を読むのをやめた」投稿のスレッドでの追加の返信群。grilling では全ての制約を捉えきれないのは事実だが、制約や望ましさを正しく引き出す方法は話すことではなく作ることであり、大抵は tracer bullet で作らせて実現可能性の問題を早く片付けるとした。AI の要約能力を概ね信頼していること、設計概念の出典である Brooks の著書は冗長で煮え切っておらず勧めるとは限らないと評価したこと、読むのをやめたのは計画でありコードを読むのをやめたとは言っていないと範囲を明確にしたことを述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-constraints-elicited-by-building-2026-02-09、x-tracer-bullets-feasibility-2026-02-09、x-trusts-ai-summarization-2026-02-09、x-brooks-book-assessment-2026-02-09、x-not-stopped-reading-code-2026-02-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第2部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #53。「計画は対話の圧縮版」（#50）の範囲の明確化を含む）
- 主張の状態: 再確認された（grilling の方法論（主張監査 #10）と #50 の運用面を補足した）
- メモ: 参照先: https://x.com/mattpocockuk/status/2020845280711815524 、 https://x.com/mattpocockuk/status/2020859385560371280 、 https://x.com/mattpocockuk/status/2020834031181746222 、 https://x.com/mattpocockuk/status/2020844941052912084 、 https://x.com/mattpocockuk/status/2020862648955387996

### 2026-02-10: 「doc rot」と名付け、危険な git コマンドへのフックのスキルを公開した。あわせて AI を操る技能の将来を論じた

- 要約: コメント欄で生まれた「doc rot」という言葉を取り上げた。LLM が吐き出す計画や文書が古くなって将来のセッションを壊す現象を指し、その対策として、文書はコードへ変換し、コードを真実の源とすべきだとした。文書への自分の意見は LLM 以前から変わっていないとも述べた。Claude Code が危険な git コマンドを実行するのを止める方法として、フックをスキルとしてまとめ、短縮リンクで公開した（Docker サンドボックスで Ralph を回すとき必須）。確率的なシステムを信頼する理由はなく、ガードレールは絶対に必須だともした。スレッドの続きでは、アプリケーションの振る舞いを前もって網羅的に仕様化できるとは依然思わないこと、番号付きユーザーストーリーの PRD は読む量が多いこと、Claude Code のコースを近々公開する予定であること、こうしたシステムの評価は非常に難しいことを述べた。別の投稿では、今後10〜20年は AI を操ることが多くの産業で非常に価値ある技能になり、開発者は先行者として楽観できるという見方を示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-doc-rot-term-2026-02-10、x-code-source-of-truth-2026-02-10、x-docs-opinions-unchanged-2026-02-10、x-git-hooks-skill-2026-02-10、x-guardrails-essential-2026-02-10、x-no-exhaustive-upfront-spec-2026-02-10、x-prd-numbered-stories-reading-2026-02-10、x-claude-code-course-soon-2026-02-10、x-evaluating-systems-hard-2026-02-10、x-wrangling-ai-optimism-2026-02-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第2部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #54、#55。フックのスキルの実物は mattpocock/skills に収録され精読済み（github-skills-git-guardrails-claude-code）であり、公開の事実の扱いは #55 にある）
- 主張の状態: 再確認された（文書をコードに置く立場（#51）と事前仕様化への懐疑（#19）を再表明し、「doc rot」の命名を新たに加えた）
- メモ: フックのスキルの短縮リンク https://aihero.dev/s/jiOinX は展開 URL を記録した（リンク先のページ自体はこの遡行では開いていない）。AI Hero では同日に git-guardrails スキルの記事も公開されている（下記 2026-02-10 の記事項目）。参照先: https://x.com/mattpocockuk/status/2021190906540437593 、 https://x.com/mattpocockuk/status/2021232187152936962 、 https://x.com/mattpocockuk/status/2020897186603524605

### 2026-02-11: フックの強制は決定的にすべきだとし、LLM のばらつきへの規則を述べた

- 要約: 前日のフックのスキルのスレッドの続き。ほぼ無償で決定的に強制できるのに、なぜしないのか。特定の振る舞いへの RL は驚くほど高くつく、とした。LLM のばらつきへの自分の規則は、自分が代表的なサンプルを目にすることは決してないと仮定することだとし、YOLO モードで問題が起きたことは自分には無いが、起きた人を大勢知っていると述べた。別のスレッドでは、plan mode の有用性は JIT ドキュメントの生成にある（仕事の完了に必要なファイルとパターンの理解）という 2月3日の説明を再確認した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-deterministic-enforcement-vs-rl-2026-02-11、x-llm-variance-rule-2026-02-11、x-plan-mode-jit-documentation-2026-02-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第2部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #56、#57）
- 主張の状態: 再確認された（Plan Mode＝JIT ドキュメント（#40）を再表明した）
- メモ: 参照先: https://x.com/mattpocockuk/status/2021312435253096531 、 https://x.com/mattpocockuk/status/2021518282709143713 、 https://x.com/mattpocockuk/status/2021598977364267165

### 2026-02-12: ライブ Ralph ワークショップの参加者の振り返りに感謝を述べた

- 要約: 参加者 @aniketapanjwani の、2月11日のライブ Ralph ワークショップの振り返り投稿への返信で、ワークショップを通じた素晴らしい貢献に感謝すると述べた。この返信により、1月に告知されていたワークショップ（2月11日 9時〜13時（PST）、最大40人）が実際に開催されたことが、本人の側から裏付けられる
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-workshop-held-2026-02-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第2部）
- 内容の裏付け: なし（開催の裏付けは本人の返信のみ。参加者の振り返り投稿自体は第三者の投稿であり、情報源としては登録していない。主張監査 #58）
- 主張の状態: 再確認された（1月22日に告知したワークショップ（時系列の 2026-01-22 の項目）の実施）
- メモ: 参照先: https://x.com/mattpocockuk/status/2021848113766428838

### 2026-02-13: TDD スキルを公開し、ソフトウェア品質をめぐる投票の結果を示した

- 要約: Claude Code で TDD を使うスキルを公開したと投稿した。以前は実装に密結合した駄目なテストが大量にできたが、今は必要なテストだけが実際の振る舞いを検証する、という対比で紹介し、短縮リンクを示した。夜には、Ralph ワークショップで聞いたという質問（AI コーディングの時代にソフトウェアの品質は人間と書く時代より重要か、同じか、劣るか）の投票結果を示した（1,411票。より重要 47.3%、同じ 25.2%、劣る 16.7%、その他 10.8%）。自分は「より重要」派であり、LLM との新しい会話は毎回コードベースの新人と同じで、コードベースが整理されフィードバックループが良いほど良い結果が得られる、と述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tdd-skill-published-2026-02-13、x-software-quality-poll-2026-02-13、x-quality-matters-more-2026-02-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第2部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #59、#60。TDD スキルの実物と紹介記事は深掘りで確認済み）
- 主張の状態: 再確認された（TDD の規則（#11）と、コードベースの質が結果を決めるという立場（#42）を再表明した）
- メモ: 短縮リンク https://aihero.dev/s/VklZvQ は展開 URL を記録した（リンク先のページ自体はこの遡行では開いていない）。カードのタイトルは深掘りで登録した紹介記事（aihero-skill-test-driven-development-claude-code）と一致する。参照先: https://x.com/mattpocockuk/status/2022036754648166527 、 https://x.com/mattpocockuk/status/2022320332808286571 、 https://x.com/mattpocockuk/status/2022324652379357441

### 2026-02-13: コードベース論と TDD の議論で、AI の無状態性と深いモジュールを論じた

- 要約: 前日から続く大きなコードベースをめぐる議論（「A possible future」投稿のスレッド）と TDD スキルのスレッドで相次いで述べた。AI は人ではなく、記憶も状態を持つキャッシュもない無状態な確率的過程であり、「同じ AI」という言い方には悪い前提が含まれるとした。地獄のようなコードベースからでも小さな漸進で抜け出せるとし、TDD については、ループにモジュール設計の感覚を組み込むべきであり、単体テスト対統合テストは偽の二分法で、深いモジュールと単純なインターフェースを設計してそのインターフェースをテストするのが自分のフローだとした。スキルは利用者をその方向（欲しいモジュールの種類を具体的に考えさせる）へ誘導するものだとも述べた。あわせて、Vercel には 2022 年から在籍していないことを明らかにした
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-stateless-stochastic-2026-02-13、x-tdd-module-design-2026-02-13、x-deep-modules-test-interfaces-2026-02-13、x-skill-steers-deep-modules-2026-02-13、x-hellish-codebase-incremental-2026-02-13、x-not-at-vercel-since-2022-2026-02-13
- 出所の確かさ: 高（本人の返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第3部）
- 内容の裏付け: あり（TDD とモジュール設計の方法論は、TDD スキルとコードベース設計のスキルの実物と整合する。主張監査 #63。AI の無状態性と Vercel の退職時期は本人の発言のみ。主張監査 #62、#68）
- 主張の状態: 再確認された（LLM には記憶がないという立場（#42 関連）と、深いモジュールによる設計（#12）を再表明し、TDD の規則（#11）をモジュール設計の観点で補った）
- メモ: 参照先: https://x.com/mattpocockuk/status/2022069167344824618 、 https://x.com/mattpocockuk/status/2022284781879230953 、 https://x.com/mattpocockuk/status/2022269927302865001 、 https://x.com/mattpocockuk/status/2022239492036534660 、 https://x.com/mattpocockuk/status/2022067305061220424 、 https://x.com/mattpocockuk/status/2022065511216153000

### 2026-02-13: ソフトウェア品質を「新人の立ち上がり速度」と定義し、「仕様はコンパイラ」の比喩に反論した

- 要約: 投票のスレッドの文脈で、ソフトウェア品質を「新人がどれだけ速く立ち上がって、そのコードベースに変更を加えられるか」と定義しようと述べた（従来「Let's define it」投稿として別件に扱われていたものと同一の1件であることが第4部で確定した）。また @unclebobmartin への返信では、「仕様はコンパイラ」という比喩に同意できないとし、AI は仕様をコードへ確実にコンパイルできるほど良いということと、AI はコードベースを自分に説明できるほど良くないということは両立しないと述べた。同日には短い返信2件（@sereck28 宛てと、@schteppe 宛ての、「LLM を訓練データより賢くすることはできない」という言明への懐疑と出典の要求）も確定した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-quality-defined-onboarding-speed-2026-02-13、x-spec-as-compiler-disagreement-2026-02-13
- 出所の確かさ: 高（本人の返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第4部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #69、#70。品質の定義は、コードベースの質が結果を決めるという立場（#42）と品質はより重要だという立場（#60）の具体化）
- 主張の状態: 再確認された（#42 と #60 の立場を、定義と反論の形で具体化した）
- メモ: この4 ID は第2部の残作業リストに残っていたもので、第4部で個別ページにより確定した。台帳には既存行が無かったため新規行として追加した。引用投稿2件（ID 2022321127154991196、2022322034919768432）はこの定義の返信を引用したものであり、台帳の link_note を確定済みに更新した。参照先: https://x.com/mattpocockuk/status/2022320794299138097 、 https://x.com/mattpocockuk/status/2022034705861030141

### 2026-02-13: ソフトウェアエントロピーの「ありうる未来」を描き、静的な文書の維持に疑問を示した

- 要約: ありうる未来として、現在の LLM は監督なしではコードベースを悪化させるが、やがて触れるたびに良くするようになり、その時点で人間のレビューは不要になって入出力だけを見るようになる、という見通しを述べた（Opus 4.5 で初めてエントロピーが管理可能と感じた、とも）。直後の自分宛て返信で、これはエンジニアの仕事を完全に作り替えうる未来として書いたが真かは分からない、と留保した。@unclebobmartin への返信では、静的な文書の維持は、システムに自身の振る舞いを説明させられる世界では意味をなさないと述べた。@cagataykalan への短い返信では、エントロピーを止めるには100%ではなく51%の改善で足りると述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-entropy-possible-future-2026-02-13、x-entropy-future-caveat-2026-02-13、x-static-docs-maintenance-meaningless-2026-02-13、x-entropy-fiftyone-percent-2026-02-13、x-hellish-codebase-incremental-2026-02-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #96、#97、#98）
- 主張の状態: 新規（エントロピーは必然ではないという立場（2026-02-08）に、未来像と漸進の目安を加えた）
- メモ: 最終確定分（統合バッチ10）で追加した項目。参照先: https://x.com/mattpocockuk/status/2022005584828997932 、 https://x.com/mattpocockuk/status/2022024616172978486

### 2026-02-14: 技術的負債を溜めるほど遅くなると述べた

- 要約: 前日の品質をめぐる投票のスレッドの続きで、技術的負債を溜めるほど遅くなると反対した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tech-debt-slows-2026-02-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第2部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #61）
- 主張の状態: 再確認された（コードベースの質と速度の関係（#42）の表明）
- メモ: 2月14日分はこの時点で投票スレッド内の2件のみ確認済みであり、2月14日窓自体は未実施（第3部で継続）。参照先: https://x.com/mattpocockuk/status/2022357990792400919

### 2026-02-14: 人間にとって良いコードベースはエージェントにとっても良いと述べた

- 要約: @johnlindquist への返信で、コードベースにおいて、人間にとって良いものとエージェントにとって良いもののベン図は円（完全に一致する）だと思うと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の投稿で確認できる）
- 情報源: x-good-for-humans-agents-circle-2026-02-14
- 出所の確かさ: 高（本人の返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第3部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #66）
- 主張の状態: 再確認された（コードベースの質が結果を決めるという立場（#42、#60 関連）の一般化）
- メモ: 2月14日窓で確認した追加分はこの1件のみであり、2月14日分は計3件となった。参照先: https://x.com/mattpocockuk/status/2022401476010872877

### 2026-02-16: Cognitive Debt を紹介し、インターフェースの共有理解とグレイボックスモジュールを対策として示した

- 要約: Margaret Storey の記事を引いて Cognitive Debt（認知的負債）の概念を紹介し（エージェントが理解しやすいコードを作っても、関わる人間が筋を見失い、プログラムが何をすべきか分からなくなることがある）、自分の対策の理論をスレッドで述べた。チーム全体でコードベースの共有理解を保つ必要があるが、理解すべきは全ての実装ではなくインターフェースだけであり、小さいインターフェースを持つ「グレイボックスモジュール」を大量に持つことが鍵で、インターフェースは人間が設計し実装は AI が管理する。共有理解を保つ規律は未解決の問題とし、ペアプログラミング、AI による主要インターフェースの週次報告、インターフェース変更への RFC を案として挙げた。あわせて、Cognitive Debt はコーディングの基礎の知識で回避可能であり、AI コーディングのパニックは文字通り全て20年前の基礎（RTFM）で答えられると述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cognitive-debt-intro-2026-02-16、x-shared-understanding-interfaces-2026-02-16、x-grey-box-modules-2026-02-16、x-keeping-shared-understanding-2026-02-16、x-cognitive-debt-avoidable-2026-02-16、x-rtfm-fundamentals-2026-02-16、third-party-storey-cognitive-debt-2026
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第3部。Storey の記事は原典ページで確認）
- 内容の裏付け: あり（Cognitive Debt の概念の出所は Storey の記事 third-party-storey-cognitive-debt-2026 で確認。主張監査 #64。対策の理論と RTFM の主張自体は本人の発言のみ。主張監査 #65、#67）
- 主張の状態: 新規（Cognitive Debt への言及は初出。深いモジュールによる設計（#12）の発展形）
- メモ: 投稿側のカードの完全な展開 URL は未確認であり、記事の URL はカードのタイトルと表示された部分的な URL との一致から特定して原典を確認した。参照先: https://x.com/mattpocockuk/status/2023345536255111485 、 https://x.com/mattpocockuk/status/2023352416955977923 、 https://x.com/mattpocockuk/status/2023353785121177957

### 2026-02-17: テスト書きの指示群を相次いで述べ、新コースの撮影を開始した

- 要約: 新しい AI コーディングコースの撮影初日を報告した（画像つき）。テストを書くエージェントへの指示を相次いで述べた。「型システムが既に保証することのテストを書くな」（駄目なテストの一群全体を防ぐ）、「振る舞いの検証にはインターフェースで使えるメソッドだけを使え」、テストを1つだけ書かせてそのテストを通すコードだけを実装させる、「テストを書け。多すぎず。主に統合テスト」、新機能では red-green リファクタの進め方がテストが価値あるものを検証していることを保証する、指示はモデル非依存であるべき（新しい人気モデルが出たら差し替えられるように）。コーディングエージェントではメモリを使うな、無状態こそ強みであり古いメモリによるキャッシュ問題を防ぐ、とも述べた。この分野の最良の本は20年前に書かれた（『リファクタリング』『エクストリームプログラミング』『達人プログラマー』に戻れ）とし、制作中のコースの売りの一つは、20年前から知られていたが部分的にしか実装されてこなかった知識を使うことだとした。タスク管理では、別のタスクマニフェストは最初は採用したが後に捨てた（また試すかもしれない）とし、他者の Ralph フレームワークについては、PRD から直接ではなく依存関係つきのタスクのかんばんへ分解する点と、タスクの状態と説明が同じ場所にある点を評価した。モデルの選択では、オープンなモデルでは SOTA の性能は得られず、モデルの良し悪しを正しく検証するならクローズドなモデルを使うべきで、初心者には勧めないと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-new-course-filming-day-one-2026-02-17、x-dont-test-type-system-guarantees-2026-02-17、x-test-via-interface-methods-only-2026-02-17、x-one-test-at-a-time-2026-02-17、x-write-tests-mostly-integration-2026-02-17、x-red-green-refactor-guarantees-2026-02-17、x-instructions-model-agnostic-2026-02-17、x-stateless-memory-strength-2026-02-17、x-best-books-twenty-years-ago-2026-02-17、x-course-usp-twenty-year-knowledge-2026-02-17、x-task-manifest-discarded-retry-2026-02-17、x-ralph-framework-kanban-praise-2026-02-17、x-open-models-not-recommended-2026-02-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第4部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #71〜#75、#81。テストの指示群は TDD の規則（#11）と整合する）
- 主張の状態: 再確認された（TDD の規則（#11）と AI の無状態性（#62）、20年前の基礎への回帰（#67）を、具体的な指示と実践の形で再表明した）
- メモ: @OneAbodFTW 宛ての別の返信では「agents.md はあまり勧めない」としてガイドのカードを示したが、カードの完全な展開 URL は未確認であり、台帳にリンク未確認として記録した。参照先: https://x.com/mattpocockuk/status/2023687545352323216 、 https://x.com/mattpocockuk/status/2023712176729715184 、 https://x.com/mattpocockuk/status/2023738630674448629 、 https://x.com/mattpocockuk/status/2023705450240262304

### 2026-02-18: 「100% AI 寄与コードで起きた脳の変化9つ」を公表し、PGLite のテスト構成を述べた

- 要約: 数か月間、自分のコードの100%が AI の寄与になったとして、「脳の変化9つ」をオリジナル投稿で公表した。(1) 統合テストを考える時間が大幅に増えた (2) pre-commit フック・CI・強い型による摩擦が非常に望ましくなった (3) AI には UI の趣味がないため、PRD に進む前に試作を極めて積極的に行う (4) AI にはアーキテクチャの趣味がないため、欲しいモジュールを極めて明示的にし、インターフェースを考える (5) 単純なインターフェースを持つ深いグレイボックスモジュールが王であり、箱の中は AI に任せて認知的負荷を下げる (6) 依存性注入と強く型付けされたエラーに Effect.ts を多用するようになった (7) メタプログラミングが増え、自分のスキルを再現可能な手順（SOP）化した (8) 文書は多いほど良いと思っていたが doc rot は実在し、plan mode で JIT ドキュメントを生成させるほうが良い (9) LLM がコードベースに加える変更に追いつく認知的負荷が大幅に増えた。自分の目標は AI をできる限り AFK で回すことだとも述べた。テスト基盤では、テスト用のインメモリ Postgres として PGLite を初めて使い、Drizzle ORM との組み合わせが非常に良いとした。理由は設定の極端な単純さと並列化であり、開発では実 Postgres でのスモークテストも併用するため表面積は小さいとした。エージェントの素の振る舞いは本当に悪いが、少しの方向付けと構造を与えれば実際によくやる、とも述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-brain-changes-nine-2026-02-18、x-goal-maximize-afk-2026-02-18、x-pglite-first-use-drizzle-2026-02-18、x-pglite-rationale-2026-02-18、x-agents-base-behavior-direction-structure-2026-02-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第4部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #76〜#79。グレイボックスモジュールは #65、doc rot は #54 の再表明を含む）
- 主張の状態: 再確認された（AFK 志向（#6、#9）とグレイボックスモジュール（#65）、doc rot（#54）を、数か月の実践の総括として再表明した）
- メモ: 「脳の変化9つ」の自分宛て返信でニュースレターでの詳述を示したが、カードの完全な展開 URL は未確認。また Ralph プラグイン批判の記事へのリンクつき返信と、PGLite のファイルシステム向け設定へのリンクつき返信もあったが、いずれもカード・リンクの完全な展開 URL は未確認であり、台帳にリンク未確認として記録した。参照先: https://x.com/mattpocockuk/status/2024049581529460839 、 https://x.com/mattpocockuk/status/2023815495062090066

### 2026-02-19: 試作→洗練→消去→実行の手順と、文書を書く無駄を述べた

- 要約: 自分の手順は「試作→洗練→消去→実行」で上手くいっていると述べた。文書については、AI がその場で必要な文書を生成できるなら文書を書くのは無駄な努力であり、doc rot もある（LLM は矛盾する情報の解消が苦手）ためだと補足した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prototype-refine-clear-execute-2026-02-19、x-doc-rot-llm-conflicting-info-2026-02-19
- 出所の確かさ: 高（本人の返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の第4部）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #80。doc rot の補足は #54 へ反映した）
- 主張の状態: 再確認された（文書をコードに置く立場（#51）と doc rot（#54）を補足した）
- メモ: 2月19日窓は最終確定分（統合バッチ10）で全量を個別ページにより確定した（この項目の2件は第4部で先行して確定したもの）。参照先: https://x.com/mattpocockuk/status/2024330042029785125 、 https://x.com/mattpocockuk/status/2024323429847924884

### 2026-02-19: /do-work スキルを各リポジトリに入れていると述べた

- 要約: 各リポジトリに /do-work スキルを入れていて気に入っていると述べた。死ぬほど単純で、機能構築とバグ修正のやり方を符号化したもので、段階は 1. Plan、2. Explore、3. Build、4. テストと型を実行、5. Commit。各段階に複雑さをぶら下げられ（新フロントエンドのインターフェースでは使い捨てルートで複数の試作、バックエンドでは RGR、フロントエンドでは agent-browser で QA）、追加分はそれぞれ別の markdown ファイルに置いてコンテキストを圧迫しない。AGENTS ファイルの外に保てることが決定的に重要で、AGENTS はほぼ空であるべきだとした。翌20日には自身の投稿を引用して /do-work のほうがずっと好みだと述べ、一方で /do-work が doc rot しやすいのではないか、なぜ要約してコミット履歴に入れないのかという問いも立てた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-do-work-skill-2026-02-19、x-do-work-preferred-quote-2026-02-20、x-do-work-doc-rot-question-2026-02-20
- 出所の確かさ: 高（本人の投稿・引用を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #82）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ10）で追加した項目。参照先: https://x.com/mattpocockuk/status/2024488394429014134

### 2026-02-19: 次のコースは3月下旬と述べた。あわせて smart zone の考えを示した

- 要約: @Baileybillyb への返信で、次のコースは3月下旬だと思うと述べた。オリジナル投稿では、どのコーディングエージェントの夢も同じ仕事をより少ないトークンでこなすことであり、それは smart zone（コンテキストの最初の40〜50%）にいる時間を増やすことだとし、サブエージェントは非常に優雅な解でこれから至る所で見られるだろうと述べた。@ykgup への返信では、コストよりも smart zone／dumb zone の制約を気にするとし、Haiku 4.5 は非常に強い探索モデルだと述べた。@SamReaves への返信では、自分の処理能力が大幅に増え、今後も増えると予測していると述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-next-course-late-march-2026-02-19、x-smart-zone-fewer-tokens-2026-02-19、x-smart-zone-over-cost-haiku-2026-02-19、x-processing-capacity-growth-2026-02-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #81 の時期の確定と #95）
- 主張の状態: 新規（smart zone の定義の提示）。コースの時期は #81 の続報
- メモ: 最終確定分（統合バッチ10）で追加した項目。第4部の時点では未検証の目撃として扱っていた「次のコースは3月下旬」が、個別ページにより確定した。参照先: https://x.com/mattpocockuk/status/2024137667282145332 、 https://x.com/mattpocockuk/status/2024450604181955022

### 2026-02-21: ワークフロー全体像の動画を投稿し、mattpocock/skills と Claude Code コース制作を告知した

- 要約: 自分の AI コーディングのワークフローと使っている全スキルを示す動画（5:22）を投稿した。流れは、アイデア→/write-a-prd→PRD、PRD→/prd-to-issues→かんばん、かんばん→ralph.sh→Ralph ループ、Ralph ループ→手動 QA。自分宛て返信で「Skills repo:」と mattpocock/skills への GitHub カードを付け、リポジトリを告知した（当時の表示でスター約311k。リポジトリ自体は 2026-02-03 作成であり、告知投稿はこの2月21日にあった。2月1〜19日の範囲に告知投稿は無かった）。自身の動画投稿を引用する形で、まだ告知していないが Claude Code コースを作っていることも明かし、30年前のソフトウェアの基礎の助けで第一原理から教えると述べた。@klamping への返信では、コースはコホート制で生涯の更新保証は組み込まれておらず、制作期間は開始から完成まで約10週間だと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-workflow-video-2026-02-21、x-skills-repo-announcement-2026-02-21、x-claude-code-course-announcement-2026-02-21、x-course-cohort-ten-weeks-2026-02-21、x-course-teaches-concepts-2026-02-21
- 出所の確かさ: 高（本人の投稿・返信・引用を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: あり（リポジトリの作成日 2026-02-03 は GitHub のメタデータ、情報源 github-mattpocock-skills。主張監査 #83、#84、#85）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ10）で追加した項目。参照先: https://x.com/mattpocockuk/status/2024874219662905676 、 https://x.com/mattpocockuk/status/2024874705346261101

### 2026-02-22: claude --worktree を新しいデフォルトにすると述べた

- 要約: claude --worktree が非常に良いので新しいデフォルトにすると述べ、Anthropic の告知は技術的すぎたとしてデモ動画（7:56）を用意した。同日の別の動画（7:43）では、Worktree で複数の Claude Code を同じリポジトリで同時に回し、独立に出荷できてスループットが大幅に増えると説明した。@bcherny の worktree 告知を引用し、CC 自体に組み込まれるのが嬉しく、特にサブエージェントの並列化と、マージ競合が非常に安い点が良いと述べた。worktree 運用の細部（共有キャッシュで pnpm i は自明、husky がフックを再導入する、env ファイルのコピーは自明、開発サーバは空きポートを自動で見つける）や、ラベルつき PR を別のループが正しい順序でマージする構想も述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-claude-worktree-new-default-2026-02-22、x-worktree-multiple-claude-video-2026-02-22、x-worktree-parallel-subagents-quote-2026-02-22、x-worktree-setup-four-points-2026-02-22、x-merge-loop-label-idea-2026-02-22
- 出所の確かさ: 高（本人の投稿・返信・引用を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #86）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ10）で追加した項目。同日には、自身の1月19日の Cursor 離脱投稿を引用して1か月後も VS Code に満足だと述べた投稿もある。参照先: https://x.com/mattpocockuk/status/2025242370816487487

### 2026-02-23: 新 YouTube チャンネル「Matt Pocock AI」を開設し、ADR への問いかけと RGR の強調をした

- 要約: 本チャンネルとは別の「alt」チャンネルが欲しかったとして、より生の内容を高頻度に投稿する新 YouTube チャンネル「Matt Pocock AI」の開設を告知した（AI の出力の全量の firehose）。ADR（アーキテクチャ決定記録）については、コーディングエージェントと ADR を使っている人たちへ、どう進んでいるか・何に気づいたかを問いかける投稿をし、複数の相手に形式や理想像、レビュー段階で何を捕まえているのかを質問した。本人はどの仕事でも ADR を使ったことがなく、必要を感じないと述べた。RGR については、RGR + Claude Code は非常に良いとし、赤いテスト→実装→緑のテストは LLM にとって誤魔化しにくく、速く動く自信が得られると述べた。同日に、失敗するテストを先に書くことが Claude Code の出力を改善する最も効果的な技法だという動画（5:20）も投稿した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-new-youtube-channel-matt-pocock-ai-2026-02-23、x-adr-inquiry-2026-02-23、x-adr-format-question-gustavo-2026-02-23、x-rgr-claude-code-2026-02-23、x-failing-test-first-video-2026-02-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #87、#88、#89）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ10）で追加した項目。新チャンネル「Matt Pocock AI」は動画の棚卸し（docs/video-audio-survey.md と .scratch/video-survey-state.json）への追加対象として状態ファイルにも記録した。参照先: https://x.com/mattpocockuk/status/2025867715387240629

### 2026-02-24: claude /init への警告と、CLAUDE.md の肥大を段階的開示で避ける考えを示した

- 要約: 動画（10:39）つきの投稿で、claude /init は決して実行するなと述べた。トークンを燃やし、数日で古くなり、システムプロンプトを膨らませるためだとした。@LeverCRO への返信では、巨大な CLAUDE.md は浪費だと考え、段階的に開示されるスキルの組へ直ちに変換せよと述べた。翌25日の動画（6:51）では、CLAUDE.md に「pnpm を使え」と追加しても Claude はまた「npm add...」をするとし、もっと良い方法（段階的開示）があると述べた。同24日には、コースを作るほど、それが20年前のソフトウェアの基礎（要件収集、型とテスト、アーキテクチャとコードベース設計、バックログの優先順位付け）を教えているだけだと分かり、AI は実装の詳細にすぎないと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-never-run-claude-init-2026-02-24、x-giant-claude-md-waste-progressive-disclosure-2026-02-24、x-npm-pnpm-progressive-disclosure-video-2026-02-25、x-course-teaches-fundamentals-2026-02-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #90、#91）
- 主張の状態: 新規（スキルの目的（#39）と段階的開示の立場の具体化）
- メモ: 最終確定分（統合バッチ10）で追加した項目。参照先: https://x.com/mattpocockuk/status/2026230545605161119 、 https://x.com/mattpocockuk/status/2026612337440870781

### 2026-02-26: Ralph は拡散的で原始的な概念であり「Ralph はこうする」とは言えないと述べた

- 要約: @BenHarrell_ らへの返信で、Ralph は拡散的で原始的な考えなので「Ralph はこうする／しない」とは言えないとし、自分は詳細な PRD→かんばん→Ralph の流れを使うと述べた。自分宛て返信では、GitHub issue 277件のそれぞれが自分から Ralph への通信であり、Ralph が AFK でコードを生んだものだと述べた。@rockatanescu らへの返信では、変更を smart zone に収まるよう小さめにサイズするとし、小さな変更でも全 issue を見て適切な issue を選び、コードベースを探索し、編集し、テストし、修正の予算を残す必要があると述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ralph-diffuse-concept-2026-02-26、x-github-issues-277-communication-2026-02-26、x-change-sizing-smart-zone-2026-02-26
- 出所の確かさ: 高（本人の返信を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #92）
- 主張の状態: 新規（Ralph の定義の射程を本人が限定した）
- メモ: 最終確定分（統合バッチ10）で追加した項目。参照先: https://x.com/mattpocockuk/status/2026882095381983700

### 2026-02-27: 事前リサーチを Explore のキャッシュとして TTL つきで扱う考えと、docker sandbox の推奨を示した

- 要約: PRD 設計の一部としての事前リサーチの利点について述べた。AI コーディングの「リサーチ」はエージェントで Explore 相を行い、結果をキャッシュすること（通常はリポジトリの markdown ファイルへ保存）であり、アクセスしにくいもの（API ドキュメント、内部プロセス）に有用だとした。このキャッシュの TTL を常に考えるとし、古くなれば無用で積極的に害になり、損失の大きい（要約が下手な）場合はエージェントを混乱させると述べた。@wstone_bd の投稿を引用する形で、追加テキスト「docker sandbox run claude .」のみを添えて docker sandbox での実行を推奨した（前日26日の短い返信でも、docker sandbox run claude が上手くいくと述べている）
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-research-explore-cache-ttl-2026-02-27、x-docker-sandbox-run-claude-2026-02-27
- 出所の確かさ: 高（本人の投稿・引用を個別ページで確認、2026-11-05。X 遡行 2026 年 2 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #93、#94）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ10）で追加した項目。参照先: https://x.com/mattpocockuk/status/2027319225400856992 、 https://x.com/mattpocockuk/status/2027363801922752605

### 2026-03-02: SPEC.md＝目的地・PLAN.md＝旅程の比喩と、禁止フレーズの決定論的フィードバックループを述べた

- 要約: 多エージェントへの入力の比喩として、SPEC.md は目的地、PLAN.md は旅程だと述べた（what と how は互いに滲み合う）。自分の AI 文章ツールの禁止フレーズは、単なる語句の一覧ではなく、ストリームを止める決定論的なフィードバックループで強制しているとした。同日、@feruz_111 への返信で、自分の作業はすべて GitHub issue で行い別のチケット置き場は無いと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-spec-destination-plan-journey-2026-03-02、x-banned-phrases-deterministic-loop-2026-03-02、x-all-work-github-issues-feruz-2026-03-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #99）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。GitHub issue の件は、2月分で未解決だった @Feruz 宛て返信の確定であり、これにより2月分の当該未解決は解消した。参照先: https://x.com/mattpocockuk/status/2028379248981946851

### 2026-03-03: 「ローカル過ぎる」失敗様式と、/grill-me の24問を述べた

- 要約: ファイルを1つずつ渡すような「ローカル過ぎる」文脈の与え方は、エージェントの探索を止める失敗様式だと指摘し、コードベースを積極的に探索させるべきだと述べた。同日、/grill-me が PRD を書いている最中に24問連続で質問してきたことも報告した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-too-local-failure-mode-2026-03-03、x-push-agent-explore-codebase-2026-03-03、x-grill-me-twentyfour-questions-2026-03-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #100）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2028539287055052865

### 2026-03-04: AI アプリ構築の7フェーズの動画を投稿し、Ralph の継続使用を述べた

- 要約: すべての AI アプリ構築フレームワークは同じ7フェーズを共有するという動画（8:26）を投稿した。コースのクリップ「AI 時代にコードは安くない」も投稿した。返信では、Ralph はループ内のコーディングエージェントにすぎず今も使っていること、ハーネスは1つを習熟すべきこと、技法は人気ではなく質で判断すべきことを述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-seven-phases-ai-frameworks-video-2026-03-04、x-code-not-cheap-ai-age-clip-2026-03-04、x-ralph-still-used-2026-03-04、x-master-one-harness-2026-03-04、x-techniques-judged-by-quality-2026-03-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #101）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2028944332632338621

### 2026-03-05: 仕事の約80%が AFK・20%が HITL という運用実態とグレーボックス設計を述べた

- 要約: 自分の仕事は今や約80%が AFK、20%が HITL だと述べた。単純なインターフェースと境界を持つグレーボックスを設計して AI が誤魔化しにくくし、出力はアーキテクチャの変更を除いてレビューする。タスクには HITL か AFK かを指定し、AFK は docker サンドボックス内で回す。同日、/init は段階的開示とスキルの提案をもっと積極的にすべきだという提案と、AI がバックログを吸い上げるため自分はより積極的に追加するようになったという報告もあった
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-eighty-percent-afk-grey-boxes-2026-03-05、x-hitl-afk-task-designation-2026-03-05、x-afk-docker-sandbox-2026-03-05、x-init-progressive-disclosure-proposal-2026-03-05、x-backlog-hoovering-ralph-2026-03-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #102）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2029476597460320263

### 2026-03-08: 指示予算は約500、実効コンテキストは 200K で満杯だと述べた

- 要約: LLM あたりの指示予算は約500で、各スキルがおよそ1つの指示を消費すると述べた。コンテキストは 200K トークンで（1M コンテキストのモデルでも）実質満杯の状態になり、懸念は 80〜100K から始まる。おおよそのトークン数の数え方（バイト数を4で割る）で十分だとも述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-instruction-budget-five-hundred-2026-03-08、x-two-hundred-k-maxed-out-2026-03-08、x-worry-starts-eighty-to-hundred-k-2026-03-08、x-token-counting-bytes-over-four-2026-03-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #103）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2030298289552097705

### 2026-03-15: Anthropic へ OAuth トークンと Agent SDK についての公開質問を投稿した（3月27日時点で未回答）

- 要約: サブスクリプションの OAuth トークンで Agent SDK を駆動し、厳密にローカルな Claude Code の開発ループにだけ使うことが許されるか、そのパターンで作ったオープンソースのツールを配布してよいか、の2点を Anthropic へ公開で尋ねた。コンプライアンス文書と @trq212 の公開発言が矛盾していることを指摘し、声明が無い限りこのパターンは教えないと述べた。3月16日に @trq212 から「より明確なガイダンスに取り組んでいる」との返信があり、名指しの直接責任者を求めたが、3月27日時点でも明確な回答は無い（@nicolekcha への返信）
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-anthropic-oauth-agent-sdk-question-2026-03-15、x-anthropic-oss-distribution-question-2026-03-15、x-anthropic-docs-statements-contradiction-2026-03-15、x-wont-teach-without-anthropic-statement-2026-03-15、x-trq212-clearer-guidance-2026-03-16、x-named-dri-anthropic-2026-03-16、x-anthropic-no-answer-yet-2026-03-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #104）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2033080785347948574

### 2026-03-17: コース「Claude Code for Real Engineers」を正式に発表した

- 要約: 第一原理から AI コーディングを教える2週間のコホート「Claude Code for Real Engineers」を正式に発表した。要件収集から AFK 委任までを扱い、開始は2週間後、今週だけ40%オフ。「本物のエンジニア」であることはスキルセットではなくマインドセットだとし、内容は大部分がハーネス非依存（スキル、編成、ステアリング、フィードバックループ）だと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-claude-code-for-real-engineers-announced-2026-03-17、x-cohort-starts-two-weeks-forty-off-2026-03-17、x-real-engineer-mindset-2026-03-17、x-course-harness-agnostic-2026-03-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #105。コース制作の経緯は #81、#85 も参照）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2033574421563130048

### 2026-03-17: 毎日使う5つのスキルの動画を投稿し、サンドボックスは素の Docker コンテナに落ち着いたと述べた

- 要約: 毎日使う5つのスキル（/grill-me、/write-a-prd、/prd-to-issues、/tdd、/improve-my-codebase）を紹介する動画（16:42）を投稿した。同日、ユビキタス言語のドキュメントはトークンあたりの価値が信じられないほど高いと述べたほか、サンドボックスは素の Docker コンテナ（コードを入れ、パッチを取り出す）に落ち着き、外向き通信の制御はしないトレードオフを受け入れていると述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-five-daily-skills-video-2026-03-17、x-five-daily-skills-detail-2026-03-17、x-ubiquitous-language-value-per-token-2026-03-17、x-sandbox-plain-docker-container-2026-03-17、x-sandbox-no-egress-control-2026-03-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #106、#107）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2033575387712622900

### 2026-03-19: 1M コンテキストの実験で「100K 超は dumb zone」だと述べた

- 要約: 1M コンテキストの実験として、100K トークンを超えた先は判断・コード・指示への追従が悪化する「dumb zone」であり、ウィンドウは 100K の smart な領域と 900K の dumb な領域から成ると述べた。150〜200K で1時間詰まった問題が、コンテキストを消して 80K で解けた経験も報告した。翌20日には、ワークフローはタスクが smart zone 内で完了するよう設計していると述べ、フォロー開始の理由を問う投票（TypeScript 71.8%／AI 22.1%、1,736票）と、テスト境界への自信を問う投票（「分からない」57.8%）も実施した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-one-million-context-dumb-zone-2026-03-19、x-one-million-window-smart-dumb-2026-03-19、x-clearing-context-solved-2026-03-19、x-workflow-designed-smart-zone-2026-03-20、x-poll-why-follow-me-2026-03-20、x-poll-test-boundary-confidence-2026-03-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #108）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2034307197895651394

### 2026-03-23: コホートは過去最も成功したローンチだと述べ、/grill-me の拡散を報告した

- 要約: 今回のコホートは、これまでで最も成功したローンチだと述べた。購入しなかった人へ何が止めたのかを尋ね（フィードバックの募集、返信では返金にも応じていた）、/grill-me が拡散したこと、mattpocock/skills がその時点で 9K スターに達していたことも報告した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cohort-most-successful-launch-2026-03-23、x-asked-non-buyers-2026-03-23、x-grill-me-went-viral-2026-03-23、x-skills-repo-nine-k-stars-2026-03-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #105）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。AI Hero の記事「My Grill-Me Skill Has Gone Viral」（2026-03-23 の時系列項目）と同じ出来事を X 側から記録したもの。参照先: https://x.com/mattpocockuk/status/2035746949027009003

### 2026-03-24: Sandcastle を告知した

- 要約: Sandcastle を告知した。ローカルでサンドボックス化したコーディングエージェントを TypeScript で編成する道具で、Docker サンドボックス化され、100% オフラインで動き（サンドボックス内のコミットはホストへパッチで戻す）、複雑なワークフローを TypeScript で書ける。設計上の望みは、呼び出し可能な関数であること、依存は Docker Desktop のみ、GitHub ではなく git のみ、エージェント非依存（Claude／Codex／OpenCode）であること、サンドボックスへ git の資格情報を配線しないこと。同日に /init 改善の動画（11:17）も投稿した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-sandcastle-announced-2026-03-24、x-sandcastle-callable-function-2026-03-24、x-sandcastle-design-wants-2026-03-24、x-sandcastle-no-git-credentials-2026-03-24、x-init-improvement-video-2026-03-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #109）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。リポジトリ自体の作成は 2026-03-17（2026-03-17 の時系列項目。GitHub のメタデータ）。この項目は X での告知を記録する。参照先: https://x.com/mattpocockuk/status/2036096263683256409

### 2026-03-25: 「インターフェースを設計し、実装を委ねよ」と述べた

- 要約: 既存のコードベースはプロンプトの一部であるだけでなく最も重要な部分だと述べ、認知的負債への tip として「インターフェースを設計し、実装を委ねよ」とした（薄く、理解できてテスト可能なインターフェースの内側では AI が自由に動く）。フロントエンドでは reducer が深いモジュールにあたること、複数案を作る技法の出典は Ousterhout の「Design It Twice」であることも述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-codebase-most-important-prompt-2026-03-25、x-design-interface-delegate-implementation-2026-03-25、x-reducer-deep-module-frontend-2026-03-25、x-design-it-twice-ousterhout-2026-03-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #110）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2036695923783295476

### 2026-03-26: 通話から AFK 実装までのパイプラインと Sandcastle の更新を述べた

- 要約: 自分のパイプラインは、同僚や専門家との通話→文字起こし→メモ→コーディングエージェントがチケットを作る→AFK エージェントがコードを作る→繰り返し、だと述べた（「通話は無くせないが、コーディングは無くせる」）。Sandcastle の更新として、バックログを読み、別々の worktree のサンドボックスで N 個の Claude を起動して対象ブランチへ戻す動作（すべてローカル）も報告した。同日、「LLM が何を言っても、裏付けとなる情報源を読んでいない限り自動的に BS とみなす」という姿勢と、おべっかは RL ループに組み込まれているという指摘も述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-call-to-afk-code-pipeline-2026-03-26、x-pipeline-detail-2026-03-26、x-sandcastle-update-backlog-2026-03-26、x-sandcastle-merge-back-detail-2026-03-26、x-llm-statements-assume-bs-2026-03-26、x-sycophancy-rl-loop-2026-03-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #114、#109、#111）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2036842294939201862

### 2026-03-27: 最適なチーム規模は約3人、バックログは AFK エージェントのキューだと述べた

- 要約: AI 時代の最適な開発チームの規模は約3人だと述べた（おそらく AI 以前でもそうだった）。issue の追跡は以前より重要になっており、バックログは自分の AFK エージェントが読み取り還元していくキューだという位置づけを示した。プラットフォームの作業とエンジニアリングの作業は融合していくとも述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-optimal-team-size-three-2026-03-27、x-backlog-queue-afk-agents-2026-03-27、x-platform-engineering-merge-2026-03-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #112）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2037224585926430889

### 2026-03-31: コースは公式に過去最も成功したローンチになり、「Tools < Approach」だと述べた

- 要約: コースは公式に、これまでで最も成功したローンチになったと述べた。コースが語るのは主にソフトウェアエンジニアリングの基礎で Claude Code 自体は少しだけであり、OpenCode や Codex への貼り替えは簡単だという見方（Tools < Approach）も示した。同日、npm の a.map ファイルを通じて Claude Code のソースが露出した件（約512K行、約1,900ファイルとされる）も報告した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-officially-most-successful-2026-03-31、x-tools-less-than-approach-2026-03-31、x-claude-code-source-exposure-2026-03-31
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-05。X 遡行 2026 年 3 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #105）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ11）で追加した項目。参照先: https://x.com/mattpocockuk/status/2038679703737798881

### 2026-04-01: Sandcastle の統合スレッドと、レビュー工程への投資を述べた

- 要約: GitHub 統合の紹介スレッドで、Sandcastle の3種のトリガーと onSetup のベストプラクティス、/sandcastle による導入手順を説明した。レビュー工程については、熱心な首席エンジニア型の自動レビュー担当の価値、レビュー用フィードバックループを AI Hero のフィードバックループ講座で扱うこと、自動レビューの型を /code-review スキルとして使えるようになったことを述べた。同日、ラベルベースの状態機械で動く GitHub issue トリアージ用スキルの作成にも着手していた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-controversy-sells-2026-04-01、x-github-triage-skill-building-2026-04-01、x-triage-skill-os-for-judgment-2026-04-01、x-sandcastle-announcement-2026-04-01、x-sandcastle-dockerfile-fully-open-2026-04-01、x-sandcastle-afk-framework-video-2026-04-01、x-sandcastle-run-maxiterations-ralph-2026-04-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。なし（自動レビューの型は主張監査 #122 の前段にあたる））
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2039093004367958224

### 2026-04-02: Sandcastle のコンテナ向け API への再設計と「誰もコードを読まない」時代の見方を示した

- 要約: Sandcastle をコンテナ内で動く API へ作り替える再設計の方針を示した（編集済み投稿）。約27万回表示されたバイラル投稿については「投稿の寿命は1か月ではなく数日だ」と振り返った。Dario の「誰もコードを読まない未来」への反応では、プロンプトインジェクションの商用ニーズは薄れるかもしれないが、セキュリティは形を変えて残るという見方を示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-sandcastle-containerization-optional-2026-04-02、x-sandcastle-iptables-dockerfile-2026-04-02、x-sandcastle-local-dockerfile-seamless-2026-04-02、x-sandcastle-run-merges-branches-2026-04-02、x-sandcastle-run-call-workflow-2026-04-02、x-sandcastle-ai-sdk-style-api-2026-04-02、x-sandcastle-not-general-sandbox-2026-04-02、x-sandcastle-afk-not-agent-teams-2026-04-02、x-afk-sandboxing-subagents-containers-2026-04-02、x-sandcastle-promptfile-worktree-copy-2026-04-02、x-sandcastle-programmatic-usage-2026-04-02、x-afk-sandboxing-zero-permissions-2026-04-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。なし（コンテナ向け API への再設計は主張監査 #120 の前段にあたる））
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2039388218336878645

### 2026-04-03: AI Hero 記事への回答群と、Sandcastle の検証の限界を述べた

- 要約: AI Hero の「/grill-me がバイラルになった」記事と「毎日使う5つのスキル」記事への補足回答を多数返した（/grill-me が効く理由、ドキュメントを持たない自己完結型であること、質問リストを事前に渡すこと、など）。Sandcastle については、出力が期待どおりかを検証する手段はなく、失敗モードを全面的に禁止するくらいしか打つ手がないと述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-plan-mode-abandoned-grill-me-2026-04-03、x-claude-md-ball-of-mud-removal-2026-04-03、x-communication-fatigue-2026-04-03、x-plan-mode-usage-facts-2026-04-03、x-success-in-planning-plan-mode-poor-2026-04-03、x-ralph-is-looping-claude-p-2026-04-03、x-sonnet-implementation-opus-review-2026-04-03、x-quit-plan-mode-not-planning-2026-04-03、x-grilling-four-steps-assets-2026-04-03、x-plan-mode-clarification-skills-2026-04-03、x-grilling-until-shared-understanding-2026-04-03、x-grill-me-aggressive-interviewing-2026-04-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2039806494435074555

### 2026-04-04: 自動レビューの現状と費用負担の見方を述べた

- 要約: AI 生成の PR は自動レビューを通したうえで人間の目視に回す運用であり、PR の量に対して人間のレビュアーが不足していること、モデルの誤りから学ぶ仕組みはまだ無いことを述べた。費用については、重要なのは金額そのものではなく利率（rate）だという見方も示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-me-step-before-process-2026-04-04、x-ai-familiarity-read-every-line-2026-04-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。なし（主張監査 #122 の前段にあたる））
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2040101892156531134

### 2026-04-05: Anthropic のサブスクリプション規約への疑問を具体例で展開した

- 要約: 3月から続く未回答の問題について、毎日1回の cron で Gmail を仕分ける使い方や、妻と共有するアドレスでの利用など、具体例を列挙して許容範囲を問うスレッドを展開し、Anthropic 側の担当者との直接対話を求めた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-anthropic-tos-unclarity-thread-2026-04-05、x-anthropic-tos-boundary-questions-2026-04-05、x-teaching-in-information-vacuum-2026-04-05、x-claude-code-wrapper-license-tos-2026-04-05、x-anthropic-question-still-unanswered-april-2026-04-05、x-subscription-token-tos-unclear-2026-04-05、x-clear-rules-for-recommendations-2026-04-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #104 を更新）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2040536403289764275

### 2026-04-06: Sandcastle の実行機能の使い方を示した

- 要約: ゲストコードのテストや静的解析のジョブを、Sandcastle の run() で回せることを示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-incentives-free-materials-rebuttal-2026-04-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。なし（主張監査 #120 の文脈））
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2040910943287234765

### 2026-04-09: 一晩エージェントの進化形は tmux 的なものだと述べた

- 要約: 一晩中走らせるエージェントについて、進化した形は tmux のようなものになるという見方を示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prototype-ui-workflow-2026-04-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2042152257664278904

### 2026-04-10: Sandcastle のプラガブルサンドボックス化を提案した

- 要約: Sandcastle を Docker から切り離し、ローカルでもリモートでも任意のサンドボックスで任意のコーディングエージェントと動くオーケストレーターにする提案を投稿し（GitHub Issue #250 のカード付き）、フィードバックを求めた。あわせて Anthropic のスタッフエンジニア募集にも言及した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-delegation-deep-module-interiors-2026-04-10、x-grill-me-139-questions-record-2026-04-10、x-plan-mode-underperforms-2026-04-10、x-align-design-concepts-before-prd-2026-04-10、x-grilling-modeled-on-pm-stamina-2026-04-10、x-sandcastle-pluggable-sandbox-proposal-2026-04-10、x-just-bash-overconstrains-agents-2026-04-10、x-sandcastle-bind-mount-remote-patch-2026-04-10、x-draft-prs-not-read-policy-2026-04-10、x-prd-is-destination-document-2026-04-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #120）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2042301280849179015

### 2026-04-12: CODE_STANDARDS.md の整備と、規約読み込みのトレードオフを述べた

- 要約: 以前の CODE_STANDARDS.md をエージェントに読ませてレビューさせる型と、コーディング規約をスキルとして公開する構想を述べた（編集済み投稿）。規約を毎回読み込ませること自体がモデルの能力を下げるトレードオフになるとの指摘にも答えた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-code-standards-md-reviewer-agent-2026-04-12、x-architecture-in-plan-style-to-reviewer-2026-04-12、x-rgr-split-two-sessions-2026-04-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #122）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2043320548776681627

### 2026-04-13: 全 PR にレビュアーエージェントを付ける運用と、作業ツリー分離の注意を述べた

- 要約: PR を作るたびにレビュアーエージェントを走らせる運用を明かし、GitHub の公式エージェントではなく claude -p を使う自作スクリプトで回していると述べた。メインの作業ツリーで作業するエージェントの分離漏れによる実害（勝手なコミット、作業の上書き）にも触れた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-explicit-skill-content-to-reviewer-2026-04-13、x-reviewer-agent-always-needed-2026-04-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #122）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2043347068740108758

### 2026-04-14: Sandcastle v0.4.1 と、AI Hero の到達指標を報告した

- 要約: Sandcastle v0.4.1 のリリースノートを転載した（Codex の使用量リミット対応、interactive の土台となるセッション API など）。AI Hero については受講者5万人・メール登録210万人に到達したと報告し、サインアップファネルの改善にも触れた。今読むなら『ドメイン駆動設計』の原著（青本）がよいという推薦や、深いモジュールへの関心も示した
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-sandcastle-0-4-1-release-2026-04-14、x-sandcastle-bind-mount-codex-auth-2026-04-14、x-sandcastle-any-sandbox-abstraction-2026-04-14、x-sandcastle-afk-interactive-api-2026-04-14、x-sandcastle-just-a-runner-2026-04-14、x-opencode-supported-with-cc-codex-pi-2026-04-14、x-afk-sandbox-distinction-meaningless-2026-04-14、x-sandcastle-branch-strategy-options-2026-04-14、x-sandcastle-no-prompt-streaming-resume-2026-04-14、x-i-dont-know-this-area-prompt-2026-04-14、x-workshop-two-thousand-frameworks-feedback-2026-04-14、x-process-is-context-decisions-2026-04-14、x-most-successful-workshop-ever-2026-04-14、x-own-most-code-delegate-deep-modules-2026-04-14、x-own-your-process-2026-04-14、x-build-own-controllable-skills-2026-04-14、x-good-frameworks-control-observability-2026-04-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #120）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2043773444416770285

### 2026-04-15: Sandcastle に interactive() を追加し、Anthropic への不満を改めて述べた

- 要約: 人間がサンドボックス内のエージェントと対話できる interactive() を発表した（翌日には「自分でもまだ使っていない未検証のコードだ」と補足した）。Claude のサブスクリプション規約の問題については、問い合わせへの反応がなく「見捨てられた気がする」と改めて述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-open-models-not-good-enough-2026-04-15、x-sandcastle-interactive-announcement-2026-04-15、x-interactive-works-in-sandbox-2026-04-15、x-sandcastle-1-0-api-shape-first-2026-04-15、x-anthropic-ghosted-quote-2026-04-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #120、#104 を更新）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2044279986253631584

### 2026-04-16: 「怠惰な DDD」と /grill-me-ddd を打ち出し、skills の15.5Kスターを報告した

- 要約: /grill-me に DDD を統合する方針を示し、DDD は全部ではなく「interesting な部分だけ」を採る怠惰な採用だと説明した。ADR については、自動レビューの利用と、フォーマットは最小限にしつつ git 内のファイルで決定を保持する方針を述べた（2月の「使ったことがない、必要ない」という発言からの変化）。skills リポジトリは15.5Kスターに到達し、スターの伸びに伴い後方互換への配慮が必要になったことも明かした
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-catch-up-skill-idea-2026-04-16、x-prompting-advice-red-flag-2026-04-16、x-two-grilling-sessions-parallel-2026-04-16、x-ddd-might-be-the-answer-2026-04-16、x-ddd-language-into-software-2026-04-16、x-adr-in-repo-auto-reviewer-2026-04-16、x-context-map-at-repo-root-2026-04-16、x-adr-materialization-idea-2026-04-16、x-grill-me-ddd-announcement-2026-04-16、x-skills-repo-15-5k-stars-backcompat-2026-04-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #121、#132、#88 を更新）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2044649210994102681

### 2026-04-17: /domain-model によるラインナップ改編と、DDD の選択的採用を明示した

- 要約: /grill-me を置き換える /domain-model を中心とする新スキルラインナップを発表した。DDD の選択的採用として、良いものにユビキタス言語・境界づけられたコンテキスト・ADR、悪いものにエンティティ・値オブジェクト・集約・ドメインイベントを挙げた。プロプライエタリモデルの品質は桁違いだという評価と、Opus 4.7 で effort の既定が引き上げられたことへの注意喚起（PSA）も同日。/domain-model スレッドへの所属が推定の返信が11件ある（台帳の注記参照）
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-opus-4-7-effort-default-psa-2026-04-17、x-ddd-selective-adoption-good-bad-2026-04-17、x-ddd-light-touch-best-parts-2026-04-17、x-just-right-docs-framework-2026-04-17、x-ddd-draw-the-line-2026-04-17、x-adr-tracking-files-in-git-2026-04-17、x-domain-model-lineup-announcement-2026-04-17、x-ddd-minimal-terminology-bounded-context-2026-04-17、x-lazy-ddd-thin-layer-2026-04-17、x-no-lifetime-updates-guarantee-2026-04-17、x-prototype-before-prd-commit-2026-04-17、x-ready-for-agent-tag-triage-2026-04-17、x-watch-me-work-single-project-call-2026-04-17、x-own-process-or-ball-of-mud-2026-04-17、x-observability-platform-idea-2026-04-17、x-live-stream-announcement-april-17-2026-04-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #121、#130）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2044802839709372798

### 2026-04-18: Slopwatch を発表し、開発者体験の摩擦を語った

- 要約: コードベースの健全性を測るダッシュボード構想「Slopwatch」のプロジェクト開始を発表した（編集済み投稿）。完了したと思ってもレビューで問題が見つかる摩擦や、開発者の投稿をリポストする側を雇う視点なども述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-slopwatch-announcement-2026-04-18、x-docs-for-humans-and-llms-2026-04-18、x-brownfield-greenfield-reverse-question-2026-04-18、x-why-followed-fundamentals-approach-2026-04-18、x-task-list-checkbox-token-waste-2026-04-18、x-still-agile-short-iterations-2026-04-18、x-domain-model-workflow-context-windows-2026-04-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #127）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2045172490121416710

### 2026-04-19: Zen of Python の適用と AGENTS.md の運用知見を述べた

- 要約: Zen of Python を AI コーディングの心得として重ねる見方を示した。AGENTS.md については、既に強い Claude Code では周辺的な領域で効くという見方を示した。プロンプト転送ツール（モデル側が別モデルへ橋渡しする仕組み）の開発状況にも触れた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-domain-model-grill-me-plus-scaffolding-2026-04-19、x-best-model-for-grilling-2026-04-19、x-domain-model-feedback-request-2026-04-19、x-just-start-progressive-docs-2026-04-19、x-people-rush-to-answer-2026-04-19、x-context-map-md-linking-2026-04-19、x-domain-model-context-to-prd-2026-04-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2045518852012826992

### 2026-04-20: プランモードを否定する2段階論と、スマートゾーン100Kの再述を示した

- 要約: プランモードではなく、まず grilling（問い詰め）で線形に理解を固め、その後に作成へ入る2段階の進め方を展開した（オリジナル＋返信群）。スマートゾーンは約100Kであり、モデルはコンテキスト長ではなく設定された努力水準で頭打ちになるという見方も再述した。Slopwatch の初動画も同日に公開された
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-domain-model-replacement-lazy-docs-2026-04-20、x-two-phase-grilling-then-create-doc-2026-04-20、x-grilling-doc-same-context-window-2026-04-20、x-plan-mode-too-eager-2026-04-20、x-grilling-rarely-100k-tokens-2026-04-20、x-grilling-usually-under-80k-2026-04-20、x-create-doc-as-to-prd-substitute-2026-04-20、x-domain-model-in-repo-grill-me-outside-2026-04-20、x-grilling-session-rich-context-2026-04-20、x-slopwatch-first-video-2026-04-20、x-smart-zone-100k-restatement-2026-04-20、x-too-much-info-for-agents-md-2026-04-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #126、#108 を更新、#127）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2045934618990285289

### 2026-04-21: AI の迎合への対抗技法と、冗長な計画文書への不満を述べた

- 要約: AI の迎合への対策として、AI に自分の立場をスチールマンさせてから反証を出させる技法を紹介した。vibe coding 系ツールは長大な計画文書を生成しすぎるという不満（編集済み投稿）、100K 未満のコンテキストでも幻覚は出るという指摘、テストの薄い箇所への tdd スキルの適用なども同日
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-under-100k-no-hallucination-increase-2026-04-21、x-grill-me-conversation-not-exam-2026-04-21、x-when-to-skip-making-plan-2026-04-21、x-create-doc-not-my-skill-2026-04-21、x-grilling-context-awareness-2026-04-21、x-vibe-coding-tools-prototyping-2026-04-21、x-vibe-tools-for-validation-research-2026-04-21、x-grilling-needs-strong-model-2026-04-21、x-evals-skepticism-nuance-2026-04-21、x-sandcastle-monorepo-wrapper-recipe-2026-04-21、x-sandcastle-assumes-cwd-2026-04-21、x-sandcastle-monorepo-branch-problem-2026-04-21、x-ai-sycophancy-steelman-2026-04-21、x-being-wrong-unknowingly-dangerous-2026-04-21、x-complexity-moved-to-orchestration-2026-04-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。なし（100K 未満の幻覚は主張監査 #108 の文脈））
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2046285057476706514

### 2026-04-22: 不安定なテストのコストと、co-change 分析の見方を述べた

- 要約: 不安定なテスト（フレーキーなテスト）のコストへの問題意識、人間による調整はフィードバックループのコストを上げるという見方、co-change（同時変更）は経路依存であり避けられないという分析を述べた
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-flaky-test-cost-fix-now-2026-04-22、x-pre-commit-cadence-architecture-2026-04-22、x-sandcastle-connected-to-slack-2026-04-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2046675467470540858

### 2026-04-23: /grill-me の /discuss への改名を検討し、依存方向の設計観を示した

- 要約: /grill-me を、歴史ある議論の型に倣って /discuss と改名する検討を明かした。モジュール間の依存方向は設計の最重要点だという見方、/to-issues を推す告知なども同日
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-to-prd-input-is-conversation-2026-04-23、x-afk-queue-forgot-to-launch-2026-04-23、x-tasks-short-dag-auto-review-2026-04-23、x-github-triage-demo-2026-04-23、x-software-is-language-problem-2026-04-23、x-light-ddd-on-normal-agile-2026-04-23、x-english-always-most-important-language-2026-04-23、x-split-bounded-contexts-reasoning-limits-2026-04-23、x-grill-me-to-discuss-rename-2026-04-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #131）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2047199744410124410

### 2026-04-24: Sandstorm 構想を発表し、同日のうちに距離を置いた

- 要約: デーモンと Slack 連携でエージェントを回す「Sandstorm」の構想を発表したが（編集済み投稿）、同日夕方には「IDE に留まりたい」と距離を置く姿勢を示した。次コース「AI Coding for Real Engineers」はハーネス非依存であること、Opus 4.7 のコスト感、ロンドンでの講演告知も同日
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-slack-flow-triage-implement-2026-04-24、x-slack-flow-benefits-2026-04-24、x-slack-triage-multiple-domain-model-2026-04-24、x-planning-agent-assigns-pr-branches-2026-04-24、x-all-issues-passed-ownership-caveat-2026-04-24、x-triage-planner-multiple-issues-2026-04-24、x-software-fundamentals-talk-video-2026-04-24、x-prd-in-that-language-2026-04-24、x-opus-4-7-rushes-to-implementation-2026-04-24、x-want-to-stay-in-ide-2026-04-24、x-next-course-ai-coding-real-engineers-2026-04-24、x-cc-codex-cover-80-90-percent-2026-04-24、x-align-ai-to-codebase-language-2026-04-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #128、#133）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2047349861855482072

### 2026-04-25: ハーネスへの .d.ts 先行提示の要望と、用語集付きの設計改善の出荷を述べた

- 要約: コーディングハーネスは、モデルの初回プロンプトにコードベースの .d.ts を含めるべきだという要望を述べた。/improve-codebase-architecture に用語集を組み合わせた改善版の出荷も報告した。数学とソフトウェアは同じ思考の異なる形式だという見方なども同日
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-sandstorm-maybe-name-factory-status-2026-04-25、x-prototype-then-improve-architecture-flow-2026-04-25、x-improve-codebase-architecture-glossary-2026-04-25、x-sandcastle-stacked-pr-cli-soon-2026-04-25、x-sandstorm-daemon-concept-2026-04-25、x-harness-dts-first-request-2026-04-25、x-extra-tool-calls-are-cheap-2026-04-25、x-benchmarks-teach-nothing-reputation-2026-04-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #129、#12 を更新）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2047700237918044175

### 2026-04-26: ニュースレター登録への誘導を投稿した

- 要約: AI Hero ニュースレターの登録を促す投稿をした（短縮リンクと棒グラフの画像付き）。当日は要旨の記録が無い返信が複数ある（台帳に明記）
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-domain-model-is-ul-plus-grill-me-2026-04-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2048143815404380533

### 2026-04-27: /compact の見方と、スキル説明の簡潔さの基準を述べた

- 要約: /compact は「変な感じ」がするという引用投稿をした（編集済み）。スキルの説明文は人間に読ませるに足る簡潔さでなければならないという基準、TypeScript 限定コースの開講予告なども同日
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-deliberate-compact-is-good-2026-04-27、x-skills-repo-near-23k-stars-2026-04-27、x-compact-thread-skill-improvements-2026-04-27、x-claude-code-auto-mode-evidence-2026-04-27、x-diagnose-skill-in-progress-2026-04-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2048487745144709539

### 2026-04-28: /skills サイトの公開と、スキル構想の列挙を示した

- 要約: 公開スキルを閲覧できる /skills サイトの公開を告知し（編集済み投稿）、使い方への回答を重ねた。AGENTS.md の完全ガイド記事の告知、未着手のスキル構想（/domain-model、/ubiquitous-language、/improve-architecture、/codebase-design）の列挙、モデルを clanker と呼ぶジョークへの反応なども同日
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-me-eulogy-most-impactful-2026-04-28、x-skills-repo-github-trending-one-2026-04-28、x-dont-use-skills-blindly-2026-04-28、x-newsletter-signups-surge-2026-04-28、x-newsletter-essential-for-education-2026-04-28、x-afk-specified-hitl-taste-2026-04-28、x-domain-model-rename-before-videos-2026-04-28、x-skills-readme-rewrite-2026-04-28、x-skills-same-slot-no-combining-2026-04-28、x-grill-with-docs-not-code-harness-agnostic-2026-04-28、x-skills-site-launched-2026-04-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。なし（スキル変更履歴は主張監査 #124 の前段））
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2048795562946830517

### 2026-04-29: スキルリポジトリのトレンド1位をライブ配信で扱った

- 要約: 自分のスキルリポジトリが GitHub トレンド1位になった理由を考えるライブ配信を行い（YouTube リンク付き。完全な URL は未確認）、当該リポジトリがトレンド1位になった理由の考察や、変更履歴の告知はライブ配信と重なったとする投稿もした
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-any-issue-tracker-update-2026-04-29、x-skills-trending-livestream-2026-04-29、x-caveman-plugin-basis-attribution-2026-04-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2049155323047407869

### 2026-04-30: スキル変更履歴の告知と、「Feedback Loops」の用語確定を示した

- 要約: /ubiquitous-language の非推奨化と /grill-with-docs への移行、任意の Issue トラッカーへの対応、実験的スキル（/diagnose、/triage）の追加などを動画付きで告知した（同内容は AI Hero の変更履歴ページでも裏付けられ、既存の時系列項目にも記録がある。用語投票では Feedback Loops が80.2%（867票）を得た一方、同日夜には自動チェック（automated checks）の方が自分の定義に合うと述べた。AI Coding Dictionary の制作進行、ソフトウェアファクトリーのオープンソース化、自身の作業フロー（/grill-with-docs→/to-prd→/to-issues）の提示も同日
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-software-factory-open-sourced-sandcastle-2026-04-30、x-sandcastle-vs-sandbox-mechanism-2026-04-30、x-sandcastle-is-a-primitive-2026-04-30、x-skill-flow-grill-with-docs-to-issues-2026-04-30、x-setup-matt-pocock-skills-behavior-2026-04-30、x-context-md-and-adrs-lightweight-2026-04-30、x-ubiquitous-language-merged-into-grill-with-docs-2026-04-30、x-skills-changelog-april-30-2026-04-30、x-diagnose-own-tdd-loop-reads-adr-2026-04-30、x-feedback-loops-terminology-poll-2026-04-30、x-feedback-loops-definition-2026-04-30、x-automated-check-most-intuitive-term-2026-04-30、x-ai-coding-dictionary-in-progress-2026-04-30、x-automated-check-fits-definition-question-2026-04-30、x-automated-checks-are-continuous-2026-04-30、x-feedback-loops-too-big-2026-04-30、x-london-event-speaking-slot-2026-04-30、x-tickets-multiple-sessions-grilling-start-2026-04-30、x-to-prd-to-issues-rename-candidates-2026-04-30、x-to-spec-to-tickets-agreement-2026-04-30、x-subagents-context-saving-not-steering-2026-04-30、x-automated-checks-preferred-narrower-term-2026-04-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 4 月分の最終確定分）
- 内容の裏付け: なし（本人の発言のみ。主張監査 #124、#123、#125、#120、#107 を更新）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ12）で追加した項目。参照先: https://x.com/mattpocockuk/status/2049506712801935611
### 2026-04-26: AFK エージェント Q&A への回答（並行化と計画、プロトタイプの資産化）

- 要約: @hunvreus の AFK エージェントについての Q&A スレッドへの返信で、(1) 先の計画はあまり立てられないが、タスクあたりのトークンを増やせば（レビュー段階の追加等で）長くなるだろう、ただし AFK でもレイテンシは懸念、(2) 計画/QA と実装の並行化は自分にとって非常に大きかった、(3) nightshift のコードを丸ごと捨てることは非常に稀で、計画に力を入れるため大抵は揃っている、と述べた。続く返信では、計画から抜け出してプロトタイプを作り repo にコミットして AFK エージェントの資産として使うこと、共有理解が得られるまで grill すること、未知の未知を洗い出すため早くコードに行きたがることを述べた。
- 原文引用: "Yes, 100%. Parallelising planning/QA and implementation has been huge for me."（2026-04-26 15:14 JST の返信。個別ページで全文を確認）
- 情報源: x-afk-agents-qa-planning-parallel-2026-04-26、x-prototypes-as-assets-grill-shared-understanding-2026-04-26
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の回収便。当初は要旨未記録の断片として台帳にあり、回収で全文を確定して実質的と再判定した）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2048284586241646938、https://x.com/mattpocockuk/status/2048287245501681708

### 2026-04-26: Claude Code の Auto Mode はシステムプロンプトへ指示を注入すると批判した

- 要約: 自分の4月24日の投稿（/grill-me を使っても Opus 4.7 がすぐ実装に飛ぶ）を引用し、その原因が分かったと述べた。Auto Mode は権限を処理するだけでなく、システムプロンプトへ指示を注入してより AFK 寄りにする。それはすべきではなく、自分のスキルをすべて乱している。フロー全体を所有していないことの代償だ、と批判した。続く自己返信では、設計判断としては両面あり得る（AFK 化しなければ auto mode らしく感じられない）とも認めつつ、自分は AFK 化しない側を好むと述べた。5月24日には、Auto Mode がスキル内の HITL チェックポイントをすべて壊し、ほぼ使い物にならなくなるとも述べている。
- 原文引用: "Turns out Auto Mode doesn't just handle permissions / It also injects instructions into the system prompt to make it more AFK"（2026-04-26 22:01 JST の投稿。個別ページで全文を確認）
- 情報源: x-claude-code-auto-mode-injects-instructions-2026-04-26、x-auto-mode-design-tradeoff-2026-04-26、x-auto-mode-breaks-hitl-checkpoints-2026-05-24
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-08 の回収便。当初は要旨未記録の断片として台帳にあり、回収で全文を確定して実質的と再判定した）
- 内容の裏付け: 本人申告のみ（Auto Mode の内部動作についての本人の主張であり、製品側の公式情報での照合は未実施。主張 #196 として監査表へ追加した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2048387101981323409

### 2026-05-01: 「A Dictionary of AI Coding」公開と3層レビュー
- 要約: AI コーディング用語の辞典「A Dictionary of AI Coding」を告知（用語ネットワーク図つき）。辞典は wiki 化しつつあり線形ナビ付きだと述べた。レビューは3層（1. 実装／CI の自動チェック、2. 全コミットへの自動レビュー、3. PR への人間レビュー）というモデルを示した。エージェントにゴールを見せると finish line へ急ぐため、各ステップで全工程を見せないとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-dictionary-of-ai-coding-announcement-2026-05-01, x-three-layer-review-model-2026-05-01, x-finish-line-rushing-agent-goal-visibility-2026-05-01, x-dictionary-becoming-wiki-linear-navigation-2026-05-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（辞典の実在は AI Hero 側の精読で確認済み）
- 主張の状態: 新規（#125 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2049880544989573372

### 2026-05-01: de-slop スキルと Sandcastle の実例提示
- 要約: AI で荒れたコードベースを1つのスキルで de-slop する動画を公開。自分のスキルで出荷したプロジェクトの例として Sandcastle を挙げ（AFK エージェントが Issue 履歴を処理し、889コミット中手書きはゼロ）。あわせて /ubiquitous-language は /grill-with-docs に改名したと確定させた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-de-slop-skill-announcement-video-2026-05-01, x-sandcastle-skills-shipped-example-2026-05-01, x-grill-with-docs-rename-confirmed-2026-05-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（コミット数の内訳は未検証）
- 主張の状態: 新規（#107 の補強として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2050102353248874884

### 2026-05-02: 用語定義（Model／Harness／Environment／Agent）と MCP の自己訂正
- 要約: AI の最も紛らわしい用語4つを定義した長文：Model は次トークン予測だけを行う無状態のパラメータの塊、Harness はモデルをエージェントに変える周囲のすべて、Environment はエージェントが作用する世界、Agent は環境の中でハーネスされたモデル。当初「MCP サーバーは環境にツールを追加する」としたが、同日の返信で「MCP ツールはハーネスに追加される」と自己訂正した。/sandbox（サンドボックスモード）は AFK で走らせるには信頼できないとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-four-term-definitions-model-harness-environment-agent-2026-05-02, x-mcp-tools-added-to-harness-correction-2026-05-02, x-sandbox-mode-untrustworthy-afk-2026-05-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（用語の定義自体は本人の規定であり、裏付けの対象は採用状況）
- 主張の状態: 新規（#134 として主張監査に登録）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2050456062520615131

### 2026-05-02: クリエイティブライティングの方法論（3ステップフロー）
- 要約: AI で良いクリエイティブライティングが分かったとする大スレッドを開始。クリエイティブライティングのスマートゾーンはコーディング（約100K）よりずっと小さく、モデルは50Kトークンで愚かな選択を始める。方法は3ステップ：緩く切り離された断片を生成し人間が手を入れる、等。ニュースレターは通常は木曜だけとも述べた。/triage スキルの動画も公開した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-creative-writing-breakthrough-thread-start-2026-05-02, x-creative-writing-smart-zone-smaller-2026-05-02, x-creative-writing-three-step-flow-2026-05-02, x-newsletter-usually-thursdays-only-2026-05-02, x-triage-skill-video-backlog-2026-05-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#108 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2050574631979844040

### 2026-05-03: サブエージェント不使用の硬化と小タスクフロー
- 要約: 「サブエージェントは決して使うな。メインエージェントに比べて力不足だ。大きなタスクは常に Issue に入れて Sandcastle に拾わせる」と述べ、同スレッドで「実装のような重要なタスクには決して使わない」と補足した。小さいタスクの手順は /grill-with-docs → コンテキストをクリアするな → 実装。すべてのフロンティアモデルに約100Kのスマートゾーンがあるとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-never-use-subagents-for-implementation-2026-05-03, x-subagents-never-for-important-tasks-addendum-2026-05-03, x-small-task-flow-grill-dont-clear-implement-2026-05-03, x-all-frontier-models-100k-smart-zone-2026-05-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#27・#108 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2050665329215349008

### 2026-05-03: チーム内の不注意な AI 使用への対応論
- 要約: 「チームの誰かが AI を不注意に使っていたらどうするか」という長文（編集済み）を投稿。レビューせず slop に身を委ねる振る舞いへの対応を論じた（AI 以前からある問題だとも指摘）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-negligent-ai-use-in-team-response-2026-05-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2050860119928262883

### 2026-05-04: コホート＝コースというモデルへの疑義
- 要約: 「コホートは本質的にコースだ。自分にとってコースは今は間違ったモデルだ。変化が速く、生涯アップデートを保証することに縛られる」と述べた。grilling は Opus、実装は Sonnet への移行を検討中とも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cohort-is-a-course-course-model-wrong-2026-05-04, x-opus-for-grilling-sonnet-for-implementation-idea-2026-05-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（5月19日の v2 告知で一部具体化）
- 主張の状態: 新規（#105・#22 の文脈として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2051175992622715308

### 2026-05-05: Context Pointers の提唱
- 要約: Context Pointers（コンテキストポインタ）は AI がコードベースをナビゲートする助けとなる重要な概念だとするオリジナル投稿。ドキュメント内に他のドキュメントへのポインタを埋め込む考え方。サブエージェントは通常のエージェントに比べて力不足だという主張も再述した。「Cooking something」と題して AI Skills for Real Engineers のスキルシステムの画像も予告した（この時点でスター数 59,955 が画像に表示）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-context-pointers-concept-2026-05-05, x-subagents-underpowered-restated-2026-05-05, x-cooking-something-skills-system-teaser-2026-05-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#27 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2051587758238371858

### 2026-05-06: /prototype スキルの構築と「AFK コードの QA はエージェントの QA」
- 要約: ビジネスロジックのプロトタイピングを助けるスキル /prototype を構築中だと告知（状態遷移をショートカットできる TUI）。「AFK エージェントが生んだコードを QA しているとき、QA しているのはエージェント自体でもある。両方に同じコミットで修正を入れる」と述べた。ADR の置き場所（grill 系スキルか /improve-codebase-architecture か）の検討も示した。辞典の最終ボスとして「AI とは何か」の定義を募集し、skills が 60K スターに達したとも投稿した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prototype-skill-business-logic-announcement-2026-05-06, x-qa-ing-afk-code-is-qa-ing-agent-2026-05-06, x-adr-placement-deliberation-lossy-history-2026-05-06, x-define-ai-crowdsourced-final-boss-2026-05-06, x-skills-60k-vs-gstack-90k-2026-05-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#88 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2051950382906016019

### 2026-05-07: ワークフローの全図と /review スキルのベンチ入り
- 要約: 自分のワークフローを列挙した：/grill-with-docs → /handoff → /prototype → /handoff で戻す → /to-prd、/to-issues → npm run sandcastle → /improve-codebase-architecture。/handoff は新しくとても良いと述べた（動画は進行中）。スキルベンチには /review スキル（元の仕様とコーディング基準に対してチェックする）が入った。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-full-workflow-grill-handoff-prototype-prd-2026-05-07, x-handoff-very-good-newsletter-pointer-2026-05-07, x-review-skill-on-the-bench-2026-05-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2052042499053453330

### 2026-05-08: /handoff の提示と /compact との違い
- 要約: /handoff は自分の新しいお気に入りのスキルかもしれないと画像つきで投稿。/compact は現在のセッションを上書きしてしまうため別物だとし、/handoff の賢い使い方（fire and forget で即座に引き継ぐ等）を列挙した。ハンドオフドキュメント（＝計画）を作ることは必須で、実装は計画と別のセッションで走らせる必要があるとも述べた。スポンサーシップは受けないとも明言した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-handoff-new-favourite-skill-2026-05-08, x-handoff-vs-compact-smart-uses-2026-05-08, x-compact-overwrites-session-not-handoff-2026-05-08, x-handoff-doc-mandatory-separate-session-2026-05-08, x-no-sponsorships-github-sponsors-removal-2026-05-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2052489881088049407

### 2026-05-08: 講演術の長文記事（talk craft）
- 要約: バイラルになった講演について、その方法を説明する長文の X 記事を投稿した（@swyx の依頼。将来の AIE 講演者と学びたい人のため）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-talk-craft-article-how-talk-went-viral-2026-05-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（記事本文は X 記事のため構造のみ確認）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2052644435427479883

### 2026-05-09: 言語への執着と value per token
- 要約: 「AI のせいで言語に取り憑かれている。抽象的なビジネスプロセスを取り出して名前を付けることは途方もなく強力だ」と投稿。hook note は説得（人の心を掴むアイデア）、brick note はコースの構成要素だという区別も示した。「あまりに多くの人が総トークン数を気にしている。正しい指標はトークンあたりの価値（value per token）だ」とも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-language-obsession-naming-business-processes-2026-05-09, x-hook-notes-vs-brick-notes-2026-05-09, x-value-per-token-not-total-tokens-2026-05-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#138 として主張監査に登録）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2053114415877165089

### 2026-05-10: /rewind と要約のフロー
- 要約: 試して気に入ったフローを紹介した（編集済み）：/grill-with-docs で新しい UI について話す → プロトタイプしなければ答えられない質問を集める → 巻き戻し（rewind）して要約する。rewind は CC の機能で、巻き戻した部分を圧縮することだと説明した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-rewind-and-summarise-flow-2026-05-10, x-rewind-is-cc-feature-2026-05-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2053459748532392343

### 2026-05-11: 新スキル2つ（/handoff・/prototype）の告知
- 要約: 今週の新スキル2つを告知した：/handoff（現在のセッションを markdown ファイルへコンパクト化する）と /prototype（UI でもバックエンドでも）。スキルは毎週変わるとも述べた。自分の動画の総視聴時間が96K時間を超えたとも投稿した。Effect はマーケティング不可能だが TypeScript で堅牢なものを構築する最良の方法だとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-two-new-skills-handoff-prototype-announcement-2026-05-11, x-skills-change-weekly-subscribe-nudge-2026-05-11, x-youtube-96k-hours-watched-milestone-2026-05-11, x-effect-unmarketable-best-for-robust-typescript-2026-05-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2053789346084331569

### 2026-05-13: /learn-to-code と /teach の構想
- 要約: /learn-to-code スキルを作りたくてたまらないと投稿。構想は「/grill-with-docs のイメージで、理解のための共通言語を構築する」。ステートレスな /explain と、現在地の記憶を持つステートフルな /teach（長期学習向け）の区別も論じた。AI は素晴らしい教育ツールだが正しくハーネスする必要があると述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-learn-to-code-skill-longing-2026-05-13, x-learn-to-code-design-grill-for-understanding-2026-05-13, x-explain-stateless-vs-teach-stateful-2026-05-13, x-ai-great-education-tool-needs-harnessing-2026-05-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（5月27〜28日に /teach として具体化）
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2054285379172225262

### 2026-05-14: Anthropic「専用月額クレジット」への反応
- 要約: Anthropic が与えた「専用の月額クレジット」は、実質的に Claude Code の AFK 利用上限を約5〜20倍に切り下げるものだと投稿した。待ち望んでいた明確化だが毒杯だとも引用投稿で述べた。自分は claude -p を中心にオーケストレーション基盤全体を構築しているため相当に関わっている。約2か月近く求めてきた返答がようやくあったとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-anthropic-dedicated-monthly-credit-afk-cut-2026-05-14, x-dedicated-credit-clarification-poisoned-chalice-2026-05-14, x-built-orchestration-on-claude-p-2026-05-14, x-two-months-asking-answered-credit-2026-05-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（クレジット制度の内容自体は Anthropic 側の一次情報で別途確認が必要）
- 主張の状態: 新規（#104 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2054655310388674693

### 2026-05-14: /grill-me の人気とコード用途での停止
- 要約: /grill-me は自分のスキルで最も人気のものだが、コードについては使うのをやめた、という長文を投稿。改善版（/grill-with-docs 系）への移行を示した。/improve-codebase-architecture が近く HTML を出力するようになるという告知もあった。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-me-most-popular-stopped-for-code-2026-05-14, x-improve-codebase-architecture-html-output-soon-2026-05-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2054808143041908936

### 2026-05-15: AX（Agent Experience）の採用
- 要約: 「今日学んだこと：DX＝Developer Experience、AX＝Agent Experience」と引用投稿し、AX の概念を採用した。ただし DX と AX は約95%重なるとも述べた。Mermaid の方がはるかに信頼できるとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ax-agent-experience-adopted-2026-05-15, x-dx-ax-overlap-95-percent-2026-05-15, x-mermaid-far-more-reliable-2026-05-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（用語の出所は引用先の第三者）
- 主張の状態: 新規（#135 として主張監査に登録）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2055267400308654319

### 2026-05-15: コース改称と「長いスキルは赤信号」
- 要約: コースを「Claude Code For Real Engineers」から「AI Coding For Real Engineers」へ改称すると投稿。v2 では CC の強調を弱めるがレッスンの主ドライバとしては使い、受講生は好きな CLI を使える。「長いスキルは自分には大きな赤信号だ：監査しにくい、編集しにくい、実行が高くつく」とし、やりすぎ（制御を取りすぎる）も書き足した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-renamed-ai-coding-for-real-engineers-2026-05-15, x-course-v2-cc-led-any-cli-allowed-2026-05-15, x-long-skills-are-a-red-flag-2026-05-15, x-long-skills-overshoot-addendum-2026-05-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#136・#133 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2055298876093952489

### 2026-05-18: フィーチャーフラグ開発の検討と古典リスト
- 要約: エージェントとのフィーチャーフラグ開発を試していないが理論上有効そうだと問いかけた。seam（継ぎ目）と adapter に関する具体的な言語を使うと助けになるとも述べた。DDD の古典3冊（Implementing Domain-Driven Design、Domain-Driven Design、Patterns of Enterprise Application Architecture）の画像も投稿し、Pragmatic Programmer が好きな本だと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-feature-flag-development-with-agents-question-2026-05-18, x-seam-adapter-language-feature-flags-2026-05-18, x-classics-reading-list-ddd-books-2026-05-18, x-pragmatic-programmer-favourite-book-2026-05-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#140 の布石として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2056263621294866499

### 2026-05-19: コホート v2 の告知
- 要約: AI Coding Cohort のバージョン2を告知した（表示日時（5月19日 03:52）と snowflake の日付（5月19日）の一致による日帰属）。前回は自分がこれまでリリースした中で最も成功したコースで、2,500人超の受講生がいた。v2 は好きなコーディングエージェントを使え、AFK エージェントには Sandcastle を使用し、6月1日開始。コースの前提はターミナルの使い方の理解とコードを読む抵抗のなさだけだとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cohort-v2-announcement-most-successful-course-2026-05-19, x-course-prerequisites-terminal-and-code-reading-2026-05-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（受講生数は本人の申告。非 X 面の販売実績では未確認）
- 主張の状態: 新規（#105 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2056447804537741327

### 2026-05-19: /auto-grill の検討と同日却下
- 要約: grilling セッション中に実行する /auto-grill スキルを検討すると投稿したが、同日夜に「考えれば考えるほど嫌いになる」とし、乱用されて整合（alignment）を失う恐れを理由に実質的に却下した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-auto-grill-skill-considered-2026-05-19, x-auto-grill-rejected-on-reflection-2026-05-19, x-auto-grill-alignment-loss-fear-2026-05-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2056664383309099107

### 2026-05-20: 戦術的プログラミングと戦略的プログラミング（長文）
- 要約: 長文ポスト。エージェントはプログラミングの戦術的部分を食い、開発者の日常の仕事は100%戦略になった。だが戦略的学習は出荷とその結果のフィードバックループから来るため遅く、ジュニアを業界へ連れてくる橋を取り壊したことが不安だと論じた。自分宛て返信による続きは、スレッド表示での確認では確認できなかった（折りたたみ部分が残るため完全な否定ではない）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tactical-vs-strategic-programming-long-post-2026-05-20, x-strategic-learning-feedback-loop-shipping-2026-05-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#137 として主張監査に登録）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2057110441864696164

### 2026-05-21: /handoff 深掘り動画と /tdd の小さな改良
- 要約: 要望に応えて新スキル /handoff の深掘り動画（12:24）を公開した。/tdd スキルへ小さな改良を加えた告知、/improve-codebase-architecture を毎朝9時に自分へ提案を送るよう接続したという投稿もあった。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-handoff-deep-dive-video-2026-05-21, x-tdd-skill-small-tweak-2026-05-21, x-improve-codebase-architecture-morning-ping-setup-2026-05-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2057411932710166657

### 2026-05-22: mattpocock/skills が 100K スターに到達
- 要約: mattpocock/skills が 100K スターに到達した日だと祝う投稿（Star History のグラフつき。5月5日時点で59,955、5月6日に60K、5月18日には gstack との差が9Kまで縮小していた）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-100k-stars-milestone-2026-05-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（スター数は GitHub API の月次実測で別途確認する）
- 主張の状態: 新規（#139 として主張監査に登録）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2057761955490746444

### 2026-05-23: 合意済みテストシーム一覧という文書層の提案
- 要約: CONTEXT.md と ADR に加えて、アプリ内の合意済みテストシームの一覧という文書層を検討中だと投稿した。seam の出典は『Working Effectively With Legacy Code』（2004年）だとも述べた。スキルを評価する最良の方法は人間のフィードバックだとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agreed-test-seams-doc-layer-proposal-2026-05-23, x-seam-term-source-working-effectively-legacy-code-2026-05-23, x-evaluate-skills-by-human-feedback-2026-05-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#140 として主張監査に登録）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2057854080454631528

### 2026-05-24: 「スキルのあるべき姿」リスト
- 要約: スキルのあるべき姿を列挙した：簡潔であること、1つのことだけに責任を持つこと、構成可能であること、段階的に開示されること、ハーネス非依存であること。自己返信で「文書化されていること、移植可能であること」「安全であること」を追加した。永続化はスキルの仕事ではなくハーネスの仕事だとも述べた。スキルを単体テストすることなどできないとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-should-be-criteria-list-2026-05-24, x-skills-criteria-documented-portable-addition-2026-05-24, x-skills-criteria-secure-addition-2026-05-24, x-persistence-is-harness-job-not-skill-2026-05-24, x-skills-cannot-be-unit-tested-2026-05-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#136 の拡張として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2058457571229327367

### 2026-05-25: /handoff のリポジトリ跨ぎ利用と grill 間違い動画
- 要約: /handoff の新しい使い方を発見したと投稿：プロジェクトのディレクトリを抜けて、別リポジトリへタスクを引き継げる。実例は Sandcastle のバグ修正のための引き継ぎ文書。grill-* スキルで人々が間違える点の分解動画（13:28）も公開した（受動的すぎる、並行してグリルしない、プロトタイプしない、dumb zone に入る等）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-handoff-across-repositories-discovery-2026-05-25, x-handoff-example-sandcastle-bug-fix-2026-05-25, x-grill-skills-mistakes-breakdown-video-2026-05-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2058638344716722681

### 2026-05-26: GitHub のラベルでエージェントを起動する実験
- 要約: GitHub のラベルでエージェントを起動する方式を試していると投稿した：ラベルを付けるとアクションが走る（agent:implement、agent:ui 等）。対話はせず AFK 実行で、Sandcastle を GitHub アクションの中で動かしている。issue 一覧で全体像を見てラベルを一括で割り当てられるのが良いと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-github-labels-agent-triggering-experiment-2026-05-26, x-label-agents-are-afk-not-conversational-2026-05-26, x-sandcastle-inside-github-actions-2026-05-26, x-label-triage-bulk-assign-trigger-action-pr-2026-05-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2059008544477757887

### 2026-05-27: Sandcastle の大きな一日、skills／commands 分割構想、/teach の執筆
- 要約: Sandcastle の大きな一日を報告した：エージェントが構造化出力を返せるようにする、Cursor CLI への対応等。skills リポジトリを「モデルが起動するスキル」と「ユーザーが起動するスキル（commands）」の2種類に分けたい衝動を述べた。列車の中で /teach スキルを書いた（良い教え方についての自分の本能をすべて符号化したもの）とも投稿した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-sandcastle-big-day-cursor-cli-structured-output-2026-05-27, x-skills-vs-commands-split-idea-2026-05-27, x-teach-skill-written-on-train-2026-05-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（Sandcastle の変更内容は GitHub 側で一部確認可能）
- 主張の状態: 新規（#141 として主張監査に登録）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2059301963590672713

### 2026-05-28: テストシームは少ないほど良い
- 要約: 「テストシームはアプリに少ないほど良い」という着想を投稿した（編集済み・177語）。エージェントは単一のテストシームでテストする傾向があると述べた。高いシームでテストするほうが自動チェックと相性が良いとも述べた。Cursor の /thermo-nuclear-code-review を絶賛する投稿、新しい /teach スキルの実演（Sandcastle Linux Foundations）もあった。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-fewer-test-seams-better-2026-05-28, x-code-malleability-high-seams-preference-2026-05-28, x-cursor-thermo-nuclear-code-review-praise-2026-05-28, x-teach-skill-demo-linux-foundations-2026-05-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#140 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2059955079067713960

### 2026-05-29: 現在のモデル公表とローンチの再確認
- 要約: 現在は Opus 4.8 の medium を使っていると述べた。自分の過去で最も成功したローンチだったのは事実だとも再確認した（ローンチ割引と PPP への言及つき）。eval を作る気はあまりない（途方もなく時間がかかる）とも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-currently-opus-4-8-medium-2026-05-29, x-most-successful-launch-reaffirmed-ppp-2026-05-29, x-evals-not-worth-it-without-platform-team-2026-05-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#105 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2060345306076590179

### 2026-05-30: ADR 礼賛への転換
- 要約: 「エージェントのために ADR を書くことは、非常に良い決定だった」と投稿し、2月の慎重姿勢から転換した。バウンデッドコンテキストごとに ADR のスタックを1つ持ち、ADR は常に対象ではなくエージェントが作成するものだと述べた。ADR の作成を提案する条件（覆すコストが大きい、文脈なしでは将来の読み手が驚く、真のトレードオフの結果である、の3条件すべて）を画像で示した。残滓（cruft）は捨てて代わりに ADR を書けとも述べた。smart zone はトークンの節約に大きく効くとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-writing-adrs-for-agents-great-decision-2026-05-30, x-adr-stack-per-bounded-context-2026-05-30, x-adrs-always-written-by-agent-2026-05-30, x-adr-offer-criteria-image-2026-05-30, x-cruft-discard-write-adr-instead-2026-05-30, x-smart-zone-saves-tokens-2026-05-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ（Sandcastle の ADR 実在は GitHub 側で確認の余地あり）
- 主張の状態: 新規（#88 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2060454199838544079

### 2026-05-31: AI のデザイン言語
- 要約: AI がデザインを下手な理由の1つは、望みを伝えるのが下手だからだとする長文を投稿した。経験豊富なデザイナーはデザインを言葉で表す省略表現（デザイン言語）を千も持っている。ツールが調整の取っ手も必要な言語も与えてくれないこと、モデルの視覚がまだ十分でないことも理由に挙げた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-design-language-shorthand-2026-05-31, x-design-tools-give-no-handles-or-language-2026-05-31, x-model-vision-not-good-enough-for-design-2026-05-31
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 5 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ14）で追加した項目。参照先: https://x.com/mattpocockuk/status/2061005409779925351

### 2026-05-21: コーディング規約は実装時に見せず、レビューエージェントに課させる

- 要約: @dannybster への返信で、コツは実装時にコーディング規約を見せないこと（混乱させ、instruction budget を圧迫する）であり、代わりにレビューエージェントを立てて規約を課す責任を持たせると、ずっと命中率が高いと述べた。
- 原文引用: "The trick is to not show them the coding standards during implementation - it confuses them and strains their instruction budget."（2026-05-21 18:32 JST の返信。個別ページで全文を確認）
- 情報源: x-coding-standards-hide-from-implementer-review-agent-2026-05-21
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の回収便。当初は要旨未記録の断片として台帳にあり、回収で全文を確定して実質的と再判定した）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 再確認（主張 #170 の系譜。コーディング規約を実装者から隠しレビューで課す教義の、8月の本格的な表明より前の形）
- メモ: 参照先: https://x.com/mattpocockuk/status/2057394144633352511

### 2026-05-24: エージェントに行き先を見せるな（/grill-me と /to-prd の結合の自戒）と、Evals の定義

- 要約: @petermekh への返信で、助言は「するな」とし、エージェントが行き先を見れば見るほどそのセッションの現在の目標から集中が外れる、以前 /grill-me と /to-prd を結合していたら準備が整う前に PRD 作成を急がせることが多かったと述べた。同日、@rodrigoelias への返信で、Evals は単体テストではなく、そのメンタルモデルは本当に悪い、Evals はシステムに大量のデータを流し込む仕組みにすぎないと述べた。
- 原文引用: "Evals are not unit tests - this is a really bad mental model for them."（2026-05-24 20:33 JST の返信。個別ページで全文を確認）
- 情報源: x-grill-me-to-prd-combined-rushed-2026-05-24、x-evals-not-unit-tests-data-through-system-2026-05-24
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の回収便。当初は要旨未記録の断片として台帳にあり、回収で全文を確定して実質的と再判定した）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 再確認（Evals の定義は主張 #185 の系譜。grill の運用知見は grill 系の主張群の文脈）
- メモ: 参照先: https://x.com/mattpocockuk/status/2058460552272269797、https://x.com/mattpocockuk/status/2058511722705457451

### 2026-06-01: 「workflow」という語が workflow モードを起動する問題と用語集
- 要約: Claude Code で「workflow」という語を言うたびに（例：新しい GitHub ワークフローを作るとき）workflow モードに入り数十のサブエージェントを起動してしまう、という不満を述べた（編集済み投稿のため X 画面の表示時刻で記録）。キーワードトリガーは既定で無効であるべきだとも述べた。同日、用語集は AI の時代に非常に強力だとし、その置き場所として GLOSSARY.md というファイル名の方向に傾いていると述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-workflow-keyword-triggers-subagents-2026-06-01, x-workflow-trigger-should-be-off-by-default-2026-06-01, x-glossaries-powerful-ai-era-2026-06-01, x-glossary-file-glossary-md-2026-06-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2061120343922614519

### 2026-06-02: スキルは AGENTS.md へのコンテキストポインタ
- 要約: スキルのフル体験には AGENTS.md へコンテキストポインタを足せばよいと述べた（スキルを探すための / 構文は気に入っている）。また、/teach を既存の RAG に接続するには RESOURCES.md にクエリ方法を書くだけだとした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skill-context-pointer-agents-md-2026-06-02, x-teach-rag-resources-md-2026-06-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2061685783342256491

### 2026-06-03: エージェント向け通信はトークン効率の良い形式で
- 要約: エージェントへの通信はすべてトークン効率の良い形式で行うべきだとし、HTML がスタック全体で Markdown を置き換えるわけではなく場面ごとに使い分けるとした。スキル配布では、スキルを npm パッケージ化する案を示した。Kent Beck に着想を得た「実装前に、実装を楽にするためにコードを事前にリファクタする」プロンプトの試行も述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agent-comms-token-efficient-format-2026-06-03, x-html-markdown-use-per-context-2026-06-03, x-npm-package-skill-distribution-2026-06-03, x-refactor-first-prompt-kent-beck-2026-06-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2061888307231945005

### 2026-06-04: 「最高のローンチ」を終えたと述べた
- 要約: ローンチ後の孤独と疲れを語る投稿への返信で、自分もちょうど最高のローンチを終えたところで孤独でとても疲れていると述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-best-launch-ever-just-finished-2026-06-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#105 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2062507588231512094

### 2026-06-04: AI Coding Dictionary のプレビューを告知した
- 要約: 今月後半に出荷予定の AI Coding Dictionary のプレビューを引用投稿で告知した。AI コーディングは複雑に聞こえるが実際はそうではなく、関与の条件を理解すればよいとした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-coding-dictionary-preview-2026-06-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#125 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2062520226848063594

### 2026-06-05: 一次情報源／二次情報源のメタファーと「AI」の定義
- 要約: コンテキストエンジニアリングのメタファーを提示した：一次情報源＝真実の源（生データ、トランスクリプト、コード）、二次情報源＝一段階離れたもの（要約、圧縮、ドキュメント）であり、あらゆるコンテキストエンジニアリングは両者のトレードオフの管理である。ドキュメントをキャッシュとして使うことによる腐敗（doc rot）を問題視し、基になる一次情報源が頻繁に変わる二次情報源は削除することを推奨した。自分の AI コーディング辞書における「AI」の定義（動くラベルであり技術ではない）も紹介した（編集済み投稿のため X 画面の表示時刻で記録）。同日、アイデアを軽くグリルする /grill-prep スキルの構想も述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-primary-secondary-sources-context-engineering-2026-06-05, x-ai-label-definition-dictionary-2026-06-05, x-delete-secondary-sources-churning-primary-2026-06-05, x-doc-rot-cache-problem-2026-06-05, x-grill-prep-skill-concept-2026-06-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#51 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2062825992486269441

### 2026-06-08: /teach を公開した
- 要約: 新スキル /teach を公開した。ルービックキューブからボーカルハーモニー、ソフトウェアの基礎まで何でも学べるスキルで、特定のミッションを尋ねてすべてのことをそのミッションを中心に構成し、任意の数の会話にまたがる状態保持や質の高い信頼できるリソースの利用を特徴とする。npx skills add mattpocock/skills --skill teach で導入でき、「これまで作った中で最高のスキルだ」と述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-teach-launch-2026-06-08, x-teach-features-state-rich-html-2026-06-08, x-teach-mission-centred-2026-06-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2063988995692900439

### 2026-06-09: /teach のチュートリアルと「教育者はキュレーター」
- 要約: 自分の10年間の教育経験をすべて /teach スキルに注ぎ込んだとし、ルービックキューブの解法を教えてくれた方法を示す動画（総尺13:03）を公開した。教育者について、私たちはいつも教育者というよりキュレーター（情報の選別者）であり、人々はファストパス（近道）のためにお金を払っていると述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-teach-ten-years-experience-video-2026-06-09, x-educators-as-curators-fast-pass-2026-06-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2064023481398824993

### 2026-06-09: /goal 実験：autoCompactWindow 180000 と 80–120K 運用
- 要約: /to-prd で PRD を作成し /goal で実装する実験を行い、autoCompactWindow を 180000 に設定してスマートゾーンにおおよそ留まるようにした。圧縮はうまくいっており、ほとんどの時間 80–120K トークンで動作しタスクトラッキングも圧縮の間保持されたが、120K あたりで自分は不安になり始めるとした。翌日には、割合ではなく生のトークン数の問題だと敷衍した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-goal-experiment-smart-zone-2026-06-09, x-goal-experiment-compaction-working-2026-06-09, x-anxious-at-120k-context-2026-06-09, x-raw-token-count-not-percentage-2026-06-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#108 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2064328721230647608

### 2026-06-09: ループではなくキューを考えよ
- 要約: 皆がループについて騒いでいるが、考えるべきはキューだと述べた。イシュートラッカーはタスクのキューであり、エージェントはキューからタスクを取り完了させ、ユーザーがキューを管理する。6月11日には、キューから物を取り出す方法は1つだけではなく、実装ごとに変わらないのはキューの方であり、キューの方がループより中心的なメタファーだと敷衍した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-think-queues-not-loops-2026-06-09, x-issue-tracker-as-queue-2026-06-09, x-user-manages-queue-2026-06-09, x-queue-more-central-metaphor-than-loop-2026-06-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#112 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2064339163155976491

### 2026-06-10: シニアプログラマーになるための手順
- 要約: シニアプログラマーになるための手順を示す投稿をした：/teach スキルをインストール（npx skills add mattpocock/skills --skill teach）し、新しい作業フォルダで学び始めるというもの。/teach は今やすべてのレッスンで一次情報源の読書を推奨するようになったとも述べた（目的はエージェントに縛り付けることではなく、自分で情報源を読む自信を持たせること）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-become-senior-programmer-teach-2026-06-10, x-teach-primary-source-reading-2026-06-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2064663221718425660

### 2026-06-11: /teach の別リポジトリ移行を検討し、「モデルを待つな」と述べた
- 要約: /teach スキルを新しいリポジトリへ移すことを検討していると述べた。エンジニアリングそのものではなく、100の使用例プロンプトと基礎原理のガイド・ドキュメントで、より大きく扱うべきものだという。また、新しいモデルが自分の問題を解決してくれるのを待つ代わりに、ただ自分の問題を解決してはどうかと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-teach-skill-new-repo-plan-2026-06-11, x-dont-wait-for-models-solve-problems-2026-06-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2064733849309925652

### 2026-06-12: サブエージェントは今や優秀だ
- 要約: 「サブエージェントは今や優秀だ（Subagents are good now）」と投稿し、サブエージェントが自分自身のサブエージェントを生み出すのを見る満足感を述べた。サブエージェントは以前は弱体化されていたが、今は通常のエージェントのように扱えるとした。5月3日の「実装にサブエージェントを決して使うな」からの立場の転換である。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-subagents-are-good-now-2026-06-12, x-subagents-no-longer-nerfed-2026-06-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#27 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2065372560578003013

### 2026-06-13: スキルの下位類型は「手順」と「能力」
- 要約: スキルには「手順（procedures）」と「能力（abilities）」の2つの下位タイプがあると述べた（/grill-me は手順、/tdd は能力）。同日、戦術的プログラミングは日々のコード記述、戦略的プログラミングは長期的なコード設計・アーキテクチャだという定義（John Ousterhout 由来）も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-procedures-vs-abilities-2026-06-13, x-tactical-vs-strategic-programming-definition-2026-06-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2065687128797749294

### 2026-06-15: AI 開発の7フェーズと /decision-mapping 開発中
- 要約: AI を活用した開発の7つのフェーズ（Grill、Research、Prototype、PRD、Issues、Implement、Review）を示す図を提示し、PRD 前のフェーズにはもっと構造が必要だと考えていると述べた。計画は複数のフェーズに分けて並行して行う必要があり、実装だけでなく計画自体にもマルチセッションの計画が要る。計画を複数のセッションに分割するための /decision-mapping スキルを開発中だと発表した（/to-issues に似ているが計画のためのもの）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-seven-phases-ai-development-grill-needs-structure-2026-06-15, x-decision-mapping-skill-announcement-2026-06-15, x-planning-needs-multi-session-planning-2026-06-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2066451514672009337

### 2026-06-16: 自己改善ループへの深い不信感（instruction rot）
- 要約: コーディングエージェントにおけるほとんどすべての「自己改善」ループ（自動的に作成されるメモリ、毎セッション後に適用される CLAUDE.md の提案）に対して深い不信感を持っていると述べた。提案自体がしばしばダメで、たとえ良くてもエージェントがそれに過度に依存してエージェントを操縦不可能にする。これにふさわしい名前として「Instruction rot（指示の腐敗）」を検討した（編集済み投稿のため X 画面の表示時刻で記録）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-instruction-rot-self-improvement-loops-distrust-2026-06-16, x-teach-notes-file-overgeneralization-example-2026-06-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2066612676520779867

### 2026-06-16: Anthropic が AFK／サードパーティ利用の削減を見送った
- 要約: Anthropic が AFK（離席中）／サードパーティ利用の削減を少なくとも当面見送ったことを受け、「Codex よ、もう一度眠りにつきたまえ、まだ君は必要ない」と述べた。投稿に添えた Claude からのメール文面の画像によれば、5月に通知された、Claude Agent SDK・claude -p・サードパーティアプリをサブスクリプションのレート制限から外して専用の月額クレジットへ移行するという変更を、今日は実施しないという内容である。5月14日の月額クレジット騒動（#104）の決着である。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-anthropic-postpones-afk-credit-cut-2026-06-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#104 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2066838482761179277

### 2026-06-17: Leitwörter（導く言葉）の破壊的なまでの有効性
- 要約: Leitwörter（導く言葉）の破壊的なまでの有効性について長文を投稿した。自分が書いた優れたスキルはすべて Leitwörter を多用していることに気づいた。Leitwort は文学理論に由来する概念で、テキスト全体を通して繰り返される語句でありテーマや意味を確立するもの。スキルにおいては、エージェントが自分の行動を導くために使う語句であり、エージェントを特定の方向へ導く言葉だとした。/teach スキルから「zone of proximal development（最近接発達領域）」を例に挙げた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-leitworter-guiding-words-power-2026-06-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2066922013000671731

### 2026-06-17: スキル仕様の invocable ギャップと、ユーザー起動／モデル起動への移行
- 要約: スキルの仕様（spec）で直面している苛立たしいギャップについて長文を投稿した。「invocable（呼び出し可能）」には3つの階層（ユーザー呼び出し可能、スキル呼び出し可能、モデル呼び出し可能）が要るのに、現行の仕様ではそれを表せず、本来モデル呼び出し可能にすべきでないスキルまで説明文のトークンを消費してしまう。6つの状態が必要だという意見にも同意した。さらに、自分の言葉遣いではすでに6月13日の「能力 対 手順」から離れ、「ユーザー呼び出し 対 モデル呼び出し」になっており、すべてのスキルは「steps（手順）」や「reference（能力）」を含むことができると述べた（置き換え関係は主張 #141 に記録した）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skill-spec-invocable-three-tiers-gap-2026-06-17, x-six-invocability-states-needed-2026-06-17, x-user-vs-model-invocation-replaces-abilities-vs-procedures-2026-06-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2067205673792721057

### 2026-06-17: mattpocock/skills v1 を発表した
- 要約: mattpocock/skills v1 を発表した。スキルの説明文のトークンコストを63%削減したこと、スキルをモデル呼び出し可能とユーザー呼び出し可能に分割したこと、新規スキル（/codebase-design、/domain-modeling、/grilling）の追加、/writing-great-skills の全面書き直し、/diagnose から /diagnosing-bugs への更新（モデル呼び出し可能に）、新規スキル /ask-matt（エージェント内からスキルの使い方を尋ねられるルータースキル）の追加を発表した。GitHub リリース「mattpocock-skills@1.0.0」の画像付き。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-v1-announcement-2026-06-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2067259590488510471

### 2026-06-18: スキルはインポート可能なモジュールであり、インポート構文が要る
- 要約: スキルについて、ここでは木は正しいメンタルモデルではなく、互いにインポートできるモジュールの平坦な集合のようなものだと述べた。スキルにはトークンコストを課すことなく他のスキルをインポートできる仕組みと、ハーネスに依存しない参照構文が本当に必要だとした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-flat-importable-modules-need-import-syntax-2026-06-18, x-skills-import-without-token-cost-2026-06-18, x-harness-agnostic-skill-reference-syntax-needed-2026-06-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2067533288017715471

### 2026-06-18: decision maps の試行（フロンティアと戦争の霧）
- 要約: decision maps（意思決定マップ）というアイデアを試している。1. 短い grilling セッションで意思決定の「フロンティア（最前線）」を把握する。2. 複数の grilling／プロトタイピング／リサーチセッションに広げ、進むにつれて「fog of war（戦争の霧）」を明らかにしていく。/grill-me はステートレス（状態を持たない）、/grill-with-docs はステートフル（状態を持つ）だとも述べた。翌19日には、フロンティアと戦争の霧を、AI を使った計画作業のための2つの新しい導く言葉（Leitwörter）として紹介した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-decision-maps-frontier-fog-of-war-2026-06-18, x-grill-me-stateless-grill-with-docs-stateful-2026-06-19, x-frontier-fog-of-war-leitworter-for-planning-2026-06-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2067602690725581067

### 2026-06-19: v1 を出荷し、お気に入りスタックを明かした
- 要約: 昨日 mattpocock/skills の v1 をリリースしたことを、変更点の動画付きで発表した（/ask-matt、モデル呼び出し対ユーザー呼び出しのスキル、/writing-great-skills を含む）。自分のお気に入りの最新スタックは GitHub Actions ＋ Sandcastle ＋ Claude Code で、イシューにラベルを付けると実装が得られ、複数ステップの PRD にも使えると述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-v1-release-video-recap-2026-06-19, x-favorite-stack-actions-sandcastle-claude-code-2026-06-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2067966169860931606

### 2026-06-20: /decision-mapping から巨大な PRD、/grilling が核
- 要約: /decision-mapping セッションから作り上げた、とんでもなく巨大な PRD（製品要求仕様書）を紹介し、この新しいフローが大好きだと述べた。/grilling がそのスキルの核であり、/grill-me は基本的に人々になじみがあるからそこにあるだけで /grilling を薄くラップしたもの、/grill-with-docs は /grilling ＋ /domain-modeling だと説明した（6月19日の v1 発表投稿のスレッド内の返信）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-decision-mapping-huge-prd-course-video-manager-2026-06-20, x-grilling-core-grill-me-wrapper-grill-with-docs-composition-2026-06-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#10 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2068003650849362323

### 2026-06-21: GLM-5.2 は怪物級の思考者（3ターンの自己訂正つき）
- 要約: GLM-5.2 は怪物級の思考者だと述べた（OpenRouter の API 経由で利用）。pi と自分の /teach スキルでルービックキューブの解き方を学ぶのに使ったところ、最も低い effort でもこれまで見たどのモデルよりも長い思考トレース（約220K）を吐き出した。ただし、モデルがスマートゾーン（smart zone）を出るのに3ターンかかるという点については、当初肯定的に読まれた表現を改め、「モデルがスマートゾーンで3ターンしか与えてくれないなら、それは非常に悪いモデルだ」と自己訂正した。同日、組織のために新しいモデル／ハーネスを評価する単純な方法も示した：1つの実装エージェントを AFK で走らせる代わりに2つ走らせ、エージェントに最良の出力を選ばせるか人間のレビューで選び、週末に結果を集計する。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-glm-52-monster-thinker-long-trace-2026-06-21, x-glm-52-accessed-via-openrouter-api-2026-06-21, x-smart-zone-only-three-turns-very-bad-model-2026-06-21, x-simple-method-evaluate-new-model-or-harness-2026-06-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2068428955816759773

### 2026-06-22: コンテキストをクリアすれば実質的に別のモデル
- 要約: 人々が「別のモデルに仕事をレビューさせる」というアイデアを大好きなのは奇妙だと述べた。コンテキストをクリアするだけでよく、それは実装したモデルとは実質的に別のモデルになる。サブエージェントについても、Anthropic の規約がとても不明確だった頃の話とは違い、今はサブエージェントを使えると述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-clear-context-instead-of-another-model-review-2026-06-22, x-can-use-subagents-now-2026-06-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#27 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2068952760179900672

### 2026-06-23: AIE SF 講演の予告と、調査→Markdown はサブエージェント向き
- 要約: AI Engineer（サンフランシスコ）での自分のトークは「Building Great Skills: The Missing Manual」であり、スキルを基礎から構築し改善するための枠組みを扱うと告知した。また、grilling 中のリサーチ→Markdown 化は、バックグラウンドのサブエージェントにぴったりの仕事だと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-aie-talk-building-great-skills-missing-manual-2026-06-23, x-research-to-markdown-background-subagents-2026-06-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#27 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2069170261367128080

### 2026-06-24: git に入れるべきでない AI コーディング資産と /loop-me
- 要約: AI コーディングのアセットには、git にチェックインすべきではないと自分が思う部類があると述べた：PRD、リサーチファイル、意思決定マップ、実装計画。PRD と実装計画には GitHub イシューを使っている。同日、開発中の新しいスキル /loop-me も紹介した（仕事についてインタビューし、日々の仕事を AI に委任する機会を見つけるスキル）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-coding-assets-not-to-check-into-git-2026-06-24, x-github-issues-for-prds-and-plans-2026-06-24, x-loop-me-skill-introduction-2026-06-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#51 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2069698109492343101

### 2026-06-24: スキルの no-op 行の教義
- 要約: スキルの中の「no-op（何もしない行）」について長文を投稿した。「コミットメッセージをとても詳しく書け」「徹底せよ」「実装を読みやすくせよ」のような行は、エージェントが元々行うことを命じるだけでエージェントの行動を何も変えない。削除してみて出力が変わらなければ、その行は no-op だったということだ。エージェントが書いたスキルには no-op が散乱しており、no-op はスキルを評価しにくく、保守しにくくし、トークンを無駄に燃やす。スキルを短くする秘訣は、no-op を除去し、重複を殺し、タスクと無関係なものをすべて取り除くことだとした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-no-op-lines-in-skills-2026-06-24, x-shortening-skills-remove-no-ops-and-duplication-2026-06-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2069784839474032896

### 2026-06-25: no-op は文脈依存であり、正規のリストは無い
- 要約: no-op は文脈が重要だと敷衍した。すでに厳密なレビュー過程を記述した100行のレビュースキルには「厳密にやれ」の行は要らない。一部の人が想定するような「no-op フレーズ」の正規リストがどこかにあるわけではなく、各スキルとの関係で決まる。判定には削除テスト（削除してみて、実装が依然として読みやすいか／振る舞いが変わるか見てみる）を使う。自分の writing-* スキル群の改善も報告した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-no-op-deletion-test-context-matters-2026-06-25, x-no-op-is-contextual-to-each-skill-2026-06-25, x-deletion-test-check-implementation-readability-2026-06-25, x-improved-writing-fragments-beats-shape-skills-2026-06-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2069812144183324793

### 2026-06-27: AIE SF への旅を家族の事情でキャンセルした
- 要約: 家族の事情で @aiDotEngineer（AI Engineer、サンフランシスコ）への旅をキャンセルしたと発表した。握手できなくなる人々に申し訳ない、またすぐ会えるだろうと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cancelled-ai-engineer-sf-trip-for-family-2026-06-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2070866965938266141

### 2026-06-28: 3つの準備活動 Discuss／Research／Prototype
- 要約: ソフトウェア開発における3つの主要な「準備（prep）」活動を提示した：Discuss（何を作るかをはっきりさせる）、Research（議論を助けるために世界の知識を要約する）、Prototype（議論を助けるために何かを作る）。見落としているものがあるか、なぜ AI がここで本当に役立つと明らかでなかったのか、と問いかけた。みんなから頼まれている /research スキル（バックグラウンドエージェントが調査して Markdown にする）の構想にも言及し、確信は持てていないとした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-three-prep-activities-discuss-research-prototype-2026-06-28, x-research-skill-idea-background-agent-to-markdown-2026-06-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2070923650526589292

### 2026-06-29: dumb zone は SOTA では約120K から
- 要約: dumb zone を体感する方法を示した（SOTA モデルでは約120K トークンから始まる）：エージェントが愚かなことをしたら /rewind でその直前まで戻し、/compact してもう一度走らせれば賢くなる。コンテキストウィンドウの40%という数字は 200K のウィンドウの場合で約80K に相当し、そのような境界はモデルや状況で変わるとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-feel-the-dumb-zone-rewind-and-compact-2026-06-29, x-forty-percent-of-200k-window-is-80k-varies-2026-06-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#108 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2071288332642812229

### 2026-06-29: AIE SF 講演を遠隔収録した
- 要約: AI Engineer でのトークをリモートで収録したところだと投稿した。廊下での Q&A ができないのは残念だとし、トークのタイトルは「The Missing Manual: How To Write Great Skills」だと述べ、より良いスキルの書き方について何でも聞いてほしい（AMA）と呼びかけた。6月23日の告知のタイトル（「Building Great Skills: The Missing Manual」）とは表記が異なる。既に所在と音声を確認した AI Engineer World's Fair 2026 の講演録画（タイトル「Building Great Agent Skills: The Missing Manual」）と同一の講演・録画かどうかは未確認であり、docs/open-questions.md の oq-011 として記録した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-aie-talk-recorded-remotely-ama-2026-06-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2071562244404490633

### 2026-06-29: Karpathy 風パーソナル wiki の実験を開始した
- 要約: 個人の、完全にエージェントが管理する Karpathy 風の wiki を使った初めての実験をしていると発表した。X、Discord、Gmail がすべて数時間ごとに取り込まれており（取り込みは Sonnet が担当）、今後の自分のすべてのループの環境となるナレッジベースだという。wiki を真実の源にしているわけではなく、ほとんどのことについてコードが真実の源であるべきだと考えており、例外は用語集と ADR だと述べた。同日、新しい /decision-mapping スキルは「状態を持つ /grill-me」だとも説明した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-karpathy-style-wiki-experiment-2026-06-29, x-sonnet-does-the-wiki-ingestion-2026-06-29, x-code-is-source-of-truth-glossary-adr-exceptions-2026-06-29, x-decision-mapping-skill-stateful-grill-me-2026-06-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#51 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2071607607714890181

### 2026-06-29: 投票で disable-model-invocation の振る舞いを問うた
- 要約: /skill-1 と /skill-2 の両方に disable-model-invocation: true を設定し、Claude Code に「/skill-1, /skill-2 で XYZ をして」と指示した場合、どちらのスキルが呼び出されるかを問う投票を行った（結果：両方 38.9%／/skill-1 のみ 18.9%／/skill-2 のみ 5%／🍿 37.2%、3,458票、最終結果）。自分のこの問いへの見解は約3週間で変遷しており（約3週間前は /skill-1 のみ、約1週間前は両方、今日は再び変えた）、「どちらも正しい」という趣旨を述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-poll-both-skills-disable-model-invocation-2026-06-29, x-skill-invocation-behaviour-flipped-both-is-correct-2026-06-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2071317771753865691

### 2026-06-29: スキル執筆のよくある間違い5つと削除テスト
- 要約: スキルを書く際のよくある間違い5つを挙げた：1. DRY に保たないこと、2. 単一の分岐にのみ関連する参照資料をメインに置くこと（ほか全5件は参照先の投稿に記録）。スキルの出来は、重複／堆積物／no-op がもう見つからなくなったときに分かる。削除テスト（削除してみて、スキルが同じままかどうか見てみよ）を改めて示し、手動テストの予測不可能性を取り除くため、自分はユーザー呼び出しのスキルを主に好むとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-five-common-mistakes-writing-skills-2026-06-29, x-deletion-test-skill-behaviour-unchanged-2026-06-29, x-prefers-user-invoked-skills-for-manual-testing-2026-06-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2071565730873511990

### 2026-06-30: wiki が Claude Code を実行する唯一の場所になった
- 要約: 予想外の成果の一つとして、今では wiki を Claude Code を実行する唯一の場所として使っていると述べた。すべてのリポジトリのマスターコントローラーとして使い、リポジトリ横断のタスクを開始し、Todoist をタスクトラッカーとして使っている。wiki は個々のリポジトリには属さない高レベルな内容を置く、自分のビジネス全体の中央ドキュメントのようなものだとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wiki-only-place-to-run-claude-code-2026-06-30, x-wiki-is-central-document-for-whole-business-2026-06-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2071901405690949874

### 2026-06-30: /review へ Fowler のコードスメルを追加し、TDD からリファクタ段階を外した
- 要約: Martin Fowler の『Refactoring』に挙げられたコードの匂いの一式を、自分の /review スキルへ追加していると述べた（Mysterious Name、Duplicated Code、Feature Envy、Data Clumps、Primitive Obsession、Repeated Switches、Shotgun Surgery、Divergent Change など。GitHub の mattpocock/skills PR #394 へのカード付き）。TDD スキルからはリファクタリングのステップを外すことにした。使ってみた経験では、それは決して実行されなかったためであり、Red→green→refactor と Red→green→review は同じだという立場も示した。レビューと実装は別セッションに分けた方が良いとも気づき始めている。同日、グリル系スキルが2つあり（/grill-with-docs と /grill-me）、どちらも /grilling に依存するとも述べた（編集済み投稿のため X 画面の表示時刻で記録したものを含む）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-review-fowler-code-smells-2026-06-30, x-removed-refactoring-step-from-tdd-skill-2026-06-30, x-refactor-and-review-are-the-same-opinion-2026-06-30, x-two-grill-skills-depend-on-grilling-2026-06-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06。X 遡行 2026 年 6 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#89 と #10 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ15）で追加した項目。参照先: https://x.com/mattpocockuk/status/2071883208266776589
### 2026-07-01: /wizard を作り、個人ポッドキャストのインフラを構築した
- 要約: サードパーティ製サービスのセットアップに飽きて、対話型 CLI を作って作業を肩代わりするスキル /wizard を作った。同日のうちに /wizard が個人ポッドキャストのインフラ（Gemini API キーの用意、blob ストレージ付き Vercel デプロイ、ポッドキャストアプリへの接続）を約3分で構築し、既知エラーへの組み込みフォールバックまで備えていた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wizard-skill-setup-cli-2026-07-01, x-wizard-built-podcast-infra-2026-07-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072042214188847178

### 2026-07-01: wiki の毎日ポッドキャスト計画と「事業にとって最良の決断」
- 要約: エージェント管理の個人 wiki について、過去24時間に wiki へ入った関連事項（X・Discord・Gmail・Slack から）をまとめた毎日ポッドキャストを次の計画とし、wiki は「自分の事業にとって久しぶりの最良の決断だ」と確認した。wiki 全体をコンテキストウィンドウへ入れるわけではなく、長期計画として、エージェントが削除可能なものを尋ねる間引きの仕組みも示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-daily-wiki-podcast-plan-2026-07-01, x-agent-managed-wiki-best-decision-2026-07-01, x-wiki-not-full-context-window-2026-07-01, x-wiki-pruning-interview-plan-2026-07-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#144 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072020143849210175

### 2026-07-01: AGENTS.md は過負荷にするな、ポインタを使え
- 要約: AGENTS.md を過負荷にしてはならず、良ければ AGENTS.md から CONTEXT.md へコンテキストポインタを置くべきだと述べた。リポジトリの作業のうち語彙を要する割合を考え、毎回要るものだけを入れ、そうでなければポインタを使うという線引きも示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-dont-overload-agents-md-context-pointer-2026-07-01, x-context-vocab-pointer-rule-2026-07-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#162 の一部として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072221214601343350

### 2026-07-01: /compact・/clear・/handoff の使い分け
- 要約: /compact・/clear・/handoff をいつ使うかについて明確な根拠ができた気がするが言語化に苦労していると述べ、皆のメンタルモデルを尋ねた。この使い分けは7月22〜23日の決定木で形式化される。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-compact-clear-handoff-mental-models-2026-07-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072264322374361589

### 2026-07-02: /research スキルの提案
- 要約: バックグラウンドエージェントが高信頼の情報源を調べ、markdown ファイルに保存するだけの、本当にシンプルな /research スキルを提案した（mattpocock/skills の PR #409 へのカード付き）。残す価値があるのか純粋な no-op なのかという問いも添えた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-research-skill-proposal-2026-07-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072343173595029659

### 2026-07-02: 新スキルの命名が /wayfinder に決まった
- 要約: /grill-me よりはるかに大きな仕事の塊を計画する新スキル（決定の frontier と fog of war を特定し、決定に応じてプロトタイピング・調査・grilling を提案するもの。当初は /decision-mapping 等の候補）について、「/wayfinder に決めた」と命名を確定した。自分のスタックでは /grill-with-docs の上に立つオーケストレーターとして、/grill-with-docs に取って代わるという位置づけも示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-decision-mapping-skill-proposal-2026-07-02, x-wayfinder-name-decided-orchestrator-2026-07-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#152 の新設、#143 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072348668598927772

### 2026-07-02: /to-prd → /to-spec、/to-issues → /to-tickets へ改名
- 要約: /to-prd は /to-spec に、/to-issues は /to-tickets に変わると告知した。しばらく前から望んでいた変更で、今がその時だという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-to-prd-to-spec-to-issues-to-tickets-rename-2026-07-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#131 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072623114219835733

### 2026-07-02: AGENTS.md の「傷跡（scars）」を批判した
- 要約: AGENTS.md に失敗の「傷跡」を残す運用は広すぎて沈殿を生む（開発者は打撲を傷跡と呼んですぐ修正を投げ込む）と批判し、構造についても同意できないと述べた。頻繁に触れる部分へはポインタ1つが便利で、たいていは最重要ドキュメント上位3つへのポインタで十分だという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-md-scars-too-broad-pointers-2026-07-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#162 の一部として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072439606394462470

### 2026-07-03: /wayfinder でコース全体を計画した
- 要約: 新しいスキル /wayfinder で今まで考えたこともないことができるようになり、過去4日間、コース全体をそれで計画していると述べた。100近い grilling／プロトタイピング／リサーチのセッションがすべて中央のマップに還元され、マップは学ぶにつれて成長し答えが見つかるにつれて縮小する。「/grill-me の次の進化だ」という。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wayfinder-skill-course-planning-2026-07-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#152 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072716979195326905

### 2026-07-03: Claude Code の `claude --bg --name` と /claude-handoff
- 要約: Claude Code へのヒントとして、`claude --bg --name "Session Name" "Prompt"` でプログラム的に新しいエージェントを追加でき、別セッションへハンドオフして開かせたいときに便利だと紹介した。/handoff のドロップイン代替となる /claude-handoff スキルも使い始めたが、これはスキルの仕事ではなくハーネスの仕事だという見方も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-claude-bg-agents-tip-2026-07-03, x-claude-handoff-harness-not-skill-2026-07-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072792309150736800

### 2026-07-03: モデルの分類が難しくなった
- 要約: モデルの分類が最近難しくなったと述べた。以前は Opus 系・Sonnet 系・Haiku 系の箱に入れていたが、今は Fable があり、Sonnet 5 は Opus のように振る舞い、GLM 5.2 がどちらの系かも判然としない。effort レベルも大きな影響があるという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-model-classification-harder-fable-glm-2026-07-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2072996604018143557

### 2026-07-04: スキルの eval は難しい（困難さの階梯）
- 要約: スキルの eval について、「eval は難しい」は今年最大の控えめな表現だと述べた。分類器に対する eval は簡単だが、コーディングエージェントに対する eval は非常に難しく、ハーネスに依存しないスキルに対する eval は信じられないほど難しい。eval が努力の単体テストであるかのような考えへの反論であり、ユーザー呼び出しスキルだけを使うことで困難を完全に回避できる場合もあるという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skill-evals-hard-understatement-2026-07-04, x-eval-difficulty-classifier-agent-skill-2026-07-04, x-eval-not-unit-test-of-effort-2026-07-04, x-user-invoked-skills-effect-review-2026-07-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#159 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2073140298671091947

### 2026-07-05: AGENTS.md は必須のプリミティブだが、ほぼ全員が誤用している
- 要約: AGENTS.md は必須のプリミティブだが、ほぼ全員が誤用していると述べた（Ryan Dahl の「AGENTS.md/CLAUDE.md は概ねアンチパターン」という投稿を引用）。90%の人は AGENTS.md を削除すれば出力が改善し、重要なファイルへのポインタの索引として使い、それでも無意味なもの（no-op）は積極的に刈り込むべきだという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-md-essential-primitive-misused-2026-07-05, x-delete-agents-md-pointer-index-prune-2026-07-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#162 の一部として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2073458834505347154

### 2026-07-05: 「コードを読むべきか」は7段階のスケールだ
- 要約: 「コードを読むべきか」という議論は馬鹿げており、本当の決定は二択ではなくスケールだと述べた（編集済み投稿のため X 画面の表示時刻で記録）。すべての差分のすべての行を読む（1）から、コードもシステムも無視してすべてモデルに任せる（7）までの7段階で、自分はたいてい4（PR を無視するが抜き打ちチェック）と5（コードベースの定期的な抜き打ちチェック）のあたりにいて、リスクの高いプロジェクトではスケールを上げるが1まで行くことはめったにないという（自分宛て返信）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-code-review-reading-scale-2026-07-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2073711736838918436

### 2026-07-06: /wayfinder の PRD は二次情報源から一次情報源へ
- 要約: 複数日の /wayfinder セッションに基づく PRD を提示した。全主張が決定セッションへリンクバックされ、二次情報源→一次情報源の形になっている（PRD の Issue へのカード付き）。/wayfinder の考え方として、1セッションで初期マップを作り、可能な限り多くのチケットを並行処理し、チケットがチケットを生み、未決事項がすべて解けたら PRD 化するという流れも説明した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wayfinder-prd-secondary-to-primary-2026-07-06, x-wayfinder-map-parallel-tickets-prd-2026-07-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#152 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2073811512938868814

### 2026-07-06: 実装とレビューは別セッションで行う
- 要約: 実装と自動レビューを別セッションで行うと実装だけよりはるかに良く、実装＋自動レビュー＋人間レビューは自分一人より良いと述べた。信頼は二値ではなくダイヤルだという言い方もした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-separate-implementation-review-sessions-2026-07-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2073828629566431625

### 2026-07-06: Fable の事実性ハルシネーションと「LLM を決して信頼するな」
- 要約: Fable を10分使って既に事実性ハルシネーションが2件あったとし、「LLM を決して信頼するな」と述べた。Fable の誤りは X API の OAuth 要件の誤解と、X API が安くなったことを知らなかったことであり、本質的に Opus／Sonnet と同じ間違いだという。「スキル不足」と言う人が多いが、Fable が全ハルシネーションを直すと思うのは誤りで、劣位モデルと同じ失敗モードを持ち、自分のスキルが関わるか否かに関わらず出典のない LLM の主張はすべて強い懐疑で受け止めるべきだとした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-fable-factual-hallucinations-never-trust-llm-2026-07-06, x-fable-same-failure-modes-2026-07-06, x-skepticism-unsourced-llm-claims-2026-07-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2073829316555657241

### 2026-07-06: 開発サーバーの出力を tee して AGENTS.md にポインタを置く
- 要約: エージェントのデバッグを良くする簡単な方法として、開発サーバーの出力をローカルファイルへ tee し、AGENTS.md にそのファイルへのポインタを置く方法を紹介した。エージェントがプロセスを所有せずに出力を見られる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tee-dev-server-output-agents-md-pointer-2026-07-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2074060484047712521

### 2026-07-07: Skills v1.1 の予告と /grill-me の帰属の扱い
- 要約: Skills v1.1 を予告した（/wayfinder 公開、/to-spec と /to-tickets、/writing-great-skills の改善、/research スキル、Fowler 化した /code-review、/triage）。/grill-me の帰属については、バズる前に自分のスキルリポジトリに置いていたが帰属メタデータを知らず使うことも勧めていなかった経緯を説明した。/grill-me は skills.sh の通算ランキングで5位だという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-v11-preview-2026-07-07, x-grill-me-attribution-handling-2026-07-07, x-grill-me-skills-sh-ranking-5th-2026-07-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#142 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2074149038266449959

### 2026-07-07: /writing-great-skills はスキル作成以外にも使っている
- 要約: /writing-great-skills を、スキル作成以外（AGENTS.md、エージェント向けドキュメント、仕様とチケット、AFK ワークフローのプロンプト）にも使っていると述べた。この一般化は7月23日の改名検討、7月29日の /writing-for-agents への改名確定へつながる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-writing-great-skills-beyond-skills-2026-07-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#131 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2074218527884464523

### 2026-07-07: Claude Code のシステムプロンプトの無駄を殺す
- 要約: Claude Code の周りにプロキシを置いて Anthropic へ送られる生のリクエストを読む探求を進め、自分の settings.json で無駄を除くとセッション開始がきれいな約13Kトークンまで減ることを示した（約25Kからの削減）。プロキシで送信内容を見ることが出発点だという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-claude-code-proxy-tool-question-2026-07-07, x-claude-code-proxy-bloat-quest-2026-07-07, x-kill-claude-code-system-prompt-bloat-2026-07-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2074446031618453910

### 2026-07-08: mattpocock/skills v1.1 を公開した
- 要約: mattpocock/skills v1.1 を公開した（動画15:11付き）。/wayfinder はこれまでより野心的な仕事の計画を助け、/to-spec と /to-tickets が /to-prd と /to-issues に取って代わった。直前には /to-issues へ expand-migrate-contract（巨大なリファクタを小さな塊に割る古典的手法）を追加していた。新しい AI コーディングのクラッシュコースの開講も告知した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-mattpocock-skills-v11-release-2026-07-08, x-ai-coding-crash-course-announcement-2026-07-08, x-to-issues-expand-migrate-contract-2026-07-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#142 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2074860312423997800

### 2026-07-08: dependency-cruiser と深いモジュール
- 要約: dependency-cruiser は TypeScript で深いモジュールを作る2番目に良い方法に見えると述べ、一番良いのは Effect だという趣旨の返信もした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-dependency-cruiser-deep-modules-2026-07-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2074582321403949457

### 2026-07-09: 認知負荷とコンテキスト負荷の対比
- 要約: 認知負荷とコンテキスト負荷を対比した。認知負荷は上達で軽くなるが、コンテキスト負荷は永遠にトークンを食う。この対比は7月11日の「モデル起動スキル＝コンテキスト負荷、ユーザー起動スキル＝認知負荷」の整理へつながる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cognitive-load-vs-context-load-2026-07-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2074878991631106150

### 2026-07-09: 「コードは安い」という言い回しへの嫌悪
- 要約: 「コードは安い」という言い回しが大嫌いだと述べた（編集済み投稿のため X 画面の表示時刻で記録）。生産コストが下がったことは伝えるが、使い捨てで価値が低いという含みは誤りであり、コードはエージェントが動作する環境だという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-code-is-cheap-phrase-critique-2026-07-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#156 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2075106497176981692

### 2026-07-09: 4用語を再説明した（エージェント＝環境の中でハーネスされたモデル）
- 要約: AI の最も分かりにくい4用語（Model／Harness／Agent／Environment）を同心円図つきで再説明し、「エージェントとは、環境の中でハーネスされたモデルに過ぎない」と述べた。5月2日の定義（#134）の再表明である。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agent-harness-environment-definition-2026-07-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#134 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2075149990658191668

### 2026-07-09: スキルリポジトリ160Kスターと全フローのチュートリアル動画
- 要約: スキルリポジトリは160Kスター、750万ダウンロードに達したがチュートリアルが無いため作ったと述べた。フローは /wayfinder（マップ完成まで）→ /to-spec → /to-tickets → /implement（各サブイシュー）→ /code-review。同日には /teach の朝の習慣（紅茶とレッスン、息子が起きる前）と、/teach が Claude Cowork でも無修正で動いたことも報告した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-tutorial-video-full-flow-2026-07-09, x-full-flow-wayfinder-to-code-review-2026-07-09, x-teach-morning-tea-metaphors-2026-07-09, x-teach-works-in-claude-cowork-2026-07-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#148 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2075218406266036236

### 2026-07-10: 個人 wiki の平日ポッドキャストが稼働した
- 要約: 個人 wiki の近況は非常に好調で、平日毎日、wiki に入る新規分（X、Discord、Slack、Gmail、GitHub Issue 等）について15分のポッドキャストがあり、独自の CLI を含む仕組みが動いていると述べた。自分のデータを所有することの価値を強調した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-personal-wiki-podcast-cli-update-2026-07-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#144 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2075315723631497705

### 2026-07-10: 独自のインストール CLI と深いモジュール設定スキル
- 要約: 独自のスキル用インストール CLI を出す必要があると述べた（エージェント別にカスタマイズしたスキルの出荷、依存関係の追跡のため。`npx @ai-hero/skills init` の形）。あらゆる TypeScript コードベースで深いモジュールを設定する1回実行スキル（setup-ts-deep-modules）も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-custom-skills-install-cli-proposal-2026-07-10, x-deep-modules-setup-skill-2026-07-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2075495703028142364

### 2026-07-11: /wayfinder の明確化（仕様前に呼ぶ唯一のスキル）
- 要約: /wayfinder は仕様前に呼ぶ唯一のスキルであるべきで、frontier の各チケットへエージェントを同時に出す /spawn スキルも調理中だと述べた。大きな仕事のフローは /wayfinder → /to-spec → /to-tickets → /implement で、マップの各チケットは決定事項であって実装チケットではなく、マップが完成したら仕様化する。複数の /wayfinder を並行に走らせることもできるという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wayfinder-only-pre-spec-skill-spawn-coming-2026-07-11, x-wayfinder-flow-to-spec-tickets-implement-2026-07-11, x-wayfinder-map-decision-tickets-become-spec-2026-07-11, x-wayfinder-first-parallel-runs-2026-07-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#152 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2075694491244036200

### 2026-07-11: モデル起動＝コンテキスト負荷、ユーザー起動＝認知負荷
- 要約: モデル起動スキル（コンテキスト負荷）とユーザー起動スキル（認知負荷）を対比する傾向があると述べた。認知負荷を軽減するものはすべて勝利だという。同日には no-op のテスト方法（何かする、no-op 候補を取り除く、巻き戻す、同じことをもう一度）や、長いスキルはトークンを食いレビューも難しいため重複と no-op の掃引を検討すべきだという返信もした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-model-invoked-context-load-vs-user-invoked-cognitive-load-2026-07-11, x-how-to-test-for-noop-2026-07-11, x-long-skills-token-cost-sweep-duplicates-noops-2026-07-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2075899657503281300

### 2026-07-12: 理解負債を防ぐポッドキャスト・ダイジェストのワークフロー
- 要約: 動きの速いリポジトリでの理解負債（comprehension debt）を防ぐワークフロー案を示した。変更の diff を取り、LLM に「何が」より「なぜ」に焦点を当てたポッドキャスト原稿を出力させ、TTS に通して私的なフィードで聞く。ポッドキャストはエージェントのダイジェストを受け取る素晴らしい方法で、Gemini TTS が最適だという。あわせて、仕様はコードに表現されたらすぐに削除せよとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-podcast-digest-workflow-why-over-what-2026-07-12, x-podcast-best-for-agent-digests-gemini-tts-2026-07-12, x-podcast-digest-extracurricular-caveat-2026-07-12, x-delete-spec-once-in-code-2026-07-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#155 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2076257280501129336

### 2026-07-12: wayfinder の CLI 構想
- 要約: `npx @ai-hero/wayfinder github|gitlab|local <番号>` の形でマップを扱う wayfinder の CLI を出すべきだという構想を示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wayfinder-cli-proposal-2026-07-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2076297916336013516

### 2026-07-13: ドキュメントを削除せよ（例外は ADR と用語集、ナビゲーションポインタ）
- 要約: コードを説明するために作ったドキュメントを削除し、更新に使うトークンを節約してコードを自己説明的にすることに使えと3段階で述べた。唯一の例外はコード自体が説明できないもの、すなわち ADR と用語集であり、もう一つの例外はナビゲーションポインタ（AI がコードベースを移動するための「道路」を形作るリンクの細い鎖）だという。コードベースに頼り、必要な薄い層の追加ドキュメントだけを用いるという立場も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-delete-explanatory-docs-self-documenting-code-2026-07-13, x-docs-exception-adr-glossary-2026-07-13, x-navigation-pointers-as-roads-exception-2026-07-13, x-rely-on-codebase-thin-docs-layer-2026-07-13, x-progressive-disclosure-navigation-docs-2026-07-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#154 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2076596585069174925

### 2026-07-13: /grill-me の一般化と、grilling→/handoff→/teach の学習ループ
- 要約: /grill-me をエンジニアリング以外でも本当に使えるよう言い換えた（設計ツリー→決定ツリー、コードベース→環境など）。grilling 中に分からないことがあれば /handoff でティーチングエージェントへ渡し /teach で学ぶというループも示し、/grill-me を技術面接で使う人がいることも紹介した。ユーザーをインデックスにすればトークンを節約でき出力も予測可能になるという「ユーザー＝インデックス」論も同日のもの。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-me-reworded-beyond-engineering-2026-07-13, x-grill-unknown-handoff-teach-workflow-2026-07-13, x-grill-me-technical-interview-use-2026-07-13, x-user-as-index-saves-tokens-2026-07-13, x-power-users-trade-cognitive-load-for-savings-2026-07-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#148 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2076611482033193226

### 2026-07-14: /wayfinder へのドメインモデリング先行の検討
- 要約: /wayfinder は /grill-with-docs ほど「共有言語」の作業をしないという報告を受け、マップを作る前に明示的な /domain-modeling の段階を置く変更を検討していると述べた。言語を形作るのは労力がかかり、他の決定チケットをブロックするドメインモデリングチケットが必要かもしれないという。決定チケットは実装チケットではないという線引きも再述した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wayfinder-domain-modeling-first-step-proposal-2026-07-14, x-domain-language-formation-is-hard-2026-07-14, x-decision-tickets-not-implementation-tickets-2026-07-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#152 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2076996976525054246

### 2026-07-14: Claude プラグインを提出した
- 要約: 自分のスキル用の Claude プラグインをようやく提出したと述べ、提出プロセスにどれくらいかかるか尋ねた。承認は7月21日、公開は7月28日。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-submitted-claude-plugin-for-skills-2026-07-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#153 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2076949051610640813

### 2026-07-14: 良いコードベースとは変更しやすいコードベースだ
- 要約: 良いコードベースとは「慣習的」でも「ベストプラクティス」に仕えるものでもなく、変更しやすいコードベースだと述べた。同日には、dumb zone に深く入る実験で複雑なビルドの誤りを直すのに90分のデバッグを要したという報告もした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-good-codebase-easy-to-change-2026-07-14, x-dumb-zone-experiment-90-min-debugging-2026-07-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#108 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2076953871063138393

### 2026-07-15: effort dial の長文と「モデル＋effort」を一緒に言う懇願
- 要約: effort dial についての長文を投稿し、使用モデルを伝えるときは effort も一緒に言うよう懇願した。タスクの難しさを人々は大きく過大評価しているという指摘も同日のもの。同日の投票（最終結果）では、好きなスキルは /grill-with-docs 32.9%、/wayfinder 25.9%、/grill-me 23%だった（3,212票）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-effort-dial-long-post-2026-07-15, x-state-effort-alongside-model-2026-07-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2077329609381581156

### 2026-07-15: /grill-me のバッチ化実験、/to-questionnaire の提案、ADR の3指針
- 要約: /grill-me を改造して全質問を一度に聞く方式について述べたほか、/to-questionnaire の案と、ADR の3指針についても投稿した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-me-batch-all-questions-at-once-2026-07-15, x-to-questionnaire-skill-proposal-2026-07-15, x-adr-three-guidelines-2026-07-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#157 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2077385093027340382

### 2026-07-16: コードはエージェントの環境だ
- 要約: コードはエージェントが走る環境であり、無視すれば世界は崩れると述べた。5月の戦術的／戦略的プログラミング論への混同には反論し、戦略的プログラミングはコードベースの長期的視点とエージェントの体験の改善だと定義し直した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-code-is-agent-environment-2026-07-16, x-tactical-strategic-conflation-rebuttal-2026-07-16, x-strategic-programming-definition-2026-07-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#156 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2077459653282193756

### 2026-07-16: /batch-grill-me の改善（13問・13ラウンドから3ラウンドへ）
- 要約: /batch-grill-me の改善を報告した。13問を13ラウンドで聞くのではなく、frontier の質問のみを13問・3ラウンドで聞く形にし、調査はバックグラウンドエージェントに回して grilling を止めない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-batch-grill-me-frontier-13-to-3-rounds-2026-07-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#157 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2077715572788224003

### 2026-07-17: 自分のスキルはユーザーに超能力を与える
- 要約: 自分のスキルと superpowers を対比し、superpowers はエージェントに超能力を与えるが、自分のスキルはユーザー自身に超能力を与えるものだと述べた。コントロールを好みエージェントの文脈負荷を下げられるので自分のスキルを好むという。同日、新しいフロー（/grill-with-docs で掘り下げ、想定より大きければ /wayfinder でマップ化）を気に入っているとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-vs-superpowers-user-superpowers-2026-07-17, x-prefers-own-skills-control-context-load-2026-07-17, x-new-flow-grill-with-docs-then-wayfinder-2026-07-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2077789613691699629

### 2026-07-17: grill 系のラウンド形式への変更を告知した（v1.2 で出荷）
- 要約: /grill-me と /grill-with-docs を、1問ずつではなくラウンド形式で質問する形へ変更すると告知した。速く、トークン消費も少なく、依存関係は明確に保たれる。v1.2 で出荷予定。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-round-format-v12-announcement-2026-07-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#157 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2078077849785815465

### 2026-07-20: 1M コンテキストはギミック、最初の150Kに留まれ
- 要約: 1M コンテキストウィンドウは素敵なギミックに過ぎず、最初の150Kトークンだけに留めた方が良いかもしれないと述べた（動画付き）。大きなコードベースに大きな文脈窓が必要というのは誤った二分法であり、dumb zone で働く方が高くつくため先に compact すべきだという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-one-million-context-gimmick-150k-2026-07-20, x-large-context-false-dichotomy-2026-07-20, x-compact-before-dumb-zone-cost-2026-07-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#108 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2079150593524772864

### 2026-07-20: コースのリクエストロガーと、Claude のハーネスの取り込み
- 要約: 近日公開のコースで最も誇りに思うのは、Anthropic／OpenAI へ送られる生のリクエストを読むリクエストロガーを使うことだと述べた。仕組みが明確になりトークンへの警戒心が養われる。Claude Code をプロキシして内容を見える化し、気に入った部分を Pi に取り込むという話も同日のもの。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-request-logger-course-highlight-2026-07-20, x-inspect-claude-harness-adopt-into-pi-2026-07-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2079193858190041399

### 2026-07-21: Claude Code プラグインが承認された
- 要約: Claude Code プラグインが承認され、次のバージョンリリースまでのカウントダウンだと述べた。まもなく自分のスキルを適切に管理された形でインストールできるようになる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-claude-code-plugin-approved-managed-skill-install-2026-07-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#153 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2079318617041035618

### 2026-07-21: グリーンフィールドのコードベースは存在しない
- 要約: 「グリーンフィールド」のコードベースはもう存在しないと述べた。すべての現場はブラウンであり、既定の姿勢はレガシーコードベースとして扱うことで、新規プロジェクトでも1週間もすれば同じだという。同日には新コースの /grill-me レッスンを撮影し、46の質問を投げかけられたことも報告した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-greenfield-codebases-do-not-exist-all-brownfield-2026-07-21, x-filmed-grill-me-lesson-46-questions-2026-07-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2079506509411635549

### 2026-07-22: 仕事の一区切りの決定木
- 要約: 仕事の一区切りでどう続けるか迷ったときの決定木を投稿した（続行、/clear、/handoff、サブエージェント、区切りでの /compact。画像付き）。翌23日には、決定木を描き出した後、普段よりずっと手動で compact するようになったとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-decision-tree-when-stuck-at-end-of-work-chunk-2026-07-22, x-drawing-decision-tree-led-to-more-manual-compacting-2026-07-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#161 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2079879414297330146

### 2026-07-22: spec は目的地、tickets は旅
- 要約: 大きな仕事の計画は2つの文書に分けることを推奨した。spec は目的地、tickets はそこへの旅のステップであり、目的地を変える必要に気づいたら未完了のチケットは削除して素早く方向転換できる。Wayfinder の使い方にはプランナー型（マップを終えてから spec を作る）と実装者型があり、自分はプランナー型だという。/handoff は新しいハーネスやディレクトリへ切り替える場合かフェーズの途中に限る限定的なもので、ターミナルでは /clear は新しいセッションと同じだとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-split-plan-into-spec-and-tickets-2026-07-22, x-multi-phase-plan-spec-destination-tickets-journey-2026-07-22, x-wayfinder-used-as-planner-or-as-implementer-2026-07-22, x-handoff-narrow-use-new-harness-directory-mid-phase-2026-07-22, x-clear-equals-new-session-no-state-in-terminal-2026-07-22, x-pausing-at-natural-break-is-the-phase-boundary-2026-07-22, x-prefers-compact-unless-handoff-portability-needed-2026-07-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#161 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2079926515257520400

### 2026-07-23: スマートゾーンは約150K、compact はフェーズの境界で
- 要約: スマートゾーンは約150Kトークンだと述べた。早期に compact することもでき、おそらくしばしばすべきだが、フェーズの境界に達したときに限る。メモリシステムは嫌いで、ハーネスはステートレスの方が好きだとも述べた。spec と tickets はローカルの markdown ではなく Issue に入れるべきだという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-smart-zone-150k-compact-only-at-phase-boundaries-2026-07-23, x-dislikes-memory-systems-prefers-stateless-harness-2026-07-23, x-spec-tickets-belong-in-issues-not-local-markdown-2026-07-23, x-to-spec-to-tickets-fit-afk-agents-2026-07-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#108 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2080191683279360079

### 2026-07-23: /writing-great-skills の一般化と改名の検討
- 要約: /writing-great-skills をエージェント向けのあらゆる文章作成（Docs、AGENTS.md、Skills）に使えるよう変更することを考えており、名前の案として /writing-for-agents を挙げた。Wayfinder を基にした Pi 搭載ハーネスの公開もリストにあるという。同日には、同じターミナルで複数のエージェントを管理する CLI（herdr 等）についても尋ねた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-considering-writing-great-skills-becomes-writing-for-agents-2026-07-23, x-pi-harness-based-on-wayfinder-on-release-list-2026-07-23, x-seeking-cli-for-managing-multiple-agents-in-terminal-2026-07-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#131 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2080279667479585173

### 2026-07-24: ハーネスで直せる問題でモデルを責めるな
- 要約: SQLite に列挙型が無い件のスレッドで、steering doc に書き込める簡単なルールができれば二度と起きないのだから、直しがハーネス／環境側にあるときにモデルを責めるなという趣旨を述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-do-not-blame-model-when-harness-fix-is-easy-2026-07-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2080576449933644071

### 2026-07-25: /goal への希望（タスク間に /compact させる）
- 要約: /goal の希望する改良版として、(1) たくさんのタスクを渡せる、(2) タスク間でエージェントに /compact させる、(3) 各タスクが完了するまで進ませる、という形を挙げた。タスク途中の compact は試したことがあるが残酷だという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-goal-wishlist-many-tasks-compact-between-completion-2026-07-25, x-mid-task-compact-is-brutal-tried-it-2026-07-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#160 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2080675075397685300

### 2026-07-25: Opus 5 への所感と、汎用レビュースキルの困難
- 要約: Opus 5 についてはいつものように特に意見はなく、ハーネス／環境をうまく設計していれば失敗率が少し低いだけだと述べた。汎用的な「review」スキルを書くのは本当に難しく、自分の /code-review は少しの汎用ヒューリスティクス（主に Fowler 流）を除き、自前の基準と仕様適合への照合に委ねているという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-opus-5-no-special-opinion-well-designed-harness-2026-07-25, x-generic-review-skill-hard-needs-curated-standards-2026-07-25, x-own-code-review-delegates-to-standards-and-spec-2026-07-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2080748648120439249

### 2026-07-26: 器は空のときに最も有用だ（コンテキストウィンドウも同じ）
- 要約: 老子の「器は空のときに最も有用だ」を引き、コンテキストウィンドウも同じだと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-vessel-useful-when-empty-context-window-same-2026-07-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2081105631591698694

### 2026-07-27: 作る前にグリルを受けよ
- 要約: 「作る前にグリル（質問責め）を受けよ」と述べた。新しい機能で /prototype を勢いでやってみたらひどいものだったという失敗（先に /grill-with-docs をやるべきだった）と、何かを作った後でしか整合を取らないと変更にはるかに費用がかかるという教訓を添えた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-get-grilled-before-you-build-2026-07-27, x-prototype-without-grilling-first-was-terrible-lesson-2026-07-27, x-aligning-after-building-costs-far-more-waiter-metaphor-2026-07-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2081473558698492060

### 2026-07-27: スキルは軽く保て（モデルが変わっても生き残るために）
- 要約: スキルは軽く保つべきだと述べた。ドキュメントはモデルのためにあり、仕様は目的地を定め、チケットは仕事をスマートゾーンの大きさに割り、Wayfinder はモデルの制約を中心に設計されている。プランモードの問題は計画と資産の作成へ急ぐことだという批判も同日のもの。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-keep-skills-light-small-skills-survive-model-change-2026-07-27, x-plan-mode-rushes-to-plans-and-assets-2026-07-27, x-code-is-agent-environment-garbage-in-garbage-out-2026-07-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#126、#156 の更新・新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2081655893427450117

### 2026-07-28: Claude Code プラグインを公開した
- 要約: 自分のスキルがついに Claude Code プラグインとして利用可能になった（`claude plugins install mattpocock-skills`）。手動での更新同期はもう不要で、別名で衝突を避けられる。当初は人がいじれない管理されたインストールに反対だったが、世間の要望に屈し、スキルを変更せずに設定する方法も見つけたという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-now-claude-code-plugin-no-manual-sync-2026-07-28, x-initially-opposed-managed-install-gave-in-to-demand-2026-07-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#153 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082028549125624164

### 2026-07-28: テレプロンプター撮影とパーソナルソフトウェア
- 要約: テレプロンプターでのコース撮影を始めた。カスタムのビデオエディタがテレプロンプターの状態と同期しており、パーソナルソフトウェアがまた報われているという。コースには「AGENTS.md ファイルを剪定する」セクションも追加し、コース全体で最も長く最も深い動画になった。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-teleprompter-first-day-filming-less-tiring-better-quality-2026-07-28, x-custom-editor-teleprompter-sync-personal-software-2026-07-28, x-agents-md-pruning-section-longest-deepest-course-video-2026-07-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#162 の一部として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2081766847477666147

### 2026-07-28: llm-wiki の位置づけと、最終状態を早く見せるな
- 要約: llm-wiki は個人的には非常に役立っているがコードではまだだと述べた。Daniel Miessler とのスレッドでは、エージェントに最終状態をあまりに早く見せると急がせることになり、それが plan mode の問題の主因だとし、自分のスキルは既に可能な限り小さく、皆が plan→build→review のプリミティブに行き着いていると述べた。ADR は良いが計画は枯れ木だという言い方も同日のもの。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-llm-wiki-useful-personally-not-yet-for-code-questions-2026-07-28, x-showing-final-state-early-rushes-agent-plan-mode-flaw-2026-07-28, x-skills-already-minimal-primitives-converge-plan-build-review-2026-07-28, x-skills-enable-people-not-agent-owning-process-2026-07-28, x-adrs-good-plans-are-dead-wood-2026-07-28, x-plan-mode-does-not-plan-enough-grill-me-helps-2026-07-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#126 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082022401647210952

### 2026-07-29: /writing-for-agents への改名を確定した
- 要約: /writing-great-skills の後継について、それを /writing-for-agents に改名して、まさにそのユースケース（エージェント向けの文章作成全般）のために認めると述べた（7月29日の追加項目として回収された返信）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-renamed-to-writing-for-agents-confirmed-2026-07-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#131 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082369395616075927

### 2026-07-29: テストシームは計画のパイプライン全体に組み込まれている
- 要約: テストの継ぎ目（シーム）についての合意は /to-spec の一部であり、/tdd はあらかじめ合意したシームでのみ働き、/code-review は合意済みシームだけが使われたかを検査し、/improve-codebase-architecture がシームを改善すると述べた。ライブラリ全体のコンテキスト負荷は約600トークンで、ほとんどのスキルは disable-model-invocation だという。同日には /wayfinder マップで /to-spec をやって生み出された圧倒的な仕様書の紹介や、/grilling の質問バッチを読みやすくする絵文字追加の検討もあった。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-test-seams-agreed-in-to-spec-checked-in-review-2026-07-29, x-skills-mostly-disable-model-invocation-600-token-load-2026-07-29, x-another-overwhelming-spec-from-wayfinder-to-spec-2026-07-29, x-considering-emoji-in-grilling-for-batch-questions-2026-07-29, x-ask-matt-needs-improvement-map-issues-use-wayfinder-2026-07-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#140、#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082470683712360592

### 2026-07-30: /wayfinder を告知した（目的地→フロンティア→進みながらルート）
- 要約: /wayfinder を告知した（動画15:09付き）。目的地を与えると、今決められることの frontier を見極め、進むにつれて先のルートを明らかにしていく。マップは選んだ Issue トラッカーに置き、`npx skills add mattpocock/skills` で導入できる。無料の7レッスンコースの自己返信も添えた。手順は /to-spec で仕様書に変え、/to-tickets で実装計画に変え、チケット間に clear／compact を挟むという形で、/grill-with-docs はシングルセッション用、/wayfinder はマルチセッション用という区別も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wayfinder-most-ambitious-projects-frontier-planning-2026-07-30, x-workflow-to-spec-to-tickets-implement-clear-between-2026-07-30, x-grill-with-docs-single-session-wayfinder-multi-session-2026-07-30, x-wayfinder-decisions-then-to-spec-then-afk-handoff-2026-07-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#152 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082774006189449355

### 2026-07-30: 仕様書は完了したら全部削除する（それは SDD ではない）
- 要約: 仕様書は完了したら全部削除すると述べた。「それは SDD（spec-driven development）じゃない」という線引きも明言した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-delete-spec-when-done-that-is-not-sdd-2026-07-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#155 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082527279511450028

### 2026-07-30: 入力チャンネルの wiki 同期と、エージェントのカレンダー管理へ
- 要約: 自分の「入力」仕事チャンネルがすべてプライベート wiki に同期されるようになったと述べ、次のステップはエージェントにカレンダーを管理させ、毎朝のスタンドアップで週全体を見渡すことだとした。ウォーターフォールは「間違った忠実度での計画」、アジャイルは「正しい忠実度での計画」だという言い方も添えた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-inputs-synced-to-private-wiki-agent-to-manage-calendar-2026-07-30, x-waterfall-wrong-fidelity-agile-right-fidelity-wayfinder-2026-07-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#144 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082545875922882718

### 2026-07-30: ライブラリに必要なのは「使ってはいけない方法」のスキルだ
- 要約: ほとんどのライブラリとフレームワークに必要なのは使い方のスキルではなく、使ってはいけない方法（footgun）のスキルだと述べた。フレームワークは深刻さの順に footgun の一覧を同梱すべきで、自分は現在それを CODING_STANDARDS.md に手書きしているという。スキルリポジトリ向けの新しいドキュメントサイトの制作も同日の報告。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-libraries-need-footgun-skills-not-usage-skills-2026-07-30, x-building-new-docs-site-for-skills-repo-2026-07-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082817962965180761

### 2026-07-31: 否定的指示を肯定的指示へ変えるコードレビュー
- 要約: LLM は否定的な指示に従うのが下手で、だからコードレビューが機能する。否定的な指示をすべて肯定的なものに変えるからだと述べた。レビュー時にやるのは「するな」ではなく「見つけて除去せよ」という肯定的指示であり、/implement は /code-review を呼び出すという整理も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-llms-bad-at-negative-instructions-code-review-works-2026-07-31, x-review-with-positive-instructions-not-negative-2026-07-31
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#158 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2082886149333258415

### 2026-07-31: Opus 5 の専門用語と共有言語、/wayfinder 動画の最速10万回
- 要約: Opus 5 は 4.8 よりかなり専門用語っぽく感じられ、共有言語を作ること（/grill-with-docs）がその治療法だと述べた。共有された合意済みの言語は冗長さを減らしアラインメントを高めるという。/wayfinder の動画は自分の動画で最速の10万回再生到達だったことも報告した（wayfinder マップ自体を他のマップのチケットとして使うチーム利用の話も同日）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-opus-5-jargon-shared-language-grill-with-docs-2026-07-31, x-shared-agreed-language-reduces-redundancy-alignment-2026-07-31, x-wayfinder-video-fastest-to-100k-views-2026-07-31, x-wayfinder-team-shared-tracker-nested-maps-2026-07-31
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-06〜07。X 遡行 2026 年 7 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ16）で追加した項目。参照先: https://x.com/mattpocockuk/status/2083111661225820497

### 2026-08-01: 仕様は grilling の決定の投影であり、作ったら削除する（SDD ではない）
- 要約: 自分のスキルは仕様駆動開発（SDD）と混同されがちだが、スキルが生み出す仕様はすぐに削除されるためのもので、仕様は grilling での決定の投影に過ぎないと線引きした（「Grill-driven-development」という独自の用語を提案）。仕様はコードのキャッシュ表現であり、新しいコミットが来れば陳腐化してエージェントがそれを真実として読むため、仕様はアーカイブすべきだとも述べた。/grill-with-docs は /domain-modeling と /grilling を実行するものだという定義も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-specs-deleted-not-sdd-grill-driven-development-2026-08-01, x-specs-are-cached-representation-archive-them-2026-08-01, x-grill-with-docs-runs-domain-modeling-and-grilling-2026-08-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#155 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2083563195671667176

### 2026-08-02: 仕様のアーカイブ運用（issue を閉じたら自動アーカイブ）
- 要約: 仕様のアーカイブ手順を具体化した。(1) コードを PR に入れる、(2) PR に「closes issue X」と印を付ける、(3) PR がマージされたら仕様は自動アーカイブされる。「削除」と言わず「アーカイブ」と言うのは、閉じた GitHub issue がちょうど良い置き場だからだという。レビューするのは仕様を実装した文字通りのコミットであり、仕様はリポジトリの中ではなく GitHub issue の中にある。アーカイブ自体はよいが、エージェントが grep で簡単に見つけられる場所（リポジトリ自体）に置くべきではないとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-spec-archive-procedure-closes-issue-auto-archive-2026-08-02, x-archive-not-delete-closed-issue-is-right-place-2026-08-02, x-review-the-commit-that-implemented-the-spec-2026-08-02, x-specs-live-in-github-issues-correction-2026-08-02, x-archives-ok-but-not-where-grep-finds-2026-08-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2083603074594033907

### 2026-08-02: 「言語こそがプロダクト」——ドメイン言語の徹底
- 要約: 「言語こそがプロダクトだ」と述べ、言語が分かればプロダクトはほぼ勝手に組み上がるという意味だと説明した。ADR と CONTEXT は仕様ではなく文書であり、コードが記述できないものを記述するから例外だとも再述し、ADR は使っているが仕様より陳腐化しにくく、陳腐化したものは削除するとした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-the-language-is-the-product-2026-08-02, x-know-the-language-product-builds-itself-2026-08-02, x-adr-context-are-documents-not-specs-exception-2026-08-02, x-adrs-used-delete-when-stale-2026-08-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2083650890246865128

### 2026-08-02: ミューテーションテストへの関心と、/code-review は仕様に対してレビューする
- 要約: ミューテーションテストにエージェント／ツールを使っている人はいるかと問い、自動レビューで、テストが実際にカバーしているコードの分岐を洗い出すのに非常に効きそうだと述べた。/code-review は仕様に対してレビューするものだとも答えた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-mutation-testing-with-agents-question-2026-08-02, x-code-review-reviews-against-the-spec-2026-08-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2083807120886038716

### 2026-08-03: スキルリポジトリ20万スターと、/grilling と /wayfinder の使い分け
- 要約: mattpocock/skills が20万スターに達したことへの感謝を投稿した（skills.sh の総インストール数は1,300万に達したとも返信した）。計画が1セッションで済むタスクには /grilling を、もっとかかりそうな場合には /wayfinder を使うという使い分けも示した。「Crush Course」はほぼ完成し、2〜3週間で公開されるという見通しも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-repo-200k-stars-2026-08-03, x-grilling-for-one-session-wayfinder-for-longer-2026-08-03, x-skills-sh-13m-total-installs-2026-08-03, x-crush-course-nearly-done-launch-in-weeks-2026-08-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2084192339937948048

### 2026-08-04: 初の AI コーディング「コース」を告知
- 要約: 初めての AI コーディング「コース」の仕上げ中だと告知した。コホートではなく年365日利用可能で、対象は AI への転換を必要とする経験豊富な開発者と基礎から学びたい新規開発者（および非開発者）。約200ドル（＋PPP）で今月中に公開する。コホート参加者は専用割引が受けられ、コースはコホートの1〜2日目と同じ内容を完全に撮り直して深めたもので、コホートはクラッシュコースを入門として必須とするため、始めるならクラッシュコースが場所だとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-first-ai-coding-course-announcement-2026-08-04, x-cohort-discount-course-is-cohort-days-rerecorded-2026-08-04, x-cohort-requires-crash-course-as-onramp-2026-08-04, x-course-concepts-section-curriculum-2026-08-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#164 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2084614149321998532

### 2026-08-05: ASD-STE100 を CLAUDE.md に入れる実験と、/wait-what の由来
- 要約: グローバル CLAUDE.md への珍しい追加を実験中だと投稿した。常に ASD-STE100 簡易技術英語で話すことと、CONTEXT.md を常に読みそのユビキタス言語を使うことが内容で、「Opus 5 を征服するぞ。なお、これは現在の CLAUDE.md の唯一の内容だ」と添えた（編集済み投稿、X 画面の表示時刻で記録）。同日のうちに、自分の CLAUDE.md 投稿を引用して「うまくいかなかった。受動的な指示は出力のトーンをあまり変えない。だから v1.2 で新スキル /wait-what を出す」と述べ、エージェントが何を言っているのか全く分からないときのためのスキルだと説明した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-asd-ste100-claude-md-experiment-2026-08-05, x-opus-5-conquest-only-thing-in-claude-md-2026-08-05, x-asd-ste100-didnt-work-wait-what-rationale-2026-08-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#165 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2084753070437609606

### 2026-08-05: エージェントにエージェントを生ませる着想
- 要約: エージェントに他のエージェントを生み出させるために何を使っているかと問い、サブエージェントではなく、tmux/herdr のペインや claude エージェントをさらに開く方法だと補足した。アイデアは、マップを作って、チケットに取り組むのに必要なエージェントをすべて生み出させることだとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-spawn-more-agents-tmux-herdr-idea-2026-08-05, x-spawn-agents-from-wayfinder-map-idea-2026-08-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2084935574943576532

### 2026-08-06: /wait-what の使い道、標準の /grilling、チケット別の AFK 実行
- 要約: /wait-what の過小評価した使い道はコードの説明だ（「このモジュールは何をしているのか」等）と投稿した。/grill-me、/grill-with-docs、/wayfinder が依存する、1つの標準的な /grilling スキルが必要だとも述べた。自分の AFK セットアップは、各チケットを取り上げて別々のコンテキストウィンドウで実装するエージェントのセットだとも明かし、/ask-matt を使って、ある作業が1つのコンテキストウィンドウより大きいかどうかを尋ねたことも報告した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-wait-what-underrated-use-explaining-code-2026-08-06, x-one-canonical-grilling-skill-required-2026-08-06, x-afk-agents-per-ticket-separate-context-windows-2026-08-06, x-ask-matt-used-context-window-size-question-2026-08-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2085283315896979793

### 2026-08-07: 「Muse が /grill と /grill-with-docs を同梱している」と投稿
- 要約: 「見てほしい、Muse には /grill スキルがある。Google に続いて今度は Meta」と投稿し、編集で「深く見たら /grill-with-docs スキルまである、これはすごい」と追記した（編集済み投稿、X 画面の表示時刻で記録）。投稿内の呼称「Muse」が具体的にどの製品を指すかと、同梱の事実関係は、本人の投稿と添付画像だけが根拠であり、製品側の公式情報での確認は材料内に無い。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-claude-code-bundles-grill-and-grill-with-docs-2026-08-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#169 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2085413313672810740

### 2026-08-07: ASD-STE100 実験は失敗だったと確定
- 要約: 8月5日の CLAUDE.md 実験について、自分の投稿を引用して「ところでこれはうまくいかなかった。CLAUDE.md としても、出力スタイルとしても。Opus 5 への /wait-what 連射は続く」と確定させた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-asd-ste100-failed-wait-what-spam-continues-2026-08-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#165 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2085681281795232026

### 2026-08-07: 先導句「Dead prose」と、スマートゾーンは約150K
- 要約: 「Dead prose」（命のない散文）は AI の文章出力を改善するための一番好きな先導句で、華やかさを取り除くと LLM はまともで率直な技術ライターになると投稿した。文脈ウィンドウのサイズの方がずっと心配で、自分の見解ではスマートゾーンは約15万トークンで終わるとも返信した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-dead-prose-favourite-leading-phrase-2026-08-07, x-smart-zone-ends-around-150k-tokens-2026-08-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#161 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2085452340417417692

### 2026-08-08: AI Coding Crash Course が完全に公開された
- 要約: AI Coding Crash Course が完全に公開され準備完了だと告知した。AI コーディングが何なのかを把握しよう、どのハーネスでも＋自分のスキルリポジトリで、という内容で、今すぐ待機リストに参加を募り、10日後に販売開始とした（8月4日の「今月中に公開」告知の続報）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-coding-crash-course-fully-shipped-2026-08-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#164 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2085796061361078718

### 2026-08-08: 個人インフラはリモートボックス＋Discord へ
- 要約: コースはほぼ出荷済みで、来週は個人インフラがすべてだと投稿した。自分のエージェントとのやり取りをすべて PC から外してリモートボックスに入れ、Discord 経由で制御できるようにするという。カンファレンスに参加することがこれまで以上に価値があると感じるのは、講演のためではなく廊下での会話（hallway track）のためだという投稿も同日にした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-personal-infra-remote-boxes-via-discord-2026-08-08, x-conferences-worth-it-for-hallway-track-2026-08-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#168 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2086104430412181587

### 2026-08-09: コースの形式（自己ペース・約5時間）と「ハッピーアワー」プロンプト
- 要約: クラッシュコースは自己ペースで、約5時間の動画とたくさんのインタラクティブな演習からなり、通常はこの教材を2日間のワークショップとして教えると説明した。毎日の終わりに1つの「ハッピーアワー」プロンプトを出す実験も明かした。ルールは無視して、今日はもう終わるので何かクールなものを作ってくれと頼み、朝に確認して、捨てるかマージするかを決めるという（いずれも編集済み投稿、X 画面の表示時刻で記録）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-self-paced-five-hours-video-exercises-2026-08-09, x-daily-happy-hour-prompt-experiment-2026-08-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2086206733521695001

### 2026-08-10: エージェントはデバッグで「ダメな開発者」の特徴を示す
- 要約: エージェントはデバッグのときに典型的な「ダメな開発者」の特徴を示すと長文で論じた。希望的になり「近づいている」「これが決定的な情報だ」と言い、「すべての可能な仮説を排除した」という物語に陥るという。自分宛て返信で、/diagnosing-bugs はこれに対する良い修正だが、まだ「柔らかい目（soft eyes）」のアプローチは無いので追加する必要があると述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-show-bad-developer-debugging-traits-2026-08-10, x-diagnosing-bugs-lacks-soft-eyes-approach-2026-08-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2086770919423258707

### 2026-08-11: エラーの種類そのものを不可能にする設計と、「seam」は完璧な言葉
- 要約: 次にそのエラーが起きたときに捕捉するためのテストを書くことを減らし、より良い設計でその種類のエラーを不可能にすることを増やすべきだと投稿した。返信では例を示した。悪い例は Docker へ送るファイルの配列に追加し忘れることで、良い例は送る前にファイルを束ねるようにし、含まれるファイルが自動的に送られるようにすることだという。「seam」は命をかけて守るほど完璧な言葉で、Michael Feathers の『Working Effectively With Legacy Code』の語だと別に投稿した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-make-the-class-of-error-impossible-2026-08-11, x-docker-file-array-example-design-out-the-error-2026-08-11, x-seam-is-the-perfect-word-feathers-2026-08-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2086830429416333758

### 2026-08-11: ユーザー起動スキルの最大化（全体で約600トークン）と /to-tickets の見積もり方
- 要約: スキルの試し方として、まず /grill-me、気に入ったら /to-spec と /to-tickets、気に入ったら /implement と /code-review という順を示し、モデル起動可能なスキルを最小限に抑えているため自分のスキル全体のコンテキストは約600トークンだと述べた。自分宛て返信では、ユーザー起動スキルを最大限にしモデル起動スキルを最小限に抑えていると重ねた。/to-tickets のヒューリスティクス（タスクの大きさを考え、完了に必要なトークン数を見積もり、その合計を15万——スマートゾーン——で割る）も投稿した。小さければ grill して直接実装し、大きければ仕様を作ってチケットに分割するという、同じメインフローへの通し方も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skill-trial-sequence-total-context-600-tokens-2026-08-11, x-maximise-user-invoked-minimise-model-invoked-2026-08-11, x-to-tickets-heuristic-estimate-tokens-divide-150k-2026-08-11, x-same-main-flow-small-grill-large-spec-tickets-2026-08-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#141 と #161 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2086933648834498649

### 2026-08-12: 共有言語の理解こそコードベースの理解、Wayfinder は仕様書としては太すぎる
- 要約: コードベースの「共有言語」（使われる用語、物事の名前、それらの関係）を理解し、かつそれらの用語がコードベース内で一貫して使われているなら、コードを読むかどうかに関係なくコードベースを理解できると投稿した。Wayfinder はなされたすべての決定の記録になる傾向があり、仕様書としては少し太すぎるとも答えた。スキルリポジトリのドキュメントへのフィードバックを募り、自分には概念的な説明が少し足りないように感じるとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-shared-language-is-understanding-the-codebase-2026-08-12, x-wayfinder-too-fat-to-be-a-spec-2026-08-12, x-skills-docs-feedback-request-conceptual-gaps-2026-08-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2087508057932615740

### 2026-08-13: 「自分の IDE は Discord」
- 要約: 「My IDE is Discord」と題するオリジナルを投稿した。Discord を IDE として使うという趣旨で、8月8日の個人インフラ方針（やり取りをリモートボックスへ移し Discord 経由で制御する）の延長にある。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-my-ide-is-discord-2026-08-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#168 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2087555290174566491

### 2026-08-14: /code-review のカスタマイズ教義（CODING_STANDARDS.md）と /grill-me のラウンド制
- 要約: 自分のスキルセットで軽視してきた点はカスタマイズ性だと投稿した。特に /code-review スキルについて、エージェントの悪い挙動に気づき、CODING_STANDARDS.md（リポジトリ直下）に書いて、レビュー時に強制するという運用を示した。/grill-me は今は一度に1問ずつではなくラウンドで聞く動きで、v1.2 以降そうなったとも説明した。「Superpowers はエージェントに超能力を与える。自分のスキルはあなたに超能力を与える」という対比も示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-code-review-customisation-coding-standards-doctrine-2026-08-14, x-grill-me-no-longer-one-question-at-a-time-v12-2026-08-14, x-superpowers-give-agent-powers-mine-give-you-powers-2026-08-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#170 の新設と #157 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2088256432265167185

### 2026-08-15: 全25スキルの概要動画、/grilling は345トークン、「seamslop」
- 要約: 自分のスキルリポジトリの全スキルの適切な概要を一度も作っていないというコメントに応え、自分の25スキルを10分で解説する動画を公開した。/grilling は起動時に345トークンだという具体的な数字も返信で示した。Opus 5 に /teach で仏教を教わった経験から、人々が言う「seamslop」の意味が分かった気がするとも投稿した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-all-25-skills-overview-video-2026-08-15, x-grilling-is-345-tokens-when-invoked-2026-08-15, x-seamslop-opus-5-teach-buddhism-2026-08-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2088290952704151671

### 2026-08-16: CONTEXT.md から GLOSSARY.md への改名を検討、AGENTS.md はポインタ置き場
- 要約: CONTEXT.md を GLOSSARY.md に改名することを検討中だと投稿した。時間とともに CONTEXT.md は文字どおり用語集だけに縮んだので筋が通るという。返信では、自分の考えでは AGENTS.md はコンテキストポインタに使うのが最善で、用語集をそこに置くと単に無視されがちだが、スキル経由で具体的に要求される場合は別だとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-context-md-to-glossary-md-rename-debate-2026-08-16, x-agents-md-best-for-context-pointers-2026-08-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#162 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2088722635999834182

### 2026-08-16: /improve-me の着想と、ユーザー起動型スキルセットの利点
- 要約: 自分のスキルセットに欠けているのは compound engineering が持つもの、つまりプロセスが時間とともに改善するという約束で、あとは名前が要るだけだと投稿し、/improve-me と名付ける着想を示した。主に「ユーザー起動型」のスキルセットである利点の1つは、エラーの丸ごと1カテゴリ（「/to-spec は発火したか」等）を排除できることだとも述べた。そのとおりだが CODING_STANDARDS.md へ追加する仕組みは必要で、そちらは多少の肥大化は許容できるという補足も同日にした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-improve-me-compound-improvement-skill-idea-2026-08-16, x-user-invoked-skill-set-eliminates-error-category-2026-08-16, x-coding-standards-file-bloat-tolerable-2026-08-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#141 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2088741042744901842

### 2026-08-17: 図は計画のために作って捨てる、永続化してコードの代わりにするのは疑わしい
- 要約: 何度か試したが、複雑なシステムでは図を理解する（と slop を直す）オーバーヘッドが大きく、一貫したドメイン言語、深いモジュールへの機能の凝縮、そして実際のコードを読む方がよいと、他者の投稿を引用して述べた。計画中の図はシステムの類推として生成して捨てるのは非常に有用だが、「コードの代わりの図」を永続化して参照し続けるのは疑わしいとも返信した。同日、Sandman を楽しんでおり、新しい Discord スレッドを spawn する /handoff コマンドを追加したことも投稿した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-diagrams-vs-code-read-the-code-2026-08-17, x-planned-diagrams-useful-persistent-diagrams-dubious-2026-08-17, x-sandman-handoff-for-discord-threads-2026-08-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2089017494237290740

### 2026-08-18: AI Coding Crash Course を発売（199ドル）
- 要約: スレッド形式で AI Coding Crash Course を発売した。AI とコーディングするとき制御できていると感じるかと問い、多くのフレームワークは制御をあなたから奪いモデルの手に渡そうとするが、自分のスキルセットは今や世界で2番目にスターが多く、あなたと、あなたの直感と専門知識に頼っており、小さく、変更しやすく、モデルの邪魔をしないと述べた。学ぶ内容として、スマートゾーン／ダムゾーン等の重要概念、コンパクション対クリア対ハンドオフ、AGENTS.md とスキルによるステアリング、大規模プロジェクトに取り組むための仕様とチケットの構築を列挙した。価格は199ドルと告知された。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-crash-course-launch-control-framing-2026-08-18, x-frameworks-take-control-away-from-you-2026-08-18, x-skill-set-second-most-starred-in-the-world-2026-08-18, x-crash-course-curriculum-smart-zone-steering-specs-2026-08-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#164 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2089408899858256121

### 2026-08-18: 計画はリポジトリに保存しない、「grep の衛生」、ビター・レッスンの自己実験
- 要約: 計画は自分のリポジトリには決して保存しない。GitHub issue に置き、実装後に閉じる。必要なときに復元できるが、コードベースの grep の視界からは外れていると述べた。「grep hygiene（grep の衛生）」という概念も提唱した。コーディングエージェントがある概念を検索したとき、関連する結果だけを受け取るべきで、仕様・計画・古い調査文書の汚泥の山ではないという。今週は自分に「ビター・レッスン」を試すとして、/to-tickets のチケットに取り組む決定論的ループを手作りする代わりに、エージェントにサブエージェントへ委任させる実験を告知した。「会話そのものが文書だ」とも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-plans-never-stored-in-repo-github-issues-2026-08-18, x-grep-hygiene-concept-2026-08-18, x-bitter-lesson-self-experiment-delegate-to-subagents-2026-08-18, x-the-conversation-is-the-document-2026-08-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2089683659913593278

### 2026-08-20: オーケストレーターはハーネスの亜種、「戦術はボットに、戦略は人間に」
- 要約: オーケストレーターはハーネスではない。ただしオーケストレーターはハーネスの集合体なので、結局はハーネスの亜種だと整理して返信した。戦術／戦略の区別は「Tactics for the bots. Strategy for the people.（戦術はボットに、戦略は人間に）」という警句でも再述した。自分の考えでは仕様は RFC だという一言も同日に述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-orchestrator-is-a-subtype-of-harness-2026-08-20, x-tactics-for-the-bots-strategy-for-the-people-2026-08-20, x-a-spec-is-an-rfc-2026-08-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2090370662539956407

### 2026-08-21: /implement-spec の試行と結果
- 要約: /implement-spec スキルを試していると投稿した。仕様とチケットを受け取り、サブエージェントでコードベース調査、サブエージェントで最大並行に実装し、仕様に対して最終コードをレビューするという構成。自分宛て返信で好きな点（使いやすくほぼ失敗がなく、エージェントによるオーケストレーションで滑らか）と嫌いな点（確実に遅く、オーケストレーターのコンテキスト窓というスケーリング限界がある）を挙げ、オーケストレーション手法のティアリスト（A＝決定論的オーケストレーター、B＝/implement-spec、F＝/goal）も示した。実行結果は、1時間20分走って6チケットを構築し、メインオーケストレーターのコンテキストは120Kで、「全体としては気に入っている」と報告した。自分のスキルの目的は、重い事前アライメントによって人々が AFK 作業に安心感を持てるようにすることだとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-implement-spec-trial-announcement-2026-08-21, x-implement-spec-likes-and-dislikes-2026-08-21, x-orchestration-tier-list-deterministic-implement-spec-goal-2026-08-21, x-implement-spec-result-6-tickets-120k-context-2026-08-21, x-skills-purpose-afk-confidence-heavy-pre-alignment-2026-08-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#166 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2090744569960824949

### 2026-08-23: 「クラウドがデフォルト」——ローカル開発環境を離れる
- 要約: ローカル開発環境から離れる。今では全く意味が分からないと投稿し、スレッドで、自分のだけの小さなボックス（クラウド上の VM）に Discord 経由で接続していること、このためだけに Mac mini を買うな、ただの月20ポンドの Hetzner ボックスだということ、ローカル推論はしないことを明かした。「クラウドがデフォルト」は理にかなっているとも述べた。現在のフローは /wayfinder → /to-spec → /to-tickets → /implement-spec だと別の返信で示した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-moving-away-from-local-dev-setup-2026-08-23, x-dont-buy-a-mac-mini-20-pound-hetzner-box-2026-08-23, x-cloud-by-default-makes-sense-2026-08-23, x-flow-wayfinder-to-spec-to-tickets-implement-spec-2026-08-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#168 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2091194428639621284

### 2026-08-24: Boris Cherny の「コーディングは解決済み」への反論
- 要約: Boris Cherny（@bcherny）の「Coding is solved」という趣旨の投稿を引用し、まる1日考えたが辛辣な批判に値すると投稿した。続く長文返信では、@JohnOusterhout の戦術的 vs 戦略的プログラミングの定義に立ち戻り、「coding」の定義への関心を示して議論した。別の長文返信では、戦略的コーディングの一部が自動化されつつあることには部分的に同意し、多くの人が作る自動化パイプライン（バグ報告→再現→修正、機能要望→プロトタイプ、cron→アーキテクチャ RFC→リファクタ等）を挙げた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-boris-cherny-coding-is-solved-rebuttal-2026-08-23, x-boris-thread-ousterhout-tactical-strategic-definitions-2026-08-24, x-boris-thread-strategic-automation-pipelines-2026-08-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2091620519376544153

### 2026-08-24: 速く失敗せよ——環境変数が存在しないなら投げろ
- 要約: エージェントは速く失敗することに大きな問題がある。臆病でクラッシュの責任を取りたがらないと投稿した。「環境変数が存在しないなら投げろと何度言ったか分からない」という。自分宛て返信では、ゆっくり失敗することはひどい UX だとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-fail-slow-throw-if-env-var-missing-2026-08-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2091806367233212872

### 2026-08-24: スキルの中からスキルを呼ぶフレーズと、/retro の作業中入り
- 要約: 念のためとして、別のスキル内からスキルを呼び出すために見つけた最良のフレーズは、Skill ツールをスキル名で呼ぶよう指示する文言だと投稿した（自分宛て返信で、これはハーネスをまたいで機能するように見えると補足）。一方で、これはあまり効果がないと分かった、wayfinder で domain-modeling スキルを似た言い回しで呼び出したときにバグがあった、という留保も返信で述べた。自分の /retro スキルを作業中（in-progress）に移したことも同日に告知した。どのセッションの後（または複数のセッションに対して）でも実行して、次回のために間違いを修復しようと試みることができるという。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-best-phrase-to-invoke-a-skill-from-a-skill-2026-08-24, x-skill-invocation-phrase-less-effective-wayfinder-bug-2026-08-24, x-retro-skill-moved-to-in-progress-2026-08-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2091895678230303036

### 2026-08-25: 優れたループの案、「AI red flags」、収入は年4〜6日のローンチ日にかかっている
- 要約: 優れたループの案を示した。PlanetScale の遅いクエリ警告→Issue 作成→実装エージェントの PR を即時スケジュール→レビュアーエージェントがレビュー→人間へ ping、これをアプリが速くなるまで繰り返すという。「AI red flags」の列挙（マーケターエージェントと首席補佐エージェントの会議、エージェント向けコーディング言語の発明、250K トークンのコンテキスト、600行の CLAUDE.md 等）も投稿した。新コース33%オフの残り15時間を告知する投稿では、自分の収入は年4〜6日のローンチ日にかかっていると述べた。新しいスキルリリースを中心に自動化を構築する人向けに、スキルの RSS フィードも告知した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-great-loop-idea-planetscale-alert-to-pr-2026-08-25, x-ai-red-flags-list-2026-08-25, x-income-depends-on-4-to-6-launch-days-2026-08-25, x-skills-rss-feed-announcement-2026-08-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2091919592150995285

### 2026-08-27: スキルルーターは自作すべきだ
- 要約: 他者の /ask-matt 賞賛投稿を引用し、/ask-matt のようなスキルルーターは不合理なほど有用で、もっと多くのチームが自作すべきであり、社内スキルの訓練にも良いと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ask-matt-skill-router-build-your-own-2026-08-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2092939258243772866

### 2026-08-28: CODING_STANDARDS.md の運用詳細——/code-review に入れ、CLAUDE.md に入れるな
- 要約: 他者のテストの投稿を引用し、同義反復テストを防ぐ1コマンドとして、CODING_STANDARDS.md へ1行を追記すれば以後 /code-review が拾うという運用を示した。配置については、/code-review に含まれ既定で使われ、リポジトリ直下が基本だが、どこに置いても AGENTS.md にナビゲーションポインタを書けばよいと述べた。「CLAUDE.md に入れるな、代わりに /code-review に入れよ」という指示も示した。実装を指示で過負荷にすると結果が悪くなり、後からの簡単なレビューパスの方が負荷が低く、そこに書いた指示は守られやすいとも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-coding-standards-one-line-stops-tautology-tests-2026-08-28, x-coding-standards-placement-root-or-agents-md-pointer-2026-08-28, x-not-in-claude-md-put-it-in-code-review-2026-08-28, x-overloading-implementation-worsens-results-review-pass-2026-08-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#170 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2093068185830347088

### 2026-08-29: 自動レビューと人間レビューは同時に対立しない
- 要約: 自動レビューは良いことであり、ほとんどの人は大いに使いこなせていない。実データに基づく自動レビューは計り知れない価値があり、人間レビューに取って代わるのではなく、その質を上げると返信した。コードを読むことについての議論は苛立たしい。2つのことは同時に真でありうる：十分な自動レビューをしていない、そしてそれでも人間によるレビューをすべきだ、とも投稿した。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-automated-review-underused-raises-human-review-2026-08-29, x-automated-and-human-review-both-true-2026-08-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2093433213347581965

### 2026-08-30: 「正しいものを作ったか」は人間レビューでしか逃れられない
- 要約: 人間レビューで決して逃れられない部分は「正しいものを作ったか」であり、これは実装前に忍び寄る問題なので自動レビューでは完全には捉えられないと返信した。仕様の中には作るべきものを反映していないものがあり得て、チェックして除外するのは非常に難しく、実際のものが動くのを見るしかないとも述べた。プログラミングは常に戦術的と戦略的に分かれてきた、今は100%戦略的になっただけだという再述も同日にした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-did-it-build-the-right-thing-escapes-automation-2026-08-30, x-specs-may-not-reflect-what-to-build-see-it-run-2026-08-30, x-programming-now-100-percent-strategic-2026-08-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認された（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2093771029684392178

### 2026-08-31: AFK ワークフローの「卒業」通知
- 要約: 自分の8月21日の /implement-spec 投稿を引用し、AFK エージェントのワークフローは思っていたより良く、自分のスキルの穴を埋める。ほとんどの人はまだ設定していないが設定すべきであり、/implement-spec より良い。ただし /implement-spec も、トークンが安い間はまだ良い。休暇の後に公開スキルセットへ卒業させる予定だ、と述べた。AFK ワークフローとは、キーボードから離れている間にエージェントを使って大量の仕事を出荷するために実行できるスクリプトだという説明も返信した。オーケストレーターを決定論的に実行できるなら（エージェントをオーケストレーターに使う代わりに）、常にその方が良い。より速く、より安く、より確実に実行できる、とも述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-afk-workflow-better-than-implement-spec-graduating-2026-08-31, x-afk-workflow-definition-script-while-away-2026-08-31, x-deterministic-orchestrator-always-better-2026-08-31
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#167 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094156122441625770

### 2026-08-31: AI を教える側のキャッチアップ論
- 要約: AI を教えた経験から、人は本当に速くキャッチアップできる。2〜3回の気づきと、2回ほどの執着的な週末があればよいと述べた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-teaching-catch-up-epiphanies-obsessive-weekends-2026-08-31
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 8 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ17）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094219278048227676

### 2026-09-01: サブエージェントは探索にのみ不可欠
- 要約: @zeeg への返信。サブエージェントが不可欠だと考える唯一の場面は探索で、大きなコードベースではとても有用だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-subagents-only-for-exploration-large-codebases-2026-09-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#27 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094686850283651573

### 2026-09-01: 自動フィードバックループが多いほど性能が上がる
- 要約: @ryanvogel への返信。エージェントに与える自動フィードバックループが多いほどパフォーマンスが良くなる。テストが高レバレッジで正しいものをテストするようコードベースを構造化する必要がある（深いモジュールが秘密を隠す等）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-automated-feedback-loops-testing-structure-2026-09-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094759596803944755

### 2026-09-01: grilling の Q&A はエージェントの catnip
- 要約: @unclebobmartin への返信。/grill-with-docs を試してみてほしい。これがまさにそのためのものだ。grilling の過小評価されている点は、生み出す Q&A がエージェントにとって絶対的な魅力（catnip）であること。単一セッションのタスクでは、シンプルな Q&A が詳細な仕様と同じくらい良い場合がある（@lucasmeijer の投稿を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-try-grill-with-docs-uncle-bob-2026-09-01, x-grilling-qa-catnip-for-agents-2026-09-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#10 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094781486515818912

### 2026-09-01: Effect のドキュメントは今や模範的
- 要約: 15か月後、Effect のドキュメントは今や「模範的」と言える。よく構成され段階的開示が多く、Effect とは何かの説明も優れている（自分の2025-06-12の Effect ドキュメント批評スレッドを引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-effect-docs-now-exemplary-2026-09-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094787007184511082

### 2026-09-02: バックエンドは TS だけでなく Effect
- 要約: 以前は「JS ではなく TS」だったが、今バックエンドでは「TS だけでなく Effect」。懐疑を捨てるのに時間がかかったが Dillon に100%同意する（@dillon_mulroy の投稿を引用）。@vinpac_io への返信。テストが良ければ良いほどエージェントのパフォーマンスが良くなる。悪いコードベースはテストを悪くする。Effect はコードベースを良くする。@RichardSimp への返信。エージェントコーディングによりレビューのしにくさは無関係になる。Effect のコードは Effect でない TS より読みやすく、成功チャネルがクリーンでエラーは型付きで別々に処理できる。@The_Danchez・@vinpac_io への返信。フロントエンドでは Effect を使わないし、特に優れているとも思わない。フロントエンドにはすでに素晴らしい選択肢がたくさんある。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-use-effect-not-just-typescript-2026-09-02, x-better-tests-effect-better-codebase-2026-09-02, x-effect-code-more-readable-reviewability-2026-09-02, x-effect-not-for-frontend-2026-09-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094856026470134082

### 2026-09-02: 次の課題はエージェント PR のレビュー容易化
- 要約: 家に帰って休暇中に思いついたアイデアをすべて実現するのが楽しみ。次はエージェントが書いた PR を可能な限りレビューしやすくすること。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-next-task-agent-pr-reviewability-2026-09-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2094899413072187626

### 2026-09-03: AI 分野で自分の居場所を見つけ、TS コースのテールは AI に切られた
- 要約: AI 分野で自分の居場所を見つけるのに時間がかかったが、今年見つけた。コースを勧めてくれた皆に感謝。スキル・無料リソース・すごい人たちへのインタビューにより多くの時間を投資できる。これからも続く。画像1枚（2024年11月〜2026年9月の折れ線グラフ）。自分宛ての返信。自分の TypeScript コースの現況。2023年に出版（2022年にプレリリース）し、かなり長いテールがあると予想していたが、AI が確実にそのテールを切った。画像1枚（2022年6月〜2026年9月の折れ線グラフ）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-found-my-place-in-ai-investing-more-2026-09-03, x-typescript-course-long-tail-cut-by-ai-2026-09-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095445539026256128

### 2026-09-03: インタビューをもっとやりたい
- 要約: Uncle Bob とやったようなインタビューをもっとやりたい。非常に著名なスキルクリエイターとの1件を準備中（実現しない場合に備えて相手は言わない）。他に誰にインタビューすべきか。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-more-interviews-famous-skill-creator-2026-09-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095459601252524048

### 2026-09-03: /show-me は diff 提示のスタイルガイド
- 要約: /show-me は驚異的なスキルだ。PR の説明が非常に読みやすくなる。「コードを見る良い方法」のツールボックスだ。@RimasXYZ への返信。/show-me は diff をどう見せるかのスタイルガイドに過ぎず、どう使うかはあなた次第だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-show-me-phenomenal-pr-descriptions-2026-09-03, x-show-me-is-a-style-guide-2026-09-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095460192871698728

### 2026-09-03: /creating-content は決してオープンソースにしない
- 要約: @waldekm への返信。すでに巨大な /creating-content スキルを持っていて、おそらく決してオープンソースにしない。とても良いものだから。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-creating-content-skill-never-open-source-2026-09-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095878346743636443

### 2026-09-03: スキルは当世の方法、プロセスは残る
- 要約: @chribjel への返信。スキルが長続きするかどうかはどうでもいい。だがエージェントを囲むプロセスはどこにも行かない。スキルはただの当世の方法だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-are-current-method-process-stays-2026-09-03
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095522737544433984

### 2026-09-04: 「seam」は Michael Feathers の造語
- 要約: Opus 5 が「seam」という語を好むことについて誰かを責めたいなら、その語を生み出した Working Effectively With Legacy Code の著者 Michael Feathers を責めるといい。あるいは責めずに感謝するといい。良い本だ。画像1枚（同書を持つ写真）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-seam-coined-by-michael-feathers-2026-09-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095554201136791656

### 2026-09-04: 戦術的／戦略的の枠組みとジュニアへの懸念は不変
- 要約: 数か月前に書いたものが再発見・再投稿されているようだ。今でも支持する。この枠組みについて何も変わっておらず、ジュニアへの懸念も変わらない（自分の2026-05-20の「Tactical vs Strategic Programming, and why I'm nervous for juniors」を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tactical-strategic-framework-reaffirmed-2026-09-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095840341840613854

### 2026-09-05: ライティングは人間監督なしには使えない最難問
- 要約: /writing-for-agents は役立つが、人間の監督なしには使えない。自分の考えではエージェント工学で最も難しい問題だ（@poteto の9月3日の「writing is not solved」を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-writing-hardest-problem-human-supervision-2026-09-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095895922576085034

### 2026-09-05: 次コホートは AI Coding For Real Engineers（11月、完全再録画）
- 要約: 自分宛ての返信。次のコホートは AI Coding For Real Engineers、完全な再録画、11月ごろ。wayfinder、コードベース設計、自動チェック／レビュー、ソフトウェアファクトリーの構築を扱う。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-next-cohort-ai-coding-real-engineers-rerecord-2026-09-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095899598430552471

### 2026-09-05: ジュニアに戦略的経験を：低爆発半径で大きな仕事を
- 要約: AI が戦術的プログラミングを食べてしまったので、ジュニアは低爆発半径の環境で戦略的経験を必要とする。実現方法: (1) 大きな仕事の責任を与える。(2) その仕事は低リスクだが無リスクではない、理想的には内部ツール。(3) 速く動いて速く失敗させる。シニアエンジニアと同じ AI 予算を与える。(4) 失敗が起きたら何が悪かったかを一緒に考える（学びは組織全体へも引き上げられる）。一文で言えば「ジュニアを雇え。重要な仕事を与えよ。失敗するのを見守れ。拾い上げよ」。@jagrat_7 への返信。公平に言えば、ジュニアを雇うために想像できる唯一の道はこれで、それでもしばらくの間は本番コードに関わらせないことを明示する必要がある。@oguzcanhuner・@jagrat_7 への返信。誰も「職業」全体に責任を持っていない。誰もその職業に代わって決定を下すインセンティブを持っていない。そして現在は失業したシニアが過剰にいる。@MrOnyszko への返信。実際にはそれは本当だ。だが最も最先端のチームでは、戦術的プログラミング（TP）は完全に AI に委譲されている。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-juniors-strategic-experience-low-blast-radius-2026-09-05, x-juniors-only-path-keep-off-production-2026-09-05, x-nobody-owns-the-profession-senior-surplus-2026-09-05, x-tactical-programming-fully-delegated-to-ai-2026-09-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2095902639158440210

### 2026-09-06: 見習い制度の比喩への反論：馴染みこそ強み
- 要約: @KamStaszewski への返信。この異議の意味を見るのが難しい。他の人が持ったアイデアと似たアイデアを、誰も繰り返すべきではないと言っているのか。自分は以前の実践者の言葉を明示的に使っている、引用しているのだ。これは悪い「再包装」なのか（見習い制度の比喩についての議論）。自分宛て・@KamStaszewski への返信。一般的な職場慣行に反響するという事実は自分の主張を強めるのではないか。独創的な慣行だと主張しているわけではない。これが自分の学び方だった（ただしより高い賭けで）。馴染みがあることがその強みだ。@KamStaszewski への返信。あなたの比喩を使えば、主流の考えはトイレットペーパーにはまったく用途がないというものだ。みんな買っていない。エージェントに尻をなめさせている。だから「トイレットペーパーを使うべきだ」と言うことは以前の考えに戻ることだが、文脈の中では投稿する価値もある。主観的だが、ひどい考えだとは思わない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-apprenticeship-metaphor-repackaging-rebuttal-2026-09-06, x-familiarity-is-the-strength-2026-09-06, x-toilet-paper-metaphor-mainstream-2026-09-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2096268354591866924

### 2026-09-06: コードが読めなければ AI でコードは書けない
- 要約: @JohnMos26688606 への返信。コードを読めなければ、AI を使ってコードを書くことはできない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cant-read-code-cant-use-ai-to-write-code-2026-09-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2096325119538843781

### 2026-09-07: エージェント PR をレビューしやすくする技術
- 要約: AI が書いた PR をレビューしやすくする技術を問う投稿。/show-me による読みやすい diff、擬似コードでの変更説明、Mermaid 図、TDD の証拠。最も野心的な例は @dctanner のエージェントで、Playwright でフロントエンド機能の動作を録画し、音声合成で変更を説明させる（エージェントが文字どおり変更を説明して聞かせる）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-making-agent-prs-easy-to-review-techniques-2026-09-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2096666329495257563

### 2026-09-07: 知識労働はコードより自動化がはるかに難しい
- 要約: 知識労働はコードよりエージェントで自動化するのがはるかに難しい。ソフトウェア開発がエージェントにとってどれほど簡単かを私たちは過小評価している。理由: 質の高い自動フィードバックループ（型・テスト）が豊富、無料で検索可能な整理された文書、バージョン管理のある使いやすいワークスペース、仕事を体系化・委譲してきた長い歴史（スプリント・チケット・仕様）。知識労働にはこれらの利点がどれもない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-knowledge-work-harder-to-automate-than-code-2026-09-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#175 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2096906181121818702

### 2026-09-08: 否定的フィードバックは贈り物
- 要約: @shydev69 への返信。否定的フィードバックは贈り物だ。スキルをどう良くできるか知りたい。具体的に何が悪かったのか。また、ほとんどの人は自分のスキルを書き、自分のプロセスを持つべきだという点にも同意する。自分のスキルは実験の土台になるよう小さく保つよう努めている（/grill-with-docs についての議論）。@mrbavio・@shydev69 への返信。具体的な否定的フィードバックは非常に価値があるので、それを得るためなら釣り投稿者に付き合うリスクも取る。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-negative-feedback-is-a-gift-small-skills-2026-09-08, x-specific-negative-feedback-worth-bait-risk-2026-09-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2096979934975565862

### 2026-09-08: 戦術的プログラミングは死んだ（＝人間がやることが）
- 要約: 戦術的プログラミングは死んだ。戦略的プログラミングはかつてなく重要だ（@kentcdodds の9月7日の投稿を引用。編集済み投稿で X 画面の表示時刻で記録）。@trsrm への返信。「死んだ」とは「人間が戦術的プログラミングをすること」が死んだという意味だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tactical-programming-is-dead-strategic-vital-2026-09-08, x-tactical-dead-means-humans-doing-it-2026-09-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2096980473754866081

### 2026-09-08: grill-with-docs の主導権はユーザーにある
- 要約: @shydev69 への返信。grill-with-docs の助言: 主導権はあなたにある。自分は30〜40問を超えることはまれで、整合したと感じたら「そろそろ作り始めよう」と言う。自作スキルの方が自分の働き方に合うはずだ。あなたの resolve-merge スキルを見せてほしい、盗めるものがあるかもしれない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-with-docs-control-30-40-questions-2026-09-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#10 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097039429437468696

### 2026-09-08: エージェントは markdown ファイルを引き出しのように埋める
- 要約: 引き出しを与えればいずれケーブルで埋める。エージェントに markdown ファイルを与えれば、いずれ不要な実装詳細、セッション固有の観察、古い文書で埋める（編集済み投稿で X 画面の表示時刻で記録）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-fill-markdown-files-like-drawers-2026-09-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097238983226868194

### 2026-09-09: ソフトウェア基礎の学習順序とターミナル
- 要約: @atpaawej への返信。ソフトウェア基礎の学習順序5項目: (1) コードを読むことを学ぶ。(2) ターミナルを使うことを学ぶ。(3) 優れたチームが人間／エージェントのミスをどう防ぐか（型・テスト・リンティング）を学ぶ。(4) テストと型が良くなるようアプリを構造化する方法（深いモジュール、seam、アダプター）を学ぶ。(5) DDD からユビキタス言語を学ぶ。@KadiriZaid への返信。型とテストのフィードバックループはすべてターミナルアプリだ。さらにエージェントもターミナルを使うので、それが何をしているか理解することが重要だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-software-fundamentals-learning-order-2026-09-09, x-feedback-loops-are-terminal-apps-2026-09-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097611379763007870

### 2026-09-09: コードを書くなではなく AI に生成させて触れ
- 要約: @___forky___ への返信。コードを書くなと言っているのではない。AI にコードを生成させて、触ってみるといい。自分の /teach スキルで対話型レッスンを作るといい。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-generate-code-with-ai-teach-skill-lessons-2026-09-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097627767382614520

### 2026-09-09: 知識労働への LLM wiki 法と夜間リンティング
- 要約: AI を知識労働（コース計画）に使う試みで、今のところうまくいっている方法4点: (1) 各「成果物」に Karpathy 流の LLM wiki を与える（成果物とはコースや講演など、1日以上の労働を要する大きな仕事）。(2) 成果物を「セクション」に分割し、日中は独立したスレッドで並行作業させる（すべて wiki を共有状態として読み書きする）。(3) 自分の入力はブレインダンプ（口述した大量のテキストをモデルが wiki へ統合する。モデルは HTML レポートを返し、自分は口述で反応する）。(4) 夜間に成果物全体へ実行する「リンティング」スキルを書く（寛大に、大量のサブエージェントを使い、あらゆる弱点を探す）。これにより、作りたいものを声に出して存在させることができる。進行中だが気に入っている（自分の9月7日の知識労働の投稿を引用）。@_richardberry への返信。同じリポジトリ内の別フォルダだ。アクセスはできるが、ワークスペース外への書き込みは控えめにされている。エージェントは自分の CMS でコマンドを実行している、しばらく前からそうしている。@jesusgollonet への返信。そうではなく「内容が正しい順序か確認せよ」「言語が分かりにくくないか確認せよ」のようなものだ。自動チェックというより自動レビューに近い（夜間のリンティングについて）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-knowledge-work-llm-wiki-method-2026-09-09, x-agent-runs-commands-in-my-cms-2026-09-09, x-night-linting-is-automated-review-2026-09-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#175 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097638166232457451

### 2026-09-09: AI Engineer Paris へ PR ボトルネック解消のセッションを提出
- 要約: @aiDotEngineer Paris へセッション「Fixing The PR Bottleneck」を提出した。ソフトウェア基礎と自動レビューを応用して PR を速く通す方法についての話。録画されて YouTube に送られる（編集済み投稿で X 画面の表示時刻で記録）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-aie-paris-session-submitted-pr-bottleneck-2026-09-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097693327889961091

### 2026-09-10: 「プロトタイプ」と呼べば品質期待が早めに設定できる
- 要約: Alper の言う通り、ソフトウェア品質への期待を早めに設定することが本当に重要だ。作っているものを明示的に「プロトタイプ」と呼ぶと、ずっと良い体験になる。一方、エージェントが金融・医療系のアプリだと検知すると、長い grilling が待っている（@alperortac の9月9日の /grill-me のコツ投稿を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-call-it-a-prototype-quality-expectations-2026-09-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097710169245323303

### 2026-09-10: 戦略的ミスは体感しにくい：/retro への組み込み計画
- 要約: AI でコーディングしていて怖いことの一つは、戦略的ミスを体感しにくいことだ。自分は今でも駆け出し時代（2018年頃）のミスを覚えている（複雑なフォームライブラリをブラウザ標準でなく使ったこと、馬鹿げた webpack と PHP の組み合わせ）。それらのミスは貴重な時間を奪ったが、当時はミスだとすら見えず「そういうやり方だ」と思っていた。仕事の戦術面に張り付き、高次の代替案を考えなかった。エージェントにも同じ姿勢が見える。タスクを与えればそのタスクを実行するが、枠の外で考えたり戦略的代替案を提案したりするようには訓練されていない。だから人間が戦略的機会を見張る必要があるが、その中で働く痛みを感じなければどうやって見張るのか。これを /retro スキル（まだ進行中）に組み込もうと計画している。少なくともエージェントがリファクタリング機会を特定する機会にはなる。どうなるか見てみるが、まだ不安だ。mattpocock/skills に近日公開: /retro。実際のセッションデータに基づいて、時間をかけてコードベース・スキル・ステアリングを改善する機会を与える。本日 8:30AM PT のライブストリーム（GitHub Copilot Day）でもこれについて話す。画像1枚（ワークフローボード図）。@kksrini89 への返信。だいたいそう。/improve-codebase-architecture は入力ゼロで済むが、/retro はうまく働くためにセッション履歴が必要だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-strategic-mistakes-hard-to-feel-retro-plan-2026-09-10, x-retro-coming-soon-session-data-2026-09-10, x-retro-needs-session-history-2026-09-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#173 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2097967205216379355

### 2026-09-12: 公式見解：/wayfinder、決定論的ガードレール、/to-spec 系
- 要約: @maxedapps への返信。自分の公式見解として4点: (1) /wayfinder。(2) 同意。(3) 同意するが、決定論的ガードレールは良いし、/retro と /writing-for-agents で機能するスキルも設計できる。(4) プロトタイプは実は素晴らしく、(1) の調査にも役立つ。その他の点については /to-spec ＋ /to-tickets ＋ /implement-spec が、大きな仕事の塊の仕様化と、複数エージェントが一気に片付けられる分割の両方で素晴らしかった。自己宣伝への謝罪つき。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-canonical-take-wayfinder-guardrails-to-spec-2026-09-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2098452455839457588

### 2026-09-12: 否定的フィードバックを掘り出すのが改善の主法
- 要約: @a2a_2030 への返信。もう少し具体的に。どのような具体的な失敗モードに遭遇したのか。否定的フィードバックを恥ずかしげもなく掘り出そうとしている。それがスキルを改善する主な方法だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-dig-for-negative-feedback-failure-modes-2026-09-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2098680615730139200

### 2026-09-12: スキルリポジトリのスターが React を超えた
- 要約: 自分のスキルリポジトリが React より多くのスターを獲得したことが信じがたい。React はキャリア初期にフルタイムで使っていた技術だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-repo-passed-react-in-stars-2026-09-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2098696179081007514

### 2026-09-12: CS 卒業生の就職率 40%→28%、2026年は急落の見込み
- 要約: 2025年、CS 卒業生がプログラマーとして就職する割合は40%から28%へ下がった。自分は2025年12月を、AI コーディングが「十分に良い」ものになった瞬間だとみなしている。だから2026年には急落が見られるだろう。ジュニアにとって怖い時代だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cs-graduates-jobs-40-to-28-percent-2026-09-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2098703221355081996

### 2026-09-13: エージェントには言葉にできない膨大な文脈が必要
- 要約: @elhaamthinks への返信。その捉え方がおそらく正しい。だが実はとても厄介な文脈の問題だ。エージェントには極めて大量の文脈が必要で、そのほとんどは言葉にできないものだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-need-vast-tacit-context-2026-09-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#42 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2098892897944789453

### 2026-09-13: 疑っているのはジュニアでなく CTO の採用意欲
- 要約: @frontleftwill への返信。ジュニアが反応できる能力を疑っているのではない。CTO がジュニアを雇う意欲の方だ（CS 卒業生の就職難スレッドへの返信）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-doubting-ctos-willingness-to-hire-juniors-2026-09-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099131042820944166

### 2026-09-14: コンタクトシートでエージェントに時間変化を見せる
- 要約: コンタクトシートは1枚の画像あたりの価値を高めるのに非常に有用な道具だ。1枚の代わりに12枚のスクリーンショットを詰め込めば、エージェントに時間経過に伴う変化を見せられる（@pvncher の9月13日の投稿を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-contact-sheets-show-agents-change-over-time-2026-09-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099172859599880503

### 2026-09-14: 受講生が職場の「AI 担当」になるのが夢の最終状態
- 要約: 誰かが DM で伝えてきた: 自分のコースを受け、職場の「AI 担当」になり、社内研修を頼まれるようになり、（自分の仕事を奪っているようで）罪悪感を感じている。罪悪感を感じる必要はない、それこそが受講生にとっての夢の最終状態だ。知識は依然として価値がある。会社の AI 担当になることはキャリアを大きく変えうる。同じ立場の人は知らせてほしい、研修の実施を手伝える（教材・助言など）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-student-became-workplace-ai-person-2026-09-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099422382368641064

### 2026-09-14: スキルは方法論の中で使ってこそ
- 要約: @ajinkya_talks への返信。いや、自分はスキルをエージェントを助ける方法論の中で使っている。方法論を外そうとするたびに、エージェントの性能が落ちる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-within-methodology-performance-drops-2026-09-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099428310203671006

### 2026-09-14: コホートの締めはソフトウェアファクトリー構築
- 要約: 計画中のコホートは次で締めくくる: ソフトウェアファクトリーを構築すること、ソフトウェアファクトリーの設計を演習として行うこと、自分のソフトウェアファクトリーを設計すること。他に /wayfinder、コードベース設計、自動／人間レビュー、DDD、フィードバックループも扱う。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-cohort-finale-software-factories-curriculum-2026-09-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099466360208187393

### 2026-09-14: あらゆる組織が AI 導入に必死だ
- 要約: 明らかなことを言わせてほしい。あなたの組織も含め、あらゆる組織がコーディングへの AI 導入に必死だ。できれば外部の助けを雇うだろう。そうしなくて済むようにすれば、彼らはあなたに報いるだろう。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-every-org-desperate-to-adopt-ai-2026-09-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099509694171611411

### 2026-09-15: 報いない会社は次の会社の訓練場にせよ
- 要約: @T06277696・@agentnativedev への返信。その会社が報いてくれないなら別の会社が報いてくれる。今の会社を次の会社の訓練場として使え。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-use-current-company-as-training-ground-2026-09-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099765580915958021

### 2026-09-15: /resolving-merge-conflicts はハーネスの関心事ゆえ削除へ
- 要約: 次のバージョンでこのスキル（/resolving-merge-conflicts）を削除するつもりだ。自分の考えでは、これはスキルの関心事ではなくハーネスの関心事だ。異論はあるか。@alex98075wa への返信。いや、このスキルは自分のスキルセットの中では「プロセス」に紐づいていない点で比較的ユニークだ。自分のスキルのほとんどは方法論の一部だが、このスキルは自由に浮動している（/resolving-merge-conflicts について）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-resolving-merge-conflicts-removal-harness-concern-2026-09-15, x-resolving-merge-conflicts-free-floating-skill-2026-09-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#172 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099783476132057121

### 2026-09-15: /retro は曖昧なルールを決定論的チェックへ変える機会を狩る
- 要約: /retro はこれから、曖昧なルールを決定論的なチェックに変える機会を積極的に探すようになる。カスタム lint ルール、pre-commit フック、CI ワークフローを提案する。エラーを見つけたら /retro を実行し、次回は不可能にせよ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-retro-hunts-fuzzy-rules-deterministic-checks-2026-09-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#173 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099859946053533933

### 2026-09-16: 何を入れるかの判断が要るから HITL が良い
- 要約: @enekes_abel への返信。同意しない。何を入れるべきかを判断するには良い判断力が必要だから、HITL の方が良い（エージェントエンジニアリング UX の摩擦について）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-hitl-better-judgment-what-to-include-2026-09-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099895619242377424

### 2026-09-16: grilling は「質問の敷居を下げて」と言えば調整できる
- 要約: @elconsta への返信。grilling の主導権はあなたにあることを思い出してほしい。「質問の敷居を少し下げてくれ。自分の最善の判断を使え」と言うだけでいい。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grilling-lower-the-question-threshold-2026-09-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#10 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099931484744212645

### 2026-09-16: /retro が CODING_STANDARDS を作り /code-review が読む
- 要約: @berenddeboer への返信。そうだ、/retro がそれを作れる。/code-review がそれを読む（CODING_STANDARDS.md について）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-retro-creates-code-review-reads-2026-09-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#170 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2099960207098966073

### 2026-09-16: ソフトウェアファクトリーは1日1件から小さく始める
- 要約: @dexhorthy から盗んだ素晴らしいアイデア: ソフトウェアファクトリーを作り始めるときは、まず小さくする。全 Issue をトリアージさせるのではなく、1日1件だけ。出力を確認し、調整し、通常の仕事を続ける。判断を信頼できるようになったら、1日2件、次に5件、10件へ増やす。小さく始めて、調整し、信頼を築き、拡大せよ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-software-factory-start-tiny-one-issue-a-day-2026-09-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100178563362074889

### 2026-09-17: フレームワークが隠す秘密が多いほどトークン効率が良い
- 要約: @BenLesh への返信。自分の考えでは、フレームワークが隠せる秘密が多いほどトークン効率が良くなる。ある程度までは、だが。エージェントと人間で閾値はほぼ同じだろうと想像する。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-frameworks-hide-secrets-token-efficiency-2026-09-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100520338412945914

### 2026-09-17: /pr スキルの提案と PR #1092
- 要約: /pr スキルの作成を検討している。呼び出すと PR を作成するもので、要件は: 人間レビューをできるだけ速く簡単にすること、@dexhorthy の /show-me の良い部分を取り入れること、（/grill-with-docs 由来の）ドメイン言語を使うこと、変更が機能する証拠（画像・テスト出力など）を示すこと、マージリスク（一方向ドアか双方向ドアか）を評価すること。自分の見たすべてのモデル／ハーネスはゴミのような PR 本文を作る。ここにはスキルが必要だ。どう思うか。@jdaplant・@dexhorthy への返信。自分の考えでは、PR が双方向ドアなら（いつでも戻れるなら）、マージ後にレビューしても問題ない。自分宛ての返信（個別ページタイトルは @dexhorthy 宛てのみ）。「さあオタクたち、これだ」と github.com カード（mattpocock/skills の PR #1092「Add the pr skill (in-progress)」）を添える（/pr スキルの提案への自己返信）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-pr-skill-proposal-human-review-2026-09-17, x-two-way-door-pr-review-after-merge-2026-09-17, x-pr-skill-pr-1092-added-2026-09-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#171 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100521948786667822

### 2026-09-17: 何もテストしないグリーンテストと擬似コードの効用
- 要約: @heyjonyee・@dexhorthy への返信。実際には何もテストしていないグリーンテストを作るのはとても簡単だ。コードの高レベルな見方（擬似コード経由）が、コード変更の「なぜ」を理解する信じられないほど良い方法だった。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-green-tests-that-test-nothing-pseudocode-why-2026-09-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100574289393004839

### 2026-09-18: コース計画はノートカードとペンと紙で
- 要約: 数週間、AI をコース計画にうまく使おうとしてきた。今日は新しい方法を試した。ノートカード、ペン、紙、はさみ。結局 AI を使わないのがかなり良いということだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-planning-notecards-pen-and-paper-2026-09-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#176 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100602713012568373

### 2026-09-18: PR のマージ危険度を一方向ドア／爆発半径で分類せよ
- 要約: ヒント: エージェントに PR のマージ危険度を分類させること。(1) 一方向ドアか双方向ドアか。一方向ドアは高価なマイグレーションを伴うか元に戻すのが難しく、徹底的なレビューが必要。双方向ドアは簡単に戻せる。(2) 爆発半径は何か。うまくいかなかったらどれだけ悪いか。爆発半径が大きければより綿密なレビューを。これにより貴重なレビュー時間を本当に必要なところに当てられる。画像1枚（「Merge Danger」の分類例スクリーンショット）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-classify-pr-merge-danger-one-way-door-blast-radius-2026-09-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100895593618907402

### 2026-09-18: コーディング規約は実装者から隠しレビューで直す
- 要約: 来週木曜日の @aiDotEngineer Paris での自分の講演からの実際のスライド。人々は、実装者エージェントがコーディング規約も適用すべきだという狂った考えを持っている。解決策は、コーディング規約を実装者エージェントから隠し、レビューで修正することだ。画像1枚（スライド「Automated Review / Stop Trying To One-Shot Good Code」）（編集済み投稿で X 画面の表示時刻で記録）。@JulienVallini・@aiDotEngineer への返信。いや、実装者はすでに要求で過負荷だ。コーディング規約もやらせるよう頼めば、もっと悪い出力になる。@JulienVallini・@aiDotEngineer への返信。そうだ、実装者エージェントはテスト／リンターで制約する。だが自動チェックは嘘をつくことがあるので、ごまかしたり下手なテスト設計をしたりするのを止めるための追加の層が上に必要だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-hide-coding-standards-from-implementer-slide-2026-09-18, x-implementer-already-overloaded-2026-09-18, x-automated-checks-can-lie-extra-layer-2026-09-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#170 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100928387753635892

### 2026-09-19: 実装者は過負荷、レビュアーは過小負荷
- 要約: @0xMartj・@aiDotEngineer への返信。あなたの実装者エージェントは過負荷で、レビューエージェントは過小負荷だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-implementer-overloaded-reviewer-underloaded-2026-09-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100963340549800384

### 2026-09-19: チケットは実装直前に、仕様は長く残す
- 要約: @BiedermannMarco への返信。(1) チケットは実装の直前に作るべきだ。仕様はもっと長く残しておけて、実装の詳細も少ない。(2) 新しい /pr スキルを使え。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tickets-just-in-time-specs-linger-2026-09-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2100970119908184332

### 2026-09-19: ペンと紙の続報：カメがウサギに勝つ場面
- 要約: 自分宛ての返信。コース計画についての追加の考え。エージェントに手伝わせてコースの一節を計画するのは本当に難しく感じられた。エージェントは無関係な質問で気を散らし、結論を急ぎすぎ、複雑な資産を速く作りすぎ、自分の思考をコメントで溺れさせ、制御不能に感じた。ペンと紙では完全に制御できていると感じ、ゆっくりだが着実に進み、媒体の遅さのおかげで人間の速度で決断できた。AI は出力全体を一度に見渡す必要がある場面（ある箇所の変更が全体に波及する場面）では自分には合わないようだ。ある種のものについては、ウサギよりカメが勝つ（自分の9月18日の「ノートカード」の投稿を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-planning-pen-and-paper-tortoise-beats-hare-2026-09-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#176 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2101303255397494867

### 2026-09-21: AI 以前のコードベース設計テクニックのうち今も効くもの
- 要約: AI 以前の時代のコードベース設計テクニックのうち、どれが今もエージェントの役に立つか。深いモジュール、アダプター／シームなど。新しいコースの「コードベース設計」の部分を書いており、確実に仕上げたい。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-codebase-design-techniques-that-still-help-agents-2026-09-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2101960323435504080

### 2026-09-21: /code-review はリンターが触れないものを見て、仕様とも照合する
- 要約: @sebastienlorber・@JulienVallini・@aiDotEngineer への返信。いや、どのテクニックを使うか、モジュールをどう構成するか、元の仕様に適合しているかといった、リンターが触れられないものだ（/code-review が見るものについて）。@VanTanev・@aiDotEngineer への返信。/code-review には組み込みの良いものがある。例えば Martin Fowler のコードスメルのいくつかだ。さらに /code-review は仕様レビューも行い、最初に提案されたものと照合してチェックする。@VanTanev・@aiDotEngineer への返信。自分の考えでは、すべての PR には自動化された /code-review チェックを付けるべきだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-code-review-checks-what-linters-cant-touch-2026-09-21, x-code-review-built-ins-fowler-smells-spec-review-2026-09-21, x-every-pr-automated-code-review-check-2026-09-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2101983422793011451

### 2026-09-21: DDD はユビキタス言語までで十分、それがエージェントと絶大に効く
- 要約: @VedaAtharva への返信。自分の考えでは、DDD ではユビキタス言語までで十分であり、ランタイムのものまでは必要ない。自分宛ての返信（個別ページタイトルは @VedaAtharva 宛てのみ）。とはいえ、ユビキタス言語はエージェントと使うと信じられないほど素晴らしい。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ddd-ubiquitous-language-is-far-enough-2026-09-21, x-ubiquitous-language-incredible-with-agents-2026-09-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#121 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102013485945069612

### 2026-09-22: 同語反復のテストは無し
- 要約: 同語反復のテストは無し（@dexhorthy の9月20日の投稿を引用。個別ページの本文表示はカタロニア語への自動翻訳で表示されたが、タイトル（英語原文）を採用した）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-no-tautological-tests-2026-09-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102088071244054697

### 2026-09-22: 指示は実装者でなくレビュアーへ、自動 /code-review の実例
- 要約: @lukebsilver への返信。この指示は実装者ではなくレビュアーに入れろ。@VanTanev・@aiDotEngineer への返信。本文はリンクのみ（github.com カード：mattpocock/course-video-manager の agent-review.yml）。自動化された /code-review チェックのセットアップ例として自分のリポジトリのワークフローへのリンクを共有する返信。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-put-instructions-in-reviewer-not-implementer-2026-09-22, x-automated-code-review-workflow-agent-review-yml-2026-09-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#170 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102122113700131042

### 2026-09-23: vibe-coded コードベースの救済が次コースの大きな部分
- 要約: パニック状態の開発者からよく聞く話: 「vibe-coded なコードベースを引き継いだ。どう救えばいいか」。次のコースの大きな部分でこれに取り組む: モジュールの深化、ドメイン言語の確立、テスト容易性の向上、ADR による非自明なコードの説明、自動化されたコード移行。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-rescuing-vibe-coded-codebases-next-course-2026-09-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102449695545012581

### 2026-09-23: より大きな単位のテストと、深いモジュールの多面的価値
- 要約: 概ね正しいが、「unit」が「最小可能な単位」を意味すると仮定している。より大きな単位のテストは常により良い実践だった（構造変化に敏感になりにくい）。だから「死に体」ではなく、ソフトウェアの基礎が戻ってきただけだ（@nateberkopec の9月23日の投稿を引用）。@nateberkopec への返信。深いモジュールからは「チャーンの減少」以上の価値が得られる。コードベースをナビゲートしやすく、モジュール内に情報を隠しやすく、人間がレビューしない「ブラックボックス」を作りやすく、局所性が高まるのでエージェントの成功率が上がる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-larger-unit-tests-fundamentals-returning-2026-09-23, x-deep-modules-navigability-locality-agent-success-2026-09-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102716664857207032

### 2026-09-23: モデルのリリースを気にするな、ハーネスと環境に集中せよ
- 要約: 自分宛ての返信。モデルのリリースをそんなに気にするのはやめろ。ハーネスと、エージェントが動作する環境の改善に集中しろ。そうすれば自分がはるかに先を行っていることに気づくだろう。@CognitiveTake への返信。つまり、モデルがいつリリースされるかは気にしない。モデルの最適化（ミニマックス化）について考えていない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-stop-caring-about-model-releases-harness-environment-2026-09-23, x-dont-care-when-models-release-2026-09-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#177 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102757952180686945

### 2026-09-24: ハーネスと環境は自分の制御下にあるからこそ気にかける
- 要約: @CognitiveTake への返信。新しいモデルがあるのは良いことだ。だが人々は、新しいモデルがあればハーネスやコードベースを気にしなくてよいかのように振る舞う。両方を気にかけるべきだが、ハーネスと環境の方をもっと気にかけるべきだ。それは自分の制御下にあるからだ。@jonnygravity への返信。モデルが重要でないと言っているのではない。ほとんどの人が思っているほど重要ではないと言っているのだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-care-more-about-harness-and-environment-2026-09-24, x-models-matter-less-than-people-think-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#177 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102784581510541612

### 2026-09-24: プランモードはユーザーランドの関心事に
- 要約: @trq212 への返信。自分の考えでは、プランモードをユーザーランドの関心事にすることの方がずっと理にかなっている。人の計画の仕方はタスク・組織・人によってカスタムになる。「モード」を強制しなければ、ユーザーもメンテナーも幸せになる。殺せ。ユーザーに好きなように計画させろ（@trq212 の9月24日の投稿を引用。プランモード廃止の検討について）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-plan-mode-should-be-userland-concern-2026-09-24, x-kill-plan-mode-let-users-plan-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#18 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2102817293369508031

### 2026-09-24: v1.3 調理中：/retro・/pr・/implement-spec が卒業、競合解消スキルは削除
- 要約: v1.3 が調理中: /retro、/pr、/implement-spec が卒業し、/resolving-merge-conflicts は削除される。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-v1-3-cooking-retro-pr-implement-spec-graduate-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#172 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103038241578397823

### 2026-09-24: /implement は単一変更、/implement-spec は仕様＋チケットで巨大 PR
- 要約: @theDrewDag への返信。/implement-spec によって基本的に /implement を置き換えることになる（任意で）。@alperortac・@theDrewDag への返信。/implement は単一のコード変更のために設計されており、/implement-spec は仕様＋チケットのために設計されている。作業を並列化し、戻してマージし、最後に1つの大きな PR を作る。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-implement-spec-replaces-implement-2026-09-24, x-implement-vs-implement-spec-mega-pr-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#166 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103039107949821976

### 2026-09-24: テストには e2e と小単位の2レベルがある
- 要約: @KorNimrod への返信。テストには2つのレベルがあると考えている。e2e テストは、すべての実行中のサービスとともにアプリを真にテストするもの。テストは、より小さな単位をテストするもの。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-two-levels-of-tests-e2e-and-unit-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103063606669852777

### 2026-09-24: AI Coding Dictionary に Software Factory と Dark Factory を登録
- 要約: AI Coding Dictionary に新しい用語「Software Factory」を出荷した。今日の流行語だ。正しく使い始める時だ。自分宛ての返信。それは dark factory とは少し違う。dark factory も追加した。@giacomomasseron への返信。そうだ、彼らは「AFK」エージェントを意味するときに「Software Factory」を使う。@SkrOYC への返信。vibe coding とはコードを見ずにコードを書くことだ。Karpathy の元の定義によれば。それは Dark Factory の定義に合うように思える。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-dictionary-software-factory-term-shipped-2026-09-24, x-dictionary-dark-factory-term-added-2026-09-24, x-software-factory-means-afk-agents-2026-09-24, x-vibe-coding-fits-dark-factory-definition-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#14 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103103504567107712

### 2026-09-24: Check・Pointer・Standard の3区分
- 要約: @tkukurin への返信。Check は自動チェック、Pointer は AGENTS.md 内のナビゲーションポインタ、Standard は CODING_STANDARDS.md という3つの区分の説明。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-check-pointer-standard-three-categories-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#170 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103108890787299645

### 2026-09-24: ハーネスの評価は大組織のプラットフォームチームでない限り割に合わない
- 要約: @ammar37112 への返信。いや、自分の考えでは、ハーネスの評価は、巨大な組織のプラットフォームチームでない限り、めったに価値がない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-harness-evals-rarely-worth-it-2026-09-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103121177279606895

### 2026-09-25: バックプレッシャーはファクトリーの定義でなく自然な結果
- 要約: @dexhorthy への返信。それは理にかなっている。定義を広げるのではなく狭めている。だが自分にとってそれはファクトリーの自然な結果であって、ファクトリーを定義するものではない。つまり、ファクトリーの前からバックプレッシャーはやっていた。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-backpressure-consequence-not-definition-of-factory-2026-09-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#123 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103154224875917731

### 2026-09-25: Claude Code にモードが来れば grill モードを初日に出す
- 要約: おっと、grill モードが来る。Claude Code が shift-tab で組み込み mod 経由でカスタムモードに切り替えられるようにしたら、初日に出す。こういう Pi のような小さな追加は大好きだ（@trq212 の9月25日の投稿を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-mode-day-one-if-claude-code-ships-modes-2026-09-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103217446257578424

### 2026-09-25: Lauren Tan の講演の3点要約（ロックダウン、検証インフラ、フィーチャーマップ）
- 要約: 「これは極めて良い視聴だ」に続く長文で、Lauren Tan の講演を3点に要約する: (1) エージェントをロックダウンする（抽象化は失敗できないように設計し lint ルールが強制する。内部フレームワークでエージェントを軌道に乗せ、小さなコンテキストウィンドウでも生産的に働ける）。(2) 検証インフラを作る（エージェントを見守るか、改善の証拠を出させる。カスタム CLI への投資。アプリを最初から「factory ready」にする）。(3) フィーチャーマップ（彼女の言う「outer loop」のソフトウェアファクトリーは曖昧なバグ報告を潜在的な修正へ分解することが多く、そのために主要機能のフィーチャーマップを作った。これはコードベースのナビゲーションに不可欠なインフラであり、陳腐化の警告はあるが、新しい行動を可能にするなら価値がある）。長文のため要旨のみを記録する（@poteto の9月22日の投稿を引用。動画38分2秒）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-lauren-tan-talk-three-points-summary-2026-09-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103431302527508886

### 2026-09-26: AI Engineer Paris 講演で /retro と /pr を発表
- 要約: AI Engineer Paris で行った講演の紹介。/retro と /pr を発表し、スロップを止めることと /pr で PR をレビューしやすくすることで、組織を通る PR を速くする話をした。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ai-engineer-paris-talk-retro-pr-announced-2026-09-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103501498361798983

### 2026-09-26: /fix-one-thing の構想と「テストしすぎた」
- 要約: /fix-one-thing というスキルを作ることを考えている。CODING_STANDARDS.md を読み、コードベースの違反を見つけて修正する。PR は小さくレビューしやすく、影響範囲を小さくする。空き時間に走らせるか、1時間に1回スケジュールで走らせる。笑、テストしすぎた。画像1枚（/fix-one-thing のテストで大量の修正 PR・項目が並んだスクリーンショット）（自分の /fix-one-thing の投稿を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-fix-one-thing-skill-idea-2026-09-26, x-fix-one-thing-went-too-hard-testing-2026-09-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#174 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103506709633466648

### 2026-09-26: Lauren の動画を見た朝は出荷が多かった
- 要約: 今朝 Lauren の動画を見た。数週間で一番たくさん仕事を出した。時には相関が因果だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-watched-lauren-video-shipped-more-2026-09-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103590750617485505

### 2026-09-26: エージェントに反論の余地のない証拠を投稿させよ
- 要約: @ItayShmuelX への返信。エージェントに、修正したという反論の余地のない証拠を投稿させろ。つまり、全サービスを付けた実行中のアプリへのアクセスを与えろ。それに、間違っても影響範囲が小さく簡単に取り戻せることが合わさると、マージしやすくなる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-irrefutable-evidence-running-app-small-blast-radius-2026-09-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103601654113112276

### 2026-09-26: CODING_STANDARDS はエージェントの意味あるミスで埋める
- 要約: たくさんの人が CODING_STANDARDS.md ファイルをどう作るか聞いてくる。正しく使えば、5分ほどしか空っぽでないはずだ。エージェントが間違えた意味のあることはすべて CODING_STANDARDS に書き込め（ダークモードの実装忘れ、バリデーションルールの忘れ、間違ったフレームワークプリミティブの使用）。/retro で埋めるか、自分で修正せよ。@GustavoValverde への返信。CODING_STANDARDS の中に DESIGN_SYSTEM.md へのコンテキストポインタを持て。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-coding-standards-how-to-fill-five-minutes-2026-09-26, x-coding-standards-design-system-pointer-2026-09-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#170 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103748049906397613

### 2026-09-27: ファジーリンター：決定論 lint には複雑すぎるルールの受け皿
- 要約: これは本当に賢い。決定論的に lint するには複雑すぎて、フルスケールの知能にはもったいないと感じるルールが確かにある。useEffect を賢明に使うこと、良いコメントを残しつつ悪いコメントを殺すこと（ファジーリンター Jev について）（@MichaelThiessen の9月26日の投稿を引用）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-fuzzy-linter-rules-too-complex-for-deterministic-lint-2026-09-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#179 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103904095996088628

### 2026-09-27: アニマティクス（AI 静止画＋TTS）で撮影前に確認する
- 要約: コース作成プロセスで新しいことを試している。アニマティクス（AI 生成の静止画＋TTS 音声）で、撮影後の動画の見え方を確認する。エージェントに、撮影時と同じように演習を歩かせる。作るのは遅い（今は逐次的）が、非常に高忠実度で、撮影時にしか表面化しない問題を洗い出すのに素晴らしい。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-animatics-course-creation-ai-stills-tts-2026-09-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#178 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2103946189112586352

### 2026-09-29: TypeScript の型で正確な文字列長を強制する
- 要約: @danfrydev への返信。C と D には & {} が不要のようだ（TypeScript の型で正確な文字列長を強制する話）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-typescript-type-level-exact-string-length-2026-09-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2104658897969500344

### 2026-09-30: トップ3のスキル制作者は poteto、dexhorthy、emilkowalski
- 要約: 自分のトップ3のスキル制作者: @poteto、@dexhorthy、@emilkowalski。彼らのスキルを読むといつもたくさん学ぶ（9月30日窓の両ロードで現れず、スレッド経由で回収した）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-top-three-skill-makers-poteto-dex-emil-2026-09-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105022638368403658

### 2026-09-30: Effect は非同期バックエンド関数の受け皿として何にでも
- 要約: @stolinski への返信。基本的に何でも。自分は React Router と使っている。非同期のバックエンド関数を見たらいつでも Effect で埋められる（Effect を使うのに最適なフルスタックスタックへの回答。窓で現れずスレッド経由で回収した）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-effect-for-async-backend-react-router-2026-09-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105035085800226849

### 2026-09-30: Opus が作るアニマティクスと「ビート」の渡し方
- 要約: Opus 5.5 が自分のためにアニマティクスを作ってくれている。撮影予定の動画の下書き版だ。実際のレッスンを歩き、学習者が見るべきものの静止画を作り、TTS でナレーションする。動画の計画に途方もなく役立つ（2倍速で見てほしい、ゆっくり話すので）。メディアあり（動画。長さは窓表示の「長さ: 8分31秒」を採用）。@zuhayr_dev への返信。ヒットしてほしい「ビート」の緩いリストを渡す。それを計画するのに長い時間がかかる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-opus-making-animatics-video-planning-2026-09-30, x-animatics-loose-list-of-beats-2026-09-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#178 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105212971307667862

### 2026-09-30: 自分のスキルを永遠に使ってもらう動機はゼロ
- 要約: @joesadoski・@poteto への返信。あなたの旅の一部になれて嬉しい。自分の実際のスキルをキャリアの残りずっと使ってもらう動機はゼロだ。スキルを使うことが価値ある学習体験であってほしいだけだ（自分のスキルをアンインストールして Lauren のスキルを入れたという投稿への返信）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-zero-incentive-to-use-my-skills-forever-2026-09-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105224496864981450

### 2026-09-30: 公開リポジトリ course-video-manager へのリンク回答
- 要約: @6catsinacoat・@stolinski への返信。本文なし、リンクのみ（github.com/mattpocock/course-video-manager カード。公開リポジトリを教えてほしいという質問への回答）。リンクあり。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-video-manager-repo-pointer-2026-09-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 9 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ18）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105263302011961846

### 2026-10-01: 良いスキルの3条件
- 要約: @davekiss・@poteto・@dexhorthy・@emilkowalski への返信。彼らのスキルが良い理由は3点: 機能する新しく簡潔なアイデアを含むこと、味のあるコードと出力を作ること、手書きでよく整理されている感じがすること。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-good-skills-three-qualities-2026-10-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105329608115859622

### 2026-10-01: Effect はエージェントと使うと非常に相性が良い
- 要約: @EffectTS_ の Effect v4 リリース告知を引用。Effect はエージェントと使うと非常に良い。型付きエラー／依存関係が型チェックを強化し、DI が良いコードベース設計を容易にし、あらゆるものに組み込みがありエージェントの創造性が不要。非フロントエンドの TS にとって大きな利点。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-effect-great-with-agents-2026-10-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105547727275003919

### 2026-10-01: プロンプト・オブ・ザ・デイ: /codebase-design と削除テスト
- 要約: mattpocock/skills 今日のプロンプト: /codebase-design。リポジトリの浅いモジュールを見て削除テストを適用し、削除候補を探せ。不必要な抽象化を殺すのに役立つ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-codebase-design-deletion-test-2026-10-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105563604384915639

### 2026-10-01: 自分は自動 eval を書かずユーザーの声を聞く
- 要約: @ArielSh への返信。自分は eval を書かない。モデルプロバイダー分のトークンを eval に投げる余裕がなく、書けば時間の95%を維持に費やしスキル作成や出荷ができない。eval はシステムに大量のデータを流すだけで実際の利用と似ており、事前に模倣するよりユーザーのフィードバックに耳を傾ける方がよい。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-does-not-write-evals-listens-to-users-2026-10-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105573381265301884

### 2026-10-01: コードベースの一貫性は前例のコピーで決まる
- 要約: 2020年の自分は「このコードはひどい、ついでに直そう」、2026年の Claude は「コードベースの一貫性のためリポジトリの先行事例をコピーさせてくれ」（編集済み投稿、X 画面の表示時刻で記録）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-codebase-consistency-precedent-copying-2026-10-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105626588024815663

### 2026-10-01: 意図を5語で言い直させる実践を始めた
- 要約: @poteto の9月29日の投稿を引用。これをやり始めた。口述で自分が何を言ったか半分しか覚えていないときに非常に役立つ。自分は5語版が好み: 続ける前に自分の意図を言い直せ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-restate-intent-five-words-2026-10-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105628270930845990

### 2026-10-01: エージェントには戦略家と運転手が要る
- 要約: @sergical への返信。エージェントは戦術的プログラミングは得意だが戦略的変更を自ら開始する意欲はない。だから駆動する戦略家が必要で、ソフトウェアファクトリーは持てるが明かりを点け続けなければならない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-need-strategist-driver-2026-10-01
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105628971635277837

### 2026-10-02: 環境とアクセスの差がモデルの差を上回る
- 要約: A: デバッグ可能／クリック可能な開発サーバーにアクセスできるエージェント、B: それがないエージェント。A と B の違いはほとんどのモデル間の違いより大きい。エージェントが動作する環境を修正せよ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-environment-access-beats-model-differences-2026-10-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#177 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105740664973775163

### 2026-10-02: GitHub Actions は最も簡単なソフトウェアファクトリー
- 要約: GitHub Actions はソフトウェアファクトリーを始める超簡単な方法: 公開リポジトリ向けに実質無料のサンドボックス、ログインは既にある、作業単位のチケットを Issue として作る、ラベルでアクションを起動して PR を作る、アクションがラベルを適用してループを作る、日次ジョブ用の cron、何が悪かったかを見るシンプルなオブザーバビリティ。自分のインフラで構築する前に遊ぶのに最適。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-github-actions-easiest-software-factory-2026-10-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105947776236376475

### 2026-10-02: プロンプト・オブ・ザ・デイ: /retro でナビゲーション改善とトークン節約
- 要約: 今日のプロンプト: /retro。直近10件のコーディングエージェントセッションを読み、リポジトリをナビゲートしやすくする方法を見つけろ。エージェントが関連情報を見つけるのに時間がかかりすぎる場所や古いドキュメントに頼る場所を見つけろ。ナビゲーションのしやすさの改善はトークンを節約する過小評価された方法だ（編集済み投稿、X 画面の表示時刻で記録）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-retro-navigation-token-saving-2026-10-02
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#173 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2105951409887949107

### 2026-10-04: 抽象化についてのホットテイク
- 要約: @poteto との会話からのホットテイク: AI の時代にはより多くの抽象化を使うべきだ。厳しい lint ルールと組み合わせるとエージェントの設計空間を減らし良い決定だけに制約できる。高レバレッジの抽象化はトークン効率が良い。悪い抽象化の巻き戻しはエージェントでは安い。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-more-abstractions-hot-take-2026-10-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2106425743479546343

### 2026-10-04: スキル v1.3 を本日出荷
- 要約: 人気の要望により今日スキルの v1.3 を出荷する。/retro の hype が大きすぎて出荷しないわけにはいかない。ドキュメント・動画・告知は月曜日（github.com カード「Release v1.3.1 · mattpocock/skills」）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-shipping-v1-3-today-2026-10-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#172 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2106729173511188654

### 2026-10-04: v1.3 リリース前にスキルを再確認するプロンプト
- 要約: 今日のプロンプト: v1.3 リリースのために mattpocock/skills を再チェックせよ、CONTEXT.md を GLOSSARY.md に改名せよ、/setup-matt-pocock-skills の要変更点を確認せよ、自分のリポジトリのスキルと Matt のものとを diff せよ、直近25セッションをスキャンして自分のスキル利用を把握し、このリリースがワークフローをどう改善しうるか推奨せよ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-recheck-skills-v1-3-release-2026-10-04
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2106730768789602313

### 2026-10-05: 基本は再発明ではなく再強調
- 要約: @Dr_Gingerballs への返信。もちろん再発明ではなく再強調だ。「ソフトウェアエンジニアリングは死んだ」という世界で、ソフトウェアの基礎がエージェントからより良いパフォーマンスを引き出せるという考えは言う価値がある。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-fundamentals-reemphasis-not-reinvention-2026-10-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107012955355095464

### 2026-10-05: /retro が Main Flow に入り、PR コメント起点のプロンプトを共有
- 要約: /retro を自分のスキルの「メインフロー」に追加した、それほど重要だと考えている。成功したエージェントセッションに対して実行しても、エージェントが戦っている非効率性や回避策が見つかることがある。リンクあり。今日のプロンプト: /retro。チームからアクセスできるだけ多くの GitHub PR レビューコメントを見て、CODING_STANDARDS.md の更新案を作成せよ（必要に応じて複数ファイルに分割）。PR コメントが今後のコードに反映されるようにする。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-retro-added-to-main-flow-2026-10-05, x-prompt-retro-pr-comments-coding-standards-2026-10-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#173 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107037429324513535

### 2026-10-05: AI クラッシュコースを出荷し、今後のコホートは上級編へ
- 要約: AI Coding Crash Course（主に初心者／中級者向け）を出荷したことで、今後のコホートはかなり高度で深いものになる。DDD・シナリオテスト・言語の研ぎ澄ましについて11分の /grill-with-docs セッションを録画したばかりだ、とても良い。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-crash-course-shipped-future-cohorts-advanced-2026-10-05
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107109226011398350

### 2026-10-06: スキルは自分の仕事に特化させるほど価値が出る
- 要約: 自分の見解では、自分のスキルを自分の仕事に合わせて専門化すべきだ。つまり /grill-me を拡張して: (1) プロダクトデザインの高い基準を自分に課す、(2) セキュリティへの影響について調査する、(3) /show-me を使ってコードをプレビューする。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-specialise-skills-to-your-work-2026-10-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107376343537385946

### 2026-10-06: プロンプト・オブ・ザ・デイ: /writing-for-agents で AGENTS.md を全面改訂
- 要約: 今日のプロンプト: /writing-for-agents。自分の AGENTS.md はひどい混乱だ。no-op を除去し、プログレッシブディスクロージャーを使い、指示を CODING_STANDARDS.md に移す一連の再構築を提案せよ。作業を3つのサブエージェントに適用し、それぞれ前のものより過激にし、単一の PR を作れ。AGENTS.md はトークン非効率の最も一般的な原因だ、このプロンプトはそれを完全に殺す。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-writing-for-agents-agents-md-overhaul-2026-10-06
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107433940638457866

### 2026-10-07: chief of staff がプロジェクト横断の単一窓口になる
- 要約: 「おそらく何でもない」という短文に /chief-of-staff スキルの更新画面のスクリーンショット。画像内の要旨: 繰り返す失敗を防ぐ3つの修正（リスクの高い場当たりコマンドを置き換える制約付き git stack ツール、セッション照合の当て推量を止める filming log、filler コミットと CVM ドリフトの清理（クリーンアップ））を特定し、可逆で他が依存する stack ツールから背景エージェント PR として着手。自分宛ての返信。プロジェクト全体の単一の連絡先があるのは本当に素晴らしい。すべてを背景エージェントで実行するので常時利用可能で、起きていることをすべて把握し、自分よりワークストリームをよく追跡できる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-chief-of-staff-update-screenshot-2026-10-07, x-chief-of-staff-single-point-of-contact-2026-10-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#193 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107528718121869448

### 2026-10-07: ADR は決定の身体化された見方
- 要約: @thdxr への返信。ADR はそのためのものだ。コードは下されたすべての決定の具現化されたビューだ。決定を追跡しなければエージェントが元に戻してしまう。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-adr-embodied-view-of-decisions-2026-10-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107560148243812772

### 2026-10-07: 物語の8段階と「ソフトウェアエンジニアリングは死んでいない」
- 要約: 8段階の物語: AI が自分の仕事を自分より上手くできる→ソフトウェアエンジニアリングは死んだ→好きなだけ slop を vibe code できる→うまくいっていない、モデルはみんなひどい→エージェントを制約したらどうか、拘束衣に入れたら→結果はかなり良い、どうやって深めるか→ソフトウェアエンジニアリングの本を12冊注文→ソフトウェアエンジニアリングは生きている。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-eight-stage-narrative-software-engineering-alive-2026-10-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107749763789578692

### 2026-10-07: エージェントを戦略的にするには明確な目標だけ
- 要約: エージェントを戦略的にするには明確な目標だけが必要だと気づき始めている。データさえあれば何でも hill climb できるが、どこへ向かうかを知る必要がある。目標の定義を助ける /the-ideal-codebase スキルを作る必要があると感じる。そうすればエージェントに方向を選ばせ、ひたすら改善させ続けられる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ideal-codebase-skill-clear-goals-2026-10-07
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107820205816565975

### 2026-10-08: エージェントは戦略的プログラミングが上手い
- 要約: 今日のホットテイク（動画4:01）: エージェントは実際には戦略的プログラミングが非常に上手い。ただそれを気にかけるよう RL されていないだけだ。エージェントに自分のコードベースを気にかけるよう言えばよい。しかし実際は多くの人はコードが動けばコードベースをあまり気にしない。これは変わらなければならない。コードを気にかけて、エージェントにもそう言え。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-agents-strategic-need-to-care-2026-10-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2107864881508540874

### 2026-10-08: 「公式」ベンチマークの1ポイント誇張への批判
- 要約: @kunchenguid への返信。「公式」という言い回しは本当に気に障る。単一の1ポイントのベンチマーク差から公式の証明を主張するのは大きな誇張だ。短期的な利益のために長期的なコードベースの健全性を犠牲にするのは狂っている。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-official-benchmark-claim-exaggeration-2026-10-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108156685785194532

### 2026-10-08: テストの質はモジュール設計で決まり、TDD 論は冷静に
- 要約: @Adiiizi・@kunchenguid への返信。テストの品質はコードベースのモジュール設計に依存する。良いコードベースほど良いテストができる。より大きな単位でテストし、依存関係チェッカーでその単位を強制すべきだ。同語反復的なテストは害だが、すべてを禁止するのは間違った考えだ。@kanesoko・@kunchenguid への返信。「テストは良いか」と「TDD は良いか」という質問には違いがある。明示的な実践としての TDD には冷め始めているが、テストは依然として良いと思う。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-test-quality-depends-on-module-design-2026-10-08, x-tests-good-tdd-practice-cooling-2026-10-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108159719189692635

### 2026-10-08: プロンプト・オブ・ザ・デイ: /wait-what で散らかった質問を集める
- 要約: 今日のプロンプト: /wait-what、君は私にどんな質問があったか。エージェントが何時間も独りで進み、コンテキストウィンドウのあちこちにランダムな質問が散らばっているときに最適だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-wait-what-scattered-questions-2026-10-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108175792945676313

### 2026-10-08: モデルはスキルを使うことも上手くなっている
- 要約: 「モデルが良くなっている、スキルは不要だ」――モデルはスキルを使うことも上手くなっていると言ったらどうだろう。良いスキルはモデルに何を気にかけるかを伝え、あとは邪魔をしない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-models-better-at-using-skills-2026-10-08
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108186533303898293

### 2026-10-09: /grill か /wayfinder かの判断フローチャート
- 要約: /grill-with-docs か /wayfinder か、それともワンショットでコードを書くか。diff が小さければ grill するな（コストはほぼゼロになる）。/wayfinder から始めるな（計画とチケットを作ったのに不要だったと気づく失敗モードがある）。期待される diff が中〜大なら常に /grill-with-docs から始め、計画が手に負えなくなったら「/wayfinder let's turn this into a map」と言えばよい（画像はフローチャート）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-or-wayfinder-decision-flowchart-2026-10-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108216899439894574

### 2026-10-09: エージェントが苦戦したらスキルを書く合図
- 要約: @Adiiizi・@kunchenguid への返信。この発言は、私たちにはエージェントを改善する力がない、あるいはモデルがエージェントの能力の唯一の決定要因だということを意味する。エージェントが何かを下手にやっているのを見たら、それを助けるスキルを書く。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-write-a-skill-when-agent-struggles-2026-10-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108220279352905837

### 2026-10-09: ベンチマーク懐疑論: 決定論的指標で測れ
- 要約: @kunchenguid への返信。このもっと控えめな枠組みの方がずっと好きだ。データを集める必要があることには同意するが、人々は逸話的データをふわふわしすぎて確固たる数字を与えないからと退ける。それは不誠実なベンチマークを作る気のある人々に優位を与える。君が不誠実だと言っているわけではないが、こうしたインセンティブがあるためベンチマーク自体を避ける。テストカバレッジ／ミュータントの数が有用な決定論的指標になるはずだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-benchmark-skepticism-deterministic-metrics-2026-10-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108238697539805304

### 2026-10-09: Anthropic へのプラグインキャッシュ版数固定の要望
- 要約: Anthropic の誰かに mattpocock/skills のキャッシュされたバージョンを上げてもらえないか。誰かが手動でプラグインバージョンを更新する必要があるようだ。自分のユーザーは全員 v1.2 に留まっている。ついでにこのプロセスをもっと自動化できないか（github.com カード、claude-plugins-official の Issue #6360）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-anthropic-plugin-cache-version-request-2026-10-09
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108273349847810479

### 2026-10-10: /retro の推薦はカスタムツールを優先する
- 要約: /retro に繰り返しタスクをカスタムツール（CLI＋スキル）に変える推奨を追加することを検討している。@poteto と話して、エージェントが自分が所有・管理するスクリプトにタスクを委譲する力に気づいた。トークンが少なくなりハルシネーションも少なくなる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-retro-recommendation-custom-tools-2026-10-10
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#173 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108882450617074039

### 2026-10-11: 戦術的トルネード（Ousterhout の引用）
- 要約: John Ousterhout『A Philosophy of Software Design』（2018）から tactical tornado（戦術的竜巻）の引用を2段落紹介し、見覚えがないかと問いかける。戦術的竜巻は他人より遥かに速くコードを量産するが完全に戦術的に働き、一部の組織では管理職が英雄扱いするが破壊の跡を残す（編集済み投稿、X 画面の表示時刻で記録）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-tactical-tornado-ousterhout-quote-2026-10-11
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#137 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2108985674657362080

### 2026-10-12: chief of staff の OBS 代替の検証
- 要約: Opus と週末を楽しく過ごしている。実験的な /chief-of-staff スキルが OBS を自作のビデオレコーダーに置き換えようとしている。並列のレイテンシ比較を実行中で、自分に6つの手順（自分が作った動画を自分の電話にダウンロードする、それを立ててカメラに見せる、マイクを向ける、画面を記録しながら音を同時再生する、利用可能なすべての入力のレイテンシをチェックする、OBS と自分のセットアップと比較する）を頼んできた。実に狂ったレベルの検証で大好きだ。自分で開発していたらここまで徹底しなかっただろう。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-chief-of-staff-obs-replacement-verification-2026-10-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#193 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2109314001704194090

### 2026-10-12: 悪いテストはエージェントでなくコードベースを責めよ
- 要約: 悪いテストを書いたエージェントを責めるな。悪いテストを書くことを許したコードベースを責めよ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-blame-codebase-not-agent-bad-tests-2026-10-12
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2109589900706083024

### 2026-10-13: 防衛線は引けるが悪コードを不可能にはできない
- 要約: @atpaawej への返信。悪いコードを不可能にすることはできないが、防衛線（自動チェック、自動レビュー、人間によるレビュー）を設けることはできる（aicodingdictionary.com カード付き）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-defense-lines-not-impossibility-2026-10-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2109670047740502438

### 2026-10-13: GLOSSARY.md の使用感を尋ねた
- 要約: /grill-with-docs の GLOSSARY.md を使っている人たちにどう感じているか尋ねる。個人的には用語集に注ぐ労力が増えるほど生産性が高く感じられ、エージェントが自分の言語を話すのは温かく心地よい感覚だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-glossary-md-productivity-feeling-2026-10-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#183 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2109735647267430497

### 2026-10-13: 悪いテストを直す18の間違い
- 要約: 犯しがちな間違い18項目のリスト: 努力レベルが高すぎる、スキルが長すぎる、作業開始前に整合させていない、整合させすぎ・強すぎ、自動チェックが緩すぎる、カスタムツールがトークン非効率、自動レビューが足りない、過去のコーディングセッションのレビューをしていない、人間レビューが多すぎる、プロトタイプの vibe coding が足りない、エージェントが自分の作業を検証できない、エージェントのベビーシッターをしすぎている、グローバルステアリングファイルが過負荷、コードベースがナビゲートしにくい、共有言語を構築していない、コードベースのアーキテクチャが悪いテストの記述を許している、戦略的に考えていない、十分に考えていない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-eighteen-mistakes-list-2026-10-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2109973273924579720

### 2026-10-13: 悪いテストの直し方はアーキテクチャに行き着く
- 要約: @coskar4422 への返信。4つの助言: コードを深いモジュールに引き込む、テストはモジュールのインターフェースだけをテストするよう強制する（dependency-cruiser 等）、自動レビューにテストを上に押し上げるよう指示する、/improve-codebase-architecture を使ってテストを深いモジュールへ移す。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-four-ways-fix-bad-tests-architecture-2026-10-13
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2109974442302480670

### 2026-10-14: スキルの eval は分類器より難しい
- 要約: @Douglance・@acoyfellow への返信。evals を使ってもスキルの変更が結果を改善したかどうかは分からない。スキルに対する evals は分類器に対するものよりずっと難しい。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skill-evals-harder-than-classifier-2026-10-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2110085145143169220

### 2026-10-14: /implement-spec のコンパクション耐性
- 要約: @DigitalAnalog9 への返信。そう、それが /implement-spec の危険性で問題に内在するものだ。だが正直あまり心配しなくてよい。オーケストレーターのタスクはかなり単純なので compact してもかなり安全だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-implement-spec-compaction-safety-2026-10-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2110113782894678335

### 2026-10-14: GRILL.md の提案と grill 系の簡素化計画
- 要約: /grill-me の動作をカスタマイズする GRILL.md ファイルの追加を検討している。利点: (1) /grill-with-docs が不要になる（GRILL.md に domain-modeling スキルの起動を書いて /grill-me を使う）、(2) 計画時に何を気にするか／何を聞かれるかをカスタマイズできる、(3) 一つずつ grill されるかまとめて grill されるかを選べる。人々はスキル自体を編集することに非常に消極的なのでこれは理にかなっている。@JaeTask への返信。むしろ物事を単純にする: /grilling は削除されて /grill-me に統合され、/grill-with-docs は削除され、GRILL.md は何のためのものか自明で /setup-matt-pocock-skills でセットアップされる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-md-proposal-2026-10-14, x-grill-family-simplification-plan-2026-10-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#182 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2110271202740560215

### 2026-10-14: スキルはインターフェースではない
- 要約: @JaeTask への返信。スキルはインターフェースではない。実際の実行ベースの API より制約が少ない。自分のマシンにインストールするブログ記事にすぎない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-are-not-interfaces-2026-10-14
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2110359114492871063

### 2026-10-15: スキルはプロセスを楽にするもの
- 要約: 優れたプロセスに従っている場合にエージェントスキルは必要か？もちろん不要だ。ただスキルがあるとそのプロセスに従いやすくなる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-make-process-easier-2026-10-15
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2110400432132530260

### 2026-10-16: 状態機械はプログラムを劇的に堅牢にする
- 要約: エージェントにステートマシンを作らせることに中毒になっている。エージェントがステートマシン（あるいは reducer）を作ったのを見るたびに堅牢性が大きく上がるのを感じ、今後の更新は些細でテスト可能になることが分かる。フロントエンドにはお勧めだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-state-machines-robustness-2026-10-16
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#184 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2110818314499072493

### 2026-10-17: 一方通行ドアには文脈が要り、双方向ドアは自動マージ
- 要約: @thorstenball への返信。いくつかの変更は一方通行のドアだ。リポジトリを膨らませることなく変更の理由のより豊かな文脈を添付すること。コードだけでなくプロセスのレビューにも素晴らしい。だが自分の PR のほとんどは自動マージされる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-one-way-doors-context-auto-merge-2026-10-17
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#187 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2111167136852824519

### 2026-10-18: プロンプト・オブ・ザ・デイ: pre-commit フックで巨大ファイルを止める
- 要約: 今日のプロンプト: 5,000トークン以上のファイルを防ぐ pre-commit hook を作れ。トークン＝バイト数÷4。ステージされたファイルだけに実行し、ロックファイルやコード生成物のようなエージェントが書いたのではないファイルは無視し、エラーメッセージにファイルを分割する方法の明示的な指示を入れよ。コードベースへの最も単純な投資で、とても良い。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-pre-commit-hook-file-size-2026-10-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2111708560715292675

### 2026-10-18: evals と observability の定義
- 要約: @MichaelThiessen への返信。evals はベンチマークのようなものだ。時間とともに持続する静的なテストの集合だ。オブザーバビリティとはライブシステム（コードベース＋ハーネス）の採点を意味する。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-evals-vs-observability-definition-2026-10-18
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#185 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2111819943473766889

### 2026-10-19: 個人的 LLM wiki は事業インフラ
- 要約: 自身の7月10日の wiki 投稿を引用。3か月で個人 wiki が事業の重要インフラになった。ベンダーの記憶への依存はロックインの元。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-personal-wiki-business-infrastructure-2026-10-19
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#175 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2112131671097020895

### 2026-10-20: 静的テストスイートは古くなり価値が反転する
- 要約: @fashy・@MichaelThiessen への返信。静的なテスト群は有用と思えない。良いコードベースは成長し続けるので、3か月前（あるいは1か月前）の版を対象とするテストは要らない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-static-test-suites-age-out-2026-10-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2112537995752423853

### 2026-10-20: 無料コンテンツで夢の仕事を作る事業モデル
- 要約: @theo の同日の投稿を引用。自分のビジネスモデルは「無料コンテンツで夢の仕事を得て、その仕事で有料コンテンツを買う」。借金して買うな、無料のものを徹底的に使え。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-business-model-free-content-dream-job-2026-10-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#188 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2112549581493788684

### 2026-10-20: コース素材は YouTube に置かない
- 要約: @AntonThomsenSE への返信。コース内容の90%が YouTube で無料という主張は正しくない。動画素材は0%同じで、有料の人には本当に新しい素材が届くよう気を使っている。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-course-material-not-on-youtube-2026-10-20
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2112552876740575565

### 2026-10-21: 本物のプログラマーになる3ステップ
- 要約: 実際のプログラマになる3段階（個人用→社内用→公開用）。公開用を作る前に実際の利用者に使ってもらうことが大事。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-three-steps-real-programmer-2026-10-21
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2112880319934165307

### 2026-10-22: プロンプト・オブ・ザ・デイ: /software-factory と PR #1316
- 要約: 今日のプロンプト: /grill-me で /software-factory が役立つかを見極め、必要なインフラをブレインストーミングする（github.com カード、mattpocock/skills PR #1316「software-factory: glossary skill」）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-software-factory-grill-2026-10-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113196247964074322

### 2026-10-22: 仕様でなくコードが宇宙の中心
- 要約: コードこそが宇宙の中心であるべきで、仕様ではない（仕様駆動開発の流行への反論）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-code-not-spec-center-of-universe-2026-10-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113264229453033684

### 2026-10-22: /grill-me は一度に1問だけ聞く
- 要約: 自分でもまだ時々 /grill-me を一問一答で使う。特に何を作るか本当に分からず問題が大きく未定義で、一度の Q&A で全く違う方向に進みうる場合に。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-grill-me-one-question-at-a-time-2026-10-22
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#10 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113278944594325761

### 2026-10-23: SDD はセマンティック拡散への対処
- 要約: 仕様駆動開発（SDD）をどう定義するか。SDD はセマンティック・ディフュージョンに大きく侵されており、まともな定義に引き戻そう。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-sdd-semantic-diffusion-definition-2026-10-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113309036984795237

### 2026-10-23: 自作の実績を列挙して答えた
- 要約: @giffboake への返信。自作物（個人用ビデオエディタ course-video-manager、OSS、XState コアチーム）を列挙。教えることを専業にして4年間は公開ソフトを作っていない。人身攻撃は反論のしようがない。リンクあり。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-own-works-credentials-reply-2026-10-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113312308050972941

### 2026-10-23: 教える仕事を選んだ理由の擁護
- 要約: @giffboake への返信。資格攻撃への長文の返答。雇われて出荷することもできたが、若い家族との柔軟な時間のため高額オファーを断ってきた。教師として良くなるのは教えることだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-teaching-career-choice-defense-2026-10-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113314825208037454

### 2026-10-23: TypeScript のコンテンツマッパー
- 要約: @typescript の10月21日の TypeScript 7.1 Beta 告知を引用。コンテンツマッパー（非 TS ファイルから型を抽出し tsc --runExternalCode で型推論を得る）の興奮を説明。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-typescript-content-mappers-2026-10-23
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113507665733197892

### 2026-10-24: スキルはスター30万・インストール約3,000万回
- 要約: mattpocock/skills の30万スターと約3,000万インストールへの感謝。2027年の大きな計画を示唆（画像あり）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-300k-stars-30m-installs-2026-10-24
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#190 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2113920252593786989

### 2026-10-25: 自ペースコースが収入の98%を占める
- 要約: @PlayUGC Mark Price の同日の投稿を引用。別のデータポイント: 自ペース動画コース販売が今年最高で、2022年以来収入の98%を占める。コースはキュレーションであり、学習者を世界の中で再定位させる。ハーネス／モデル／言語に依存しない技術が学ぶ価値がある。今なら Total TypeScript は作らず「TypeScript for AI」を作る（長文）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-self-paced-courses-revenue-curation-2026-10-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#188 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2114264078889762990

### 2026-10-25: 決定論的自動マージの条件と、バンドル不変リファクタリングの夢
- 要約: PR を自動マージできるか決定論的に判定できるのではないか（厳格な制約: コードの再編成のみ、モジュールグラフ不変、テストカバレッジ悪化なし等）。新機能には使えずバグ修正にも使えないかもしれないが、ある種のリファクタリングを可能にする道具が待っている。自分宛ての返信。バンドル出力を変えないリファクタリングの夢と、そのための厳格な規則（import.meta.glob や実行時のソース位置読み取りなし、グローバル状態なし）。考えれば考えるほど不可能そうだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-deterministic-automerge-refactoring-2026-10-25, x-bundle-preserving-refactoring-dream-2026-10-25
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#187 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2114311664069718370

### 2026-10-26: エージェント向け言語の条件と Bend の試用
- 要約: エージェント向け次世代言語の条件（Rust並みの速さ、Go並みに狭い設計空間、史上最も厳格な型／検証システム）。Bend は興味深い最初の試み。自分宛ての返信。Bend は本番使用には全く準備できていない。オンラインプレイグラウンドを3〜4プロンプトで壊した。リンクあり。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-language-for-agents-bend-2026-10-26, x-bend-playground-broken-2026-10-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2114407583167705279

### 2026-10-26: 新コース最終セクションはソフトウェアファクトリー
- 要約: 新コース最終セクションの紹介（GitHub Actions 上の基本的なソフトウェアファクトリーを実演し、各部に名前を付け、自分のファクトリー構築をブレインストーミングし、自分のインフラで5種類のタスクをスケッチする。他に mutation testing、/wayfinder、DDD、コードベース設計、自動レビュー、人間レビュー）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-new-course-final-section-factory-2026-10-26
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2114432666103931215

### 2026-10-27: プロンプト・オブ・ザ・デイ: 一方通行ドアの PR を2つに分割
- 要約: 今日のプロンプト: 一方通行ドアの PR を2つに分割する（expand/contract: 戻しやすい双方向ドアの PR と、その上に積む一方通行ドアの PR。必要に応じフィーチャーフラグ）。巨大な PR の大半を先に本番でテストしてリスクを下げる。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-prompt-split-one-way-door-pr-2026-10-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#187 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2114749427889979405

### 2026-10-27: 講演前の緊張と心拍データ
- 要約: 講演前の緊張は今も消えない。20分の講演（聴衆約600人）での心拍データ（登壇時にピーク、Q&A で落ち着く）。元ボイスコーチでも慣れない（画像あり、心拍チャート）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-pre-talk-nerves-heart-rate-2026-10-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2114812980948808016

### 2026-10-27: ドメイン知識の価値: 摩擦音の一語で IPA 議論が始まった
- 要約: ドメイン知識が重要だという最高の例: ビデオエディタの無音検出で、音声学の知識（摩擦音）一語でエージェントが国際音声記号を駆使して議論を始めた。知っていることは本当に価値がある（画像あり、エージェントとの会話のスクリーンショット）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-domain-knowledge-fricatives-2026-10-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115023694942662985

### 2026-10-27: 「完全に検証可能なタスク」に名前が欲しい
- 要約: エージェントが本当に得意な種類のタスク（データ100%、実験・独立検証・ヒルクライムが可能で信頼が最大になる）に名前が欲しい。@PhiloGroves への返信。部分的に検証可能なタスクでエージェントが検証済みと思い込むのが問題。「100%検証可能」という言葉を考えている。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-naming-fully-verifiable-tasks-2026-10-27, x-fully-verifiable-tasks-naming-followup-2026-10-27
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#192 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115035446627459461

### 2026-10-28: 成功のブラックホール
- 要約: かつての「成功の落とし穴」（pit of success）は人間向けの社会的契約だった。今必要なのはエージェント向けの「成功のブラックホール」— 越えられない事象の地平面。エージェントは煩わしがらないので圧力を無限に上げられる。優れたコードを必然にせよ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-black-hole-of-success-2026-10-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#181 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115368342898848021

### 2026-10-28: /pr が作った Banger PR の実例
- 要約: /pr スキルが作った素晴らしい PR の例（要約・証拠・マージの危険性が的確）（github.com カード、course-video-manager #2399）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-pr-skill-banger-pr-example-2026-10-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 再確認（#171 の更新として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115394392273895644

### 2026-10-28: useState の全面禁止を検討
- 要約: React アプリで useState を全面的に禁止することを検討している。エージェントを「成功のブラックホール」へ押し込む。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-ban-usestate-black-hole-2026-10-28
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#181 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115442777647726835

### 2026-10-29: 仕様はコードに翻訳されるまでの一時的な文書
- 要約: @0xtomdaniel への返信。仕様はコードに翻訳されるまでの間にだけ存在する一時的な文書だ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-spec-temporary-document-2026-10-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115542173319835986

### 2026-10-29: Pragmatic Engineer の「WILD な話」の要約
- 要約: @GergelyOrosz ポッドキャストの「WILD な話」の紹介: キャッシュフロー赤字の会社の無名の CTO が、ライセンスしていた事業必須コンポーネントを開発者がエージェントで自社版に置き換えたところ、より良く速くなった。オープンソース化を相談するとライセンス会社が慌てて阻止の対価と再ライセンス料を払い、一時収入が継続収入になった。個人の貢献者はかつてないほど強力だ。リンクあり。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-pragmatic-engineer-wild-story-summary-2026-10-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115711568524554277

### 2026-10-29: Codex のサブエージェント文脈フォーク修正を出荷
- 要約: Codex 向けの重要なスキル修正を出荷。Codex がサブエージェントに親の文脈ウィンドウを継承（フォーク）させていたため、クリーンな文脈に依存するスキル（コードレビュー、implement-spec 等）に大きな悪影響があった（github.com カード、PR #1341）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-codex-subagent-context-fork-fix-2026-10-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#191 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115751897558614073

### 2026-10-29: 形容詞1語でバグを直した PR
- 要約: 形容詞1語でバグを直した「最も2026年らしい PR」（github.com カード、PR #1342、implement-spec: チケットごとに新しい実装サブエージェント）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-one-adjective-bug-fix-pr-2026-10-29
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115756445862134157

### 2026-10-30: /pr はモデルの重みに入っていない
- 要約: @RaghavKoch19380 への返信。Opus 5.5 のカットオフは6月で、このスキルは9月まで存在しなかったので、/pr が重みに入っているとは思えない。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-pr-not-in-model-weights-cutoff-2026-10-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2115858622630506506

### 2026-10-30: 新コースの Session パネル
- 要約: 新コースは撮影済みだがまだ出荷作業中。セッションの全文書き起こし付きでビデオと自動スクロールし、セカンドスクリーンに切り出せる「Session」パネルを追加（画像あり）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-new-course-session-panel-2026-10-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2116097915685052636

### 2026-10-30: 本物のエンジニアはマインドセット
- 要約: @trizo_za・@buildwithhassan への返信。本物のエンジニアであることはスキルセットではなくマインドセットで、出荷物だけでなく出荷の背後にあるプロセスも気にかけることだ。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-real-engineer-mindset-process-2026-10-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2116129180630851627

### 2026-10-30: 双方向ドアはすべて自動マージ、一方通行ドアはすべて人間が確認
- 要約: @Mnapps169004・@mikeev・@stevebauman・@theo・@poteto・@natebjones・@mo への返信。一方通行ドア論の締め: 最終目標は、双方向ドアはすべて自動マージ、一方通行ドアはすべて人間がチェックする。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-two-way-automerge-one-way-human-2026-10-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#187 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2116134077896225052

### 2026-10-30: Pixel Watch 用の音声アシスタントアプリをエージェントが作成中
- 要約: エージェントが Pixel Watch 用のカスタム音声アシスタントアプリを作成中（録音を直接エージェントへ送れる）。/pr スキルは QA なしで視覚的変化を捉えるのにとても良い（画像あり、3枚）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-pixel-watch-voice-assistant-app-2026-10-30
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2116172513801863211

### 2026-10-31: スキル仕様はひどく壊れている
- 要約: スキル仕様がひどく壊れている（/to-tickets はユーザーがタイプしたときしか走らない、等。画像あり、ターミナルのスクリーンショット）。@cleverhoods への返信。プロンプトでスキルを少し間違った位置に置くとモデルがスキルを呼び出せなくなるのは最悪だ（「/grill-me /software-factory」は動くが「/grill-me about my /software-factory」は動かない）。
- 原文引用: 引用なし（ブラウザでの確認は要旨の取得であり、原文は参照先の各投稿で確認できる）
- 情報源: x-skills-spec-is-broken-2026-10-31, x-skill-invocation-position-fragility-2026-10-31
- 出所の確かさ: 高（本人の投稿・返信を個別ページで確認、2026-11-07。X 遡行 2026 年 10 月分の最終確定分）
- 内容の裏付け: 本人申告のみ
- 主張の状態: 新規（#186 の新設として主張監査に反映）
- メモ: 最終確定分（統合バッチ19）で追加した項目。参照先: https://x.com/mattpocockuk/status/2116240284870684737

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

- 要約: AI Engineer 公式の講演ページで、AI コーディングのワークフローを歩行解説する96分の動画が公開された（2026-04-24 は動画の公開日）。音声で確認した内容は、/grill-me による要件の詰め、垂直スライスへの分解、曳光弾（tracer bullet）による即時フィードバックの確保、issue 運用を演習で示すものである。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-aie-workshop-ai-coding-walkthrough
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: どの回（edition）のワークショップかは未特定。音声で確認したところ、実施は AI Engineer Europe 2026 の前日で、翌日の基調講演と対をなす。参照先: https://ai.engineer/talks/-QFHIoCo-Ko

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

- 要約: David Ondrej の YouTube 動画「Matt Pocock's Agentic Engineering Workflow (just copy him)」に出演し、エージェント的エンジニアリングのワークフローを語った。音声で確認した中心は、モデルそのものよりハーネス（実行環境）を改善せよという主張と、計画は Claude Code、実装は自作の Sandcastle で AFK に回すという本人の運用である。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-david-ondrej-agentic-workflow
- 出所の確かさ: 中（動画ページは直接確認したが、公開日は第三者の書き起こしリポジトリ由来、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 公開日 2026-06-18 は第三者の書き起こしリポジトリ由来であり、留保とする。発言内容は音声で確認済み（モデル名や版への言及は収録日 2026-05-17 時点のもの）。参照先: https://www.youtube.com/watch?v=nQwJVHCtDDY

### 2026-06-30: AI Engineer World's Fair 2026 でエージェントスキルの講演（収録）が使われた

- 要約: AI Engineer World's Fair 2026 で「Building Great Agent Skills: The Missing Manual」と題して講演した。本人は家庭の事情で現地に参加できず、収録した講演が使われた。音声で確認した内容は、Skill Hell の問題提起と、スキルを steps と reference の2単位で構成し SKILL.md を小さく保つ設計論である。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-aie-worlds-fair-2026-agent-skills
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://ai.engineer/talks/UNzCG3lw6O0

### 2026-07-08: スキル v1.1 を告知した（wayfinder 新設と改名）

- 要約: v1.1 の変更履歴。wayfinder の新設、to-prd から to-spec・to-tickets への改名、grilling の改善を告知した。改名・統合を含むため、インストーラ任せにせず再インストールと旧スキルの残存確認が必要と案内した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1-1
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills/skills-changelog-v1-1-wayfinder-to-spec-to-tickets-grilling-improvements

### 2026-07-31: The Unhandled Exception Podcast でエージェントスキルと戦略的プログラミングを語った

- 要約: ポッドキャスト The Unhandled Exception Podcast の第88回『Agent Skills - with Matt Pocock』に出演した。戦術的なプログラミング作業は AI が担うようになったため、採用や育成は戦略的なプログラミング（正しいものを作っているか、CI 等の基盤が機能しているか）を問う形へ移るべきだと論じ、本人の /grill-me をその方向の試みと位置づけた。戦略的思考は失敗が戻ってくる長いフィードバックループでしか学べず、若手の育成が課題になるという指摘を含む。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: unhandled-exception-ep88
- 出所の確かさ: 高（番組公式ページで確認し、2026-11-05 に音声で本人の発言と話者を確認）
- 内容の裏付け: 対象外（本人の方法論の表明自体が主題）
- 主張の状態: 新規
- メモ: ホストは Dan Clarke（音声の聞き取りでは表記が揺れるため、番組の公表情報で同定した）。参照先: https://unhandledexceptionpodcast.com/posts/0088-mattpocock/

### 2026-08-05: スキル v1.2 を告知した（プラグイン配布の開始）

- 要約: v1.2 の変更履歴。スキル群を Claude Code プラグインとして配布開始し、全スキルに Codex 用メタデータを付けた。wait-what の新設、writing-great-skills から writing-for-agents への改名、wizard と to-questionnaire の卒業、6件の削除、grilling のラウンド制への移行を告知した。ドキュメントサイト aihero.dev/skills の開設もこの版である。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1-2、x-skills-v1-2-release-announcement-2026-08-05
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills/skills-changelog-v12-wait-what-writing-for-agents-claude-code-plugin-and-more X 側の告知原典（投稿 ID 2084985277102031137、2026-08-05 21:50）も統合バッチ17で情報源として併記した。

### 2026-08-19: Robert C. Martin（Uncle Bob）へインタビューした

- 要約: 本人の YouTube ライブ配信で、Robert C. Martin（Uncle Bob）へインタビューした。前半は彼の来歴と「朝のバスローブ動画」の由来、後半は AI エージェント時代のソフトウェア論（実装計画を渡して実装させる運用、アーキテクチャビューアによるモジュール構造の可視化、依存ルールを仕様ファイルに定義してエージェントに守らせる方法等）が語られた。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: youtube-zcLPGC-tvgk、x-uncle-bob-live-announcement-youtube-2026-08-19
- 出所の確かさ: 高（本人のチャンネルのライブ配信。音声でホストとゲストの話者を特定した。格付け1）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.youtube.com/watch?v=zcLPGC-tvgk X 側の告知原典（投稿 ID 2090074211104465239、2026-08-19 22:51）も統合バッチ17で情報源として併記した。

### 2026-09-17: The Pragmatic Engineer のインタビューで AI スキルとソフトウェアの基礎を語った

- 要約: Gergely Orosz によるインタビュー『AI Skills with Matt Pocock』（The Pragmatic Engineer）に出演した。スキル集は利用者が監査しやすく改変しやすい単純さを意図して設計したこと、エージェントの振る舞いを導く短い合言葉（leading words。例として tracer bullet）をプロンプトに繰り返し使う実践、戦略的プログラミングは多数のトレードオフの調整であり習得が難しいこと、コードベースを清潔に保つことはエージェントにとっても重要であることを語った。Total TypeScript の売上については、本人がフルコース公開時に売上が7桁に急速に達したと述べた（250万ドルという数字自体はホスト側の言及であり、主張監査 #5 に記録した）。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: pragmatic-engineer-ai-skills、x-pragmatic-engineer-interview-thanks-2026-09-17
- 出所の確かさ: 高（2026-11-05 にポッドキャスト／YouTube 版の音声で本人の発言と話者を確認）
- 内容の裏付け: 対象外（本人の方法論と経験の語り自体が主題。売上数字の裏付けは主張監査 #5）
- 主張の状態: 新規
- メモ: 登録の正の URL はニュースレター記事であり、内容は YouTube 版（動画 ID 4DhcSPkEbwI）の音声で確認した。導入部と締めは別収録の構成で、書き起こしは会話の途中から始まる。参照先: https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock X 側の告知原典（投稿 ID 2100547174517895251、2026-09-17 20:27）も統合バッチ18で情報源として併記した。

### 2026-09-24: AI Coding Dictionary の現行版（71項目）を確認した

- 要約: 本人の AI コーディング用語集 AI Coding Dictionary は71項目からなり、各項目に 2026-09-24 の更新日が表示される現行版を精読で確認した。grilling、handoff、spec、smart zone、software factory 等、彼の方法論の中核語を本人の定義で収録する一方、ubiquitous language、feedback loop、ralph の項目は存在しない。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-ai-coding-dictionary
- 出所の確かさ: 高（本人の公式サイトの用語集を索引と個別ページで直接確認、2026-11-05）
- 内容の裏付け: 対象外（用語集の存在と構成自体が主題）
- 主張の状態: 新規
- メモ: 日付は項目ページの更新日表示によるもので、初回の公開日ではない。参照先: https://www.aihero.dev/ai-coding-dictionary

### 2026-09-26: AI Engineer Paris 2026 の講演ページ「Fixing the PR Bottleneck」が公開された

- 要約: AI Engineer Paris 2026 の公式講演ページに「Fixing the PR Bottleneck」が掲載された（Coding Agents & Software Factories トラック）。音声で確認した内容は、ソフトウェアファクトリーのブレーキとして自動チェックと自動レビューを積み重ね、可逆な変更については人間のレビューを任意化できるという主張である。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: third-party-aie-paris-2026-pr-bottleneck
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。同日に音声で本人の発言を確認し、情報源の格付けを1へ更新した）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 日付 2026-09-26 は公式講演ページの公開日表示によるもので、講演当日の日付とは限らない。発言内容は音声で確認済み。参照先: https://ai.engineer/talks/LlgiOCmFG_w

### 2026-10-02: Lauren Tan へインタビューした

- 要約: 本人の YouTube ライブ配信で、Lauren Tan（poteto）へインタビューした。彼女が X で話題になった「先月プロダクションへ2,500 PR を出荷した」という講演を題材に、エージェントへの信頼を段階的に上げる「trust ladder」の登り方、ソフトウェアファクトリー的な運用、スキル設計の考え方（スキルはモデルの進化とともに小さく・手順中心になっていくという見立て等）が Q&A 形式で掘り下げられた。
- 原文引用: 引用なし（発言内容は音声で確認し、要旨のみを記録する）
- 情報源: youtube-MN9dGgmLyso、x-lauren-tan-live-interview-announcement-2026-09-30、x-lauren-tan-live-start-reminder-2026-10-03
- 出所の確かさ: 高（本人のチャンネルのライブ配信。音声でホストとゲストの話者を特定した。書き起こしでは poteto が potato と誤記される箇所があるが、終盤で本人が「Lauren」と呼びかけている。格付け1）
- 内容の裏付け: 対象外（出演の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.youtube.com/watch?v=MN9dGgmLyso X 側の告知原典（投稿 ID 2105239236178018636、2026-09-30 19:12）も統合バッチ18で情報源として併記した。 X 側の開始告知（投稿 ID 2106045923893928078、2026-10-03 00:37、自分の9月30日の告知を引用しライブ開始23分前を伝えたもの）も統合バッチ19で情報源として併記した。

### 2026-10-05: スキル v1.3 を告知した（3スキルの卒業と1件の削除）

- 要約: v1.3 の変更履歴。implement-spec、pr、retro の3スキルが in-progress から engineering へ卒業し、CONTEXT.md から GLOSSARY.md（CONTEXT-MAP.md から GLOSSARY-MAP.md）へのファイル改名、resolving-merge-conflicts の削除（後継なし。プラグイン・README・ask-matt から除外し、docs ページはアーカイブとして残置）を告知した。本文は完全な変更一覧は v1.3.1 リリースへの案内である。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: aihero-skills-changelog-v1-3、x-skills-v1-3-release-2026-10-05
- 出所の確かさ: 高（本人の公式サイトの変更履歴、2026-11-05 精読）
- 内容の裏付け: 対象外（告知の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md X 側のリリース投稿（投稿 ID 2107062474914550098、2026-10-05 19:56）も統合バッチ19で情報源として併記した。添付動画（14分34秒）は動画工程で確認済みの youtube-BsJGo1wFTvQ と同一であり、二重に項目を作らなかった。

### 2026-10-23: React Advanced London 2026 で講演と Q&A を行った

- 要約: React Advanced London 2026 に現地で登壇し、「Why Software Fundamentals Still Matter」の講演と Q&A の2枠を行った。録画の音声確認（2026-11-06）による内容は次の通り。講演では、ソフトウェアの基礎、とりわけ React の理解はこれまでになく高いレバレッジを持つと主張し、「コードは安い」という言説を、コードは保守の対象でありエージェントを制約する環境（第一のプロンプト）でもあるとして退けた。ソフトウェアファクトリーの「ブレーキ」として3層を論じた: 自動チェック（同語反復的・構造に敏感・失敗し得ない、の3種の悪いテストと、深いモジュールによる処方箋。状態の reducer／ステートマシンへの集約）、自動レビュー（コーディング標準は過負荷な実装エージェントではなく新鮮なコンテキストのレビュー用サブエージェントに担わせる。一般のレビューツールへは外部化しない）、人間のレビュー（同じコメントを二度書かず、taste を自動チェック／自動レビューへ上流化する。導く言葉による知識の圧縮）。Q&A では、変更の一方向ドア／双方向ドアの区別（双方向ドアは自動マージできる）、/retro によるループの改善、ジュニアの戦略的技能の育て方などを述べた。要旨と留保の詳細は情報源の注記に記録した。
- 原文引用: 引用なし（要旨のみを記録する）
- 情報源: third-party-react-advanced-london-2026-fundamentals
- 出所の確かさ: 高（主催・番組側の公式ページで確認、2026-11-05 の棚卸し oq-005。2026-11-06 に録画の音声で本人の発言を確認し、情報源は格付け1へ改訂済み）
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
- メモ: 投稿時刻は個別ページの表示で 2026-10-29 05:18（タイムゾーンの明記なし。項目の日付はこの表示日による）。カードリンク「Software Factories for Real Engineers」の完全な展開 URL は https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m と確定した（2026-11-05、oq-008 は解決済み）。AI Hero 側のコース資料との対応付けは oq-002 の照合と該当月の遡行で扱う。参照先: https://x.com/mattpocockuk/status/2115538750147023323 統合バッチ19（X 遡行 2026 年 10 月分）で本投稿を個別ページで検証し台帳へ統合した（情報源は既存の x-mattpocockuk-pinned-software-factories を指す）。

### 2026-11-01: Sandcastle v1 のピッチ（スキルが Agent() 関数になる）

- 要約: Sandcastle v1 のピッチを投稿した。ソフトウェアファクトリー構築を助けるもので、6種の組み込みハーネス（Claude Code、Codex 等）か自前ハーネスを使え、主要サンドボックス事業者（Daytona、Vercel、E2B 等）と統合し、Inngest/Trigger.dev 向けの durable なファクトリー用テンプレートを同梱する。HITL（Slack・Discord）と AFK 実行の両方に対応し、repo の全スキルが Agent()、すなわちそのワークフローを呼び出す関数になる（CodeReview()、ImplementSpec()、Retro()、ImproveCodebaseArchitecture()）。自分のスキルを、自分が用意したインフラと既に使うサービスへ差し込む形だとした。
- 原文引用: "Every skill in my repo becomes an Agent(), a function you can invoke to get that workflow"（2026-11-01 17:13 JST の投稿。個別ページで全文を確認）
- 情報源: x-sandcastle-v1-pitch-skills-as-agent-functions-2026-11-01
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 本人申告のみ（ピッチの表明であり、v1 の出荷・仕様の実物確認は未実施。主張 #195 として監査表へ追加した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2116805878187794740

### 2026-11-02: AI 返信の質への不満と、第二子誕生時に1か月休む計画

- 要約: このプラットフォームの AI 返信は質がひどく、通知を確認する代わりに知っている人のプロフィール画像を探して投稿をたどるようになったと述べた。続く自己返信で、第二子が生まれる時にこのプラットフォームを丸1か月休む計画だと述べ、2018年以来毎日チェックしてきたと付け加えた。
- 原文引用: 引用なし（2投稿の要旨のみを記録する。原文は参照先の投稿で確認できる）
- 情報源: x-ai-replies-bad-profile-pictures-notifications-2026-11-02、x-month-off-platform-second-child-2026-11-02
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 本人申告のみ（休止計画は本人の表明であり、実施は今後の確認事項。主張 #203 として監査表へ追加した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2116925366669312413、https://x.com/mattpocockuk/status/2116925681649193036

### 2026-11-02: Redux 的な状態管理の復権と、状態の置き場所をめぐる議論

- 要約: Redux や Redux 的な枠組みの復権が必要かもしれないと投稿し、状態を1箇所だけに置くことはエージェントにとって有益で、エージェントの決定空間を制限するとした。直後の自己返信では、状態は実際には URL やサーバなど複数箇所に常に住んでいるため、その現実に対応して働く Effect system が必要だと補足した。一連の議論では、状態が複雑になるほど「1箇所」方式は効かなくなること、Foldkit についての「aha」体験の募集、状態遷移の可視性や HTML 更新の効率、エージェントが dev tools にどうアクセスするかへの問いが続いた。権限の文脈では、denylist より allowlist の方が簡単かもしれないとも述べた。
- 原文引用: 引用なし（一連の投稿・返信の要旨のみを記録する。原文は参照先で確認できる）
- 情報源: x-redux-comeback-state-in-one-place-2026-11-02、x-state-lives-multiple-places-effect-system-2026-11-02、x-complex-state-redux-approach-breaks-down-2026-11-02、x-foldkit-aha-moment-ask-2026-11-02、x-state-transitions-visibility-question-2026-11-02、x-foldkit-html-update-efficiency-question-2026-11-02、x-foldkit-dev-tools-agent-access-question-2026-11-02、x-allowlist-easier-than-denylist-2026-11-02
- 出所の確かさ: 高（本人の投稿・返信をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規（状態の置き場所についての立場は主張 #202 として監査表へ追加した）
- メモ: 参照先: https://x.com/mattpocockuk/status/2116988157933560144 ほか。同日の別の返信では「編集は安いが悪いコードは高い」という方向性への同意もあった（x-edits-cheap-bad-code-expensive-2026-11-02）

### 2026-11-03: モデル観の再述（SOTA なら気にしない、自分の仕事は環境）と CC Ultra £180

- 要約: 一連の返信で、どのモデルかはそれが SOTA である限りあまり気にせず、自分の仕事はモデルが動作する環境をより良くすることだと述べた。Opus 4.7 から 5 は「SOTA enough」だと考えていたこと、勝敗が本当に明らかになれば乗り換えるが X はバブルであること、モデルリリースのノイズを無視することで durable なものに関心を向けられることも述べた。費用については、CC Ultra の月額 £180 が自分の支出のすべてだと事実を表明した（11月6日の返信でも同額を再述）。
- 原文引用: 引用なし（一連の返信の要旨のみを記録する。原文は参照先で確認できる）
- 情報源: x-model-sota-enough-job-is-environment-2026-11-03、x-switch-models-clear-winner-x-is-bubble-2026-11-03、x-opus-4-7-to-5-sota-enough-2026-11-03、x-ignore-model-release-noise-durable-things-2026-11-03、x-cc-ultra-180-pounds-only-2026-11-03
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 本人申告のみ（モデル観は主張 #177 の再確認として監査表を更新した。£180 の支出は主張 #201 として追加した）
- 主張の状態: 再確認・新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2117566834639855962、https://x.com/mattpocockuk/status/2117503565887574143

### 2026-11-03: 長命オーケストレータスレッドとソフトウェアファクトリーの組み合わせを試行

- 要約: 2方式の組み合わせを試行していると投稿した。(1) 単一ドメインを扱うローカルで長命なオーケストレータスレッド（おそらく /chief-of-staff スキルを付ける。「私の Cohort 005 エージェントに話しかける」感覚だという）、(2) それをソフトウェアファクトリーに接続し、ファクトリー側で実装役をサンドボックス内で動かす。人間は平易な言葉でオーケストレータとだけ話す。各エージェントは時間をかけて wiki を構築するので、会話履歴全体を捨ててハーネスを切り替えることができ、各エージェントは skill pack を知り /implement-spec や /retro を実行できる。同内容の自己投稿を引用して再提示もした。同日、空き時間にストリーミング・プラットフォームを自作していること、機能の「言語」を理解すると機能自体を理解できることも述べた。
- 原文引用: 引用なし（一連の投稿・返信の要旨のみを記録する。原文は参照先で確認できる）
- 情報源: x-long-running-orchestrator-thread-software-factory-combo-2026-11-03、x-long-running-threads-single-domain-2026-11-03、x-agents-build-wiki-drop-history-switch-harnesses-2026-11-03、x-quote-agents-build-wiki-2026-11-03、x-building-streaming-platform-free-time-2026-11-03、x-understanding-language-of-feature-2026-11-03
- 出所の確かさ: 高（本人の投稿・返信をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 本人申告のみ（試行の表明であり、成果の実測は材料内に無い。主張 #197 として監査表へ追加し、wiki の件は主張 #175 の更新にも使った）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2117570433134313951

### 2026-11-03: /retro スキルの効果を評価した論文（arXiv:2610.34938）

- 要約: 「史上最高の issue レポートだと思う」と述べ、自分の /retro スキルの効果を評価した論文へのリンクを付けた。論文は Treude・Baltes の実証研究で、SWE-bench Verified 30件で /retro の提案125件を分類し、24件を実装、12件のハーネス変更を評価したもの。自己返信では論文を引用し、ハーネスの自己進化には、加えた変更が後のタスクに実際に役立つかを確立する仕組みと、役立たなかった変更を見直し除去する仕組みが必要で、「/retro の変更自体を /retro する必要がある」と述べた。関連する返信では、稼働中のシステムについては時間を通じた observability で、予防できたバグを追跡しているとも述べた。
- 原文引用: "We need to /retro whether our /retro changes actually made a difference"（2026-11-03 21:06 JST の返信。個別ページで全文を確認）
- 情報源: x-retro-skill-paper-arxiv-2026-11-03、arxiv-retro-harness-self-evolve-2610-34938、x-retro-the-retro-changes-2026-11-03、x-running-system-observability-over-time-2026-11-03
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認し、論文自体もリンク先を開いて確認、2026-11-08 の X 遡行）
- 内容の裏付け: 独立裏付けあり（論文の実在と内容は arXiv の原典で確認した。論文の評価結果そのものの再現検証は未実施。主張 #198 として監査表へ追加した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2117588845864575397、https://arxiv.org/pdf/2610.34938

### 2026-11-04: Zach Lloyd のファクトリー講演を must follow に追加

- 要約: @zachlloydtweets を must follow リストに加えたと投稿し、ソフトウェアファクトリーについての彼の講演は素晴らしく、自分の考えるベストプラクティスの多くと一致していたと述べた。自己返信で講演動画（Warp の Zach Lloyd「Software Engineering Is Becoming Factory Engineering」、AI Engineer World's Fair、20分36秒）へのリンクを付けた。
- 原文引用: 引用なし（要旨のみを記録する。原文は参照先で確認できる）
- 情報源: x-zach-lloyd-must-follow-factory-talk-2026-11-04、x-zach-lloyd-factory-talk-link-2026-11-04
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認し、講演ページも開いて確認、2026-11-08 の X 遡行）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規（監査表への追加は見送った。推薦の表明であり、検証可能な主張には当たらないため）
- メモ: 参照先: https://x.com/mattpocockuk/status/2117930875287679098、https://www.youtube.com/watch?v=tUPPVhBBcoM

### 2026-11-04: mattpocock/skills が世界最多スター目前と、スキルのレジストリ配信構想

- 要約: mattpocock/skills がスキル系リポジトリで世界最多スターまであと15スター、すべてのリポジトリの中では歴代13位にあと少しだと投稿した（自己返信「We did it」で到達を示唆）。同日、ソフトウェアファクトリーで使えるよう自分のスキルを npm などのレジストリへ出す版を作っているとも投稿した。エージェントごとに動的にし、版を固定（pin）できる形にし、添付画像ではスキルを関数として import するコード例を示した。関連する返信では、ファクトリー側が今のまま npx skills add で取り込むのは構わないとも述べた。
- 原文引用: 引用なし（要旨のみを記録する。原文は参照先で確認できる）
- 情報源: x-skills-repo-15-stars-from-most-starred-2026-11-04、x-skills-to-npm-registries-plan-2026-11-04、x-factories-npx-skills-add-fine-2026-11-04
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 本人申告のみ（順位の主張は本人の申告。スター数自体はカード表示 311k を確認した。レジストリ配信は主張 #200 として監査表へ追加した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2117947025354539286、https://x.com/mattpocockuk/status/2117948553381515721

### 2026-11-04: コード可読性の前提の再考（エージェントにとっては検証可能性）

- 要約: コード可読性についての自分の前提を長年再考してきたとする長文を投稿した。可読性は (1) 人間が必要な時に飛び込んで理解できること、(2) コードが人間のドメイン言語を使うこと、に帰着する。可読性は nicety で necessity ではなく、エージェントにとっての「読みやすさ」は verifiability（検証可能性）である。モジュールは読みやすさでなく検証しやすさで判断し、独立にテスト・検証できるよう設計すべきで、性能のために可読性を少し犠牲にしてよい。循環的複雑度と関数の大きさはエージェントには関係ない。一連の返信では、AGENTS.md などはコードの隣に住む steering files＝context injectors として考えるべきこと、エージェントは人間より速くコードを処理するので読みやすさの意味が違うが変数・関数名のドメイン言語は人間と揃える必要があることを述べた。自分の投稿を引用し、ソフトウェアの基礎理解は依然重要で、我々は巨人の肩の上に立つが世界は変わった、とも述べた。
- 原文引用: 引用なし（長文のため要旨のみを記録する。原文は参照先の投稿で確認できる）
- 情報源: x-readability-reconsidered-verifiability-2026-11-04、x-steering-files-context-injectors-2026-11-04、x-agents-read-code-faster-domain-language-2026-11-04、x-subeditor-rebuttal-2026-11-04、x-quote-fundamentals-shoulders-of-giants-2026-11-04、x-larkinn-extraordinary-observe-this-2026-11-04
- 出所の確かさ: 高（本人の投稿・返信をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 対象外（立場の表明自体が主題。主張 #199 として監査表へ追加した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2117953152376799498。翌11月5日の CRAP への評価（検証可能性の部分だけが有用）と同じ軸の議論である

### 2026-11-04: one-way door の PR は全件人間がレビューすべき

- 要約: @PyrosAI への返信で、人間は one-way door（一度通ると戻れない）の PR をすべてレビューすべきであり、産業によって一方通行ドアの多さは違う。ユーザーがいることも助けになると述べた。
- 原文引用: 引用なし（要旨のみを記録する。原文は参照先で確認できる）
- 情報源: x-one-way-door-prs-human-review-every-one-2026-11-04
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の X 遡行）
- 内容の裏付け: 対象外（発言の存在自体が主題。主張 #187 の再確認として監査表を更新した）
- 主張の状態: 再確認
- メモ: 参照先: https://x.com/mattpocockuk/status/2117980688058343700

### 2026-11-05: CRAP は検証可能性の部分だけが有用だと述べた

- 要約: @satmca110 の「Cyclomatic complexity and function size don't matter to agents」への返信（@unclebobmartin にも言及）で、CRAP は検証可能性（カバレッジ）と可読性（循環的複雑度）を混ぜたものだが、有用なのは検証可能性の部分だけだという立場を示した。
- 原文引用: "Yeah CRAP blends verifiability (coverage) with readability (cyclomatic complexity)
  IMO only the verifiability part of that is useful"（2026-11-05 17:00 JST の返信。個別ページで全文を確認）
- 情報源: x-crap-verifiability-only-useful-2026-11-05
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-05 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118251972608336351。循環的複雑度への評価はソフトウェア品質の議論と関連するが、継続は後の発言で確認する。

### 2026-11-05: grilling が脳に与えた影響について述べた

- 要約: grilling（尋問・議論）が自分の脳にどう影響したかについての雑感を投稿した。共通理解に至るのは難しく、練習になるので大きな利点だろうと述べた。
- 原文引用: "I sometimes wonder how grilling has changed my brain / Probably a huge benefit - being able to reach a shared understanding about a topic is hard, and practice is good"（2026-11-05 19:37 JST の投稿。個別ページで全文を確認）
- 情報源: x-grilling-changed-my-brain-2026-11-05
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-05 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118291535267508678。grilling は毎日使うスキル /grill-me（#106）や、計画を読むのをやめた（設計概念と grilling。#50）の文脈と関連する。

### 2026-11-05: 抽象化はトークン効率と信頼性のために依然として重要だと述べた

- 要約: @MoiTrades の「The best abstraction is no abstraction」への返信で、抽象化はトークン効率と信頼性のために依然として非常に重要だと述べた。
- 原文引用: "@MoiTrades Because abstractions are still incredibly important for token efficiency and reliability"（2026-11-05 20:00 JST の返信。個別ページで全文を確認）
- 情報源: x-abstractions-token-efficiency-reliability-2026-11-05
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-05 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118297332383191142。抽象化の価値をめぐる立場であり、深いモジュールとインターフェースの議論（#70 ほか）と関連する。

### 2026-11-05: 「Prompt of the day」— 変更を完全に検証可能にする問い

- 要約: 「Prompt of the day」として「この変更を完全に検証可能にするにはどうするか」を問うプロンプトを紹介した。エージェントが変更の検証に奔走し、実際のサービスへの登録やフロントエンドのクリックまで行い、品質が大きく上がると述べた。
- 原文引用: "Prompt of the day is a simple one: \"How do we make this change fully verifiable?\" / Makes the agent bend over backwards to verify all its changes. Signing up for real services, clicking through the frontend. Quality goes through the roof."（2026-11-05 21:05 JST の投稿。個別ページで全文を確認）
- 情報源: x-prompt-of-the-day-fully-verifiable-2026-11-05
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-05 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118313863917564136。検証可能性を問う姿勢は CRAP の検証可能性の部分（#115）や、計画を読むのをやめた（設計概念と grilling。#50）の文脈と関連する。

### 2026-11-05: スポットチェックはモジュールの境目と呼び出しシグネチャを見る

- 要約: @unclebobmartin @satmca110 への返信で、スポットチェックではモジュールの実装ではなくモジュール間の境目と、それが理にかなっているかを確認すると述べた。呼び出しシグネチャ／形状のチェックに近いとした。
- 原文引用: "@unclebobmartin @satmca110 Seems like a reasonable take / Though for me my spot checking will likely not be looking at the implementations of modules, but the seams between them and making sure they make sense. / I.e. more like call signatures/shape checking"（2026-11-05 22:28 JST の返信。個別ページで全文を確認）
- 情報源: x-spot-check-seams-call-signatures-2026-11-05
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-05 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118334593904562485。モジュールの境目への着目はグレイボックス設計（#102）や、深いモジュールとインターフェースの議論（#70 ほか）と関連する。

### 2026-11-06: 抽象化はエージェントがコードを書く効率を上げる

- 要約: @pureppl・@MoiTrades への返信で、抽象化はエージェントがコードを書く効率を上げるため必要だと述べた。前日の「抽象化はトークン効率と信頼性のために重要」という立場の続きで、理由づけが効率の面へ広がった。
- 原文引用: "No, because abstractions make code more efficient to write for agents."（2026-11-06 06:33 JST の返信。個別ページで全文を確認）
- 情報源: x-abstractions-agent-code-efficiency-2026-11-06
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-06 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118456610133594509。抽象化の価値の議論（#117）の続きであり、深いモジュールとインターフェースの議論（#70 ほか）と関連する。

### 2026-11-06: React の理解は今まで以上に重要

- 要約: @ReactAdvanced の投稿を引用し、AI がコードを書く時代でも React の理解は今まで以上に重要だと述べた。引用元の投稿は GitNation の録画「Why Software Fundamentals Still Matter」へのリンクつき。
- 原文引用: \"And specifically, does understanding React still matter? / I'd say yes, more than ever\"（2026-11-06 20:14 JST の引用投稿。個別ページで全文を確認）
- 情報源: x-react-understanding-matters-more-2026-11-06
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-06 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118663407616606637。引用元の @ReactAdvanced 投稿（2026-11-06 19:54 JST、https://x.com/ReactAdvanced/status/2118658173112287645）は GitNation の録画ページ（情報源 third-party-react-advanced-london-2026-fundamentals、格付け1）へリンクしている。ソフトウェア基礎の重要性は React Advanced London 2026 の講演（2026-10-23 の時系列項目）と関連する。20:22 の返信で理由が補われた。

### 2026-11-06: 知識は予算の許す限りのエージェント数に拡張できる

- 要約: @alperortac への返信で、知識が1人の開発者の出力にしか拡張しなかったものが、今では予算の許す限りのエージェント数に拡張できると述べた。20:14 の「React の理解は今まで以上に重要」という主張への「なぜ以前より重要なのか」という問いへの回答。
- 原文引用: \"Because instead of that knowledge scaling to one developer's output (yours), it can now scale to as many agents as your budget allows\"（2026-11-06 20:22 JST の返信。個別ページで全文を確認）
- 情報源: x-knowledge-scales-to-agents-budget-2026-11-06
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-06 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118665400653316519。React の理解の重要性（#151）と関連する。

### 2026-11-06: Short で /retro スキルを論じた学術論文を紹介

- 要約: 自分の /retro スキルが学術論文（arXiv:2610.34938）の研究対象になったことを Short で紹介した。論文は /retro の提案125件を分析し、実装された24件と12件のハーネス変更を評価したもので、本人は、変更の効果を検証し効かない変更を改訂・除去する仕組み（人間がループに入ること）が必要という結論に同意する一方、データから導かれた結論の一部には同意しないと述べた。
- 情報源: youtube-KJr1Q-k-yH0
- 出所の確かさ: 高（本人の動画を全編解析、2026-11-21）
- 内容の裏付け: 論文の実在と研究設計は arXiv の情報源（arxiv-retro-harness-self-evolve-2610-34938）と画面表示で裏付け。本人の同意・不同意は本人の表明
- 主張の状態: 新規
- メモ: 主張 #245 として監査表へ追加した。

### 2026-11-07: ランディングページは React で人々がやっていることの全体像ではない

- 要約: @sankalpgotbaned への返信で、ランディングページを見て React で人々がやっていることの全体像だと考えるのかと問いかけ、ランディングページは React の活用のごく一部にすぎないという立場を示した。返信先は、Opus 5.5 が詳細指示なしのプロンプト一発で sankalpmukim.dev を生成したという内容の投稿。
- 原文引用: \"But also, this is a freaking landing page - do you really think this is the extent of what people are doing with React?\"（2026-11-07 05:14 JST の返信。個別ページで全文を確認）
- 情報源: x-react-landing-page-not-extent-2026-11-07
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-07 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118799307188977725。React の理解の重要性（#151）の議論の続きにあたる。主張監査への追加は見送った（通りすがりの修辞的な一言であり、監査表の対象とする検証可能な主張・発展した立場には当たらないため）。
### 2026-11-07: エージェントをハッピーパスに制約するには全体像を知る必要がある

- 要約: @trq212 への返信で、エージェントをハッピーパスに適切に制約したいなら、全体像・地図を知る必要があると述べた。React の基礎に関する引用ポストへのスレッド内での返信。
- 原文引用: "IMO if you want to properly constrain your agent to happy paths, you need to know the map"（2026-11-07 16:40 JST の返信。個別ページで全文を確認）
- 情報源: x-agent-happy-paths-need-map-2026-11-07
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-07 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2118971776680308946。React の理解の重要性（#151）の議論の続きにあたる。主張 #180 として監査表へ追加した。

### 2026-11-07: mattpocock/skills が Thoughtworks Technology Radar に掲載された

- 要約: Thoughtworksへの謝意とともに、自身の agent skills 集（mattpocock/skills）が Thoughtworks Technology Radar（Vol. 35、Trial、2026-11-04公開）に掲載されたことへの驚きを述べた。添付画像は Radar の掲載画面。
- 原文引用: "Thanks @thoughtworks! Markdown files in the Thoughtworks Technology Radar, who'd have thunk"（2026-11-07 23:00 JST の投稿。個別ページで全文を確認）
- 情報源: x-skills-thoughtworks-tech-radar-2026-11-07
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-07 の前方キャッチアップ）
- 内容の裏付け: 独立裏付けあり（Thoughtworks Technology Radar Vol. 35 の Tools ページに mattpocock/skills の掲載項目を確認。情報源 thoughtworks-radar-vol35-mattpocock-skills）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119067549438542226。投稿内のリンクは添付画像（写真）のみで、外部サイトへの直接リンクはない。主張 #194 として監査表へ追加した。

### 2026-11-08: ハーネスがモデルへ文脈情報を渡していることに言及した

- 要約: @AidenAllred2 への返信で、どのモデルを使っているのか尋ねつつ、ハーネスがモデルへ文脈情報を渡しているのは非常に興味深く、見たことがないと述べた。Claude Code の thinking tokens についてのスレッド内での返信。
- 原文引用: "Or rather, what model are you using? Either way, something in the harness is passing in context information to the model, which is very cool - I've not seen that before, hence why I'm asking."（2026-11-08 01:10 JST の返信。個別ページで全文を確認）
- 情報源: x-harness-passing-context-information-2026-11-08
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119100286518304813。主張監査への追加は見送った（通りすがりの観察であり、監査表の対象とする検証可能な主張・発展した立場には当たらないため）。

### 2026-11-08: 自動圧縮のタイミングと圧縮の改善について言及した

- 要約: @DogPawHat への返信で、タイミングの悪い自動圧縮に時々やられるため、クリア／圧縮のタイミングは厳しく管理していると述べた。圧縮自体は大幅に改善したが、自動圧縮はまだだという趣旨。
- 原文引用: "Yes, although I still occasionally get whomped by a badly timed autocompaction / So I keep a tight rein over when I clear/compact / Albeit compaction has massively, massively improved - but autocompaction hasn't quite yet"（2026-11-08 05:33 JST の返信。個別ページで全文を確認）
- 情報源: x-autocompaction-timing-compaction-improvement-2026-11-08
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119166398778032408。主張監査への追加は見送った（通りすがりの観察であり、監査表の対象とする検証可能な主張・発展した立場には当たらないため）。

### 2026-11-08: リクエストをプロキシして確認したが context management に関するものは無かった

- 要約: @RonitChidara @AidenAllred2 への返信で、リクエストをプロキシして送られる内容をすべて確認したが、context management に関するものは何もなかったと述べた。@AidenAllred2 との文脈（ハーネスがモデルへ文脈情報を渡していることへの言及）の続きにあたる。
- 原文引用: "It can't - I've proxied the request so I can see everything that's sent and there's nothing about context management"（2026-11-08 18:28 JST の返信。個別ページで全文を確認）
- 情報源: x-proxied-request-no-context-management-2026-11-08
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の前方キャッチアップで初確認、2026-11-09 の前方キャッチアップで再確認）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119361365311701350。主張 #204 として監査表へ追加した。

### 2026-11-08: Sandcastle v1 のタスクは構造化出力を返せる

- 要約: @DigitalAnalog9 への返信で、Sandcastle v1 のタスクは構造化出力を返すことができ、それをもとに判断できると述べた。
- 原文引用: "Absolutely, tasks in Sandcastle v1 can return structured output so you can make decisions"（2026-11-08 18:42 JST の返信。個別ページで全文を確認）
- 情報源: x-sandcastle-v1-tasks-structured-output-2026-11-08
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-08 の前方キャッチアップで初確認、2026-11-09 の前方キャッチアップで再確認）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119364855090352312。主張 #205 として監査表へ追加した。Sandcastle v1 のピッチ（主張 #195）の具体化にあたる。

### 2026-11-09: 今年最後のコホートが本日開始

- 要約: 今年最後のコホートが本日開始し、新しい教材が多く含まれると述べた。いつも興奮し、少し恐ろしいとも添え、チケット購入者へ楽しんでほしいと呼びかけた。
- 原文引用: "Last cohort of the year starting today."（2026-11-09 19:42 JST の投稿。個別ページで全文を確認）
- 情報源: x-last-cohort-of-the-year-2026-11-09
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-09 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119742312976642488。主張 #206 として監査表へ追加した。

### 2026-11-09: 「Software Factory」という用語を擁護した

- 要約: 「Software Factory」という用語を擁護した。用語は誇張で流行に乗ったものだと断りつつ、最先端チームは年初にはエージェントを製品作りに使っていたが、今はエージェントが製品を作るための自動化を作る層へ移っているという実際の変化を指していると述べた。その層を指す呼び名として「Software Factory」は他の汎用的な呼び名と同等以上にふさわしく、今後も使い続けるとした。
- 原文引用: "We're not working on the product, we're working on the factory that builds the product."（2026-11-09 20:06 JST の投稿。個別ページで全文を確認）
- 情報源: x-software-factory-defense-2026-11-09
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-09 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119748545691402733。主張 #207 として監査表へ追加した。

### 2026-11-10: grill では作るものではなく理由を説明する

- 要約: grill（質問）での助言を投稿した。作るもの（what）ではなく理由（why）を説明すること。解決策から話すとエージェントは実装の詰問に終始するが、問題を説明すれば創造的な余地が生まれ、より深く良い会話になると述べた。
- 原文引用: "Instead of talking about the 'what', try explaining more of the 'why'."（2026-11-10 05:22 JST の投稿。個別ページで全文を確認）
- 情報源: x-grilling-tip-why-not-what-2026-11-10
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-10 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119888414736859356。主張 #208 として監査表へ追加した。BAD/GOOD の具体例（管理者向け分析パネル）を挙げた長文投稿。

### 2026-11-10: エージェントへの伝え直しに同意し lint ルール化を付け加えた

- 要約: @badlogicgames の投稿への引用投稿で、エージェントの出力が駄目なときに「wtf is this crap, no, not like this」と伝え直すことが 2026 年でも最も重要なスキルだという主張に同意し、「not ever again. new lint rule」という修正を加えた。
- 原文引用: "Agree, with a modification: \"wtf is this crap, no, not like this. not ever again. new lint rule\""（2026-11-10 05:33 JST の引用投稿。個別ページで全文を確認）
- 情報源: x-agree-tell-agents-wtf-lint-rule-2026-11-10
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-10 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2119891047840919932。引用元は @badlogicgames の 2026-11-10 02:19 JST の投稿（ID 2119842382023680391）。主張 #209 として監査表へ追加した。

### 2026-11-10: 計画は適切な忠実度で行う場合にのみ有効

- 要約: @GergelyOrosz への返信で、計画は適切な忠実度で行う場合にのみ有効だと述べた。/wayfinder などで1か月かけて計画しても望むものが得られないという話をいまだに聞く。テキスト中心の計画が原因の可能性がある。エージェントによりプロトタイプ作成と早期フィードバック収集はかつてなく容易になったので、アジャイルも AI で良くなると述べた。
- 原文引用: "Yes, but only if it's done at the right fidelity. I still hear stories of folks taking a month to plan something (with, say, /wayfinder) and not getting what they want at the end. That's probably because they're mostly planning with text, not code. Building prototypes and gathering early feedback has never been easier with agents. So agile is ALSO better with AI"（2026-11-10 19:24 JST の返信。個別ページで全文を確認。原文は段落区切りあり）
- 情報源: x-planning-right-fidelity-2026-11-10
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-10 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120100383527682165。主張 #210 として監査表へ追加した。

### 2026-11-10: ウォーターフォールとアジャイルの違いは薄れた

- 要約: @GergelyOrosz への自己スレッドの返信で、ウォーターフォールとアジャイルの違いは薄れたと述べた。違いは人間の労働の適用方法にあった。今は基本的に「計画するか、どれだけ、どの忠実度でか」という問題になったと述べた。
- 原文引用: "Essentially the differences between waterfall and agile have faded. Because the differences were about how you applied human labour. Now, it's basically "do you plan? how much? at what fidelity?""（2026-11-10 19:26 JST の返信。個別ページで全文を確認。原文は段落区切りあり）
- 情報源: x-waterfall-agile-distinction-faded-2026-11-10
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-10 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120100656195555654。主張 #211 として監査表へ追加した。

### 2026-11-10: エージェントはグッドハートの法則を大幅に悪化させる

- 要約: エージェントはグッドハートの法則を大幅に悪化させると述べた。エージェントは指標のハックが非常にうまいので、PR数などを追跡する組織は破綻している。生産性の測定はもともと不可能だったが、今では積極的に有害になりうると述べた。
- 原文引用: "Agents make Goodhart's Law a LOT worse: "When a measure becomes a target, it ceases to be a good measure." Agents are incredibly good at gaming metrics. So any organisation that says "we track your number of PR's" is fucked. Measuring productivity was already impossible. Now it might be actively harmful."（2026-11-10 19:36 JST の投稿。個別ページで全文を確認。原文は段落区切りあり）
- 情報源: x-goodhart-agents-worsen-measurement-2026-11-10
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-10 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120103371335962979。主張 #212 として監査表へ追加した。

### 2026-11-10: grilling 用の decision ticket ボードを試作中

- 要約: grilling 用の別の UI を試作中だと投稿した。チームが実装前に決定について話し合える共有の「decision ticket」ボードで、アライメントをレビューまで残さず早期に済ませるという趣旨。
- 原文引用: "Playing around with a different UI for grilling. A shared 'decision ticket' board, where your team can talk through decisions before implementation. Why leave all the alignment until review - get it done early"（2026-11-10 21:45 JST の投稿。個別ページで全文を確認）
- 情報源: x-grilling-decision-ticket-board-2026-11-10
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-10 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120135880916808093。画像添付あり（t.co/ZiMABVXnWA）。主張 #213 として監査表へ追加した。

### 2026-11-11: 複数リポジトリでエージェントを動かす「Home Repo」の方法を投稿

- 要約: 複数のリポジトリでエージェントを同時に動かす方法として、スキル・steering files・wiki を1か所に置く「Home Repo」を提示した。エージェントは Home Repo で動かし、AGENTS.md に他リポジトリへのポインタを置く（skills は ~/repos/skills、Sandcastle は ~/repos/sandcastle へ clone）。利点として、steering files とツールを1か所に置けること、エージェントを動かす場所が1か所になること、複数リポジトリにわたる大規模な変更ができることを挙げた。前日のコースで話した内容で、受講者に好評だったと述べた。同投稿への返信9件でも Home Repo の運用（チームの財産、worktree、クロスリポジトリの issue の置き場所など）に答えた。
- 原文引用: "I have a very simple solution - the Home Repo"（2026-11-11 06:03 JST の投稿。個別ページで全文を確認）
- 情報源: x-home-repo-multi-repo-agents-2026-11-11
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-11 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120260969750540327。画像添付あり（Catalin氏の投稿のスクリーンショット、t.co/umO84wVD7a）。主張 #214 として監査表へ追加した。返信9件は台帳のみ（ID 2120261712699900309、2120262332354077102、2120262371075670256、2120262528701956125、2120269279991836878、2120273977385922673、2120274646348030270、2120274753219068368、2120274797448069515）。

### 2026-11-11: コースで最も受講者を驚かせているのは DDD だと投稿

- 要約: コースで受講者を最も驚かせているのはエージェントの話ではなく DDD（ドメイン駆動設計）だと投稿した。ユビキタス言語を作り、エージェントとともに使い、コードをそれに合わせてリファクタリングするという趣旨で、「どれだけ良いか信じられないほどだ」と述べた。
- 原文引用: "As expected, the thing that is blowing people's minds most in my course is not the agentic stuff. It's the DDD stuff - domain-driven design. Building a ubiquitous language, using it with the agent, and refactoring the code to use it. Just bonkers how good it is"（2026-11-11 22:06 JST の投稿。個別ページで全文を確認）
- 情報源: x-course-ddd-most-mind-blowing-2026-11-11
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-11 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120503390333768170。リンクなし。主張 #215 として監査表へ追加した。

### 2026-11-11: grill では毎回 grill-with-docs を使うと返信

- 要約: grill のたびに grill-with-docs を使うべきだと返信した。@_thneed の「grill-with-docs I think?」という問いに対するもので、「Correct, use it every time you grill」と述べた。
- 原文引用: "Correct, use it every time you grill"（2026-11-11 22:54 JST の返信。個別ページで全文を確認）
- 情報源: x-grill-use-every-time-2026-11-11
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-11 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120515557371871613。リンクなし。主張 #216 として監査表へ追加した。

### 2026-11-12: Pi の作者らとのライブインタビューを月曜 16:20 UTC に実施すると告知

- 要約: Pi の作者 @mitsuhiko と @badlogicgames とのライブインタビューを月曜 16:20 UTC（2026-11-17 01:20 JST）に実施すると告知した。AI 時代のコードの書き方について creators of Pi から学ぶ趣旨で、YouTube ライブへのリンクを付けた。
- 原文引用: "Super excited to be doing another one of my live interviews / This time, with two legends in the space: @mitsuhiko and @badlogicgames / You'll learn how the creators of Pi think code should be written in the AI age / Monday, 4:20PM UTC"（2026-11-12 01:31 JST の投稿。個別ページで全文を確認）
- 情報源: x-pi-live-interview-creators-2026-11-12
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-12 の前方キャッチアップ）
- 内容の裏付け: あり（YouTube ライブ「LIVE: Writing code that doesn't suck with the creators of Pi」のページで 2026/11/17 1:20 開始予定を確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120554967035433183。リンク：https://www.youtube.com/live/ZBTegd8DUZM。主張 #217 として監査表へ追加した。

### 2026-11-12: 非コーディング業務への DDD の適用は非常にうまくいくと返信

- 要約: 非コーディング業務への DDD の適用について「Extremely well」と返信した。@builtwithjon の「How well does this work for non-coding work? I'm thinking of DDD'ing my entire business repo.」という問いに対するもので、業務プロセスを言語で固めれば、それを助けるアプリを作るのはごく簡単になるという趣旨で述べた。
- 原文引用: "Extremely well / Especially because once you nail down your processes in language it's then pretty trivial to build an app to help you"（2026-11-12 04:54 JST の返信。個別ページで全文を確認）
- 情報源: x-ddd-non-coding-work-2026-11-12
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-12 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120606009861284188。リンクなし。主張 #218 として監査表へ追加した（04:56 の引用投稿と同一の主張）。

### 2026-11-12: 業務プロセスを言語で記述できればソフトウェアは半分できたも同然だと投稿

- 要約: @builtwithjon の投稿を引用し、業務プロセスを明確で一貫した言語で記述できれば、自動化に必要なソフトウェアは半分できたも同然であり、DDD はかつてないほど強力だと投稿した。
- 原文引用: "One odd quirk of AI is that if you can describe your business processes in clear, consistent language... / ...you've already half-built all the software you need to automate the process / DDD has never been more powerful"（2026-11-12 04:56 JST 最終更新の引用投稿。個別ページで全文を確認。中間の「...」は投稿本文そのものに含まれる文字）
- 情報源: x-ddd-describe-business-processes-2026-11-12
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-12 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120606575819956439。引用元: https://x.com/builtwithjon/status/2120555188906041811。編集済み投稿（旧バージョン ID 2120606488372957346）。主張 #218 として監査表へ追加した。

### 2026-11-12: エージェントに「treat me like a tool call」と指示したと投稿

- 要約: エージェントに「treat me like a tool call」と指示した、と単独投稿で述べた。エージェントへの指示の言い回しに関する発言。
- 原文引用: "I just told my agent "treat me like a tool call" So degrading"（2026-11-12 17:28 JST の投稿。2026-11-12 の前方キャッチアップで確認）
- 情報源: x-agent-treat-me-like-tool-call-2026-11-12
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-12 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120795868509151239。リンクなし。主張 #219 として監査表へ追加した。

### 2026-11-12: Home Repo パターンの記事公開を告知

- 要約: 複数リポジトリにまたがるエージェント運用の単純な解決策として、Home Repo パターンの正式な記事を公開したと告知した。組織のリポジトリに適用して自分で設定するのを助けるプロンプトが記事に含まれている。
- 原文引用: "Published a proper article on the Home Repo pattern - the simple solution to running agents across multiple repos. / Contains a prompt you can run on your org's repos to help you set it up for yourself. / Enjoy your new home"（2026-11-12 20:18 JST の投稿。2026-11-13 の前方キャッチアップで個別ページ確定）
- 情報源: x-home-repo-pattern-article-2026-11-12
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: あり（リンク先の記事ページ「The Home Repo Pattern」（aihero.dev、公開 2026-11-12）でパターンの内容とセットアップ用プロンプトを確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120838662254420341。リンク：https://www.aihero.dev/the-home-repo-pattern。主張 #220 として監査表へ追加した（20:52 の動画投稿、20:53 のプロンプト提示と同一の主張）。

### 2026-11-12: Home Repo パターンを動画で提案

- 要約: 複数リポジトリにまたがるエージェント作業の煩わしさ（スキル・ステアリングファイル・ツールの置き場所の問題）を挙げ、数か月使ってきた解決策として Home Repo パターンを動画（約8分53秒）で提案した。20:18 の記事投稿と同一テーマの動画版。
- 原文引用: "Working with agents across multiple repos is a pain / Where do you put the skills? The steering files? The tooling? / Let me propose a solution I've been using for months (that I thought was too boring and obvious to post) / It's a pattern called the Home Repo. Enjoy:"（2026-11-12 20:52 JST の投稿。2026-11-13 の前方キャッチアップで個別ページ確定）
- 情報源: x-home-repo-pattern-video-2026-11-12
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: あり（リンク先の記事ページ「The Home Repo Pattern」でパターンの内容を確認。動画の音声内容は 2026-11-21 の全編解析で確認済みで、YouTube 版と同一の動画であることも確定）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120847219788308872。リンクなし（文末の t.co は動画自体へのリンク）。主張 #220 として監査表へ追加した。

### 2026-11-12: Home Repo 設定用のコピー可能なプロンプトを提示

- 要約: 20:52 の動画投稿への自己返信で、自分の Home Repo を設定するためのコピー可能なプロンプトを提示した。プロンプト自体はリンク先の記事ページに掲載されている。
- 原文引用: "Here's a copy-pasteable prompt you can use to set up your own home repo:"（2026-11-12 20:53 JST の返信。2026-11-13 の前方キャッチアップで個別ページ確定）
- 情報源: x-home-repo-setup-prompt-2026-11-12
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: あり（リンク先の記事ページ「The Home Repo Pattern」に同一のセットアップ用プロンプトが掲載されていることを確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120847356539400629。リンク：https://www.aihero.dev/the-home-repo-pattern。主張 #220 として監査表へ追加した。

### 2026-11-12: フォロワー数の節目への感謝を投稿

- 要約: 1月に20万、8月に30万を達成し、2週間後に40万に到達する見込みだと述べて、X での1年への感謝を単独投稿で述べた。
- 原文引用: "Hit 200K in January / Hit 300K in August / Will hit 400K in 2 weeks' time / Thanks for a crazy year on X, folks. Glad you're enjoying it!"（2026-11-12 21:19 JST の投稿。2026-11-12 の前方キャッチアップで確認）
- 情報源: x-follower-milestone-400k-2026-11-12
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-12 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2120854082730541515。リンクなし。23:52 JST 時点のプロフィール表示はフォロワー数 38.9 万。主張 #221 として監査表へ追加した。

### 2026-11-12: 動画「The Home Repo」で Home Repo パターンを長尺解説

- 要約: Home Repo パターンを約9分の動画で長尺解説した。コホートの office hours が起源であること、Home Repo の中に公開しない private skills と版管理された settings.json があること、新規マシンではエージェントが不足リポジトリを clone し worktree で並行作業すること、適用規模は 20〜40 リポジトリ程度で 400 級では AGENTS.md の progressive disclosure が必要になること、Home Repo が Karpathy 流の LLM wiki を兼ねることなどを述べた。X 投稿版の動画と同一の動画であることを書き起こし照合で確定した。
- 情報源: youtube-hWe-j78vNpc
- 出所の確かさ: 高（本人の動画を全編解析、2026-11-21）
- 内容の裏付け: 記事「The Home Repo Pattern」と画面表示（本人の CLAUDE.md 実物）で裏付け
- 主張の状態: 新規
- メモ: 主張 #246 として監査表へ追加し、主張 #220 の未確認事項（動画の音声内容）を解消した。

### 2026-11-12: Short「The Home Repo Pattern」で Home Repo を短尺で紹介

- 要約: Home Repo パターンを Short で短尺紹介した（単一の home リポジトリへのスキル等の集約、ポインタは AGENTS.md 内の実パス、30〜40リポジトリでの重複解消）。長尺版 yt-hWe-j78vNpc の凝縮版で、新規の主張はない。
- 情報源: youtube-zyQxyNQZ8B4
- 出所の確かさ: 高（本人の動画を全編解析、2026-11-21）
- 内容の裏付け: 記事「The Home Repo Pattern」と長尺動画で同一内容を確認済み
- 主張の状態: 既存（長尺動画・記事と同一の主張であり、そちらで扱う）

### 2026-11-13: 重要な PR には動画を添える夢と /animatic スキルを投稿

- 要約: 重要な PR にはすべて、その仕組みを示す動画を添えるのが夢であり、そのための /animatic スキルに取り組んでいると単独投稿で述べた。
- 原文引用: "My dream is for every important PR to be accompanied by a video that shows folks how it works" / "Working on an /animatic skill for this"（2026-11-13 17:21 JST の投稿。2026-11-13 の前方キャッチアップで確認）
- 情報源: x-animatic-pr-video-dream-2026-11-13
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: あり（21:00 の投稿で /setup-animatic と /animatic の2スキルとプレビュー動画が提示された）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121156583979962734。リンクなし。主張 #222 として監査表へ追加した。

### 2026-11-13: /animatic の目下の問題は遅延だと自己返信

- 要約: 17:21 の /animatic 投稿への自己返信で、目下の問題は遅延であり、できるだけ速くしようとしていると述べた。
- 原文引用: "The problem at the moment is latency - trying to get the thing as fast as possible"（2026-11-13 17:22 JST の返信。2026-11-13 の前方キャッチアップで確認）
- 情報源: x-animatic-latency-problem-2026-11-13
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121156751307481134。リンクなし。主張 #222 として監査表へ追加した。

### 2026-11-13: /animatic の改善を示す Before/After 比較表を投稿

- 要約: 17:21 の /animatic 投稿への自己返信で「Getting better」と述べ、/animatic 生成の Before/After 比較表の画像を付けた。表の数値は Wall clock 397秒→96秒、Model time 244秒→85秒、Turns 27→12、Cost $1.38→$0.49、Script time per build 〜50秒（未検証）→〜6秒（全フレーム検証済み）。
- 原文引用: "Getting better"（2026-11-13 19:53 JST の返信。画像付き。2026-11-13 の前方キャッチアップで確認。画像の展開先は月次確認のブラウザ走査で確認）
- 情報源: x-animatic-getting-better-2026-11-13
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: あり（画像の比較表そのものが改善の実物である。ただし表の数値が何の計測かは投稿からは分からず留保とする）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121194833176105259。画像: https://x.com/mattpocockuk/status/2121194833176105259/photo/1。主張 #222 として監査表へ追加した。

### 2026-11-13: /setup-animatic と /animatic の2スキルを開発中と告知

- 要約: /setup-animatic（道具選びとセットアップ）と /animatic（アップロード用動画の作成）の2スキルを開発中で、しばらく使ってきたとしてプレビュー動画を提示した。
- 原文引用: "Tired of walls of markdown? Try an /animatic. / I'm working on two skills: / - /setup-animatic, that chooses the tooling and sets it up on your machine (or a remote machine) / - /animatic, that creates a video ready for upload / I've been using them for a while. Here's a preview:"（2026-11-13 21:00 JST の投稿。2026-11-13 の前方キャッチアップで確認）
- 情報源: x-setup-animatic-two-skills-preview-2026-11-13
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: あり（プレビュー動画 1分42秒の実物を確認。タイトルカードは「PROPOSAL · MATTPOCOCK/SKILLS — An animatic on every PR — two in-progress skills」。動画の音声内容は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121211579098083668。動画: https://x.com/mattpocockuk/status/2121211579098083668/video/1。主張 #222 として監査表へ追加した。

### 2026-11-13: /animatic は Playwright の撮影物も取り込めると返信

- 要約: @p_wilfried_ 宛て返信で、Playwright 等で撮ったスクリーンショット／動画も取り込めるが、それでも時間はかからないと述べた。
- 原文引用: "No - it can also incorporate screenshots/videos taken by Playwright etc, but still doesn't take long."（2026-11-13 22:23 JST の返信。2026-11-13 の前方キャッチアップで確認）
- 情報源: x-animatic-playwright-screenshots-2026-11-13
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121232432322015368。リンクなし。主張 #222 として監査表へ追加した。

### 2026-11-13: セットアップは animatic 無しでも必須で信頼性を上げると返信

- 要約: @p_wilfried_ 宛て返信で、animatic を作らなくてもセットアップは必須であり、エージェントの作業がずっと信頼できるようになると述べた。
- 原文引用: "IMO you HAVE to set this up even if you don't want to do animatics, it makes any agent's work so much more reliable"（2026-11-13 22:53 JST の返信。2026-11-13 の前方キャッチアップで確認）
- 情報源: x-animatic-setup-reliability-2026-11-13
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121240050197532898。リンクなし。主張 #222 として監査表へ追加した。

### 2026-11-13: animatic の量産には再利用可能なプロセスが貴重だと返信

- 要約: @synthshareai 宛て返信で、animatic は1本なら簡単に作れるが、たくさん作るなら再利用可能なプロセスが非常に貴重だと述べた。
- 原文引用: "Of course it's simple to make one of these, once / But if you want to make a lot of them, having a reusable process is invaluable"（2026-11-13 23:19 JST の返信。2026-11-13 の前方キャッチアップで確認）
- 情報源: x-animatic-reusable-process-2026-11-13
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-13 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121246524395098439。リンクなし。主張 #222 として監査表へ追加した。

### 2026-11-14: /animatic の音声・遅延・字幕・品質への言及を返信

- 要約: @_onmax 宛て返信で、/animatic について音声は設定可でたいてい2倍速で見る、遅延とトークン消費が大きな懸念で単純さを保つことが必須、字幕をオンにする、品質は悪くないが驚くほどではない、と述べた。
- 原文引用: "1. Yep, voice is configurable and mostly you'll watch these on 2x speed / 2. Latency and token spend is a huge concern with these so IMO keeping things simple is essential / 3. Turn closed captions on / 4. It's fine, not amazing"（2026-11-14 04:48 JST の返信。2026-11-14 の前方キャッチアップで確認）
- 情報源: x-animatic-voice-latency-captions-2026-11-14
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-14 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121329381041684601。リンクなし。主張 #222 として監査表へ追加した。

### 2026-11-15: チケットは個別作業への指示で完了とともに閉じると返信

- 要約: @nateberkopec の「仕様を issue やチケットのバックログに変える AI SDLC ワークフロー」への返信で、チケットは個別の作業への指示にすぎず、作業完了とともに閉じるものであり、目的地だけを選んで進むのではなく右左の指示も与えることに例えた。
- 原文引用: "Madness / A ticket is just an instruction to do a discreet piece of work, closed as soon as the work is complete / This is like saying you can only navigate by choosing a destination, not giving right/left directions"（2026-11-15 00:44 JST の返信。全文は月次確認のブラウザ走査で個別ページ確定）
- 情報源: x-tickets-instructions-close-on-done-2026-11-15
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-15 の前方キャッチアップと月次確認）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121630366180192528。リンクなし。返信先は @nateberkopec の「Any AI SDLC workflow which involves taking a spec and turning it into a backlog of issues or tickets」という投稿。主張 #223 として監査表へ追加した。

### 2026-11-15: チケットは目的地への実装上の詳細にすぎないと返信

- 要約: @_lopopolo・@nateberkopec 宛て返信で、チケットを価値あるものとして扱ってはいないが、それは目的地へ向かう途中の実装上の詳細にすぎず、価値が低いことには同意するが「使うな」と言うのはおかしいと述べた。00:44 のチケット観の続き。
- 原文引用: "But I'm not treating the ticket as anything valuable, it's just an implementation detail on the way to the destination. / I agree that they aren't worth much, but saying don't use them is just odd"（2026-11-15 17:51 JST の返信。2026-11-15 の月次確認で確認）
- 情報源: x-tickets-implementation-detail-2026-11-15
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-15 の月次確認）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121888708005900582。リンクなし。主張 #223 として監査表へ追加した。

### 2026-11-15: /animatic は何のスキルが解決するのかと問う返信

- 要約: @codemonkeyz31 宛て返信で、11-13 の /animatic 投稿への返信スレッドにおいて「どういう意味か。何のスキルがこれを解決するのか」と問うた。
- 原文引用: "How so? What skill is this solving for?"（2026-11-15 17:58 JST の返信。2026-11-15 の月次確認で確認）
- 情報源: x-animatic-what-skill-solving-for-2026-11-15
- 出所の確かさ: 高（本人の返信をログイン済みブラウザで直接確認、2026-11-15 の月次確認）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2121890503163630045。リンクなし。主張 #222 として監査表へ追加した。

### 2026-11-09: Evalite を非推奨化し Langfuse への移行を案内

- 要約: mattpocock/evalite の README に非推奨の通知と Langfuse への移行案を追加し、Evalite を非推奨化した（PR #409、2026-11-09 マージ）。
- 原文引用: （コミットメッセージ）"Deprecate Evalite: add notice and Langfuse migration notes to README"（コミット 3584b77。GitHub API で確認）
- 情報源: github-evalite-deprecation-2026-11-09
- 出所の確かさ: 高（本人のリポジトリのコミットと PR を GitHub API で直接確認、2026-11-15 の月次確認）
- 内容の裏付け: あり（README の変更コミットそのものが実物である）
- 主張の状態: 新規
- メモ: 参照先: https://github.com/mattpocock/evalite/pull/409。マージコミット 4129d73。主張 #224 として監査表へ追加した。

### 2026-11-16: 2025年11月以降の AI コーディング史を綴る

- 要約: 2025年11月以降の AI コーディング史を月ごとに綴った長文の単独投稿。Opus 4.5 のリリースと OpenClaw の構築、モデルがコーディング作業の 95% をこなせるという合意、Ralph loops の流行、認知負債への懸念、スキルの爆発、SOTA 開発者が数か月コードを書いていないこと、HTML の不合理な有効性、Loop Engineering、software factory 講演の氾濫、Opus 5 と ASD-STE100、Grok Bot と manager スレッド、約束された速度向上の未実現、No-slop manifesto と並べ、TL;DR として「誰もコードを書かなくなっており、その意味をまだ模索中」と締めた。
- 原文引用: "TL;DR: no-one is writing code anymore, and we are still figuring out what that means"（2026-11-16 20:16 JST の単独投稿。2026-11-17 の前方キャッチアップで個別ページで全文を確認）
- 情報源: x-ai-coding-history-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122287575557706226。リンクなし。主張 #226 として監査表へ追加した。

### 2026-11-16: 手でコードを書いている人をもう知らないと返信

- 要約: @paulbkimdev 宛て返信で、手でコードを書いている人をもう知らないと述べた。
- 原文引用: "I don't know anyone still writing code by hand"（2026-11-16 20:44 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-no-one-writing-code-by-hand-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122294784236966191。リンクなし。主張 #226 として監査表へ追加した。

### 2026-11-16: Home Repo の llm-wiki を説明する返信

- 要約: @nateberkopec 宛て返信で、Home Repo の llm-wiki について説明した。良いツイート／Discord メッセージ／Slack メッセージ／Gmail／YouTube コメント／LinkedIn コメントをすべて取り込み、聴衆の理解に不可欠だと述べた。主張には日付（日付またはコミットへの permalinks）を必ず付け、古くなりにくくしている。いずれ圧縮が必要になるが、まだ必要はないと述べた。
- 原文引用: "Yes, I use a llm-wiki in my home repo, it ingests every good tweet/Discord message/Slack message/gmail/YouTube comment/LinkedIn comment"（2026-11-16 20:22 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-llm-wiki-home-repo-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122289114183516440。リンクなし。主張 #225 として監査表へ追加した。

### 2026-11-16: llm-wiki の具体例を挙げる返信

- 要約: @mattpocockuk・@nateberkopec 宛て自己返信で、llm-wiki の具体例を挙げた。「/wayfinder について人々は何に混乱しているか」「今何を聞かれているか」「コンピレーション動画にできる100のヒントを出して」といった質問に答えられ、回答の質は非常に高いと述べた。
- 原文引用: "As a concrete example, it allows me to answer questions like: \"What do people get confused about with /wayfinder?\""（2026-11-16 20:23 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-llm-wiki-concrete-examples-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122289504027546106。リンクなし。主張 #225 として監査表へ追加した。

### 2026-11-16: llm-wiki は記憶ではなくエージェント向けデータ構造だと返信

- 要約: @mattpocockuk・@nateberkopec 宛て自己返信で、llm-wiki を「記憶」とは呼ばず、既存のデータから作るエージェント向けのデータ構造だと述べた。
- 原文引用: "But I wouldn't really describe it as \"memory\", it's just creating a more agent-friendly data structure out of existing data"（2026-11-16 20:24 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-llm-wiki-not-memory-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122289744243503184。リンクなし。主張 #225 として監査表へ追加した。

### 2026-11-16: 速度は欠陥率次第だと返信

- 要約: @ddyods 宛て返信で、速度は欠陥率次第で、バグを抑えなければ 1倍（あるいはそれ以下）に落ちると述べた。
- 原文引用: "IMO it all depends on the defect rate, you WILL get slowed back down to 1x (or slower) if you don't stay on top of bugs"（2026-11-16 20:30 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-defect-rate-speed-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122291330038874532。リンクなし。主張 #229 として監査表へ追加した。

### 2026-11-16: SOP は人間監査、llm-wiki は時々の監査でよいと返信

- 要約: @nateberkopec 宛て返信で、llm-wiki は3時間ごとに最新のものを集めると述べ、SOP はより構造化して人間が監査すべきで、llm-wiki は時々の人間監査でよいと述べた。
- 原文引用: "Yes I would agree with that prior - i.e. SOP's should be more structured and largely human-audited. LLM-wiki only needs occasional human audit"（2026-11-16 20:53 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-sop-human-audit-llm-wiki-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122296878008283161。リンクなし。主張 #225 として監査表へ追加した。

### 2026-11-16: @poteto の講演「nuance tends to lead to slop」を紹介

- 要約: @poteto の AIE Code 講演を「excellent」と紹介する単独投稿。最も独創的な要点として「nuance tends to lead to slop」を挙げ、品質を上げるにはエージェントの判断からニュアンスを除く API と自動チェックを設計すべきだと述べた。useEffect の禁止、説明コメントの 99% の禁止、複雑さを隠す API の作成を挙げた。添付画像は講演スライド。
- 原文引用: "\"nuance tends to lead to slop\""（2026-11-16 22:11 JST の単独投稿。2026-11-17 の前方キャッチアップで個別ページで全文を確認）
- 情報源: x-poteto-talk-nuance-slop-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122316570852487441。投稿自体に外部リンクはなく、添付画像は講演スライド。「Full talk below」は自己返信 2122316636895981883 の YouTube リンクを指す。講演動画の内容自体は未確認（Lauren Tan 調査で全編解析の対象）。主張 #227 として監査表へ追加した。

### 2026-11-16: 「SOTA」は自分にとっての SOTA だと返信

- 要約: @paulbkimdev 宛て返信で、「SOTA」と言うときは自分にとっての SOTA を意味すると述べ、自分の見方だけが重要だと思うほど近視眼的だと思われるならブロックに値するほどの非常識さだと述べた。
- 原文引用: "I suppose I meant \"SOTA to me\", or \"what I consider SOTA\""（2026-11-16 22:13 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-sota-to-me-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122317108394565741。リンクなし。主張 #228 として監査表へ追加した。

### 2026-11-16: Pi 開発者へのインタビュー配信を告知

- 要約: Pi の開発者 @badlogicgames と @mitsuhiko を招き、現在のソフトウェアエンジニアリングのメタについてインタビューする YouTube ライブを告知する単独投稿。「もっとゆっくり進む必要があるかもしれない」と述べた。開始は 4:20PM UTC（2026-11-17 01:20 JST）。
- 原文引用: "Starting in a couple of hours! / I'll be interviewing @badlogicgames and @mitsuhiko about the current software engineering meta"（2026-11-16 22:47 JST の単独投稿。2026-11-17 の前方キャッチアップで個別ページで全文とリンク先を確認）
- 情報源: x-pi-creators-interview-announce-2026-11-16
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122325627529519558。リンク先は YouTube ライブ「LIVE: Writing code that doesn't suck with the creators of Pi」（https://www.youtube.com/live/ZBTegd8DUZM、Matt Pocock チャンネル）。動画自体は情報源 youtube-ZBTegd8DUZM として登録済み（全編解析は 2026-11-21 に実施済み）。主張 #230 として監査表へ追加した。

### 2026-11-17: 用語集と ADR はコードで表現できないもののためにあると返信

- 要約: @kevinjrosenberg・@poteto 宛て返信で、コードで表現できないものについては用語集と ADR を明示的に用意すると述べた。
- 原文引用: "Define 'heavily'? Just a glossary and some ADR's explicitly for stuff the code can't represent"（2026-11-17 00:22 JST の返信。2026-11-17 の前方キャッチアップで確認）
- 情報源: x-glossary-adrs-2026-11-17
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-17 の前方キャッチアップ）
- 内容の裏付け: 対象外（発言の存在自体が主題）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122349585385525621。リンクなし。主張 #231 として監査表へ追加した。

### 2026-11-17: 「Prompt of the day」として XState v6 beta の評価軸を提示

- 要約: XState v6 beta を評価する手順を提示した。問題の特定、ドラフト PR での概念実証、結果の完全な検証ののち、API のニュアンスの少なさ、型安全性、テスト容易性、循環的複雑性、ドキュメント品質、デプロイ変更の6軸で採点し総合推奨を出す。あわせて自己返信で Stately の告知記事「Announcing XState v6 beta」（2026-11-05 公開）を共有した。
- 原文引用: "Let's assess the XState v6 beta"／"XState v6 Beta (nice work @DavidKPiano)"（2026-11-17 18:11 JST の単独投稿と自己返信。2026-11-18 の前方キャッチアップで検索結果で全文を確認し、リンク先は個別ページで展開先を確認）
- 情報源: x-prompt-of-the-day-xstate-v6-2026-11-17、x-xstate-v6-beta-announce-2026-11-17
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-18 の前方キャッチアップ）
- 内容の裏付け: あり（Stately の告知記事「Announcing XState v6 beta」が存在し、投稿の日時・内容と一致した。記事内容そのものの精読は未実施）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122618527840354327、https://stately.ai/blog/2026-11-05-xstate-v6-beta。主張 #232 として監査表へ追加した。

### 2026-11-17: /constrain 構想——好みのツールを極端に制約する実験を提示

- 要約: 選択肢が多すぎることがエージェントに悪いなら、好みのツールを極端に制約した版を作る実験を提示した。React は使えるが状態は Zustand／useReducer のみに限定するなど、厳しい lint ルールでニュアンスを削り「成功のブラックホール」を作る。/constrain と呼ぶことを考えている。
- 原文引用: "Thinking of calling it /constrain"（2026-11-17 20:53 JST の単独投稿。2026-11-18 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-constrain-experiment-2026-11-17
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-18 の前方キャッチアップ）
- 内容の裏付け: なし（本人の構想の表明であり、実装・公開は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122659341685694586。リンクなし。主張 #233 として監査表へ追加した。

### 2026-11-17: Pi の作者2名を招いたライブ配信「Writing code that doesn't suck」を実施

- 要約: Pi の作者 Armin Ronacher と Mario Zechner を招いたライブ配信を司会した。本人は、エージェントは戦術的作業に強く戦略的作業に弱いこと、手書きコードは今年初めにほぼゼロになり現在の変化点は人間レビューの量であること、配信当日の朝に Lauren Tan の AIE 講演を見て "nuance often leads to slop" を引用したこと、検証については「制約と少ない選択肢でエージェントが成功できる環境を作る」側であることを述べた。ゲストの発言は本人の主張と分離して証拠ファイルに記録した。
- 情報源: youtube-ZBTegd8DUZM
- 出所の確かさ: 高（配信を全編解析、2026-11-21。話者は画面ラベルと自己紹介で特定）
- 内容の裏付け: 本人の発話による裏付け（ゲスト発言は分離）
- 主張の状態: 新規
- メモ: 主張 #247 として監査表へ追加し、主張 #227 へ本動画を根拠情報源として追加した。公開録画は Armin の自己紹介の途中から始まっており、冒頭数秒は録画自体に含まれていない。

### 2026-11-18: XState v6 beta は未採用だがレンダリング3倍速の誤りを指摘したと返信

- 要約: @shuba_dev への返信で、XState v6 beta は未採用だが、既存の実装の大きな誤りを指摘し、レンダリングを3倍速くする修正につながったと述べた。
- 原文引用: "Yes, we decided not to adopt it yet but it pointed out a big mistake in what I was already doing that speeds up renders by 3x"（2026-11-18 00:48 JST の返信。2026-11-18 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-xstate-v6-not-adopted-render-3x-2026-11-18
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-18 の前方キャッチアップ）
- 内容の裏付け: なし（本人の申告のみ。誤りの内容と修正の実物は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2122718523768426931。リンクなし。主張 #234 として監査表へ追加した。

### 2026-11-14: 無料メールコース「AI Skills for Real Engineers」全7回を完結

- 要約: Muse 専用 Gmail で受信した全7回のメールを確認した。Day 1 はスキルを「自分の意思決定をエンコードしたワークフロー」と定義し AI Hero の9スキルをエージェントへ入れる手順、Day 2 はあいまいな指示から作らせず /grill-with-docs で不足を埋める、Day 3 は分からない問いは「おもちゃ版」で検証する、Day 4 は作業を隔離されたサンドボックスで行う、Day 5 は安全な作業場所の6習慣、Day 6 はまずコンテキストを作り次にものを作る、Day 7 は「何を」ではなく「なぜ／どこで／誰が」を伝える振り返り。2026-11-06〜13 に配信され、11-14 に修了証明書のメールが届いた。
- 原文引用: 「AI Skills for Real Engineers: Free Seven-Lesson Email Course」（申込ページのタイトル。2026-11-19 の前方キャッチアップで Gmail の受信7通と修了メールを確認し、要旨を記録）
- 情報源: email-ai-skills-day1、email-ai-skills-day2、email-ai-skills-day3、email-ai-skills-day4、email-ai-skills-day5、email-ai-skills-day6、email-ai-skills-day7、aihero-skills-subscribe
- 出所の確かさ: 高（本人のメールを Muse 専用 Gmail で直接確認、2026-11-19 の前方キャッチアップ）
- 内容の裏付け: あり（申込ページの存在と7通の配信を確認した。クイズへの回答・確認ボタン・証明書リンクのクリックはしていない）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/skills/subscribe。主張 #242 として監査表へ追加した。

### 2026-11-19: Home Repo を使うと返信

- 要約: @stevebeauge への返信で Home Repo を使うと述べ、YouTube「The Home Repo」動画へのリンクカードを添えた。
- 原文引用: "I'd use a Home Repo:"（2026-11-19 01:37 JST の返信。2026-11-19 の前方キャッチアップで検索結果で全文を確認し、リンク先は個別ページで展開先を確認）
- 情報源: x-home-repo-recommend-2026-11-19、youtube-hWe-j78vNpc
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-19 の前方キャッチアップ）
- 内容の裏付け: あり（リンク先の YouTube 動画「The Home Repo」は既存の情報源として登録済み）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123093348626186625、https://www.youtube.com/watch?v=hWe-j78vNpc。主張 #235 として監査表へ追加した。

### 2026-11-19: 70分の作業実況動画「watch me work」深掘りを投稿

- 要約: 約6か月ぶりの「watch me work」深掘りとして、21,000行 PR の構築を70分で実況する X ネイティブ動画（1:09:30）を添えた。DDD with /grill-with-docs、/retro によるコードベース改善、ヒューマンレビューの効果的な進め方に焦点を当てた。スキルリポジトリは世界で最もスターの多いスキルリポジトリになったと述べた。
- 原文引用: "It's been nearly 6 months since I posted a 'watch me work' deep dive on my skills"（2026-11-19 01:57 JST の単独投稿。2026-11-19 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-watch-me-work-70min-video-2026-11-19
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-19 の前方キャッチアップ）
- 内容の裏付け: あり（2026-11-21 に動画全編を解析し、投稿文の記述が動画内容と一致することを確認。主張 #248・#249 を監査表へ追加した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123098316867051991。動画は X ネイティブでタイトルなし。主張 #236 として監査表へ追加した。

### 2026-11-19: 無料メールコース「AI Skills for Real Engineers」を紹介

- 要約: 自分宛ての自己返信で、開発プロセスを高める無料メールコースを紹介し、申込ページへのリンクカードを添えた。コースは全7レッスン。
- 原文引用: "Here's a free email course you can use to level up your development process:"（2026-11-19 01:58 JST の自己返信。2026-11-19 の前方キャッチアップで検索結果で全文を確認し、リンク先は個別ページで展開先を確認）
- 情報源: x-email-course-ai-skills-2026-11-19、aihero-skills-subscribe
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-19 の前方キャッチアップ）
- 内容の裏付け: あり（申込ページの存在と7通の配信を 2026-11-19 のブラウザ・Gmail 確認で確認した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123098517422129660、https://www.aihero.dev/skills/subscribe。主張 #237 として監査表へ追加した。

### 2026-11-19: Home Repo は問題空間・ドメイン単位で整理できると返信

- 要約: @CrypticTac への返信（@stevebeauge のスレッド）で、Home Repo により、リポジトリ単位ではなく問題空間・ドメイン単位で整理できると述べた。
- 原文引用: "Yep, all of that is true But that allows you to organise things not by repo, but by problem space or domain"（2026-11-19 02:21 JST の返信。2026-11-19 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-home-repo-organise-problem-space-2026-11-19
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-19 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123104323877880108。リンクなし。主張 #238 として監査表へ追加した。

### 2026-11-19: 単一モデルなら home repo に GLOSSARY.md を置くと返信

- 要約: @MiguelColeto への返信で、単一モデルなら home repo に GLOSSARY.md を置くのがよいと述べた。
- 原文引用: "IMO if it's a single model, use a GLOSSARY.md in the home repo"（2026-11-19 16:21 JST の返信。2026-11-20 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-glossary-md-home-repo-2026-11-19
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-20 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ。GLOSSARY.md の扱いは主張 #231 と関連）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123315809800126872。リンクなし。主張 #239 として監査表へ追加した。

### 2026-11-19: Home Repo・セットアップ doctrine の5点を返信

- 要約: @buildwithquinn への返信で、Home Repo・セットアップ doctrine の5点を述べた。コードベースは記憶、セットアップの執拗な剪定、home repo が「3つの主要リポジトリ」問題を解く、セッション開始スキルは不要、サブエージェントの編成は Claude Code で十分。
- 原文引用: "Your codebase is your memory"／"Relentlessly prune your setup"（2026-11-19 16:23 JST の返信。2026-11-20 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-home-repo-five-points-2026-11-19
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-20 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123316173366296886。リンクなし。主張 #240 として監査表へ追加した。

### 2026-11-19: AI Coding Crash Course の非コーディング業務への転用を示唆

- 要約: AI Coding Crash Course を読み返し、その多くが非コーディング業務へ直接転用できると述べ、アイデアを得ているとした。
- 原文引用: "it is insane how much of it can be directly ported to non-coding work"（2026-11-19 18:05 JST の単独投稿。2026-11-20 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-crash-course-non-coding-2026-11-19
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-20 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ。転用の具体例は材料内に無い）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123341910559318124。リンクなし。主張 #241 として監査表へ追加した。

### 2026-11-20: aihero.dev の記事「How To Kill The Bloat In Claude Code's System Prompt」を共有

- 要約: @buildwithquinn への返信で、aihero.dev の記事へのリンクのみを投稿した。
- 原文引用: （リンクのみの投稿のため引用なし。2026-11-20 01:00 JST の返信。2026-11-20 の前方キャッチアップで検索結果で確認し、リンク先は個別ページで展開先を確認）
- 情報源: x-aihero-bloat-system-prompt-article-2026-11-20
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-20 の前方キャッチアップ）
- 内容の裏付け: なし（記事本文の精読は未実施）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123446244551131205、https://www.aihero.dev/how-to-kill-the-bloat-in-claude-codes-system-prompt。主張監査への追加は見送った（リンク共有のみで主張の表明を含まないため）。

### 2026-11-21: 「Prompt of the day」コメントは有害——分類・削除・ADR への移行を提示

- 要約: 「Prompt of the day」として、コードコメントを同語反復・言い訳・陳腐化・意思決定記録の4種に分類し、同語反復／陳腐化は削除、言い訳は削除して issue 化、意思決定記録は ADR へ移すプロンプトを提示した。コメントを禁じる lint ルール、ラチェット方式、/delete-comment スキルの作成、削減行数の見積もりまで含む。「コメントは有害」という立場を表明した。
- 原文引用: "I'm sold - comments considered harmful"（2026-11-21 00:19 JST の単独投稿。2026-11-21 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-prompt-of-the-day-comments-harmful-2026-11-21
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-21 の前方キャッチアップ）
- 内容の裏付け: なし（本人の構想・立場の表明であり、/delete-comment スキルの実装は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123798388227403983。リンクなし。主張 #243 として監査表へ追加した。

### 2026-11-21: 非開発者向け初のスキル /vector を開発中と告知

- 要約: 非開発者向け初のスキル /vector を開発中と告知した。あらゆるタスクへの AI の委譲を導く6ステップのワークフローで、使いやすく、信頼でき、時間とともに改善するもの。企業で VECTOR セッションを運営するためのフレームワークとドキュメントも公開予定で、近日公開とした。
- 原文引用: "Cooking my first skill for non-devs"／"It's called /vector"（2026-11-21 01:05 JST の単独投稿。2026-11-21 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-vector-skill-non-devs-2026-11-21
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-21 の前方キャッチアップ）
- 内容の裏付け: なし（スキルの公開は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123810087361810663。画像1枚付き。主張 #244 として監査表へ追加した。

### 2026-11-21: ADR スレッド——コメントの価値と ADR の使い方を返信

- 要約: @ItsPatrickU とのスレッドで、コメントには削除前に抽出すべき価値があること、ADR は短く鋭いのが最良で驚くべき決定・反転しにくい決定に使うこと、ADR はエージェントが既に検討済みの道を繰り返し勧めないために必須であること、「なぜ置かれたかを知るまではフェンスを外すな」という考え方、コメントがコードベースの「なぜ」の悪い置き場所である以上 ADR が良い置き場所であることを、返信と自己返信で述べた。
- 原文引用: "do not remove a fence until you know why it was put up in the first place"（2026-11-21 03:50〜04:29 JST の返信と自己返信。2026-11-21 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-comments-value-before-deletion-2026-11-21、x-adrs-short-sharp-surprising-2026-11-21、x-adrs-essential-for-agents-2026-11-21、x-do-not-remove-fence-2026-11-21、x-adr-store-of-why-2026-11-21
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-21 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ。主張 #231・#243 と関連）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2123851525571375458、https://x.com/mattpocockuk/status/2123860597963894965、https://x.com/mattpocockuk/status/2123860812607758629、https://x.com/mattpocockuk/status/2123861012550148104、https://x.com/mattpocockuk/status/2123861337650471082。リンクなし。主張 #243 として監査表へ追加した。

### 2026-11-21: ADR 0060「A Thumbnail Diagram is not a Diagram」の実例を投稿

- 要約: course-video-manager の ADR 0060 の全文画像を添えて「Good ADR's are good, actually」と投稿した。命名とデータ関係をめぐる長い grilling の結果の決定で、この ADR が無ければエージェントが置く前提を想像せよと述べた。ADR 0060 は、Thumbnail の図は Diagram モデルに組み込まず Thumbnail が所有する「Thumbnail Diagram」とする決定である（その場編集、スナップショットなし、Snapshot Rule の対象外。Diagram の head からコピーする際はその head を unpreserved な DiagramSnapshot としてピン留めし、コピー元を記録する）。同じころ、自分の ADR 集（docs/adr）へのリンクも共有した。
- 原文引用: "Good ADR's are good, actually"／"Imagine the assumptions the agent would make if this ADR didn't exist."（2026-11-21 17:31 JST の単独投稿。2026-11-22 の前方キャッチアップで個別ページで本文を確認。ADR 原文は GitHub のファイルを 2026-11-23 に取得して確認）
- 情報源: x-adr-0060-thumbnail-diagram-post-2026-11-21、github-mattpocock-course-video-manager-adr-0060
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-22 の前方キャッチアップ。ADR 原文は本人のリポジトリの一次ファイル）
- 内容の裏付け: あり（ADR 原文ファイルを GitHub API で取得し、投稿画像の要旨と一致することを確認した）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124058139477594142、https://github.com/mattpocock/course-video-manager/blob/main/docs/adr/0060-a-thumbnail-diagram-is-not-a-diagram.md。ADR 集へのリンク共有は https://x.com/mattpocockuk/status/2124057153753506191（台帳のみ）。主張 #254 として監査表へ追加した。

### 2026-11-21: ドメイン言語が整えば関連 ADR は検索で提示されると返信

- 要約: @f_stack_snack への返信で、ドメイン言語が正しく整っていれば（物事の名前が一致していれば）、関連する ADR は適切な語で検索するたびに提示されるようになると述べた。
- 原文引用: "If your domain language is set up right, i.e. things are named the same, then relevant ADR's are going to be shown whenever it searches for the right terms"（2026-11-21 17:42 JST の返信。2026-11-22 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-domain-language-adr-discovery-2026-11-21
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-22 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ。主張 #243・#254 と関連）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124060786641313884。リンクなし。主張 #253 として監査表へ追加した。

### 2026-11-21: GLOSSARY には推論や実装詳細を入れるなと返信

- 要約: @tri_rizeki への返信で、用語集（GLOSSARY）は有用だが、推論や実装詳細を用語集に入れるべきではないと述べた。
- 原文引用: "It is, but you shouldn't put reasoning or implementation details in the glossary"（2026-11-21 20:04 JST の返信。2026-11-22 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-glossary-no-reasoning-details-2026-11-21
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-22 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ。GLOSSARY.md の扱いは主張 #239 と関連）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124096506617549030。リンクなし。主張 #252 として監査表へ追加した。

### 2026-11-21: 手戻りスレッド——信頼の度合いと手戻りのコストを返信

- 要約: @housecor とのスレッド（@jamonholmgren も参加）で、手戻りをめぐって述べた。より本質的なのはエージェントをどれだけ信頼しているかで、まだ信頼できていなければ手戻りは押しつぶされるように感じる。自分が話しているのは手戻りのコストが高い状況（大きな diff や機能）に限られ、手戻りが安ければ事前の計画はあまり要らない。手戻りは AI を使っても苛立たしく士気を下げ、他のことに使えたはずの時間を失ったと感じさせる、とも述べた。
- 原文引用: "how much you trust the agent"／"if you don't trust the agent yet then rework feels crushing"（2026-11-21 23:18 JST から 2026-11-22 01:37 JST にかけての返信。2026-11-22 の前方キャッチアップで個別ページ・検索結果で全文を確認）
- 情報源: x-rework-costly-only-large-diffs-2026-11-21、x-agent-trust-rework-salience-2026-11-22
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-22 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124147482238333210、https://x.com/mattpocockuk/status/2124180407759282627。同じスレッドの短文返信2件（2124145322028904893、2124147224234107214）は台帳のみ。主張 #251 として監査表へ追加した。

### 2026-11-22: 文体 scorer アプリの提案と、single が multi より優れるという続報

- 要約: エージェントに自分の文体で書かせる方法として「scorer」アプリを提案した。エージェントが例文を1件ずつ送り、利用者がスワイプ式に採点する（1〜4の単独採点 single か、どちらが良いかの比較 multi）。記事を一緒に計画して文単位で進め、エージェントが文体の仮説を検証しながらプロファイルを蓄積する。自己返信では、AI は人間が持つ高品質なワーキングメモリの小さな「指ぬき」分を中心に最適化する助けになると述べた。同日夜の続報では、single が multi よりはるかに優れていると結論した（3つの選択肢を読んで最良を選ぶ作業は、速い感覚ベースのフィードバックより脳への負担が大きいため）。
- 原文引用: "Thinking about a new, very simple way of getting an agent to write in your style"／"single is FAR better than multi"（2026-11-22 03:51 JST の単独投稿と自己返信、20:31 JST の自己返信。2026-11-22・11-23 の前方キャッチアップで個別ページ・検索結果で全文を確認。続報の親投稿は syndication API で特定）
- 情報源: x-scorer-app-proposal-2026-11-22、x-working-memory-thimble-2026-11-22、x-scorer-single-far-better-2026-11-22
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-22・11-23 の前方キャッチアップ）
- 内容の裏付け: なし（本人の構想と実践報告のみ。アプリの実装は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124214098984370645、https://x.com/mattpocockuk/status/2124214716461359499、https://x.com/mattpocockuk/status/2124465699955335538。リンクなし。主張 #250 として監査表へ追加した。

### 2026-11-22: 自分の /wayfinder 解説動画へのリンクを共有

- 要約: @EricJorgenson・@0xMorgz への返信で、リンクのみを投稿し、自分の YouTube 動画「/wayfinder: Nothing is too big to plan anymore」（2026-07-30 公開）を共有した。
- 原文引用: （リンクのみの投稿のため引用なし。2026-11-22 21:11 JST の返信。2026-11-23 の前方キャッチアップで検索結果で確認し、リンク先は 2026-11-23 の統合時に t.co を展開して確認）
- 情報源: x-wayfinder-video-share-2026-11-22、youtube-F3lL98Pj90o
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-23 の前方キャッチアップ）
- 内容の裏付け: あり（リンク先の動画は登録済みの情報源であり、2026-11-05 に音声確認済み）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124475893917581471、https://www.youtube.com/watch?v=F3lL98Pj90o。主張監査への追加は見送った（リンク共有のみで主張の表明を含まないため）。

### 2026-11-22: VECTOR のドキュメント内容・対象・運営の考え方を返信

- 要約: 自分の11月21日の /vector 告知投稿を引用し、VECTOR のドキュメントを執筆中であると述べた。内容は、自分のワークフローを作る /vector スキル、AI 未経験者が自分のワークフローを作るためのワークショップテンプレート（「consultant catnip」）、ワークフロー作成用のプロンプト例であり、AI 導入で困っている用途を尋ねた。返信では、VECTOR はワークフローを作るためのプロセスにすぎないこと、他者の AI 導入を助けたい人が誰でも運営できること、プロセス全体を写し取り信頼はゆっくりとだけ委譲することを述べた。
- 原文引用: "Working on the docs for VECTOR today"／"we map the whole process and then only delegate trust slowly"（2026-11-22 20:52 JST の引用投稿と同日の返信。2026-11-23 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-vector-docs-contents-2026-11-22、x-vector-process-for-workflows-2026-11-22、x-vector-for-ai-adoption-helpers-2026-11-22、x-delegate-trust-slowly-2026-11-22
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-23 の前方キャッチアップ）
- 内容の裏付け: なし（本人の告知と主張の表明のみ。ドキュメントの公開は未確認。主張 #244 と関連）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124471135953723528、https://x.com/mattpocockuk/status/2124499707367936063、https://x.com/mattpocockuk/status/2124498185863282757、https://x.com/mattpocockuk/status/2124476439307391342。リンクなし。主張 #256 として監査表へ追加した。

### 2026-11-22: 育休の開始と「緩んだ脳は創造的」

- 要約: 育休がもうすぐ始まると述べ、すぐに頭から離れない仕事のアイデアが浮かんだとし、「緩んだ脳は創造的だ」と述べた。
- 原文引用: "My pat leave is starting soon"／"A relaxed brain is a creative one eh"（2026-11-22 21:39 JST の単独投稿。2026-11-23 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-pat-leave-relaxed-brain-2026-11-22
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-23 の前方キャッチアップ）
- 内容の裏付け: なし（本人の近況の表明のみ）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124482879463805378。リンクなし。主張監査への追加は見送った（近況の表明であり検証可能な方法論の主張を含まないため）。

### 2026-11-22: /the-perfect-typescript-codebase スキルの構想を告知

- 要約: /the-perfect-typescript-codebase スキルの作成を検討していると告知した。優れたコードベースの姿のプラトン的理想を定義するものとし、何を含めるべきかを尋ねた。返信では、当然ながら強い意見を持つ（opinionated）ものになること、そのスキルは lint ルールや CI などを記述するものだと補足した。
- 原文引用: "Thinking about creating a /the-perfect-typescript-codebase skill"／"a platonic ideal for what a great codebase looks like"（2026-11-22 22:50 JST の単独投稿。2026-11-23 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-perfect-typescript-codebase-idea-2026-11-22
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-23 の前方キャッチアップ）
- 内容の裏付け: なし（本人の構想の表明のみ。スキルの公開は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124500662436151797。リンクなし。補足の返信2件（2124507000487006310、2124549022585344202）は台帳のみ。主張 #255 として監査表へ追加した。

### 2026-11-23: /the-perfect-typescript-codebase 早期版の実践報告

- 要約: 自分の構想投稿を引用し、同スキルの早期版で新規プロジェクトを始めたところ、これまでで最高のコードベースが既に得られたと述べた。グリーンフィールドではこのスキルなしでどう生きてきたか分からないとした。
- 原文引用: "Just started a project with an early version of this skill and it's already the best codebase I've ever produced"（2026-11-23 03:53 JST の引用投稿。2026-11-23 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-perfect-typescript-codebase-first-use-2026-11-23
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-23 の前方キャッチアップ）
- 内容の裏付け: なし（本人の実践報告のみ。対象プロジェクトとコードベースは未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124577125814657374。リンクなし。主張 #255 として監査表へ追加した。

### 2026-11-23: Vercel Board についての長文投稿と再実装の表明

- 要約: Vercel Board について長文投稿した。「Vercel Board has been lighting my brain on fire for the last few days」と述べ、天才的な発想だが多くのチームは自作すべきとした。エージェントと開発者のためのプライベートな Slack ワークスペースという発想で、(1) Collaborative grilling、(2) Locally running agents、(3) Schedules、(4) Multi-vendor setups、(5) Deterministic workflows as commands の5点を挙げた。自己返信では、現在はトークンを大量に使ってこの仕組みを自作で再実装中であると述べた。
- 原文引用: "Vercel Board has been lighting my brain on fire for the last few days"／"It's a genius idea, but I think most teams should build it from scratch"／"And yes I am currently burning a bunch of tokens reimplementing this"（2026-11-23 18:30 JST の単独投稿と 18:31 JST の自己返信。2026-11-24 の前方キャッチアップで詳細ページで確認。長文の冒頭280文字は syndication API でも取得）
- 情報源: x-vercel-board-build-from-scratch-2026-11-23、x-vercel-board-reimplementation-tokens-2026-11-23
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-24 の前方キャッチアップ）
- 内容の裏付け: なし（本人の構想と実践報告のみ。再実装の対象は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124797717834543167、https://x.com/mattpocockuk/status/2124797892808384889。リンク先: https://vercel.com/blog/introducing-vercel-board（Vercel「Introducing Vercel Board」、2026-11-18）。留保: 長文の後半は詳細ページで確認した要旨であり、syndication API は先頭280文字のみを返した。主張 #257 として監査表へ追加した。

### 2026-11-23: エージェント同士の通信と compaction についての返信

- 要約: @cramforce・@astuyve への返信で、エージェント同士の通信は人間の通信手段を混雑させるべきではないと述べた。@NateDoesNumbers らへの返信では、知識労働においてエージェントに本当に賢い仕事をさせたいなら compaction がさらに重要になると述べた。
- 原文引用: "100%, agents should not have to crowd human comms to communicate to each other"／"IMO compaction is even more essential in knowledge work when you REALLY want your agent doing smart stuff"（2026-11-23 23:53 JST と 23:07 JST の返信。2026-11-24 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-agents-should-not-crowd-human-comms-2026-11-23、x-compaction-essential-knowledge-work-2026-11-23
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-24 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124878905672675552、https://x.com/mattpocockuk/status/2124867544674611510。リンクなし。主張 #259・#260 として監査表へ追加した。

### 2026-11-24: 自作 cookout アプリの初出

- 要約: 「I've been cooking」とだけ述べ、自作の「cookout」というダークテーマの Slack 風アプリ（エージェントと開発者のためのプライベートなワークスペース）の画面スクリーンショットを添えた。Vercel Board の発想を自作で実装したアプリの初出とみられる。
- 原文引用: "I've been cooking"（2026-11-24 05:18 JST の単独投稿。2026-11-24 の前方キャッチアップで詳細ページで確認）
- 情報源: x-cookout-app-first-post-2026-11-24
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-24 の前方キャッチアップ）
- 内容の裏付け: なし（本文は1文のみで、内容は添付画像の画面から読み取った。アプリの公開・動作は未確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2124960763450126399。画像: https://pbs.twimg.com/media/HX1gjE1W4AEk3VC?format=png&name=large。主張 #258 として監査表へ追加した。

### 2026-11-25: cookout リポジトリの紹介、CI 高速化の動画予告、長時間エージェントの分割の問い

- 要約: 自作 cookout アプリのリポジトリ（2,000コミット）を紹介し、コードの構造についての現時点の考え方が見られると述べた。CI 高速化の動画を作るかもしれないと予告し、自動チェックは良いが sloptimize して工場全体を遅くしやすいと述べた。長時間動かすエージェントを compact/clear しない運用で、エージェントが過負荷になる兆候をどう知るか、いつエージェントを2つに分割するかを問うた。
- 原文引用: "2,000 commits later, still cooking"／"Might need to put together a video on speeding up CI / Automated checks are great but it's so easy to sloptimize them and slow down the whole factory"／"Folks who run long-running agents and never compact/clear them: How do you know when an agent is overloaded? In terms of its number of tasks/responsibilities. I.e. when do you split an agent into two?"（2026-11-25 19:41・21:03・21:30 JST の単独投稿。2026-11-26 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-cookout-repo-2000-commits-2026-11-25、x-ci-speedup-video-preview-2026-11-25、x-agent-overload-compaction-split-2026-11-25
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-26 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ。2,000コミットは本人の主張。リポジトリの実在は API で確認）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2125540436483711074、https://x.com/mattpocockuk/status/2125561070404428270、https://x.com/mattpocockuk/status/2125567797656977783。リンク: https://github.com/mattpocock/cookout。主張 #262・#263・#264 として監査表へ追加した。CI 動画は未公開のため全編解析の登録は不要。

### 2026-11-26: X 休止の告知（2027-01-01 復帰予定）

- 要約: 出産を控え X をしばらく休止し、2027-01-01 に復帰すると告知した。業務の連絡先は team@aihero.dev とした。
- 原文引用: "New baby on the way, so blocking X for a while. Thanks all for a wonderful year. See you back here Jan 1st, 2027. Any business enquiries, send them to team@aihero.dev"（2026-11-26 00:54 JST の単独投稿。プロフィールに固定表示。2026-11-26 の前方キャッチアップで検索結果で全文を確認）
- 情報源: x-hiatus-until-2027-01-01-2026-11-26
- 出所の確かさ: 高（本人の投稿をログイン済みブラウザで直接確認、2026-11-26 の前方キャッチアップ）
- 内容の裏付け: なし（本人の主張の表明のみ）
- 主張の状態: 新規
- メモ: 参照先: https://x.com/mattpocockuk/status/2125619044640592189。リンクなし。主張 #261 として監査表へ追加した。本投稿により、前方キャッチアップは 2027-01-01 頃まで新規投稿がほぼ止まる見込み。

### 2026-11-18: AI Hero 記事と YouTube 動画で21,000行機能の出荷過程を公開

- 要約: AI Hero 記事「Watch me ship a 21,000-line feature with mattpocock/skills」（2026-11-18 公開）と同題の YouTube 動画（2026-11-19 表示、1:09:30）で、Course Video Manager の実機能を grilling から retro まで通しで示した。実装フェーズではエージェントに決定空間を与えないこと、文書化直後の compact は安全でほぼ無料であること、レビューコメント12件の根本原因は書かれた基準の欠落であり ratchet 式 lint へ変換したことを述べた。YouTube 版は 2026-11-19 の X ネイティブ70分動画と同一内容であることを 2026-12-16 の全編解析で確定した（長さ一致、単語レベル一致率 0.9805、映像サンプリング地点も一致）。
- 情報源: aihero-watch-me-ship-21000-line-feature-2026-11-18、youtube-jVBlkOF8sHk
- 出所の確かさ: 高（本人の記事本文を直接確認、2026-12-15 の月次確認。動画は 2026-12-16 の全編解析で音声・映像を確認）
- 内容の裏付け: あり（X ネイティブ動画の全編解析（2026-11-21）と記事の記述が対応し、YouTube 版との同一性も確定した）
- 主張の状態: 再確認された（主張 #248・#249 の決定木と Smart Zone 見解を記事でも再述）
- メモ: 参照先: https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n、https://www.youtube.com/watch?v=jVBlkOF8sHk。主張 #265 として監査表へ追加した。

### 2026-11-18: Pi ライブの切り抜き Short を公開

- 要約: Short「Mario Zechner: STOP Running Away From Understanding」（約58秒）を公開した。2026-11-17 の Pi ライブ配信（約2,041.7〜2,108.2秒）の編集切り抜きで、話者は Mario Zechner 単独と確定した（2026-12-16 全編解析。映像の名前ラベルと音声で確認）。Matt 本人の発言は含まれない。
- 情報源: youtube-JoqqJkYt--E
- 出所の確かさ: 高（本人チャンネルの公開物。全編解析で音声・映像を確認、2026-12-16）
- 内容の裏付け: あり（Pi ライブ本編の書き起こしと文単位で対応確認済み。新規の発話は追加されていない）
- 主張の状態: 触れられていない（ゲストの発言の切り抜きであり、本人の主張の変化ではない）
- メモ: 参照先: https://www.youtube.com/watch?v=JoqqJkYt--E。全編解析は 2026-12-16 に完了し、duplicate として記録した。

### 2026-11-20: NetworkChuck の動画に出演

- 要約: NetworkChuck チャンネルの動画「How to Actually Code with AI (ft. Matt Pocock)」（約122分）に出演し、ホストとの対談と画面共有デモで、/grill-with-docs の実演、主フロー（質問→仕様／チケット→実装→コードレビュー→retro）、戦略的プログラミング、effort 水準、自動チェック、深いモジュール、software factory 等を自分の声で説明した（2026-12-16 全編解析で音声・映像確認）。
- 情報源: third-party-networkchuck-how-to-actually-code-with-ai-2026-11-20
- 出所の確かさ: 高（本人が画面に映り自分の声で発言・実演していることを全編解析で確認、2026-12-16。第三者アップロードのため編集の完全性は留保）
- 内容の裏付け: あり（音声全編の書き起こしと映像サンプリングで確認。広告区間と締めの祈りはホスト単独）
- 主張の状態: 新規主張 #270〜#277 を追加し、既存主張11件へ証拠を追加した（主張 #266 は確定内容へ改訂）
- メモ: 参照先: https://www.youtube.com/watch?v=mU8WKII1gpk。編集の有無・完全性は留保。全編解析は 2026-12-16 に完了した。収録日は公開日より前で正確な日付は未確定。主張 #266 として監査表へ追加し、確定内容へ改訂した。

### 2026-11-24: Armin Ronacher・Mario Zechner との対談記事を公開

- 要約: AI Hero 記事「Armin Ronacher and Mario Zechner on Coding With Agents」を公開した。2026-11-17 ライブ配信の要約で、本人の枠付けは「bearded skepticism」である。ゲストの主張（検証の過大評価、異モデル系の敵対的レビュー、dark factory 未成立等）はゲスト自身のものとして分離して記録する。
- 情報源: aihero-armin-ronacher-mario-zechner-coding-with-agents-2026-11-24
- 出所の確かさ: 高（本人の記事本文を直接確認、2026-12-15 の月次確認）
- 内容の裏付け: あり（元配信 youtube-ZBTegd8DUZM は全編解析済み）
- 主張の状態: 触れられていない（本人の新規主張は枠付けのみ）
- メモ: 参照先: https://www.aihero.dev/armin-ronacher-and-mario-zechner-on-coding-with-agents~fn8vd。主張 #267 として監査表へ追加した。

### 2026-12-15: skills リポジトリの継続変更（ea への改名、setup の形は維持）

- 要約: X 休止中も mattpocock/skills の開発は継続し、2026-11-15〜12-15 にコミット60件があった。chief-of-staff スキルを ea へ改名し（2026-12-15）、setup-pre-commit スキルを削除し（2026-12-14）、AGENTS.md を指示ファイルとして CLAUDE.md シンボリックリンクを廃止した（2026-12-11）。setup-matt-pocock-skills は6件変更されたが、成果物の形（docs/agents/ の3ファイルと Agent skills ブロック）は維持されている。公開リポジトリは226件（cookout の追加分）。sandcastle 90件、cookout 3,445件、course-video-manager 491件のコミットも同期間にあった（いずれも API 実測。日常的な開発作業のため個別の情報源登録はしない）。
- 情報源: github-mattpocock-skills-changes-2026-11-15-12-15
- 出所の確かさ: 高（GitHub API で直接確認、2026-12-15 の月次確認）
- 内容の裏付け: あり（コミット履歴そのものが一次証拠）
- 主張の状態: 改訂された（chief-of-staff の名称と setup-pre-commit の存否）
- メモ: 参照先: https://github.com/mattpocock/skills。主張 #268 として監査表へ追加した。setup 既定値の差分確認はプロジェクト記録の進捗に記録した。

### 2026-12-08: AI Coding Crash Course の割引とニュースレター配信

- 要約: ニュースレターで AI Coding Crash Course を 2026-12-21（PT）まで $149（定価 $299、コホート受講者は $99）と案内した。ニュースレター受信は 2026-11-21〜12-15 に4通（11-27、12-08、12-11、12-15 JST）で、投稿・告知連動の単発配信という従来の実測と整合する。
- 情報源: aihero-ai-coding-crash-course-2026-12
- 出所の確かさ: 高（販売ページを直接確認し、受信件数を Muse 専用 Gmail で実測、2026-12-15 の月次確認）
- 内容の裏付け: なし（価格と配信は本人の申告・実測のみ）
- 主張の状態: 新規
- メモ: 参照先: https://www.aihero.dev/workshops/ai-coding-crash-course。主張 #269 として監査表へ追加した。
