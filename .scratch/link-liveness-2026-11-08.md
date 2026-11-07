# リンク途切れ点検（2026-11-08）

対象: `data/sources.json` の全情報源の `url` と、`data/x-ledger.jsonl` の全 `links` 配列から重複を除いた URL 一覧。
実施日時: 2026-11-08 04:5x〜05:16 JST（第1パス＋再確認）。URL ごとの結果は同名の JSON（`link-liveness-2026-11-08.json`）に記録。

## 方法

- HEAD で確認し（リダイレクト追跡、タイムアウト10秒、ブラウザの User-Agent）、HTTP 400 以上または通信エラーの場合は GET で再確認して、そのステータスを第1パスの結果とした。HEAD のステータスも別欄（`head_status_code`）に保持した。
- 並行度は8に抑え、同一ホストへのリクエスト開始間隔を空けた（x.com 0.25秒、YouTube 0.15秒、その他 0.3秒）。
- 正常でなかった7件はすべて間隔を置いて再確認（HEAD＋GET）し、途切れ候補3件は追加の裏付け確認（GitHub リポジトリルート、npm registry API）まで行った。
- x.com は別分類で扱い、ボット遮断をもって「途切れ」とは断定しない（下記「x.com の扱い」参照）。
- Cloudflare のチャレンジ画面（"Just a moment..."、403）はボット遮断と分類し、途切れとは断定しない。

## 集計

- **総数: 2,360件**（情報源に現れる URL 2,338件、X 台帳に現れる URL 35件、両方に現れるもの13件）
- 非 x.com: 478件
  - 正常（2xx、リダイレクトなし）: **459件**
  - リダイレクト先が変わったもの（最終 URL が異なり、到達は正常）: **14件**（一覧は下記）
  - **404/410（途切れと判断できるもの）: 3件**（一覧は下記）
  - ボット遮断で未判定: 2件（npmjs.com の use-effect-reducer、podtail。いずれも Cloudflare チャレンジ。use-effect-reducer は npm registry API でパッケージの実在を確認済みのため途切れではない）
  - 到達不能（最終判定）: **0件**（第1パスでタイムアウトした1件＝npmjs.com は再確認で上記の通り遮断と判明）
  - サーバーエラー（5xx）: 0件
- x.com: 1,882件
  - 到達（2xx）: **1,882件**（第1パスで 1,880件、タイムアウトした2件は再確認で 200・タイトルまで確認）
  - ボット遮断: 0件、404/410: 0件、到達不能（最終判定）: 0件

## 途切れと判断できる URL（3件）

いずれも出典は X 台帳（`data/x-ledger.jsonl`）の `links`。

1. `https://aihero.dev/s/ai-hero-news`
   - 第1パス・再確認とも HEAD 404／GET 404（最終 URL は `https://www.aihero.dev/s/ai-hero-news`）。他の `/s/` 短縮リンクは正常に解決しており、この短縮先だけが存在しない。
   - 出典: 台帳 id `2048858558955913629`（2026-04-28 の投稿。ニュースレター登録急増＋リンク＋画像）
2. `https://github.com/mattpocock/course-video-manager/blob/main/.claude/skills/write-a-prd/SKILL.md`
   - 第1パス・再確認とも HEAD 404／GET 404。リポジトリ自体（`https://github.com/mattpocock/course-video-manager`）は 200 で、このファイルパスだけが 404（移動・改名・削除とみられる）。
   - 出典: 台帳 id `2013936917134389313`（2026-01-21 の返信。PRD を書くスキルへのリンク）
3. `https://www.npmjs.com/package/use-ef`
   - 第1パスの GET で 404。再確認時は Cloudflare チャレンジ（403）が返ったが、一次情報である npm registry API（`https://registry.npmjs.org/use-ef`）が 404 で、パッケージ `use-ef` は存在しないことを確認した（`use-effect-reducer` は registry で 200）。
   - 記録された URL が切り捨てられた展開である可能性が高い（本来は use-effect-reducer とみられる）。
   - 出典: 台帳 id `2110819618684354787`（2026-10-16 の自分宛て返信）

## リダイレクト先が変わったもの（14件、いずれも到達は正常）

正規ホストへの寄せ（aihero.dev → www.aihero.dev）と短縮リンクの解決が大半で、内容の同一性に問題は見られない。

| 元 URL | 最終 URL |
| --- | --- |
| https://aicodingdictionary.com/?term=spec | https://www.aicodingdictionary.com/?term=spec |
| https://aihero.dev/s/9tdgRM | https://www.aihero.dev/why-the-anthropic-ralph-plugin-sucks |
| https://aihero.dev/s/KQLczQ | https://www.aihero.dev/a-complete-guide-to-agents-md |
| https://aihero.dev/s/KoZP9t | https://www.aihero.dev/newsletter |
| https://aihero.dev/s/N3zoIY | https://www.aihero.dev/newsletter |
| https://aihero.dev/s/VklZvQ | https://www.aihero.dev/skill-test-driven-development-claude-code |
| https://aihero.dev/s/j3zyt8 | https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum |
| https://aihero.dev/s/jiOinX | https://www.aihero.dev/this-hook-stops-claude-code-running-dangerous-git-commands |
| https://aihero.dev/sitemap.md | https://www.aihero.dev/sitemap.md |
| https://aihero.dev/skills | https://www.aihero.dev/skills |
| https://aihero.dev/skills-retro | https://www.aihero.dev/skills-retro |
| https://aihero.dev/skills/rss.xml | https://www.aihero.dev/skills/rss.xml |
| https://bend-lang.com | https://bend-lang.com/ |
| https://youtu.be/mQu0zN4IvSI | https://www.youtube.com/watch?v=mQu0zN4IvSI&feature=youtu.be |

## 到達不能の一覧

- 最終判定で到達不能: **0件**。
- 第1パスで到達不能だった3件はすべて再確認で解消した:
  - `https://npmjs.com/package/use-effect-reducer` — タイムアウト。再確認では www.npmjs.com へリダイレクトのうえ Cloudflare チャレンジ（403）。npm registry API でパッケージの実在を確認済み（途切れではない）。
  - `https://x.com/mattpocockuk/status/2056657190702760176` — タイムアウト。再確認で HEAD／GET とも 200（投稿タイトルまで確認）。
  - `https://x.com/mattpocockuk/status/2119067549438542226/photo/1` — タイムアウト。再確認で 200（親投稿ページへ解決、タイトルまで確認）。

## ボット遮断で未判定のもの（2件）

- `https://podtail.com/fi/podcast/house-of-code/creating-a-typescript-course-with-2-5-million-in-s/` — 403（Cloudflare チャレンジ）。HTTP のボット経路では内容確認ができず、途切れとも正常とも断定しない。
- `https://npmjs.com/package/use-effect-reducer` — 上記の通り。ウェブサイト表示は遮断されるが、パッケージ自体の実在は registry API で確認済み。

## x.com の扱い（別分類の根拠）

- 実測（2026-11-08、プローブ2回）: 存在しないステータス ID では HEAD は2回とも 404 を返したが、GET は 200 を返す回と 404 を返す回があり、振る舞いが一貫しない。このため x.com では HEAD のステータスを存在判定の信号として別に記録したが、HTTP だけでは存在を確定できない。
- 今回の 1,882件では HEAD 404 は0件で、全件が到達した。再確認した2件はタイトルに投稿内容が含まれており、実在を確認できた。
- したがって x.com については「途切れと判断できる URL は無い」が、判定は HTTP ステータスに基づくものであり、個別ページの内容確認（遡行調査本体の方法）とは別物である。

## 留保

- YouTube の watch ページは HEAD に対して 204 No Content を返すため、2xx として到達に数えた。ただし、存在しない動画 ID でも HEAD は 204 を返し（プローブ実測。GET は 429 のボットページへ誘導された）、YouTube については到達確認のみであり、個別動画の存続まではこの点検では検証できていない。
- 本点検は HTTP 到達確認のみであり、リンク先の内容が記録当時と同一であることまでは保証しない。
- リポジトリ本体のファイルは変更していない（成果物はこの2ファイルのみ）。
- 訂正（2026-11-08）: プローブの完全な出力が後から届き、先に参照した断片版と YouTube／x.com のプローブ値が食い違っていたため、上記2か所の留保記述を完全版の実測どおりに是正した。途切れ3件の判定は不変（aihero・GitHub は両プローブと本点検2回で一貫して404、npm は registry API で確認）。
