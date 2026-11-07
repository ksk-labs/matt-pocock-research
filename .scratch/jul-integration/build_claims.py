# -*- coding: utf-8 -*-
"""docs/claims-audit.md の更新（統合バッチ16）: 既存主張の更新と #152〜#162 の追加、冒頭の履歴文の追記。"""
import json, re
from pathlib import Path

BASE = Path.home() / "workspace/matt_pocock_research"
path = BASE / "docs/claims-audit.md"
text = path.read_text(encoding="utf-8")
lines = text.splitlines()

# 更新: 主張番号 -> (追加する情報源, 変遷への追記 or None, 備考への追記)
UPDATES = {
108: (["x-dumb-zone-experiment-90-min-debugging-2026-07-14", "x-one-million-context-gimmick-150k-2026-07-20", "x-compact-before-dumb-zone-cost-2026-07-20", "x-smart-zone-150k-compact-only-at-phase-boundaries-2026-07-23"],
      "2026-07-23: スマートゾーンは約150Kだと述べた",
      "2026年7月には境界がさらに更新された。7月14日に dumb zone へ深く入る実験のコスト（複雑なビルドの誤りを直すのに90分のデバッグを要した）を報告し、7月20日には 1M コンテキストは「素敵なギミック」に過ぎず最初の150Kトークンに留めるべきだと述べ、dumb zone で働く方が高くつくため先に compact すべきだとした。7月23日にはスマートゾーンは約150Kトークンだと明言し、compact はフェーズの境界に達したときに限るべきだとした。運用実感の境界は約100K（3〜5月）→約120K（6月29日）→約150K（7月23日）と移っている"),
126: (["x-plan-mode-rushes-to-plans-and-assets-2026-07-27", "x-showing-final-state-early-rushes-agent-plan-mode-flaw-2026-07-28", "x-plan-mode-does-not-plan-enough-grill-me-helps-2026-07-28", "x-plan-mode-drops-asset-rushing-prompt-claude-code-2026-07-29"],
      None,
      "2026年7月にも plan mode への批判が続いた。エージェントに最終状態をあまりに早く見せることは急がせることにつながり、それが plan mode の問題の主因だとし（7月28日）、plan mode は実際には十分に計画せず結論に飛びつくとも述べた（同日）。7月29日には、plan mode は資産を作るために急がせる別のプロンプトも落とすもので、それが Claude Code のやり方だという整理も示した"),
131: (["x-to-prd-to-spec-to-issues-to-tickets-rename-2026-07-02", "x-writing-great-skills-beyond-skills-2026-07-07", "x-considering-writing-great-skills-becomes-writing-for-agents-2026-07-23", "x-renamed-to-writing-for-agents-confirmed-2026-07-29"],
      "2026-07-02: /to-prd → /to-spec、/to-issues → /to-tickets の改名を告知した／2026-07-29: /writing-great-skills の /writing-for-agents への改名を確定した",
      "検討段階だった改名の一部は2026年7月に実施・確定した。7月2日に /to-prd → /to-spec と /to-issues → /to-tickets の改名が告知され（4月30日に候補として挙がっていたもの）、/writing-great-skills については、スキル作成以外（AGENTS.md、仕様とチケット、AFK プロンプト）にも使っているという一般化（7月7日）を経て、7月23日に /writing-for-agents への改名を検討し、7月29日にそのユースケースのために改名を認めると確定した。一方、/grill-me の /discuss への改名は、実施の報は材料内に無い"),
134: (["x-agent-harness-environment-definition-2026-07-09"],
      "2026-07-09: 4用語を同心円図つきで再説明した",
      "2026年7月9日には4用語を同心円図（Model／Harness／Agent／Environment）つきで再説明し、「エージェントとは、環境の中でハーネスされたモデルに過ぎない」と再表明した。定義の内容に5月2日から変更は無い"),
140: (["x-test-seams-agreed-in-to-spec-checked-in-review-2026-07-29"],
      None,
      "2026年7月29日には、テストシームの合意が計画のパイプライン全体へ組み込まれた形が示された。合意は /to-spec の一部であり、/tdd はあらかじめ合意したシームでのみ働き、/code-review は合意済みシームだけが使われたかを検査し、/improve-codebase-architecture がシームを改善するという"),
141: (["x-cognitive-load-vs-context-load-2026-07-09", "x-model-invoked-context-load-vs-user-invoked-cognitive-load-2026-07-11", "x-skills-mostly-disable-model-invocation-600-token-load-2026-07-29"],
      None,
      "2026年7月には、この2分法が負荷の種類と結びつけて捉え直された。認知負荷は上達で軽くなるがコンテキスト負荷は永遠にトークンを食うという対比（7月9日）を経て、モデル起動スキルはコンテキスト負荷、ユーザー起動スキルは認知負荷に対応するという整理が示された（7月11日）。7月29日には、ライブラリ全体のコンテキスト負荷は約600トークンで、ほとんどのスキルは disable-model-invocation としてマークされているとされた"),
142: (["x-skills-v11-preview-2026-07-07", "x-mattpocock-skills-v11-release-2026-07-08", "x-to-issues-expand-migrate-contract-2026-07-08", "x-skills-tutorial-video-full-flow-2026-07-09"],
      "2026-07-08: mattpocock/skills v1.1 を公開した",
      "2026年7月7日に v1.1 を予告し、7月8日に公開した。/wayfinder の追加（#152）、/to-prd → /to-spec と /to-issues → /to-tickets の改名の反映（#131）、/to-issues への expand-migrate-contract の追加が含まれる。7月9日には、スキルリポジトリが160Kスター・750万ダウンロードに達したと述べた（スター数の推移は #132・#139 と同じ扱い）"),
143: (["x-decision-mapping-skill-proposal-2026-07-02", "x-wayfinder-name-decided-orchestrator-2026-07-02", "x-wayfinder-skill-course-planning-2026-07-03"],
      "2026-07-02: 計画スキルを /wayfinder と命名した",
      "この計画スキルは2026年7月2日に /wayfinder と命名され、/grill-with-docs の上に立つオーケストレーターとして位置づけられた（当初の呼称 /decision-mapping は候補の一つだった）。7月8日の v1.1 で公開され、独立の主張として #152 に切り出した"),
144: (["x-daily-wiki-podcast-plan-2026-07-01", "x-agent-managed-wiki-best-decision-2026-07-01", "x-personal-wiki-podcast-cli-update-2026-07-10", "x-inputs-synced-to-private-wiki-agent-to-manage-calendar-2026-07-30"],
      "2026-07-30: 入力チャンネル全てが wiki へ同期されるようになった",
      "2026年7月には wiki の運用が大きく進展した。7月1日に、wiki は「自分の事業にとって久しぶりの最良の決断だ」と評価し、過去24時間の取り込み分をまとめる毎日ポッドキャストを次の計画とした。7月10日には、平日毎日15分のポッドキャスト（X、Discord、Slack、Gmail、GitHub Issue 等の新規分）が独自の CLI を含む仕組みで稼働していると報告した。7月30日には、自分の「入力」仕事チャンネルがすべてプライベート wiki に同期されるようになったと述べ、次のステップはエージェントにカレンダーを管理させ毎朝のスタンドアップで週全体を見渡すことだとした。wiki 全体をコンテキストウィンドウへ入れるわけではないという線引き（7月1日）も添えられた"),
148: (["x-teach-morning-tea-metaphors-2026-07-09", "x-teach-works-in-claude-cowork-2026-07-09", "x-grill-unknown-handoff-teach-workflow-2026-07-13", "x-teach-also-tests-retrieval-2026-07-13"],
      None,
      "2026年7月には運用の具体像が増えた。毎朝、紅茶とともに /teach のレッスンを受ける習慣（7月9日）、/teach が Claude Cowork でも無修正で動いたこと（同日）、grilling 中に分からないことがあれば /handoff でティーチングエージェントへ渡し /teach で学ぶという学習ループ（7月13日）、/teach は教えるだけでなく知識の検索もテストすること（同日）が示された"),
}

def find_row(n):
    for i, l in enumerate(lines):
        if l.startswith(f"| {n} | "):
            return i
    raise AssertionError(f"主張 {n} の行が見つからない")

for n, (srcs, hist_add, note_add) in UPDATES.items():
    i = find_row(n)
    parts = lines[i].split("|")
    assert len(parts) == 9, (n, len(parts))
    # parts: ['', ' 108 ', claim, history, sources, class, note, next, '']
    src_cell = parts[4].strip()
    existing = [s.strip() for s in src_cell.split("、") if s.strip()]
    for s in srcs:
        assert s not in existing, f"#{n} に既存: {s}"
        existing.append(s)
    parts[4] = " " + "、".join(existing) + " "
    if hist_add:
        h = parts[3].strip()
        parts[3] = " " + (h + "／" + hist_add if h else hist_add) + " "
    note = parts[6].strip()
    parts[6] = " " + (note + note_add if note.endswith("。") or not note else note + "。" + note_add) + " "
    lines[i] = "|".join(parts)
    print(f"#{n} 更新（情報源 +{len(srcs)}）")

NEW = [
(152, "/wayfinder は、大きな仕事を計画するためのスキルであり、Issue トラッカーの中に「決定チケット」のマップを作り、決定のフロンティアを進めながら、すべて決まった時点でマップを仕様化する。仕様前に呼ぶ唯一のスキルであり、/grill-with-docs（シングルセッション用）の上に立つマルチセッション用のオーケストレーターである",
 "2026-07-02: 計画スキルを /wayfinder と命名した／2026-07-08: skills v1.1 で /wayfinder を公開した／2026-07-30: /wayfinder を告知した",
 ["x-wayfinder-name-decided-orchestrator-2026-07-02", "x-wayfinder-skill-course-planning-2026-07-03", "x-mattpocock-skills-v11-release-2026-07-08", "x-wayfinder-only-pre-spec-skill-spawn-coming-2026-07-11", "x-wayfinder-flow-to-spec-tickets-implement-2026-07-11", "x-wayfinder-map-decision-tickets-become-spec-2026-07-11", "x-decision-tickets-not-implementation-tickets-2026-07-14", "x-wayfinder-most-ambitious-projects-frontier-planning-2026-07-30", "x-grill-with-docs-single-session-wayfinder-multi-session-2026-07-30"],
 "本人の発表と返信のみが根拠。スキルの実物（SKILL.md）との照合は未実施。前身は /decision-mapping の構想（#143）であり、6月時点の7フェーズ論（#147）との体系上の関係は本人の明示が材料内に無い。7月11日には frontier の各チケットへエージェントを同時に出す /spawn スキルが「調理中」とされ、7月12日には wayfinder の CLI 構想も示された。7月14日には、マップ作成前に明示的な /domain-modeling の段階を置く変更を検討中だとした",
 "mattpocock/skills の wayfinder スキルの SKILL.md を取得し、マップと決定チケットの運用が発表内容と一致するか照合する"),
(153, "自分のスキルは Claude Code のプラグインとして配布されるようになった（`claude plugins install mattpocock-skills`）。手動での更新同期は不要になり、別名で名前の衝突を避けられる",
 "2026-07-14: Claude プラグインを提出した／2026-07-21: プラグインが承認された／2026-07-28: プラグインを公開した",
 ["x-submitted-claude-plugin-for-skills-2026-07-14", "x-claude-code-plugin-approved-managed-skill-install-2026-07-21", "x-skills-now-claude-code-plugin-no-manual-sync-2026-07-28", "x-initially-opposed-managed-install-gave-in-to-demand-2026-07-28"],
 "本人の投稿のみが根拠。プラグインの実物（マーケットプレイス上の配布物）の確認は材料内に無い。当初は、人がいじれない管理されたインストールを持つという考えが嫌いで反対だったが、世間の要望に屈し、スキルを変更せずに設定する方法も見つけたという経緯が添えられている。7月22日には Codex プラグインの提出も進めていると述べた（台帳の x-submitting-codex-plugin-for-skills-2026-07-22）",
 "Claude Code のプラグインマーケットプレイスで mattpocock-skills の配布物を確認し、収録スキルと版を照合する"),
(154, "コードを説明するために作ったドキュメントは削除し、更新に使うトークンを節約してコードを自己説明的にすることに使うべきである。例外は、コード自体が説明できないもの（ADR と用語集）と、ナビゲーションポインタ（AI がコードベースを移動するためのリンクの細い鎖）のみである",
 "2026-07-13: ドキュメント削除の3段階論と例外を述べた／2026-07-14: 二次資料の家内工業を批判した",
 ["x-delete-explanatory-docs-self-documenting-code-2026-07-13", "x-docs-exception-adr-glossary-2026-07-13", "x-navigation-pointers-as-roads-exception-2026-07-13", "x-rely-on-codebase-thin-docs-layer-2026-07-13", "x-progressive-disclosure-navigation-docs-2026-07-13", "x-secondary-docs-cottage-industry-critique-2026-07-14", "x-code-always-primary-invest-navigability-2026-07-14"],
 "本人の方法論の表明であり、効果の実測は材料内に無い。「情報は文書ではなくコードに置くべきだ」という従来の立場（#51）の実行形であり、例外（ADR・用語集・ナビゲーションポインタ）が初めて明示された点が新しい。最高の記憶システムはコードベースだという言い方（7月13日）も同じ方向である",
 "本人の公開リポジトリで、説明用ドキュメントの削除と例外の運用が実際にどうなっているか照合する"),
(155, "仕様書は、コードに表現されたらすぐに削除し、完了したら全部削除する。これは spec-driven development（SDD）ではない",
 "2026-07-12: 仕様はコードに表現されたら削除せよと述べた／2026-07-30: 仕様書は完了したら全部削除すると述べた",
 ["x-delete-spec-once-in-code-2026-07-12", "x-delete-spec-when-done-that-is-not-sdd-2026-07-30"],
 "本人の表明のみが根拠。PRD をスプリント後に殺すという従来のライフサイクル（#43）の延長にあり、「SDD ではない」という線引きは、自分の進め方を spec-driven development と呼ぶ解釈への明示的な否定である",
 "後の記事・スキルで、仕様書の削除の運用（削除の時点と対象）がどう形式化されるか確認する"),
(156, "コードはエージェントが動作する環境である。生産コストが下がったからといって「コードは安い」（使い捨てで価値が低い）ということにはならず、コードを無視すれば世界は崩れる",
 "2026-07-09: 「コードは安い」という言い回しへの嫌悪を述べた（編集済み）／2026-07-16: コードはエージェントの環境だと述べた",
 ["x-code-is-cheap-phrase-critique-2026-07-09", "x-code-is-agent-environment-2026-07-16", "x-code-is-agent-environment-garbage-in-garbage-out-2026-07-27"],
 "本人の立場の表明のみが根拠。4用語の定義（#134）で Environment は「エージェントが作用する世界」とされ、コードベースがその中心だという具体化である。7月31日の React Advanced 講演の裏付け（#151 の系列）とも方向が一致する",
 "記事・講演で「コードは環境」の定式化がどう使われるか確認する"),
(157, "grilling の質問はバッチ化・ラウンド化される。/batch-grill-me は frontier の質問のみを13問・3ラウンドで聞き（従来は13問・13ラウンド）、調査はバックグラウンドエージェントに回して grilling を止めない。/grill-me と /grill-with-docs はラウンド形式へ変更され、v1.2 で出荷される",
 "2026-07-15: /grill-me の全質問一括の改造について述べた／2026-07-16: /batch-grill-me の改善を報告した／2026-07-17: ラウンド形式への変更を告知した",
 ["x-grill-me-batch-all-questions-at-once-2026-07-15", "x-batch-grill-me-frontier-13-to-3-rounds-2026-07-16", "x-grill-round-format-v12-announcement-2026-07-17", "x-considering-emoji-in-grilling-for-batch-questions-2026-07-29"],
 "本人の表明のみが根拠。v1.2 の出荷自体は2026年7月末時点では未確認（告知は「v1.2 で出荷」）。7月29日には、質問のバッチを読みやすくするために /grilling へ絵文字を追加することも検討中だとした",
 "skills v1.2 の変更履歴と SKILL.md で、ラウンド形式の実施を確認する"),
(158, "LLM は否定的な指示に従うのが下手であり、コードレビューが機能するのは、否定的な指示をすべて肯定的な指示へ変えるからである。レビューの指示は「するな」ではなく「見つけて除去せよ」の形にする",
 "2026-07-31: 否定的指示を肯定的指示へ変えるコードレビューの整理を述べた",
 ["x-review-with-positive-instructions-not-negative-2026-07-31", "x-llms-bad-at-negative-instructions-code-review-works-2026-07-31"],
 "本人の整理の表明のみが根拠。同日の返信では /implement が /code-review を呼び出すという運用上の接続も示された。プロンプトで望ましくない振る舞いを抑える従来の論点（#46）とは別の、レビュー側での変換という形である",
 "/code-review の SKILL.md 実物にこの変換がどう符号化されているか照合する"),
(159, "eval の困難さには階梯がある。分類器に対する eval は簡単だが、コーディングエージェントに対する eval は非常に難しく、ハーネスに依存しないスキルに対する eval は信じられないほど難しい。eval は努力の単体テストではない",
 "2026-07-04: スキルの eval の困難さを述べた",
 ["x-skill-evals-hard-understatement-2026-07-04", "x-eval-difficulty-classifier-agent-skill-2026-07-04", "x-eval-not-unit-test-of-effort-2026-07-04", "x-user-invoked-skills-effect-review-2026-07-04"],
 "本人の表明のみが根拠。困難さの度合いを測った実測は材料内に無い。同日の返信では、ユーザー呼び出しスキルだけを使うことで困難を完全に回避できる場合もあるという実務上の帰結も示された",
 "本人が eval の実施例（スキル向けの eval ハーネス等）を公開したら、その設計と照合する"),
(160, "/goal に望む形は、たくさんのタスクを渡せて、タスク間でエージェントに /compact させ、各タスクが完了するまで進ませることである。タスク途中の compact は残酷だ",
 "2026-07-25: /goal の希望する改良版を述べた",
 ["x-goal-wishlist-many-tasks-compact-between-completion-2026-07-25", "x-mid-task-compact-is-brutal-tried-it-2026-07-25"],
 "本人の要望の表明のみが根拠。6月の /goal 実験（#108 の系列）で autoCompactWindow を使った運用の先にある要望であり、ハーネス側の対応状況は材料内に無い",
 "Claude Code の /goal の仕様変更や本人の続報を確認する"),
(161, "仕事の一区切りでは、決定木で次を判断する（続行、/clear、/handoff、サブエージェント、区切りでの /compact）。計画は spec（目的地）と tickets（旅）に分け、目的地が変われば未完了のチケットは削除して方向転換する。自然な区切りで止まることがフェーズの境界である",
 "2026-07-22: 仕事の一区切りの決定木を投稿した／2026-07-23: スマートゾーンと compact の境界を述べた",
 ["x-decision-tree-when-stuck-at-end-of-work-chunk-2026-07-22", "x-split-plan-into-spec-and-tickets-2026-07-22", "x-multi-phase-plan-spec-destination-tickets-journey-2026-07-22", "x-pausing-at-natural-break-is-the-phase-boundary-2026-07-22", "x-drawing-decision-tree-led-to-more-manual-compacting-2026-07-23", "x-smart-zone-150k-compact-only-at-phase-boundaries-2026-07-23"],
 "本人の表明のみが根拠。spec／tickets の区別は2月の SPEC.md／PLAN.md 論（目的地／旅）の言い換えであり、7月に /to-spec と /to-tickets のスキル名と一致する形に定式化された。/handoff の用途は、新しいハーネスやディレクトリへの切替かフェーズの途中に限るという限定も同日のものである",
 "決定木の図の内容（画像）と各スキルの SKILL.md を照合する"),
(162, "AGENTS.md は、重要なファイルへのポインタの索引として使い、無意味なもの（no-op）は積極的に刈り込む。90%の人は AGENTS.md を削除すれば出力が改善する。失敗の「傷跡」を溜める運用は沈殿を生む",
 "2026-07-01: AGENTS.md のポインタ運用を述べた／2026-07-05: 削除と刈り込みを述べた（引用付き）",
 ["x-dont-overload-agents-md-context-pointer-2026-07-01", "x-context-vocab-pointer-rule-2026-07-01", "x-agents-md-scars-too-broad-pointers-2026-07-02", "x-agents-md-essential-primitive-misused-2026-07-05", "x-delete-agents-md-pointer-index-prune-2026-07-05", "x-agents-md-pruning-section-longest-deepest-course-video-2026-07-28"],
 "本人の表明のみが根拠。「悪い AGENTS.md はエージェントを悪化させる」という従来の主張（#23）の具体化であり、ポインタの索引という形と刈り込みの運用が7月に明示された。7月28日には、コースに「AGENTS.md ファイルを剪定する」セクションを追加し、コース全体で最も長く最も深い動画になったと述べた",
 "本人の公開リポジトリの AGENTS.md の実物と、コースの剪定セクションの内容を照合する"),
]

i151 = find_row(151)
new_lines = []
for n, claim, hist, srcs, note, nxt in NEW:
    new_lines.append(f"| {n} | {claim} | {hist} | {'、'.join(srcs)} | 本人申告のみ | {note} | {nxt} |")
lines[i151+1:i151+1] = new_lines
print(f"新規主張 {len(new_lines)} 件を #151 の直後へ追加")

text = "\n".join(lines) + "\n"
old_tail = "同日の前方キャッチアップで #151 を追加した）"
assert text.count(old_tail) == 1
text = text.replace(old_tail,
  "同日の前方キャッチアップで #151 を追加し、同日の統合バッチ16（X 遡行 2026 年 7 月分の最終確定分）で #152〜#162 を追加し、#108、#126、#131、#134、#140、#141、#142、#143、#144、#148 にその後の発言を反映した）")
path.write_text(text, encoding="utf-8")
print("claims-audit.md 更新（行数:", text.count(chr(10)), "）")
