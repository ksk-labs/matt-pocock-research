# -*- coding: utf-8 -*-
"""統合バッチ15: docs/claims-audit.md の更新（既存主張の更新と #142〜#150 の追加、冒頭履歴の追記）。"""
import json
from pathlib import Path

BASE = Path.home() / "workspace/matt_pocock_research"
src_ids = {s["id"] for s in json.loads((BASE / "data/sources.json").read_text(encoding="utf-8"))["sources"]}

UPDATES = {
10: (["x-grilling-core-grill-me-wrapper-grill-with-docs-composition-2026-06-20", "x-two-grill-skills-depend-on-grilling-2026-06-30"],
 "2026年6月には構成が明確化された。6月20日に「/grilling がそのスキルの核だよ。/grill-me は基本的に、人々になじみがあるからそこにあるだけで、/grilling を薄くラップしたものだよ。/grill-with-docs は /grilling ＋ /domain-modeling だよ」と述べ（x-grilling-core-grill-me-wrapper-grill-with-docs-composition-2026-06-20）、6月30日にも、グリル系スキルは2つあり（/grill-with-docs と /grill-me）どちらも /grilling に依存すると再確認した（x-two-grill-skills-depend-on-grilling-2026-06-30）。中核が grilling であるという本行の要約は、この構成説明と一致する"),
27: (["x-subagents-are-good-now-2026-06-12", "x-subagents-no-longer-nerfed-2026-06-12", "x-can-use-subagents-now-2026-06-22", "x-research-to-markdown-background-subagents-2026-06-23"],
 "2026年6月には立場が転換した。6月12日に「サブエージェントは今や優秀だ（Subagents are good now）」と投稿し、サブエージェントが自分自身のサブエージェントを生み出すのを見る満足感を述べ、以前は弱体化されていたが今は通常のエージェントのように扱えるとした（x-subagents-are-good-now-2026-06-12、x-subagents-no-longer-nerfed-2026-06-12）。6月22日には、Anthropic の規約がとても不明確だった頃の話とは違い「今はサブエージェントを使える」と述べ（x-can-use-subagents-now-2026-06-22）、6月23日には grilling 中のリサーチ→Markdown 化はバックグラウンドのサブエージェントにぴったりの仕事だとした（x-research-to-markdown-background-subagents-2026-06-23）。5月までの不使用の立場は撤回されたものと読める。本行の要約は5月までの立場の記録であり、現在の立場はこの転換を含めて読む必要がある"),
51: (["x-primary-secondary-sources-context-engineering-2026-06-05", "x-delete-secondary-sources-churning-primary-2026-06-05", "x-ai-coding-assets-not-to-check-into-git-2026-06-24", "x-github-issues-for-prds-and-plans-2026-06-24", "x-code-is-source-of-truth-glossary-adr-exceptions-2026-06-29"],
 "2026年6月には、この立場が一次／二次情報源のメタファーとして形式化された。6月5日に、一次情報源＝真実の源（生データ、トランスクリプト、コード）、二次情報源＝一段階離れたもの（要約、圧縮、ドキュメント）という区別を提示し、あらゆるコンテキストエンジニアリングは両者のトレードオフの管理だとした（x-primary-secondary-sources-context-engineering-2026-06-05）。基になる一次情報源が頻繁に変わる二次情報源は削除することを推奨した（x-delete-secondary-sources-churning-primary-2026-06-05）。6月24日には、PRD、リサーチファイル、意思決定マップ、実装計画は git にチェックインすべきでない部類だとし、PRD と実装計画には GitHub イシューを使っていると述べた（x-ai-coding-assets-not-to-check-into-git-2026-06-24、x-github-issues-for-prds-and-plans-2026-06-24）。6月29日には、wiki を真実の源にはせず、ほとんどのことについてコードが真実の源であるべきで、例外は用語集と ADR だと述べた（x-code-is-source-of-truth-glossary-adr-exceptions-2026-06-29）"),
89: (["x-removed-refactoring-step-from-tdd-skill-2026-06-30", "x-refactor-and-review-are-the-same-opinion-2026-06-30"],
 "2026年6月30日には、TDD スキルからリファクタリングのステップを外すことにしたと発表した。使ってみた経験では、それは決して、決して、決して実行されなかったためである（x-removed-refactoring-step-from-tdd-skill-2026-06-30）。同日、Red→green→refactor と Red→green→review は同じだという立場も示した（x-refactor-and-review-are-the-same-opinion-2026-06-30）。本行が強調として記録した RGR の第3段階（refactor）は、その後スキルからは外された。同じ投稿では、レビューと実装は別セッションに分けた方が良いと気づき始めているとも述べた"),
104: (["x-anthropic-postpones-afk-credit-cut-2026-06-16"],
 "2026年6月16日には、Anthropic が AFK／サードパーティ利用の削減（5月14日に通知された専用月額クレジットへの移行）を少なくとも当面見送ったことを受け、「Codex よ、もう一度眠りにつきたまえ、まだ君は必要ない」と述べた（x-anthropic-postpones-afk-credit-cut-2026-06-16）。これにより5月14日のクレジット騒動自体は決着した。ただし見送りは「少なくとも当面」であり、OAuth／Agent SDK の利用可否そのものへの公式声明があったという続報は材料内に無いため、本行の問いの核心への到達とは扱わない"),
105: (["x-best-launch-ever-just-finished-2026-06-04"],
 "2026年6月4日には、ローンチ後の孤独と疲れを語る投稿への返信で「自分もちょうど最高のローンチを終えたところで孤独でとても疲れている」と述べており（x-best-launch-ever-just-finished-2026-06-04）、最も成功したローンチという自己評価が6月時点でも維持されている（どのローンチを指すかは返信の文脈からは特定できない）"),
108: (["x-goal-experiment-compaction-working-2026-06-09", "x-anxious-at-120k-context-2026-06-09", "x-feel-the-dumb-zone-rewind-and-compact-2026-06-29", "x-forty-percent-of-200k-window-is-80k-varies-2026-06-29"],
 "2026年6月には数値の置き方が更新された。6月9日の /goal 実験では autoCompactWindow を 180000 に設定し、ほとんどの時間 80–120K トークンで動作したが、120K あたりで不安になり始めるとした（x-goal-experiment-compaction-working-2026-06-09、x-anxious-at-120k-context-2026-06-09）。6月29日には、dumb zone は SOTA モデルでは約120K トークンから始まると明言し（x-feel-the-dumb-zone-rewind-and-compact-2026-06-29）、コンテキストウィンドウの「40%」という数字は 200K ウィンドウの場合で約80K に相当し、境界はモデルや状況で変わると補足した（x-forty-percent-of-200k-window-is-80k-varies-2026-06-29）。従来の「約100K」という境界は、本人の運用実感としては約120K へ移っている"),
112: (["x-think-queues-not-loops-2026-06-09", "x-issue-tracker-as-queue-2026-06-09", "x-user-manages-queue-2026-06-09", "x-queue-more-central-metaphor-than-loop-2026-06-11"],
 "2026年6月9日には、キューが明示的なメタファーとして提示された。「皆がループについて騒いでいるが、考えるべきはキューだ」と述べ（x-think-queues-not-loops-2026-06-09）、イシュートラッカーはタスクのキューであり、エージェントはキューからタスクを取り完了させ、ユーザーがキューを管理するとした（x-issue-tracker-as-queue-2026-06-09、x-user-manages-queue-2026-06-09）。6月11日には、実装ごとに変わらないのはキューの方であり、キューの方がループより中心的なメタファーだと敷衍した（x-queue-more-central-metaphor-than-loop-2026-06-11）。本行の「バックログは AFK エージェントが読み取り還元していくキューである」という位置づけは、この明示化と一貫する"),
125: (["x-ai-coding-dictionary-preview-2026-06-04", "x-ai-label-definition-dictionary-2026-06-05"],
 "2026年6月4日には、今月後半に出荷予定の AI Coding Dictionary のプレビューを告知し（x-ai-coding-dictionary-preview-2026-06-04）、6月5日には辞書における「AI」の定義を紹介した（動くラベルであり技術ではない。編集済み投稿のため X 画面の表示時刻で記録。x-ai-label-definition-dictionary-2026-06-05）。6月10日には aicodingdictionary.com へのリンクを添えた返信（台帳 ID 2064418096975081740、非実質行）があり、6月29日にも辞典の対話型3D知識グラフ版へのカードを添えた返信（台帳 ID 2071573743718019543、非実質行）がある"),
141: (["x-skills-procedures-vs-abilities-2026-06-13", "x-skill-spec-invocable-three-tiers-gap-2026-06-17", "x-six-invocability-states-needed-2026-06-17", "x-user-vs-model-invocation-replaces-abilities-vs-procedures-2026-06-17", "x-skills-v1-announcement-2026-06-17", "x-poll-both-skills-disable-model-invocation-2026-06-29"],
 "2026年6月には、この構想は2段階で具体化され、置き換えられた。まず6月13日に、スキルには「手順（procedures）」と「能力（abilities）」の2つの下位タイプがあるという分類が提示された（x-skills-procedures-vs-abilities-2026-06-13）。次に6月17日、スキル仕様の「invocable」にはユーザー／スキル／モデルの3階層が要るというギャップの指摘（x-skill-spec-invocable-three-tiers-gap-2026-06-17）と、6つの状態が必要だという意見への同意（x-six-invocability-states-needed-2026-06-17）を経て、本人の言葉遣いでは「能力 対 手順」から「ユーザー呼び出し 対 モデル呼び出し」へ置き換えられた。すべてのスキルは「steps（手順）」や「reference（能力）」を含むことができるという形である（x-user-vs-model-invocation-replaces-abilities-vs-procedures-2026-06-17）。同日に発表された skills v1 では、モデル呼び出し可能とユーザー呼び出し可能への分割が出荷された（x-skills-v1-announcement-2026-06-17）。6月29日には、/skill-1 と /skill-2 の両方に disable-model-invocation: true を設定した場合にどちらが呼び出されるかを問う投票（3,458票）が行われた（x-poll-both-skills-disable-model-invocation-2026-06-29）。本行の当初の2分法（モデルが起動するスキル 対 ユーザーが起動する commands）は、この「ユーザー起動／モデル起動」の形に置換されたものとして読む"),
}

NEW_ROWS = [
"| 142 | mattpocock/skills v1 が 2026-06-17 に発表され（リリース mattpocock-skills@1.0.0）、6月19日に出荷が再告知された。新規スキル /codebase-design、/domain-modeling、/grilling とルーター /ask-matt が追加され、/diagnose は /diagnosing-bugs へ更新され、/writing-great-skills は全面書き直しされた。スキル説明文のトークンコストは63%削減された | 2026-06-17: mattpocock/skills v1 を発表した／2026-06-19: v1 を出荷し、お気に入りスタックを明かした | x-skills-v1-announcement-2026-06-17、x-skills-v1-release-video-recap-2026-06-19 | 本人申告のみ | 本人の発表投稿のみが根拠。リポジトリの実物（リリース 1.0.0 と各 SKILL.md）での照合は材料内に無い（github-* 情報源は v1 以前の精読時点のもの）。63%という数値は本人の申告であり、実測は材料内に無い | mattpocock/skills のリリース 1.0.0 と各スキルの SKILL.md を取得し、追加・改名・説明文の変化を照合する |",
"| 143 | /decision-mapping スキルと decision maps は、計画を複数のセッションに分割する進め方であり、短い grilling で意思決定のフロンティアを把握し、複数のセッションを進めるにつれて fog of war を明らかにしていく。/decision-mapping は「状態を持つ /grill-me」である | 2026-06-15: AI 開発の7フェーズと /decision-mapping 開発中／2026-06-18: decision maps の試行（フロンティアと戦争の霧）／2026-06-20: /decision-mapping から巨大な PRD、/grilling が核／2026-06-29: Karpathy 風パーソナル wiki の実験を開始した | x-decision-mapping-skill-announcement-2026-06-15、x-decision-maps-frontier-fog-of-war-2026-06-18、x-decision-mapping-huge-prd-course-video-manager-2026-06-20、x-decision-mapping-skill-stateful-grill-me-2026-06-29 | 本人申告のみ | 開発中・試行段階の表明であり、スキルの実物（SKILL.md）は材料内に無い。6月20日に /decision-mapping から作り上げた巨大な PRD の自己報告はあるが、成果物の実物は未確認 | skills リポジトリで /decision-mapping の SKILL.md が公開されたら実物を照合する |",
"| 144 | Karpathy 風パーソナル wiki は、X・Discord・Gmail を数時間ごとに取り込み（取り込みは Sonnet が担当）、完全にエージェントが管理するナレッジベースである。2026-06-30 には Claude Code を実行する唯一の場所（全リポジトリのマスターコントローラー）となり、タスク管理は Todoist である。QMD は使わずエージェント検索のみで、Obsidian 互換の形式である | 2026-06-29: Karpathy 風パーソナル wiki の実験を開始した／2026-06-30: wiki が Claude Code を実行する唯一の場所になった | x-karpathy-style-wiki-experiment-2026-06-29、x-sonnet-does-the-wiki-ingestion-2026-06-29、x-wiki-setup-agent-search-no-qmd-obsidian-compatible-2026-06-29、x-wiki-only-place-to-run-claude-code-2026-06-30 | 本人申告のみ | 実験の自己報告のみが根拠。wiki の実体（リポジトリやファイル構成）は材料内に無く、Andrej Karpathy 本人の方式との同一性も未検証である（「Karpathy 風」は本人の表現） | 後日の記事・動画でセットアップが公開されたら照合する |",
"| 145 | スキルの no-op 行の教義：エージェントが元々行うことを命じる行はエージェントの行動を何も変えず、スキルを評価しにくく、保守しにくくし、トークンを無駄に燃やす。no-op かどうかは各スキルの文脈で決まり、正規のリストは無く、判定は削除テスト（削除してみてスキルの振る舞いや実装の読みやすさが変わるか）で行う | 2026-06-24: スキルの no-op 行の教義／2026-06-25: no-op は文脈依存であり、正規のリストは無い | x-no-op-lines-in-skills-2026-06-24、x-no-op-deletion-test-context-matters-2026-06-25、x-no-op-is-contextual-to-each-skill-2026-06-25 | 本人申告のみ | 方法論の表明であり、効果（トークン消費や評価しやすさ）の実測は材料内に無い。/writing-great-skills の実物にこの教義がどう符号化されたかは未照合 | /writing-great-skills の SKILL.md 実物（v1 以降）を取得して照合する |",
"| 146 | Leitwörter（導く言葉）：自分が書いた優れたスキルはすべて Leitwörter を多用しており、エージェントはスキルを呼び出すたびにその語句をほぼ毎回使う。フロンティア（Frontier）と戦争の霧（Fog of War）は計画作業のための新しい導く言葉である | 2026-06-17: Leitwörter（導く言葉）の破壊的なまでの有効性／2026-06-18: decision maps の試行（フロンティアと戦争の霧） | x-leitworter-guiding-words-power-2026-06-17、x-frontier-fog-of-war-leitworter-for-planning-2026-06-19 | 本人申告のみ | 本人の観察の表明であり、語句の使用頻度の実測は材料内に無い | エージェントの実行記録で語句の出現頻度を測ることは現行の材料では困難。当面は本人の続報とスキルの実物で追う |",
"| 147 | AI を活用した開発の7つのフェーズは Grill、Research、Prototype、PRD、Issues、Implement、Review であり、PRD 前のフェーズにはもっと構造が必要である | 2026-06-15: AI 開発の7フェーズと /decision-mapping 開発中 | x-seven-phases-ai-development-grill-needs-structure-2026-06-15 | 本人申告のみ | 図を提示した投稿の表明のみが根拠。6月28日の3つの準備活動（Discuss／Research／Prototype）との体系上の関係は、本人の明示が材料内に無い | 後の記事・スキルでフェーズ体系がどう形式化されるか確認する |",
"| 148 | /teach は 2026-06-08 に公開されたスキルであり、特定のミッションを尋ねてすべてをそのミッションを中心に構成し、任意の数の会話にまたがる状態保持と質の高いリソースの利用を特徴とし、2026-06-10 時点ではすべてのレッスンで一次情報源の読書を推奨するようになった | 2026-06-08: /teach を公開した／2026-06-09: /teach のチュートリアルと「教育者はキュレーター」／2026-06-10: シニアプログラマーになるための手順 | x-teach-launch-2026-06-08、x-teach-features-state-rich-html-2026-06-08、x-teach-primary-source-reading-2026-06-10 | 本人申告のみ | 公開の事実と特徴は本人の発表投稿による。スキルの実物（SKILL.md）の精読は材料内に無い | mattpocock/skills の teach スキルの SKILL.md を取得し、特徴の記述と照合する |",
"| 149 | 新しいモデル／ハーネスの評価法は、1つの実装エージェントを AFK で走らせる代わりに2つ走らせ、エージェントに最良の出力を選ばせるか人間のレビューで選び、週末に結果を集計するというものである | 2026-06-21: GLM-5.2 は怪物級の思考者（3ターンの自己訂正つき） | x-simple-method-evaluate-new-model-or-harness-2026-06-21、x-replicating-own-work-enough-signal-for-evaluation-2026-06-22 | 本人申告のみ | 方法の表明のみが根拠。この方法で実施した評価の結果の公表は材料内に無い | 評価結果が記事・投稿で公表されたら、その条件と結果を照合する |",
"| 150 | /review スキルへ Martin Fowler の『Refactoring』に挙げられたコードの匂いの一式（Mysterious Name、Duplicated Code、Feature Envy、Data Clumps、Primitive Obsession、Repeated Switches、Shotgun Surgery、Divergent Change など）が追加された（mattpocock/skills の PR #394） | 2026-06-30: /review へ Fowler のコードスメルを追加し、TDD からリファクタ段階を外した | x-review-fowler-code-smells-2026-06-30 | 本人申告のみ | 本人の投稿と PR へのカードが根拠であり、PR #394 の実物（差分とマージ状態）の確認は材料内に無い | GitHub で mattpocock/skills の PR #394 とマージ後の /review の SKILL.md を照合する |",
]

for ids, _ in UPDATES.values():
    for sid in ids:
        assert sid in src_ids, f"情報源が存在しない: {sid}"
for rowtext in NEW_ROWS:
    for token in rowtext.split(" | ")[3].split("、"):
        assert token.strip() in src_ids, f"新規行の情報源が存在しない: {token}"

text = (BASE / "docs/claims-audit.md").read_text(encoding="utf-8")
lines = text.splitlines()
for n, (ids, append_reason) in UPDATES.items():
    idx = next(i for i, l in enumerate(lines) if l.startswith(f"| {n} |"))
    line = lines[idx]
    for marker in (" | 本人申告のみ | ", " | 独立裏付けあり | "):
        if marker in line:
            line = line.replace(marker, "、" + "、".join(ids) + marker, 1)
            break
    else:
        raise AssertionError(f"#{n}: 状態マーカーが見つからない")
    head, sep, last = line.rpartition(" | ")
    assert sep and last.endswith("|")
    line = head + append_reason + " | " + last
    lines[idx] = line
# 新規行を表の末尾へ追加
last_row_idx = max(i for i, l in enumerate(lines) if l.startswith("| 141 |"))
lines[last_row_idx + 1:last_row_idx + 1] = NEW_ROWS
text = "\n".join(lines) + "\n"
old_tail = "、同日の統合バッチ13（動画・音声確認の全件完了分の情報源統合）で #5 を更新した）"
assert text.count(old_tail) == 1
text = text.replace(old_tail, old_tail[:-1] + "、同日の統合バッチ15（X 遡行 2026 年 6 月分の最終確定分）で #142〜#150 を追加し、既存の主張 #10、#27、#51、#89、#104、#105、#108、#112、#125、#141 を更新した）", 1)
(BASE / "docs/claims-audit.md").write_text(text, encoding="utf-8")
print("claims-audit 更新完了。新規行 #142〜#150、更新10件")
