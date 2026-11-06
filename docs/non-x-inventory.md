# X 以外の棚卸し：Matt Pocock 調査

2026-11-04 に実施した、X 以外のチャンネルの棚卸し（件数の実測と所在の確認）。深掘り（精読）はまだ行っていない。件数はすべてこの日の実測であり、方法を併記する。数えられなかったものは「未確認」と明記し、推定を件数として書かない。

## チャンネル別件数

| チャンネル | 実測件数 | 方法（2026-11-04） | 留保 |
| --- | --- | --- | --- |
| AI Hero（aihero.dev） | サイトマップ全212 URL | 公式 sitemap.xml を取得し `<loc>` を数えた。内訳: 単独記事・チュートリアル 81、AI Coding Dictionary 項目 71（＋索引1）、スキル個別ページ 31、スキル変更履歴 7、Sandcastle 文書 15（＋索引1）、ワークショップ関連 3、トップ・スキル索引等 3 | 記事一覧ページ（/posts）側の件数との一致は未照合（oq-002）。コホート販売ページ（/boss/ 配下等）はサイトマップに含まれず、件数は未確認 |
| Total TypeScript（totaltypescript.com） | サイトマップ全1,570 URL | 公式 sitemap-0.xml の `<loc>` を数えた。内訳: workshops 1,188、tutorials 179、tips 35、concepts 23、books 17、bonuses 13、newsletter 4、ts-reset 3、その他固定ページ等。server-sitemap.xml は0件 | workshops 1,188件の内訳は 2026-11-06 に実測で確定した（oq-003 解決）: 索引1＋コース本体5＋レッスン基幹427＋exercise 427＋solution 328。有料範囲の本文は、サンプル実測の範囲では未ログインで書き起こし全文が読めたが、全レッスンの本文確認はしていない（詳細は docs/open-questions.md の oq-003） |
| mattpocock.com | 記事0件（リンクハブ） | トップページを取得し、リンク（/twitter、/youtube、/discord、/faqs と両公式サイトへの導線）を確認。sitemap.xml は 404 | 記事置き場ではなく本人の所在確認のための情報源として扱う |
| GitHub（mattpocock） | 公開リポジトリ 225件 | GitHub API（/users/mattpocock と repos のページング全件取得）で実測。内訳: 本人のリポジトリ 170、fork 55、archived 4。フォロワー 53,661、アカウント作成 2017-05-02 | スター順の上位は右記。主要リポジトリは情報源に個別登録済み（skills、sandcastle、ts-reset、dictionary-of-ai-coding、evalite） |
| GitHub: mattpocock/skills | SKILL.md 39件 | Git Trees API（再帰）で実測。内訳: engineering 20、productivity 7、in-progress 8、misc 4。リポジトリ自体は 2026-02-03 作成、スター 312,103、MIT | AI Hero トップの「27 skills」表示との差（数え方の違いか）は未確認（oq-006） |
| YouTube（@mattpocockuk） | 動画タブ 144件 | チャンネルページ（youtube.com/@mattpocockuk/videos）の初期データから動画を数え、youtubei の継続取得で全ページを辿り、videoId の重複なし件数を数えた。チャンネル ID: UCswG6FSbgZjbWtdf_hMLaow。登録者数はページ表示で 431K。公式 RSS は直近15件と一致 | Shorts／ライブ配信タブの有無と件数は未確認（oq-001） |
| X（@mattpocockuk） | 未確認 | 本工程では X の作業を行わない（決定事項）。ハンドルの実在は GitHub プロフィールの twitter_username で確認 | プロフィールの直接確認と投稿総数は未確認（oq-004）。遡行は別段階で 2026 年分のみ |

## 主要 GitHub リポジトリ（スター順、上位）

いずれも GitHub API、2026-11-04 時点。

| リポジトリ | スター | 作成 | 備考 |
| --- | --- | --- | --- |
| mattpocock/skills | 312,103 | 2026-02-03 | エージェントスキル集。情報源登録済み |
| mattpocock/sandcastle | 8,829 | 2026-03-17 | サンドボックス化エージェントの編成。情報源登録済み |
| mattpocock/ts-reset | 8,640 | 2023-02-19 | TypeScript の型改善。情報源登録済み |
| mattpocock/dictionary-of-ai-coding | 5,358 | 2026-05-01 | AI コーディング用語集。情報源登録済み |
| mattpocock/ts-error-translator | 2,456 | 2022-04-27 | TS エラーを平易な英語にする VSCode 拡張 |
| mattpocock/evalite | 1,735 | 2024-11-12 | LLM アプリ評価。情報源登録済み |

## 第三者の手がかり（別枠）

本人の発信ではないため、上記の件数には含めない。本人を直接取材・引用する媒体は格付け2として情報源に登録した（内容の精読は未実施）。

- The Pragmatic Engineer『AI Skills with Matt Pocock』（2026-09、ニュースレター＋ポッドキャスト／YouTube）→ 情報源 pragmatic-engineer-ai-skills
- The Unhandled Exception Podcast 第88回『Agent Skills - with Matt Pocock』（2026-07-31）→ 情報源 unhandled-exception-ep88
- The Developer's Journey『Imposter Syndrome is Lying to You』（2025-08-04）→ 情報源 developers-journey-ep4

出演・登壇の網羅的な棚卸し（他のポッドキャスト、カンファレンス登壇、他媒体のインタビュー）は未実施であり、件数は未確認（oq-005）。第三者の要約・解説記事は検索で多数見かけるが、格付け3の手がかりとして深掘り段階で個別に登録する（本棚卸しでは登録していない）。
