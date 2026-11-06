# 未解決の問い：Matt Pocock 調査

分からないことを分からないまま放置せず、問いとして保持する台帳。解けたら「解決済み」へ移し、根拠（情報源 id と確認日）を書く。本調査と月次追跡のたびにここを確認し、新しい問いは随時追加する。

## 未解決

### oq-003: Total TypeScript の workshops 1,188件の内訳と有料範囲

- 問い: サイトマップの workshops 1,188件は、ワークショップ本体（コース）のページとレッスンページの合算か。ワークショップ本体は何件か。有料コースの内容はどこまでが公開情報で追えるか。
- 手がかり: サイトマップ内訳は workshops 1,188、tutorials 179、tips 35、concepts 23、books 17、bonuses 13（2026-11-04 実測）。
- 状態: 未着手（範囲の決定では TS 時代は背景扱いであるため、深掘りの優先度は AI 側より下げる）

### oq-009: /posts の全掲載件数とサイトマップ外ページの総数

- 問い: AI Hero の記事一覧ページ（/posts）の全掲載件数は何件か（2026-11-05 の精読では取得できた範囲で40件。追加読み込みでさらに表示されるかは未確認）。サイトマップに無い公開ページの総数は何件か（確認できたのは12件まで）。コースページ配下のレッスン URL は何件あるか（公開到達できるのは実例1件のみで、総数は未確認）。
- 手がかり: docs/deep-aihero-skills.md の照合結果（oq-002）。/boss/ 配下への内部リンクは未発見であり、外部流入の有無も未確認。
- 状態: 未着手（解決にはブラウザでの追加読み込みの確認が要る。月次確認の際に併せて確認する）

### oq-010: ニュースレターの配信実態と Discord の内部

- 問い: AI Hero ニュースレター本編の配信頻度はどの程度か。過去号（バックナンバー）の公開アーカイブは存在するか。Discord コミュニティの実態（名称、メンバー数）と、無料のメール登録だけで参加できるか。mattpocock.com/discord の招待リンクは現行有効か（2026-11-05 の確認では「Invite Invalid」表示）。
- 手がかり: docs/deep-aihero-skills.md の照合結果（oq-007）。ニュースレターの頻度はサイト内のどこにも明記されていない。
- 状態: 未着手（頻度の確定には購読して実測する手段が要り、Muse 専用アカウントでの購読可否の判断が前提になる）

### oq-011: AIE SF 講演の X 側タイトルと確認済み録画の対応関係

- 問い: X 側で告知・報告された AI Engineer World's Fair 2026（サンフランシスコ）の講演――2026-06-23 の告知では「Building Great Skills: The Missing Manual」、2026-06-29 の遠隔収録の報告では「The Missing Manual: How To Write Great Skills」――は、既に所在と音声を確認した同会議の講演録画（情報源 third-party-aie-worlds-fair-2026-agent-skills、タイトル「Building Great Agent Skills: The Missing Manual」、docs/timeline.md の 2026-06-30 の項目）と同一の講演・録画か。タイトルが3通りある理由（改題、告知時点の仮題、別セッションの可能性）は未確認である。
- 手がかり: 本人は家族の事情で渡航をキャンセルし（2026-06-27）、講演は遠隔収録された（2026-06-29）。確認済みの録画は収録が使われたものと記録されている。情報源 x-aie-talk-building-great-skills-missing-manual-2026-06-23、x-aie-talk-recorded-remotely-ama-2026-06-29、x-cancelled-ai-engineer-sf-trip-for-family-2026-06-27。
- 状態: 未着手（開始点: 次回月次確認。AI Engineer 側の公式プログラム・録画ページでタイトルと登壇者の対応を確認する）

## 解決済み

### oq-001: YouTube の Shorts／ライブ配信タブの有無と件数

- 解決日: 2026-11-05
- 根拠: 動画・音声調査による全タブ実測（docs/video-audio-survey.md 第1節。情報源 youtube-mattpocockuk。全件の一覧は .scratch/video-survey-state.json に保持）
- 確認した内容: Shorts タブとライブ配信タブはいずれも存在する。件数は、動画タブ144件（2020-11-10〜2026-10-05）、Shorts 149件（2022-06-21〜2026-11-04）、ライブ配信21件（2022-04-29〜2026-10-02）であり、タブ間の重複は無く、合計314件で確定した。動画タブの144件は 2026-11-04 の実測と一致した
- 残した留保: 件数は 2026-11-05 時点の実測であり、新規投稿で増える（月次確認で再実測する）。個別動画の音声確認は動画タブの新しい順18件まで完了しており、残りの動画126件・ライブ21件・Shorts 149件は未確認のままである（統合バッチ9で情報源へ反映済み。音声確認の継続が残る）（2026-11-06 追記: 統合バッチ13で、残りの動画126件・ライブ21件・Shorts 149件の音声確認結果をすべて情報源へ登録し、本人チャンネルの音声確認は全件完了した。詳細は docs/video-audio-survey.md 第6節・第9節）

### oq-002: AI Hero の記事一覧とサイトマップの一致

- 解決日: 2026-11-05
- 根拠: 深掘り第1チャンクの照合（docs/deep-aihero-skills.md の照合結果。情報源 aihero-posts、aihero-site）
- 確認した内容: /posts の掲載はサイトマップの81件と一致しない。取得できた /posts の掲載は40件（2026-03-20〜2026-08-05、種別は Skill 27・Skill-changelog 4・Article 3・Post 3・Workshop 1・Cohort 1・List 1）であり、記事だけの一覧ではない。棚卸しの「81件」の内訳は、ルート記事スラッグ77エントリ（重複1件を含む。ユニーク76）＋チュートリアル索引4件＝81件と確定した。40件のうち39件はサイトマップに含まれ、1件（コホート販売ページ）はサイトマップに無い。サイトマップに無い公開ページは12件の到達を確認した（/boss/ 配下3、/cohorts/ 2、/topics/ 4、/learn、/faq、CTA ページ1）。レッスン URL は公開到達できる実例1件のみを確認した
- 残した留保: /posts の全掲載件数（追加読み込みの有無）、サイトマップ外ページの総数、レッスン URL の総数は未確認であり、oq-009 として分離した

### oq-006: スキルの件数の数え方（27件と39件の差）

- 解決日: 2026-11-05
- 根拠: 深掘り第1チャンクの精読（docs/deep-skills-detail.md と docs/deep-aihero-skills.md の照合結果。情報源 github-mattpocock-skills、aihero-skills-index）
- 確認した内容: 「27 skills」は、安定版として配布・掲載される engineering 20件＋productivity 7件の数である。一次情報の3点が一致した: (1) リポジトリのルート README の Reference 節の掲載は27件で、in-progress と misc は載らない。(2) .claude-plugin/plugin.json の skills 配列も27件で同集合と完全一致する。(3) AI Hero の /skills 索引は「27 skills」と表示し、掲載実数も27件。in-progress のカテゴリ README には「卒業するまで plugin と top-level README から除外」、misc の README には「not promoted in the plugin」と明記されている。リポジトリ内の SKILL.md 総数39件との差はこの区別で説明が付く。なお AI Hero の個別ページは28件あり、差の1件 resolving-merge-conflicts は v1.3.0 で削除・保守終了し、ページだけアーカイブとして残っている
- 残した留保: なし（件数が変われば月次確認で再照合する）

### oq-007: ニュースレターと Discord 等の周辺チャンネルの実態

- 解決日: 2026-11-05（公開情報から分かる範囲について）
- 根拠: 深掘り第1チャンクの調査（docs/deep-aihero-skills.md の照合結果。情報源 aihero-newsletter、aihero-skills-subscribe、aihero-cohort-software-factories）
- 確認した内容: ニュースレター（/newsletter）は無料の独立チャンネルであり、登録は氏名とメールアドレスのみで、有料コースとの抱き合わせの記述はない。購読者数はページ表示で135,400超（本人申告のみ、主張監査 #15）。/skills/subscribe は7通構成の無料メールコースであり、修了後は本編ニュースレターのリストへ移る。Discord は有料コース／コホートの付帯特典である（複数の販売ページが「private AI Hero Discord」や専用チャンネルを特典として掲げる）。発信チャンネルとしての扱いは、ニュースレターは月次確認の対象に含める価値がある（ただし頻度未確認）。Discord は有料付帯のため公開の発信としては追わない
- 残した留保: ニュースレター本編の配信頻度（サイト内に明記なし）と過去号アーカイブの有無、Discord の内部実態と無料参加可否、mattpocock.com/discord の招待の有効性は未確認であり、oq-010 として分離した

### oq-005: 第三者の出演・登壇の網羅的な棚卸し

- 解決日: 2026-11-05
- 根拠: 深掘り調査の第三者チャンクによる棚卸し（docs/deep-github-thirdparty.md 第2節。登録候補は .scratch/third-party-candidates.json に保持）
- 確認した内容: 既知の登録済み3件（Pragmatic Engineer、Unhandled Exception Podcast、Developer's Journey）に加え、新規に24件の出演・登壇を確認した（ポッドキャスト出演12件、動画インタビュー等3件、カンファレンス登壇9件）。合わせて27件。このうち日付を確定できない5件は、日付留保付きとして分離して記録した。実在が公式に照合できなかった3件（Remix Conf 2022 での登壇、React Finland の同名講演の帰属、AI Engineer Europe 2026 の DDD/TDD セッション）は未確認の候補として同書に残した。
- 統合の完了: 2026-11-05 の統合バッチ2で、確認済み24件を data/sources.json へ登録した（候補ファイルの ID をそのまま採用し、既存の登録済み3件および相互の URL・ID の重複が無いことを照合済み。情報源は計158件）。この時点で本問いは、棚卸しと情報源登録の両方について完了した。時系列への反映は、日（day）まで日付が確定した17件を docs/timeline.md へ項目として追加した。月の精度にとどまる2件（revo.js 2023-10、AI Engineer Europe 2026-04）と、本項で分離した日付留保5件は、日付を推測で埋めないため時系列の項目にはせず、情報源のメモに日付の留保を明記して登録した（Whiskey Web and Whatnot は8月2日を採用したうえで揺れを留保として併記し、David Ondrej の動画は公開日の出所を留保として併記して、時系列へ追加した）。
- 残した留保: 未確認の候補3件（Remix Conf 2022 での登壇、React Finland の同名講演の帰属、AI Engineer Europe 2026 の DDD/TDD セッション）は sources.json へ入れず、候補ファイル（.scratch/third-party-candidates.json）と docs/deep-github-thirdparty.md 第2.5節に残した。動画の出演（登壇の録画・対談動画）については音声での発言確認が未了であり、格付け1への格上げ可否は動画調査側の音声確認を待つ。日付留保のある件は、番組・主催側の公式な日付表示が取れた時点で確定させる。また、棚卸しの網羅の完全性までは保証しない（追加の出演は月次追跡で拾う）。（2026-11-05 追記: 統合バッチ9で、音声確認済みの第三者出演20件（登録済み3件を含む）を格付け1へ更新した。未確認の候補3件と日付留保5件は従来どおり未確認のままである。候補側の日付と食い違った3件（PodRocket の TypeScript 質問回、Unfiltered Build 第19回、ConTejas Code）は、番組公式表示と音声内容による照合で候補側の日付を採用せず、従来の日付を維持した）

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
