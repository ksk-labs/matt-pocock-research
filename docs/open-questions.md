# 未解決の問い：Matt Pocock 調査

分からないことを分からないまま放置せず、問いとして保持する台帳。解けたら「解決済み」へ移し、根拠（情報源 id と確認日）を書く。本調査と月次追跡のたびにここを確認し、新しい問いは随時追加する。

## 未解決

### oq-001: YouTube の Shorts／ライブ配信タブの有無と件数

- 問い: 本人チャンネル（@mattpocockuk）の動画タブは144件で確定したが、Shorts やライブ配信のタブが別に存在するか。各タブの件数は何件か。
- 手がかり: 動画タブの件数は 2026-11-04 にチャンネルページと youtubei 継続取得で実測済み（情報源 youtube-mattpocockuk）。公式 RSS は直近15件のみ。
- 状態: 未着手（深掘り調査の YouTube チャンクで確認する）

### oq-002: AI Hero の記事一覧とサイトマップの一致

- 問い: AI Hero の記事一覧ページ（/posts）の掲載件数は、サイトマップの単独記事・チュートリアル81件と一致するか。サイトマップに無い公開ページ（コホート販売の /boss/ 配下、コースのレッスンページ等）は何件あるか。
- 手がかり: サイトマップは全212 URL（2026-11-04 実測、docs/non-x-inventory.md）。トップページからはコホート『Software Factories for Real Engineers』の導線が見えるが、サイトマップには含まれていない。
- 状態: 未着手（深掘り調査の AI Hero チャンクで照合する）

### oq-003: Total TypeScript の workshops 1,188件の内訳と有料範囲

- 問い: サイトマップの workshops 1,188件は、ワークショップ本体（コース）のページとレッスンページの合算か。ワークショップ本体は何件か。有料コースの内容はどこまでが公開情報で追えるか。
- 手がかり: サイトマップ内訳は workshops 1,188、tutorials 179、tips 35、concepts 23、books 17、bonuses 13（2026-11-04 実測）。
- 状態: 未着手（範囲の決定では TS 時代は背景扱いであるため、深掘りの優先度は AI 側より下げる）

### oq-006: スキルの件数の数え方（27件と39件の差）

- 問い: AI Hero トップは『27 skills』と表示する一方、mattpocock/skills のツリーには SKILL.md が39件ある（in-progress 8件と misc 4件を含む）。公式の「スキル」の数え方は何を範囲としているか。
- 手がかり: ツリーの内訳は engineering 20、productivity 7、in-progress 8、misc 4（2026-11-04 実測）。27 = 20 + 7 であれば「公開スキルの範囲は engineering と productivity」という説明が成り立つが、これは推測であり未確認。
- 状態: 未着手（深掘り調査のスキルチャンクで、AI Hero のスキルカタログページと照合する）

### oq-007: ニュースレターと Discord 等の周辺チャンネルの実態

- 問い: AI Hero のニュースレター（/newsletter、/skills/subscribe）は本人の発信チャンネルとしてどの頻度で出ているか。Discord コミュニティは有料コース付帯か、公開の発信として追うべき範囲か。
- 手がかり: サイトマップに newsletter 関連ページが含まれること、mattpocock.com に /discord への導線があることは確認済み（2026-11-04）。中身は未確認。
- 状態: 未着手（深掘り調査でチャンネルとして扱うかを判断する）

## 解決済み

### oq-005: 第三者の出演・登壇の網羅的な棚卸し

- 解決日: 2026-11-05
- 根拠: 深掘り調査の第三者チャンクによる棚卸し（docs/deep-github-thirdparty.md 第2節。登録候補は .scratch/third-party-candidates.json に保持）
- 確認した内容: 既知の登録済み3件（Pragmatic Engineer、Unhandled Exception Podcast、Developer's Journey）に加え、新規に24件の出演・登壇を確認した（ポッドキャスト出演12件、動画インタビュー等3件、カンファレンス登壇9件）。合わせて27件。このうち日付を確定できない5件は、日付留保付きとして分離して記録した。実在が公式に照合できなかった3件（Remix Conf 2022 での登壇、React Finland の同名講演の帰属、AI Engineer Europe 2026 の DDD/TDD セッション）は未確認の候補として同書に残した。
- 残した留保: **data/sources.json への統合は別工程であり、未了である。** 本問いの「解決」は棚卸し（洗い出しと確認）の完了を指し、情報源としての登録は統合工程で ID の確定と重複排除を行った時点で完了する。また、棚卸しの網羅の完全性までは保証しない（追加の出演は月次追跡で拾う）。

### oq-004: X プロフィールの直接確認（投稿総数・bio・固定投稿）

- 解決日: 2026-11-04
- 根拠: 情報源 x-mattpocockuk（ログイン済みブラウザ（@muse_ksk セッション、読み取り専用）でプロフィールを直接確認、2026-11-04）
- 確認した内容: 表示名 Matt Pocock（認証バッジあり）、bio の現行表記『I teach devs for a living. Author of Total TypeScript and AI Hero. Ex-@vercel. Used to be a voice coach.』、場所 Oxford, England、ウェブサイト aihero.dev、参加 2011年8月、フォロー中 816、固定投稿あり（2026-10-29 の新コホート『Software Factories for Real Engineers』の告知。情報源 x-mattpocockuk-pinned-software-factories として登録し、時系列へ統合した）
- 残した留保: フォロワー数（約38.4万）と総ポスト数（約3.7万）は概数表示のみで正確な整数は未確認であり、固定投稿のカードリンクの完全な展開 URL も未確認のため、oq-008 として分離した

### oq-008: X プロフィールの概数表示の正確な値と、固定投稿リンクの完全な展開 URL

- 解決日: 2026-11-05
- 根拠: 情報源 x-mattpocockuk-pinned-software-factories（固定投稿のカードリンクの t.co 短縮リンク https://t.co/QAsWNp075r を実際に遷移して確認、2026-11-05。X 遡行の再開実行）。プロフィールも同日に再確認した
- 確認した内容: 固定投稿のカードリンクの完全な展開 URL は https://www.aihero.dev/cohorts/software-factories-for-real-engineers-xdy1m（タイトル『Software Factories for Real Engineers』）と確定した。情報源と時系列の記録は同 URL で更新済み
- 件数についての結論: フォロワー数・総ポスト数の正確な整数は、X の通常画面（フォロワー一覧ページを含む）では表示されず、確認できなかった。2026-11-05 時点の表示は、フォロー中 816（整数で正確）、フォロワー 38.5万（概数。2026-11-04 の 38.4万から増加）、ポスト 3.7万（概数）であり、今後も概数表示のまま記録を続ける
