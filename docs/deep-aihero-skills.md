# 深掘り第1チャンク：AI Hero とスキルの精読記録

実施日: 2026-11-05。範囲はユーザー決定（2026-11-04）の AI エンジニアリング中心パッケージ。AI Hero（aihero.dev）の記事・辞典・スキルページ・変更履歴・Sandcastle 文書と、GitHub リポジトリ mattpocock/skills を精読し、未解決の問い oq-002・oq-006・oq-007 を照合した。統合先: 情報源は data/sources.json（本チャンクで102件を追加し計123件）、台帳は data/web-ledger.jsonl（223件）と data/github-ledger.jsonl（44件）を新設し、主要な公開は docs/timeline.md、中心的な主張は docs/claims-audit.md へ統合した。

## 構成

精読記録は行数の規約に合わせて4ファイルに分ける。本ファイルが概要と照合結果を持ち、詳細は次の3ファイルにある。

- docs/deep-aihero-articles.md: 第1部 記事の精読記録（記事ごとの要旨）
- docs/deep-aihero-dictionary-sandcastle.md: 第2部 AI Coding Dictionary（71項目）と Sandcastle 文書（15件＋索引）
- docs/deep-skills-detail.md: 第3部 mattpocock/skills の精読記録（SKILL.md 39件の要約表）と第4部 AI Hero のスキルカタログと個別ページ

## 精読件数

| 対象 | 件数 | 備考 |
| --- | --- | --- |
| AI Hero 記事（ルート記事スラッグ群） | 77エントリ＝76ユニーク URL を精読 | /what-are-tokens は同一 URL の重複エントリ（2025-09-12 の別タイトル版）があるためユニークは76。変更履歴のルート版1件（2026-04-30）を含む |
| チュートリアル索引・ワークショップ・レッスン | 7件 | 索引4、ワークショップ販売ページ2、レッスンページ実例1 |
| AI Coding Dictionary | 71項目（全項目の定義を確認、主要13項目は個別ページまで精読） | 索引の実測71件がサイトマップと一致 |
| スキル個別ページ | 28件 | うち resolving-merge-conflicts は現行カタログ外（アーカイブ） |
| スキル変更履歴 | 8 URL＝6件（同一内容の重複2組） | v1（2026-06-18）→ v1.1 → v1.2 → v1.3（2026-10-05）と版番号なし2件 |
| Sandcastle 文書 | 索引＋15件 | 全件到達 |
| mattpocock/skills の SKILL.md | 39件（engineering 20、productivity 7、in-progress 8、misc 4） | README と docs/（29件）も確認 |

日付の規則と要旨の書き方は各ファイルの冒頭に記した。

---

## 未解決の問いの照合結果

### oq-006: スキルの件数の数え方（27件と39件の差）— 解決

一次情報の3点が一致した。(1) mattpocock/skills のルート README の Reference 節の掲載は27件（engineering 20＋productivity 7）で、in-progress と misc は載らない。(2) .claude-plugin/plugin.json の skills 配列も27件で、同集合と完全一致する（プラグイン配布集合＝27）。(3) AI Hero のスキル索引ページ（/skills）は「27 skills」と表示し、掲載実数も27件だった。裏づけとして、in-progress のカテゴリ README には「卒業するまで plugin と top-level README から除外」、misc の README には「not promoted in the plugin」と明記されている。したがって「27 skills」は、リポジトリ内の SKILL.md 総数39件ではなく、安定版として配布・掲載される engineering＋productivity の27件を数えたものである。なお AI Hero の個別ページは28件あり、差の1件 resolving-merge-conflicts は v1.3.0 でプラグインから削除・保守終了し、ページだけアーカイブとして残っている（詳細は docs/deep-skills-detail.md 第4部）。

## oq-002: AI Hero の記事一覧とサイトマップの一致

### 結論の骨子

1. **/posts の掲載件数は81件と一致しない。** browser.open で取得できた /posts の掲載は **40件**（2026-08-05〜2026-03-20）で、種別の範囲も81件（単独記事・チュートリアル）とは違う。/posts は Skill・Skill-changelog・Article・Post・Workshop・Cohort・List を混ぜた新着フィードであり、記事だけの一覧ではない。
2. **サイトマップ側の212件と81件は、2026-11-05 の取得でも再現できた**（本書の再集計で内訳を分解した。後述）。
3. 差分の内訳として、次を特定した。
   - /posts の40件のうち **39件はサイトマップ（および RSS）にあり、1件だけサイトマップ外**（コホート販売ページ /cohorts/ai-coding-for-real-engineers-m0k0w）。
   - サイトマップにあるのに /posts の取得範囲に **現れない** もの: 2026-10-05 公開の v1.3 変更履歴と新規スキル3件（/posts の先頭が2026-08-05で止まっている）、2026-05-20 の記事1件。
   - /posts の取得は2026-03-20 の記事で終わっており、それより古い記事（サイトマップ記事の大半）は取得範囲に含まれない。/posts に追加読み込みや次ページがあるかは **未確認**（取得テキストに次ページへの導線は無かった）。
4. **サイトマップに無い公開ページは、到達できた範囲で12件を確認した**（/boss/ 3件、/cohorts/ 2件、/topics/ 4件、/learn 1件、/faq 1件、短縮リンク形式の販売ページ /s/c5-site-cta 1件）。このほか、コースのレッスンページ URL はサイトマップ内の1件しか公開到達できず、残りの件数は **未確認**。

### サイトマップの再集計（2026-11-05 取得、sitemap.xml と rss.xml の突合）

sitemap.xml の `<loc>` を並び順に全件読み、分類した。再集計の合計は **212件** で、2026-11-04 実測と一致した。

| 分類（本書の数え方） | 件数 | 備考 |
| --- | --- | --- |
| ルート記事スラッグ群 | 77エントリ | /how-to-kill-the-bloat-in-claude-codes-system-prompt から /what-are-evals まで。うち /what-are-tokens は同一 URL が2エントリある（タイトル違い:「What Are Tokens?」2025-09-30 と「Most Devs Still Don't Know What Tokens Are」2025-09-12。RSS でも2件として現れる）。ユニークな URL は76件。変更履歴のルート版 /skills-changelog-ubiquitous-language-grill-with-docs（2026-04-30）1件を含む |
| チュートリアル索引 | 4 | /llm-fundamentals、/ai-engineer-roadmap、/model-context-protocol-tutorial、/vercel-ai-sdk-tutorial |
| スキル個別ページ（ルート形式 /skills-*） | 28 | /skills-implement-spec、/skills-pr、/skills-retro（いずれも2026-10-05）を含む |
| 変更履歴ページ | 7 | ルート形式1件（/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md、2026-10-05）＋ /skills/ 配下6件（v1.3、v1.2、v1.1、v1、/handoff・/prototype 等、Ubiquitous Language）。ルート形式の Ubiquitous Language は上の記事群に数えた |
| AI Coding Dictionary | 72 | 索引 /ai-coding-dictionary 1件＋項目71件 |
| Sandcastle 文書 | 16 | 索引 /sandcastle 1件＋文書15件 |
| ワークショップ関連 | 3 | /workshops/ai-coding-crash-course、/workshops/ai-sdk-v6-crash-course、レッスン1件（後述） |
| 固定・索引ページ | 5 | / （トップ）、/newsletter、/skills、/skills/subscribe、/skills-catalog |
| **合計** | **212** |  |

- 棚卸しの「単独記事・チュートリアル81件」は、**ルート記事スラッグ群77エントリ＋チュートリアル索引4件＝81エントリ** として再現できる。つまり81は「エントリ数」であり、ユニークな記事 URL は80件（/what-are-tokens の重複を除く）である。
- RSS（rss.xml）は195件で、サイトマップ212件から Sandcastle 文書16件とトップページ1件を除いたものと一致する（並び順もほぼ同じ）。サイトマップの母集団が RSS と同じコンテンツ集合である裏付けになる。
- サイトマップ内に /boss、/cohorts、/topics、/faq の文字列は含まれないことを、取得テキストの検索で確認した。

### /posts の取得結果（40件）

https://www.aihero.dev/posts を開いて取得できた掲載は次の40件（表示順＝新しい順）。種別と日付は /posts の表示どおり。URL は各項目のリンク先を直接開くか、公式 RSS のタイトルと URL の対応で確定した。

| # | 種別 | 日付 | タイトル | URL |
| --- | --- | --- | --- | --- |
| 0 | Skill-changelog | 2026-08-05 | v1.2: /wait-what, /writing-for-agents, Claude Code Plugin, and more | https://www.aihero.dev/skills/skills-changelog-v12-wait-what-writing-for-agents-claude-code-plugin-and-more |
| 1 | Skill | 2026-08-05 | The /wizard Skill | https://www.aihero.dev/skills-wizard |
| 2 | Skill | 2026-08-05 | The /to-questionnaire Skill | https://www.aihero.dev/skills-to-questionnaire |
| 3 | Skill | 2026-08-05 | The /wait-what Skill | https://www.aihero.dev/skills-wait-what |
| 4 | Skill-changelog | 2026-07-08 | v1.1: /wayfinder, /to-spec, /to-tickets, /grilling improvements, and much more | https://www.aihero.dev/skills/skills-changelog-v1-1-wayfinder-to-spec-to-tickets-grilling-improvements |
| 5 | Skill | 2026-07-07 | The /writing-for-agents Skill | https://www.aihero.dev/skills-writing-for-agents |
| 6 | Skill | 2026-07-07 | The /teach Skill | https://www.aihero.dev/skills-teach |
| 7 | Skill | 2026-07-07 | The /grilling Skill | https://www.aihero.dev/skills-grilling |
| 8 | Skill | 2026-07-07 | The /wayfinder Skill | https://www.aihero.dev/skills-wayfinder |
| 9 | Skill | 2026-07-07 | The /triage Skill | https://www.aihero.dev/skills-triage |
| 10 | Skill | 2026-07-07 | The /setup-matt-pocock-skills Skill | https://www.aihero.dev/skills-setup-matt-pocock-skills |
| 11 | Skill | 2026-07-07 | The /resolving-merge-conflicts Skill | https://www.aihero.dev/skills-resolving-merge-conflicts |
| 12 | Skill | 2026-07-07 | The /implement Skill | https://www.aihero.dev/skills-implement |
| 13 | Skill | 2026-07-07 | The /grill-with-docs Skill | https://www.aihero.dev/skills-grill-with-docs |
| 14 | Skill | 2026-07-07 | The /domain-modeling Skill | https://www.aihero.dev/skills-domain-modeling |
| 15 | Skill | 2026-07-07 | The /diagnosing-bugs Skill | https://www.aihero.dev/skills-diagnosing-bugs |
| 16 | Skill | 2026-07-07 | The /codebase-design Skill | https://www.aihero.dev/skills-codebase-design |
| 17 | Skill | 2026-07-07 | The /code-review Skill | https://www.aihero.dev/skills-code-review |
| 18 | Skill | 2026-07-07 | The /ask-matt Skill | https://www.aihero.dev/skills-ask-matt |
| 19 | Skill | 2026-07-07 | The /research Skill | https://www.aihero.dev/skills-research |
| 20 | Article | 2026-07-07 | How To Kill The Bloat In Claude Code's System Prompt | https://www.aihero.dev/how-to-kill-the-bloat-in-claude-codes-system-prompt |
| 21 | Workshop | 2026-06-24 | AI Coding Crash Course | https://www.aihero.dev/workshops/ai-coding-crash-course |
| 22 | Skill-changelog | 2026-06-18 | v1: 63% Token Reduction, /ask-matt, /writing-great-skills | https://www.aihero.dev/skills/skills-changelog-v1-announcement |
| 23 | Article | 2026-06-08 | Learn Anything With My /teach Skill | https://www.aihero.dev/learn-anything-with-my-teach-skill |
| 24 | Article | 2026-05-25 | 9 Things People Get Wrong With /grill-me and /grill-with-docs | https://www.aihero.dev/things-people-get-wrong-with-grill-me-and-grill-with-docs |
| 25 | Skill | 2026-05-13 | The /improve-codebase-architecture Skill | https://www.aihero.dev/skills-improve-codebase-architecture |
| 26 | Skill | 2026-05-13 | The /handoff Skill | https://www.aihero.dev/skills-handoff |
| 27 | Skill | 2026-05-13 | The /prototype Skill | https://www.aihero.dev/skills-prototype |
| 28 | Skill-changelog | 2026-05-11 | Skills Changelog: /handoff, /prototype, /review and /writing | https://www.aihero.dev/skills/skills-changelog-handoff-prototype-review-and-writing |
| 29 | Cohort | 2026-05-08 | AI Coding for Real Engineers | https://www.aihero.dev/cohorts/ai-coding-for-real-engineers-m0k0w |
| 30 | List | 2026-05-05 | AI Skills for Real Engineers | https://www.aihero.dev/skills-catalog |
| 31 | Skill | 2026-05-05 | grill-with-docs: Align Before You Build | https://www.aihero.dev/grill-with-docs |
| 32 | Skill | 2026-05-05 | triage: Turn Backlog Mess Into Agent-Ready Work | https://www.aihero.dev/burn-through-your-backlog-with-my-triage-skill |
| 33 | Post | 2026-04-30 | Skills Changelog: Ubiquitous Language -> /grill-with-docs | https://www.aihero.dev/skills-changelog-ubiquitous-language-grill-with-docs |
| 34 | Skill | 2026-04-27 | The /tdd Skill | https://www.aihero.dev/skills-tdd |
| 35 | Skill | 2026-04-27 | The /to-tickets Skill | https://www.aihero.dev/skills-to-tickets |
| 36 | Skill | 2026-04-27 | The /to-spec Skill | https://www.aihero.dev/skills-to-spec |
| 37 | Skill | 2026-04-27 | The /grill-me Skill | https://www.aihero.dev/skills-grill-me |
| 38 | Post | 2026-03-23 | My 'Grill Me' Skill Went Viral | https://www.aihero.dev/my-grill-me-skill-has-gone-viral |
| 39 | Post | 2026-03-20 | Real-world feature build with Claude Code: every step explained | https://www.aihero.dev/real-world-feature-build-with-claude-code |

種別の内訳: Skill 27件、Skill-changelog 4件、Article 3件、Post 3件、Workshop 1件、Cohort 1件、List 1件。

### 差分の内訳

**（a）/posts にだけあるもの（サイトマップに無い）: 1件**
- #29 AI Coding for Real Engineers → https://www.aihero.dev/cohorts/ai-coding-for-real-engineers-m0k0w（2週間コホート、$995、2026-06-01開始と表示）。残り39件はすべてサイトマップ（および RSS）に存在した。

**（b）サイトマップにあるのに /posts の取得範囲に現れないもの**
- **2026-10-05 公開の5 URL**: 変更履歴 v1.3 が2 URL（ルート版 https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md と /skills/ 版 https://www.aihero.dev/skills/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md 。同一内容の二重公開）と、新規スキル3件（https://www.aihero.dev/skills-implement-spec 、https://www.aihero.dev/skills-pr 、https://www.aihero.dev/skills-retro ）。/posts の先頭は2026-08-05 の v1.2 で、これらより古い。なおトップページと /learn には v1.3 と新規スキルが既に載っており、サイト全体が v1.3 以前の状態なのではない。
- **2026-05-20 の記事1件**: 「17 Techniques For Improving Your LLM-Powered App」https://www.aihero.dev/how-to-improve-your-llm-powered-app 。/posts では前後の日付（2026-05-25 と 2026-05-13）の項目は載っているのに、この記事だけが抜けている。
- **2026-03-16 以前の記事群**: /5-agent-skills-i-use-every-day（2026-03-16）から /what-are-evals（2024-11-18）までの記事エントリは、取得できた /posts の範囲（2026-03-20 まで）に含まれない。サイトマップの記事81エントリのうち /posts 取得範囲に現れたのは8件だけである（#20、#23、#24、#31、#32、#33、#38、#39。うち #31・#32 は /posts 上は Skill 種別だが、URL は記事スラッグ形式で、サイトマップでは記事群に数えられる）。

**（c）数え方の注意**
- 変更履歴は同一内容が2つの URL で公開されている（ルート版と /skills/ 版。v1.3 と Ubiquitous Language で確認）。/posts からは、Skill-changelog 種別の項目は /skills/ 版へ、Post 種別の Ubiquitous Language はルート版へリンクしていた（直接開いて確認）。
- /posts の「Skill」種別のリンク先は、スキル個別ページ（/skills-*）だけでなく記事スラッグ形式の2件（#31、#32）も含む。

### サイトマップに無い公開ページ（到達できた範囲）

サイトマップ212件に含まれないのに公開到達できたページを、経路ごとに数えた。**確認できたのは12件**（下表）。これは「サイトマップ外の公開ページの総数」ではなく、今回たどれた範囲の実数である。

| 経路 | 件数 | URL と内容 |
| --- | --- | --- |
| /boss/ 配下（上司宛てレター） | 3 | https://www.aihero.dev/boss （AI Hero 全般への参加を求める汎用レター）、https://www.aihero.dev/boss/software-factories-for-real-engineers-xdy1m （現行コホート用）、https://www.aihero.dev/boss/ai-coding-crash-course （ワークショップ用）。いずれも「Copy and paste this letter and send it to your boss.」形式。検索インデックスでもこの3件のみが /boss/ として現れた |
| /cohorts/ 配下（コホート販売） | 2 | https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m （Software Factories for Real Engineers、$1,295、レッスンは2026-11-09公開、Office Hours 6回）、https://www.aihero.dev/cohorts/ai-coding-for-real-engineers-m0k0w （$995、/posts 経由で到達） |
| /topics/ 配下（トピック別一覧） | 4 | トップページの「More on…」導線から到達: https://www.aihero.dev/topics/learn-how-llms-think 、https://www.aihero.dev/topics/set-up-your-agent 、https://www.aihero.dev/topics/ship-solid-code 、https://www.aihero.dev/topics/build-a-software-factory |
| その他の固定ページ | 3 | https://www.aihero.dev/learn （トップの「See the full map」から到達。Map ページ）、https://www.aihero.dev/faq （コホート／ワークショップ各ページの導線から到達）、https://www.aihero.dev/s/c5-site-cta （トップの「Join the cohort」から到達。現行コホート販売ページと同一内容をこの短縮 URL で表示する） |

- /boss/ への導線について: トップページ、コホート販売ページ2件、ワークショップページの取得テキスト内には /boss/ へのリンクは **現れなかった**。/boss/ 3件の存在確認は検索インデックス経由である。どのページからリンクされているかは未確認。
- 短縮リンク /s/ 形式は、YouTube の動画説明欄にも複数現れる（Discord 用、ニュースレター用、スキル用など。検索結果で確認した手がかりのみ）。/s/ 配下の総数は未確認。

### コースのレッスンページ

- サイトマップ内で確認できるレッスン URL は **1件だけ**: https://www.aihero.dev/workshops/ai-sdk-v6-crash-course/generating-objects-via-output~dkm2k （AI SDK v6 Crash Course の演習ページ。未ログインで本文が読めた）。
- ワークショップ本体ページ2件（/workshops/ai-coding-crash-course、/workshops/ai-sdk-v6-crash-course）の取得テキストには、レッスンへのリンク（カリキュラム一覧）は **現れなかった**（ページ文面には「Check out the full course curriculum below」等とあるが、取得範囲にリンクは含まれなかった）。
- 販売ページの文面にあるレッスン数は、URL の件数ではないので数に含めない。参考として文面の数字だけを記す: AI Coding Crash Course は「nearly 60 lessons / 6 sections」、AI SDK v6 Crash Course は「94 videos / 59 exercises / 10 modules」、現行コホートは「Over 60 videos」、/boss/ のレターでは現行コホートを「seven workshops and 59 lessons」と表現している。
- **未確認**: 上記1件以外のレッスン URL が何件あるか。レッスン URL の形式（/workshops/<コース>/<レッスン>~<識別子>）は1件から推測できるが、他のレッスンが公開到達できるか、受講者限定かは、カリキュラム一覧が取得できなかったため確認できていない。コホート配下のレッスン URL も同様に未確認。

### oq-002 の未確認の境界

- /posts の全掲載件数: 取得できたのは40件まで。追加読み込み（スクロール／ページ分割）で2026-03-20 以前の項目が続くかどうかは未確認。したがって「/posts の総件数」は確定していない。確定しているのは「取得範囲の40件 ≠ 81件」「40件中1件がサイトマップ外」「サイトマップ側の2026-10-05 の5 URLと2026-05-20 の1件が取得範囲に現れない」ことである。
- サイトマップ外の公開ページの総数: 到達できた12件が下限であり、総数は未確認（/s/ 短縮リンク群、過去のコホートの販売ページ、レッスン URL 群が未網羅）。
- /boss/ へのサイト内導線の所在: 未確認。

---

## oq-007: ニュースレターと Discord 等の周辺チャンネルの実態

### 結論の骨子

1. **ニュースレター（/newsletter）は無料登録の単独チャンネルである。** 登録は氏名とメールアドレスのみで、料金や有料コースへの加入は条件として書かれていない。購読者数はページ表示で「135,400+」。
2. **配信頻度の明記は無い。** /newsletter に頻度（週刊・不定期など）の記述は無く、/skills/subscribe 側にも本編ニュースレターの頻度は書かれていない。頻度は **未確認**。
3. **/skills/subscribe はニュースレターそのものではなく、無料の全7回のメールコース**（AI Skills for Real Engineers）で、修了後に AI Hero のリスト（ニュースレター）へ移る二段構えである。配信間隔はこのコース分だけ明記がある（第1回は登録直後、次回は末尾の質問に答えれば数分後、答えなければ18時間以上あけて自動配信）。
4. **過去の配信アーカイブの公開は確認できなかった。** /newsletter にアーカイブへの導線は無く、サイトマップ212件の中にもアーカイブ用ページは無い。記事として公開された内容は /posts と RSS で追えるが、メールとして配信された号そのもののバックナンバー公開は未確認。
5. **Discord は有料コース／コホートの購入特典として案内されており、無条件の公開招待ではない。** AI Hero 側の参加口 https://www.aihero.dev/discord は「リンクの前にメールでサインインせよ」と求める作りで、販売ページは「private AI Hero Discord」への招待と受講生専用チャンネル、特典としての「Exclusive Discord access」を明記する。
6. **mattpocock.com/discord の先の Discord 招待は、取得時点では無効表示だった。** コミュニティ名・説明・メンバー数は表示されず、いずれも未確認。

### ニュースレター（/newsletter）で確認した事実

根拠ページ: https://www.aihero.dev/newsletter（2026-11-05 取得）

- ページ名:「AI Hero Newsletter by Matt Pocock」
- 見出し:「Join over 135,400+ Developers Becoming AI Heroes」、趣旨は「Engineering fundamentals are your biggest advantage. Learn how to leverage them and leave vibe coding behind.」
- 登録フォーム: First Name と Email（必須）のみ。「No spam. Unsubscribe anytime.」とあり、料金・支払いの記述は無い。**無料登録**と判断できる（有料コース付帯である旨の記述も無い）。
- ページ内の導線は、現行コホートへの案内（「Looking for a live cohort? Software Factories for Real Engineers is open now.」）のみで、アーカイブや過去号へのリンクは無い。
- 頻度の記述はページ内に無い。なお sitemap.xml で /newsletter の `<changefreq>` は weekly だが、これはサイトマップのメタデータ（ページの更新頻度の目安）であり、ニュースレターの配信頻度を述べたものではないので、頻度の根拠には使わない。

### /skills/subscribe で確認した事実

根拠ページ: https://www.aihero.dev/skills/subscribe（2026-11-05 取得）

- ページ名:「AI Skills for Real Engineers: Free Seven-Lesson Email Course」。価格表示は「Free」。購読規模の表示「135,400+」が併記されている。
- 形態: **全7回のメールコース**（1回につきスキル1つと小さな演習）。「Lesson 1 arrives as soon as you sign up. The lesson is the email itself. It will not appear under Courses in your AI Hero account.」――レッスンはメール本文そのもので、AI Hero アカウントの Courses には現れない。
- 配信間隔（このコース分のみ明記）: 末尾の質問に答えれば次のレッスンが数分後に届き、答えなければ少なくとも18時間あけて自動で届く。
- 修了後:「Seven lessons, then you're on the AI Hero list for new skills and Matt's coding letters. Leave any time.」――7回の後は、新しいスキルと Matt のコーディングレターを受け取る AI Hero のリスト（＝本編ニュースレター）に入る。
- したがって /skills/subscribe は本編ニュースレターの別入口であると同時に、先行する無料メールコースであり、有料コースの付帯物ではない。

### ニュースレターの頻度とアーカイブ（未確認の境界）

- 本編ニュースレターの配信頻度: /newsletter、/skills/subscribe のどちらにも明記が無く、**未確認**。メールコース修了後の「coding letters」がどの間隔で届くかも、公開ページからは分からない。
- 過去の配信アーカイブ: /newsletter に導線が無く、サイトマップにもアーカイブページは無い。検索でも aihero.dev 上の過去号アーカイブは見つからなかった。よって「公開アーカイブは確認できない」が正確な言い方であり、購読者向けにのみバックナンバーが見える可能性までは否定できない（未確認）。
- 補足（発信の実在の裏付け）: 記事・スキル・変更履歴の公開は /posts と公式 RSS（rss.xml）で継続的に追える。ただしこれは記事フィードであり、ニュースレターの号数や配信実績そのものではない。

### Discord で確認した事実

根拠ページ: https://www.mattpocock.com/discord 、https://www.aihero.dev/discord 、コホート／ワークショップ販売ページ（いずれも2026-11-05 取得）

- mattpocock.com のトップには Discord への導線があり、リンク先は https://www.mattpocock.com/discord 。この URL を開くと Discord の招待ページの内容が表示されるが、表示は **「Invite Invalid — This invite may be expired, or you might not have permission to join.」** であった。つまり、この経路の招待は取得時点では有効な公開招待として機能していない。
  - リダイレクト先 URL の完全な形（discord.gg/<コード> や discord.com/invite/<コード> のコード部分）は、取得ツールが表示する URL が mattpocock.com/discord のままだったため **確定できなかった（未確認）**。
  - 招待ページに通常表示されるはずのコミュニティ名・説明・メンバー数（オンライン数／総数）は、無効表示のため **いずれも出なかった（未確認）**。
  - なお、この URL は過去の YouTube 動画の説明欄で「Join the Discord: https://mattpocock.com/discord」と公開導線として使われてきたことは検索結果で確認できる（Total TypeScript 時代を含む）。現在の無効表示が一時的なものか恒常的なものかは未確認。
- AI Hero 側の参加口は https://www.aihero.dev/discord で、ページ名は「Join AI Hero Discord」、本文は **「Sign in with email before you link Discord.（Discord をリンクする前にメールでサインインせよ）」** とだけある。未サインインではここから先に進めず、公開の招待リンクは提示されない（今回はサインイン・連携・参加はしていない）。
- 有料コース付帯かどうか（販売ページの記述から確認できた範囲）:
  - 現行コホート販売ページ（/cohorts/software-factories-for-real-engineers-xdy1m、$1,295）:「you'll get invited to my private AI Hero Discord, with an exclusive channel for you to meet & learn along with your fellow attendees」「Exclusive Discord access」が特典一覧に明記されている。
  - 旧コホート販売ページ（/cohorts/ai-coding-for-real-engineers-m0k0w、$995）も同様に、招待制の private Discord と受講生専用チャンネル、「Exclusive Discord access」を特典として明記する。
  - /boss/ のレター2件（現行コホート用、AI Coding Crash Course 用）は、購入に含まれるものとして「access to the AI Hero Discord community」を挙げている。
  - 以上から、**AI Hero Discord のコミュニティ本体は、コース／コホート購入者に紐づく非公開コミュニティとして運用されている**と、公開情報だけで判断できる。受講生は購入アカウントと Discord を連携させる方式（aihero.dev/discord のサインイン要求がその入口）。
- **未確認**: 無料ニュースレターの登録だけで Discord に入れるかどうかは、公開ページのどこにも書かれていない。メンバー数、チャンネル構成、Matt 本人の発言頻度など、コミュニティ内部の実態は、参加せずに確認できる公開情報が無いため未確認のままである（今回は参加しない条件のため、内部は調査対象外）。

### oq-007 のまとめ（チャンネルとしての扱い）

- ニュースレター: 本人の発信チャンネルとして実在し、無料で登録できる。内容の柱はスキルとコーディング実践（/skills/subscribe の説明では「new skills and Matt's coding letters」）。ただし配信頻度は公開情報に明記が無く、過去号アーカイブも公開されていないため、**追跡は /posts と RSS の記事フィードが実質的な代替になる**（メールそのものの号単位の追跡は未確認の領域が残る）。
- Discord: 公開の発信チャンネルではなく、購入者向けの非公開コミュニティである。公開情報で追えるのは販売ページ上の特典記述までであり、発信の場としてではなく「有料コース付帯のコミュニティ」として記録するのが正確である。

---

## 参照したページ（すべて2026-11-05取得）

- https://www.aihero.dev/posts
- https://www.aihero.dev/sitemap.xml
- https://www.aihero.dev/rss.xml
- https://www.aihero.dev/
- https://www.aihero.dev/learn
- https://www.aihero.dev/newsletter
- https://www.aihero.dev/skills/subscribe
- https://www.aihero.dev/boss 、https://www.aihero.dev/boss/software-factories-for-real-engineers-xdy1m 、https://www.aihero.dev/boss/ai-coding-crash-course
- https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m 、https://www.aihero.dev/cohorts/ai-coding-for-real-engineers-m0k0w 、https://www.aihero.dev/s/c5-site-cta
- https://www.aihero.dev/topics/learn-how-llms-think 、https://www.aihero.dev/topics/set-up-your-agent 、https://www.aihero.dev/topics/ship-solid-code 、https://www.aihero.dev/topics/build-a-software-factory
- https://www.aihero.dev/faq
- https://www.aihero.dev/workshops/ai-coding-crash-course 、https://www.aihero.dev/workshops/ai-sdk-v6-crash-course 、https://www.aihero.dev/workshops/ai-sdk-v6-crash-course/generating-objects-via-output~dkm2k
- https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md 、https://www.aihero.dev/skills/skills-changelog-v12-wait-what-writing-for-agents-claude-code-plugin-and-more ほか /posts 掲載項目の個別ページ
- https://www.mattpocock.com/ 、https://www.mattpocock.com/discord 、https://www.aihero.dev/discord

---

## 残る留保

- /posts の全掲載件数は未確認（取得できた範囲は40件。追加読み込みの有無を確認できなかった）。サイトマップ外の公開ページの総数、コースのレッスン URL の件数も未確認。これらは oq-009 として分離した。
- ニュースレター本編の配信頻度と過去号アーカイブの有無、Discord コミュニティの内部実態と無料登録での参加可否、mattpocock.com/discord の招待の有効性は未確認であり、oq-010 として分離した。
- 辞典71項目のうち主要13項目以外は、索引の一覧表示での定義確認までであり、個別ページの補足説明までは読んでいない。
- スキル個別ページの日付はページの Published 表示であり、各スキルの初出日そのものとは限らない（リポジトリ側の初出は Git の履歴で別途確認できるが、本チャンクでは未実施）。
- 棚卸し時の数え方との差異: 棚卸しの「スキル個別ページ31件」は、ルート形式28件に /skills 索引・/skills/subscribe・/skills-catalog 等を含めた数え方だったとみられる。本記録では内訳を確定し、個別ページは28件と数える。
