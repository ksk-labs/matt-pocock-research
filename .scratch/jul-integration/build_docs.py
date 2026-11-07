# -*- coding: utf-8 -*-
"""統合バッチ16: 網羅表・未決事項・プロジェクト記録・状態ファイル2件の更新。"""
import json
from pathlib import Path

BASE = Path.home() / "workspace/matt_pocock_research"
NOW = "2026-11-07T04:20:38+09:00"

# ---------- 1. docs/x-coverage.md ----------
cov_path = BASE / "docs/x-coverage.md"
cov = cov_path.read_text(encoding="utf-8")
old_row = "| 2026-07 | 未着手 | - | - | - |  |"
assert cov.count(old_row) == 1
july_row = ("| 2026-07 | 完了（留保つき。最終確定分で全31日の日窓を消化し、個別ページ検証で確定した757件を台帳へ統合した） "
 "| 757件（台帳への確定分。判定対象プール883件＝ブラウザが項目化した869件（VERIFIED 809件＋対象外60件）と、書き起こし便第3弾で回収した7月29日の追加14件の合計。対象外126件とリポスト19件は台帳に含めない） "
 "| 221件（情報源登録済み） | 2026-11-07 "
 "| 最終確定分（ブラウザ抽出3便＋書き起こし便3弾で全31日を抽出し、個別ページ検証で確定。統合バッチ16）。範囲再判定：対象外は合計126件（ブラウザ分離59件＋統合側の範囲再判定67件）で件数のみ記録した（ブラウザ分離分の日別内訳：2日3、3日4、4日3、5日1、6日3、7日4、11日1、13日2、14日4、15日2、16日4、17日1、18日4、19日2、21日6、22日2、23日2、25日1、28日2、30日6、31日2）。件数の訂正経緯：第3便の見出しでは21〜31日分は VERIFIED 226件＋対象外22件とされたが、書き起こし便第3弾が7月30日の1件（2082808019465707746。@erikras 宛て「Extremely short bursts of activity」）を VERIFIED（境界）として再掲したため、証拠ファイル上の内訳は VERIFIED 227件＋対象外21件に変わる。当該1件は、名詞句のみで動詞による述定を持たず、文脈を離れては完結した主張・質問・指示を形成せずリンク／メディアも含まないため、範囲規則と先例（7月28日の境界項目はいずれも述定または事実の同定を含む）に従い統合側で対象外と再判定した（第3便の分類を採用。7月30日の総数は45件＋リポスト1件でどちらの分類でも一致する）。7月29日の追加14件：第3便で未解決だった14件は、書き起こし便第3弾で全件が7月29日窓にあり個別ページ検証済みとなった。同じ範囲規則で判定し、12件を台帳へ取り込み（うち実質的2件：2082369395616075927（/writing-for-agents への改名確定を認めた返信）、2082418101916741978（自分のエージェントを全面的に肯定したオリジナル））、2件を対象外とした（2082151211990487051 は「v1.2」の1語のみ、2082353677344362505 は称賛だけの断片）。未解決としては記録しない。リポスト19件は台帳対象外（1日1、3日1、4日1、5日1、8日2、9日2、10日2、12日1、13日1、14日2、18日1、24日1、30日1、31日1。このほか、7月29日窓で目撃した @johnrengwu の投稿（2082061701856575966）のリポスト1件は、実施日が画面表示からは確定できない）。編集済み投稿6件は X 画面の表示時刻で記録した（5日、9日、28日、29日、30日の2件）。表示時刻はいずれも snowflake 由来の生成時刻と分単位で一致し、編集履歴から読み取った最終更新時刻は別に記録されていないため、記録上の時刻が最終更新時刻であるかは未確認である。。7月5日の不足3件：第1便では12件とされたが、再抽出（窓の再読2回と隣接日の照合）で再確認できたのは9件のみであり、3件は回収できなかった。誤数か削除かは特定不能であり、9件で確定した。7月2日の NOT FOUND 10件群：旧要約の引き継ぎにあった10件（@TomasJansson 宛て2件、@heybenn42、@Qodesmith、@tanmaigo、@grok、@tommy5dollar、@AntoninCohen、@julienng_c、@goncabecinha）は7月2日窓と7月1日窓のいずれにも現れず、7月2日の投稿としては存在しないと判断した。7月18日の NOT FOUND 6件：7月17日窓の2回目ロードでのみ目撃された6件（@oronbz 宛て返信、@c245h845h 宛て返信、@felipefreitag2 宛て返信2件、@jamesvanderhaak 宛て返信、自分宛て返信1件）は、フレーズ検索・宛先（to:）検索・スレッド回収・隣接窓の確認を尽くしても回収できず、未解決のままである（docs/open-questions.md の oq-012。状態ファイルの棚卸しキューの対象）。7月1日窓の末尾（6月30日分）で目撃した帰属不明の返信4件（@jamonholmgren、@37FlowAI、@julienng_c 宛て2件）は日帰属を確定できず、6月分にも7月分にも含めていない（同じく oq-012 と棚卸しキューの対象）。snowflake 照合：全883件で snowflake 由来の JST 日付と証拠ファイルの日帰属を照合し、日帰属の不一致は0件だった。時刻の不一致は1件（2077278327962755147。証拠の記載は7月15日15:24だが snowflake は15:25であり、前後の投稿との ID 順序から証拠側の転記誤りと判断し、15:25 を採用して台帳へ取り込んだ）。第1便の見出し件数316件は、数え方の混在（対象内・対象外の合算の仕方が日によって異なる）によるものであり採用していない（正本は項目化プール323件） |")
cov = cov.replace(old_row, july_row, 1)
cov_path.write_text(cov, encoding="utf-8")
print("x-coverage.md 更新")

# ---------- 2. docs/open-questions.md ----------
oq_path = BASE / "docs/open-questions.md"
oq = oq_path.read_text(encoding="utf-8")
assert "oq-012" not in oq
anchor = "## 解決済み"
assert oq.count(anchor) == 1
oq012 = """### oq-012: 2026年7月分の遡行で回収できなかった目撃項目

- 問い: 次の目撃項目は実在するか。実在するなら ID と日帰属は何か。(i) 7月18日分として、7月17日窓の2回目ロードでのみ目撃された6件（@oronbz 宛て返信、@c245h845h 宛て返信、@felipefreitag2 宛て返信2件、@jamesvanderhaak 宛て返信、自分宛て返信1件）。(ii) 7月1日窓の末尾（6月30日分）で目撃した帰属不明の返信4件（@jamonholmgren、@37FlowAI、@julienng_c 宛て2件）。(iii) 7月5日分として第1便で数えられたが、再抽出で再確認できなかった3件（誤数か削除かは特定不能）。
- 手がかり: (i) はフレーズ検索・宛先（to:）検索・スレッド回収・隣接窓の確認を尽くしても回収できなかった（証拠ファイル .scratch/jul-browser-evidence-part2.md）。(ii) は7月1日窓のフッター表示のみで個別ページは未確認（同 part1.md）。(iii) は窓の再読2回と隣接日の照合でも確認できなかった（同 part1.md）。
- 関連する確定事項: 7月2日の NOT FOUND 10件群（旧要約の引き継ぎ分）は、7月2日窓と7月1日窓のいずれにも現れなかったため、7月2日の投稿としては存在しないと判断し、本問いには含めない（網羅表に記録）。7月29日の未解決14件は書き起こし便第3弾で全件回収し、範囲判定のうえ統合済みであり、本問いには含めない。
- 状態: 未解決（開始点: 7月分統合の直後に派遣する X ブラウザ棚卸し便で再試行する。状態ファイル .scratch/x-sweep-state.json の unconfirmed_sweep_queue の対象）

"""
oq = oq.replace(anchor, oq012 + anchor, 1)
oq_path.write_text(oq, encoding="utf-8")
print("open-questions.md 更新（oq-012）")

# ---------- 3. docs/project-record.md ----------
pr_path = BASE / "docs/project-record.md"
pr = pr_path.read_text(encoding="utf-8")

old_unimpl = "6 月分は統合バッチ15（2026-11-06）で完了（留保つき）とし、台帳の6月分489件（実質的274件を情報源登録）。7 月分以降は未着手。詳細は「進捗」と状態ファイル）"
assert pr.count(old_unimpl) == 1
pr = pr.replace(old_unimpl, "6 月分は統合バッチ15（2026-11-06）で完了（留保つき）とし、台帳の6月分489件（実質的274件を情報源登録）。7 月分は統合バッチ16（2026-11-07）で完了（留保つき）とし、台帳の7月分757件（実質的221件を情報源登録）。8 月分以降は未着手。詳細は「進捗」と状態ファイル）", 1)

old_next = "残作業は、7月分以降の遡行である（6月分は 2026-11-06 の統合バッチ15で完了（留保つき）とした。台帳2,306件・6月分489件（実質的274件を情報源登録）、主張監査は #150 まで。ブラウザが項目化したプール494件から統合側の範囲再判定で5件を対象外とし、対象外の短文返信は合計78件で日別件数のみ記録した。留保の詳細は進捗の統合バッチ15の項目と網羅表。5月分は統合バッチ14で完了（留保つき）とした経緯は進捗の統合バッチ14の項目に記録）。継続はメインのブラウザ継続実行で実施中。"
assert pr.count(old_next) == 1
pr = pr.replace(old_next, "残作業は、8月分以降の遡行である（7月分は 2026-11-07 の統合バッチ16で完了（留保つき）とした。台帳3,067件・7月分757件（実質的221件を情報源登録）、主張監査は #162 まで。判定対象プール883件から対象外126件（ブラウザ分離59件＋統合側の範囲再判定67件）を除き、リポスト19件は台帳対象外。留保の詳細は進捗の統合バッチ16の項目と網羅表。6月分は統合バッチ15で完了（留保つき）とした経緯は進捗の統合バッチ15の項目に記録）。継続はメインのブラウザ継続実行で実施中。", 1)

batch16_entry = "- 2026-11-07: 統合バッチ16（X 遡行 2026 年 7 月分の最終確定分）を実施し、7月分を完了（留保つき）とした。ブラウザ抽出3便と書き起こし便3弾で全31日の日窓を消化し、個別ページ検証で確定した判定対象プール883件（ブラウザが項目化した869件＝VERIFIED 809件＋対象外60件と、書き起こし便第3弾で回収した7月29日の追加14件）から、台帳へ757件を追加した（台帳は累計3,067件、情報源は累計1,895件。実質的な221件を情報源として登録した）。全883件で snowflake 由来の JST 日時と証拠記載を照合し、日帰属の不一致は0件だった（時刻の不一致1件は証拠側の転記誤りと判断し snowflake の時刻を採用した。詳細は網羅表）。docs/timeline.md へ69項目を追加し（2,839行。個別上限4,400行の範囲内）、docs/claims-audit.md へ #152〜#162 を追加して、#108、#126、#131、#134、#140、#141、#142、#143、#144、#148 へその後の発言を反映した。中心的な内容は、/wayfinder の命名（7月2日）から skills v1.1 のリリース（7月8日）、Claude Code プラグインとしての公開（7月28日）までの展開、/wizard（7月1日）、/research スキルの提案（7月2日）、/to-prd → /to-spec と /to-issues → /to-tickets への改名の実施（7月2日）、/grilling のバッチ化とラウンド形式への変更予告（v1.2。7月15〜17日）、コードを説明するドキュメントの削除（delete-the-docs）と ADR・用語集・ナビゲーションポインタの例外（7月13〜14日）、スマートゾーン約150K の再表明（7月23日）と compact はフェーズの境界でのみという運用、「コードはエージェントの環境」の定式化（7月16日）、/writing-for-agents への改名確定（7月29日）、仕様書は完了したら全部削除する（spec-driven development ではない）という主張（7月30日）、否定的な指示を肯定的な指示へ変えるコードレビューの整理（7月31日）である。範囲再判定：7月29日の追加14件は他の全項目と同じ範囲規則で判定し、12件を取り込み（実質的2件を含む）、2件（1語の返信と称賛だけの断片）を対象外とした。7月30日の分類差異1件（2082808019465707746）は、名詞句のみで述定を持たないため対象外と再判定した（第3便の分類を採用。根拠は網羅表）。統合側の再判定による対象外は合計67件であり、ブラウザ分離の59件と合わせて対象外は126件で、件数のみを網羅表に記録した。リポスト19件は台帳対象外（うち7月29日窓で目撃した @johnrengwu の投稿のリポスト1件は実施日が確定できない）。留保：7月5日分は再確認できた9件で確定し、不足3件は誤数か削除か特定不能である。7月2日の NOT FOUND 10件群は7月2日の投稿としては存在しないと判断した。7月18日の NOT FOUND 6件と、7月1日窓の末尾で目撃した帰属不明の返信4件は未解決のまま、docs/open-questions.md の oq-012 として分離した。あわせて、docs/claims-audit.md に主張 #150 の行が欠落していることを本バッチの照合で発見した（統合バッチ15の記録では #142〜#150 を追加したとされていたが、実ファイルでは #149 の次が #151 であり #150 の行が存在しなかった）。#150 の定義は統合バッチ15の生成スクリプト（.scratch/jun-integration/build_claims.py）に残っていたため、その定義どおりに復元した（/review への Fowler のコードスメル追加の主張）。次範囲は8月分であり、7月分統合の直後に X ブラウザ棚卸し便（状態ファイルの unconfirmed_sweep_queue の残り項目）を派遣する。未確認棚卸し統合コミットの Actions 最終結論は、この記録更新でリポジトリ側へ確定記録した（直後の項目）。本更新のコミットの Actions 結論はプッシュ後に確認し、状態ファイルのローカル写しと次の記録更新に同梱する（open_caveats (5)）"
discharge_entry = "- 2026-11-07: 未確認棚卸し統合コミット beb4ef98c81bdef524e012bb6bdc00b081668ed6 の checks 最終結論のリポジトリ側への確定記録（統合バッチ16の記録更新で実施し、状態ファイルの保留分を解消した）。checks の run 42218010760 は completed・cancelled である（2026-11-07 にメインが API で実測した最終結論。checks ワークフローの concurrency 設定により後続の run へ supersede されたものであり、失敗ではない。成功とは記録しない）。release の run は存在しない（.github/workflows/release.yml はコミット 42b90308 で削除済みであり、今後の発行は muse-workspace の scripts/release.py が担う）。あわせて、前方キャッチアップのコミット 086c508a8121143056ba8a713e1df1a79b78cc3f の checks run 42214195071 は、2026-11-07 の実測時点では queued のままだった。統合バッチ16のプッシュ後のドレイン後に再確認し、その状態は状態ファイルのローカル写しの保留分へ記録する。以上をもって、状態ファイルのローカル写しの last_integration_pending_bundle に保持されていた未確認棚卸し統合分の保留分の同梱は完了した"
anchor = "## 進捗\n"
assert pr.count(anchor) == 1
pr = pr.replace(anchor, anchor + batch16_entry + "\n" + discharge_entry + "\n", 1)

caveat_tail = "台帳 data/x-ledger.jsonl（2,310件）の完全な写しとなった（台帳が正本。本バッチでは6月分の489件を追記した）。"
assert pr.count(caveat_tail) == 1
caveat13 = " (13) 2026 年 7 月分の遡行は、統合バッチ16（2026-11-07）で完了（留保つき）とした（台帳の7月分757件、実質的221件を情報源登録。台帳は累計3,067件、情報源は累計1,895件。詳細は進捗の統合バッチ16の項目）。留保は次の通り: 対象外は合計126件（ブラウザ分離59件＋統合側の範囲再判定67件）で件数のみ記録した。リポスト19件は台帳対象外（うち7月29日窓で目撃した @johnrengwu の投稿のリポスト1件は実施日が確定できない）。編集済み投稿6件は X 画面の表示時刻で記録した（7月5日、9日、28日、29日、30日の2件）。表示時刻はいずれも snowflake 由来の生成時刻と分単位で一致し、編集履歴から読み取った最終更新時刻は別に記録されていないため、記録上の時刻が最終更新時刻であるかは未確認である。。7月5日分は再確認できた9件で確定し、不足3件は誤数か削除か特定不能である。7月2日の NOT FOUND 10件群は7月2日の投稿としては存在しないと判断した。7月18日の NOT FOUND 6件と、7月1日窓の末尾で目撃した帰属不明の返信4件（6月30日分か7月分かは未確定）は未解決のままであり、docs/open-questions.md の oq-012 として分離し、状態ファイルの棚卸しキューの対象とした。7月29日の追加14件は全件回収して判定済みであり、未解決としては残していない。snowflake 照合では全883件で日帰属の不一致は0件だったが、時刻の不一致が1件あった（2077278327962755147。証拠の15:24は転記誤りと判断し snowflake の15:25を採用した）。あわせて、docs/claims-audit.md の主張 #150 の行の欠落を本バッチの照合で発見し、統合バッチ15の生成スクリプトに残る定義から復元した（経緯は進捗の統合バッチ16の項目）。状態ファイルの confirmed_integrated には7月分の757件を追記し、台帳の完全な写しを維持した。"
pr = pr.replace(caveat_tail, caveat_tail + caveat13, 1)
pr_path.write_text(pr, encoding="utf-8")
print("project-record.md 更新")

# ---------- 4. .scratch/x-sweep-state.json ----------
state_path = BASE / ".scratch/x-sweep-state.json"
raw_state = state_path.read_text(encoding="utf-8")
st = json.loads(raw_state)
for ind in (1, 2, None):
    s = json.dumps(st, ensure_ascii=False, indent=ind) + "\n"
    if s == raw_state:
        print("state 直列化 indent:", ind); indent_state = ind; break
else:
    indent_state = None
    print("state 直列化は往復一致しない（キー順序保持で再構成する）")

bundle_text = st["last_integration_pending_bundle"]
assert bundle_text.startswith("統合バッチ15"), bundle_text[:50]
st["last_integration"] = ("未確認棚卸し統合（2026-11-06）のコミットは beb4ef98c81bdef524e012bb6bdc00b081668ed6（2026-11-06 に API で照合済み。親は 1deb466fb8c4f5b5751621b51cca5d7e1d823110。変更は7ファイル。全ファイルのリモート blob とローカルのバイト一致を照合済み）。checks は run 42218010760 が completed・cancelled である（2026-11-07 にメインが API で実測した最終結論。checks ワークフローの concurrency 設定により後続の run へ supersede されたものであり、失敗ではない。成功とは記録しない）。release の run は存在しない（.github/workflows/release.yml は削除済み）。内容自体の検証はローカルで実施済みである: scripts/check_x_ledger.py の通常実行（台帳2,310件）と --self-test（全16ケース）が合格し、scripts/check_line_counts.py も合格した（警告5件はいずれも既存分）。統合バッチ15と新チャンネル統合の保留分は本コミットでリポジトリ側へ同梱済みである。本統合（未確認棚卸し分）の保留分は、統合バッチ16（2026-11-07）の記録更新でリポジトリ側（docs/project-record.md）へ同梱し、discharge した")
st["last_integration_pending_bundle"] = ""
st["completed_through"] = "2026-07"
st["next_range"] = {"from": "2026-08-01", "label": "2026年8月分", "to": "2026-08-31"}
st["next_action"] = "7月分統合（統合バッチ16、2026-11-07）完了。直ちに X ブラウザ棚卸し便（unconfirmed_sweep_queue の残り14項目。7月29日分は解決済み）を同一ブラウザタスク（@muse_ksk セッション、読み取り専用）へ派遣し、その後に8月分の遡行へ進む（ブラウザ派遣は5〜6日単位に分割する。docs/x-sweep-procedure.md の手順）"
rows = json.load(open(BASE / ".scratch/jul-integration/rows.json"))
KIND_JP = {"post": "投稿", "reply": "返信", "quote": "引用"}
st["confirmed_integrated"] += [
    {"datetime": f"2026-07-{r['date'][-2:]} {r['_time']}", "kind": KIND_JP[r["kind"]], "note": r["gist"], "status_id": r["id"]}
    for r in rows
]
st["partial_progress"]["jul_final"] = {
    "browser_run": "第1〜3便＋書き起こし便3弾（2026-11-06〜07。証拠ファイルはローカル .scratch/jul-browser-evidence-part1〜3.md）。制限表示は全ラン通じて一度もなし",
    "integrated": 757,
    "verified": 883,
    "ledger_total_after": 3067,
    "substantive_registered": 221,
    "note": "判定対象プール883件（ブラウザが項目化した869件＋7月29日の追加14件）から、対象外126件（ブラウザ分離59件＋統合側の範囲再判定67件）を除き、757件を台帳へ追加した。リポスト19件は台帳対象外。全883件で snowflake 照合を行い、日帰属の不一致は0件だった。時刻の不一致1件（2077278327962755147）は証拠側の転記誤りと判断し snowflake の15:25を採用した",
}
st["updated_at"] = NOW
state_path.write_text(json.dumps(st, ensure_ascii=False, indent=indent_state if indent_state is not None else 1) + "\n", encoding="utf-8")
print("x-sweep-state.json 更新（confirmed_integrated:", len(st["confirmed_integrated"]), "）")

# ---------- 5. .scratch/survey-state.json ----------
survey_path = BASE / ".scratch/survey-state.json"
raw_survey = survey_path.read_text(encoding="utf-8")
sv = json.loads(raw_survey)
for ind in (1, 2, None):
    if json.dumps(sv, ensure_ascii=False, indent=ind) + "\n" == raw_survey:
        print("survey 直列化 indent:", ind); indent_survey = ind; break
else:
    indent_survey = 1
    print("survey 直列化は往復一致しない")
xs = sv["x_sweep"]
assert xs["current_month"] == "2026-07"
xs["current_month"] = "2026-08"
xs["july_progress"] = ("2026-11-07 の統合バッチ16で完了（留保つき）とした（判定対象プール883件から、対象外126件（ブラウザ分離59件＋統合側の範囲再判定67件）を除き、台帳へ757件を取り込み、実質的221件を情報源登録。台帳は累計3,067件、情報源は累計1,895件、主張監査は #162 まで）。対象外の短文返信は件数のみ記録した。リポスト19件は台帳対象外。7月5日分は再確認できた9件で確定し、不足3件は特定不能である。7月18日の NOT FOUND 6件と7月1日窓の末尾の帰属不明の返信4件は未解決のまま oq-012 として分離した。全883件で snowflake 照合を行い、日帰属の不一致は0件（時刻の不一致1件は snowflake の時刻を採用）")
assert "2026年1〜6月分は完了（留保つき）、7月分が次範囲" in xs["state_file"]
xs["state_file"] = xs["state_file"].replace("2026年1〜6月分は完了（留保つき）、7月分が次範囲", "2026年1〜7月分は完了（留保つき）、8月分が次範囲")
survey_path.write_text(json.dumps(sv, ensure_ascii=False, indent=indent_survey) + "\n", encoding="utf-8")
print("survey-state.json 更新")
