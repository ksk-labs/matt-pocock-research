# 統合バッチ20: 主張監査の更新（既存6件の更新＋新規 #195〜#203）
PATH = 'docs/claims-audit.md'
text = open(PATH).read()
lines = text.splitlines()

def find_row(n):
    for i, l in enumerate(lines):
        if l.startswith(f'| {n} |'):
            return i
    raise KeyError(n)

def sub_in_row(n, old, new):
    i = find_row(n)
    assert old in lines[i], (n, old[:60])
    lines[i] = lines[i].replace(old, new, 1)

# #170 コーディング規約
sub_in_row(170, '2026-08-14: カスタマイズ教義を投稿',
  '2026-05-21: 実装時に規約を見せず、レビューエージェントを立てて課させる方が命中率が高いと述べた／2026-08-14: カスタマイズ教義を投稿')
sub_in_row(170, 'x-code-review-customisation-coding-standards-doctrine-2026-08-14',
  'x-coding-standards-hide-from-implementer-review-agent-2026-05-21、x-code-review-customisation-coding-standards-doctrine-2026-08-14')
sub_in_row(170, '本人の教義の表明のみ。効果（レビューパスの方が守られる等）は本人の経験則の申告である。',
  '本人の教義の表明のみ。効果（レビューパスの方が守られる等）は本人の経験則の申告である。2026年5月21日の返信にも、実装時に見せると instruction budget を圧迫するという同じ教義の早期の形がある（2026-11-08 の回収で確定）。')
# #173 /retro
sub_in_row(173, '2026-10-10: /retro の推薦はカスタムツールを優先する',
  '2026-10-10: /retro の推薦はカスタムツールを優先する／2026-11-03: ハーネスの自己進化には /retro の変更自体の /retro が必要だと、第三者論文を引用して述べた')
sub_in_row(173, 'x-retro-recommendation-custom-tools-2026-10-10',
  'x-retro-recommendation-custom-tools-2026-10-10、x-retro-the-retro-changes-2026-11-03')
sub_in_row(173, '本人の告知と説明のみが根拠。スキルの実物の確認は未実施。',
  '本人の告知と説明のみが根拠。スキルの実物の確認は未実施。2026年11月には /retro の効果を評価した第三者論文も現れた（主張 #198）。')
# #175 LLM wiki
sub_in_row(175, '2026-10-19: 個人的 LLM wiki は事業インフラ',
  '2026-10-19: 個人的 LLM wiki は事業インフラ／2026-11-03: 各エージェントが時間をかけて wiki を構築し、会話履歴を捨ててハーネスを切り替えられる')
sub_in_row(175, 'x-personal-wiki-business-infrastructure-2026-10-19',
  'x-personal-wiki-business-infrastructure-2026-10-19、x-agents-build-wiki-drop-history-switch-harnesses-2026-11-03')
sub_in_row(175, '顧客の声やコース改善のアイデアに育てていると述べた。',
  '顧客の声やコース改善のアイデアに育てていると述べた。2026年11月3日には、エージェントごとに wiki を構築させる運用が、長命オーケストレータスレッドの試行（主張 #197）と結び付けて述べられた。')
# #177 モデル観
sub_in_row(177, '2026-10-02: 環境とアクセスの差がモデルの差を上回る',
  '2026-10-02: 環境とアクセスの差がモデルの差を上回る／2026-11-03: モデルは SOTA なら気にせず自分の仕事は環境の改善だとし、モデルリリースのノイズを無視すると述べた')
sub_in_row(177, 'x-environment-access-beats-model-differences-2026-10-02',
  'x-environment-access-beats-model-differences-2026-10-02、x-model-sota-enough-job-is-environment-2026-11-03、x-opus-4-7-to-5-sota-enough-2026-11-03、x-switch-models-clear-winner-x-is-bubble-2026-11-03、x-ignore-model-release-noise-durable-things-2026-11-03')
sub_in_row(177, '2026年10月2日には、開発サーバー等へのアクセスと環境の差がモデルの差を上回ると具体例で再述した。',
  '2026年10月2日には、開発サーバー等へのアクセスと環境の差がモデルの差を上回ると具体例で再述した。2026年11月3日にも同じモデル観が再述された（勝敗が明らかになれば乗り換える、X はバブルという留保つき）。')
# #185 evals
sub_in_row(185, '2026-10-18: evals と observability の定義',
  '2026-05-24: Evals は単体テストではなく、システムに大量のデータを流す仕組みだと述べた／2026-10-18: evals と observability の定義')
sub_in_row(185, 'x-evals-vs-observability-definition-2026-10-18',
  'x-evals-not-unit-tests-data-through-system-2026-05-24、x-evals-vs-observability-definition-2026-10-18')
sub_in_row(185, '本人の定義の表明のみが根拠',
  '本人の定義の表明のみが根拠。2026年5月24日の返信にも、Evals は単体テストではないという早期の表明がある（2026-11-08 の回収で確定）')
# #187 one-way door
sub_in_row(187, '2026-10-30: 双方向ドアはすべて自動マージ、一方通行ドアはすべて人間が確認',
  '2026-10-30: 双方向ドアはすべて自動マージ、一方通行ドアはすべて人間が確認／2026-11-04: one-way door の PR は全件人間がレビューすべきだと再述')
sub_in_row(187, 'x-two-way-automerge-one-way-human-2026-10-30',
  'x-two-way-automerge-one-way-human-2026-10-30、x-one-way-door-prs-human-review-every-one-2026-11-04')
sub_in_row(187, '本人の教義の表明のみが根拠。運用実績の数字は材料内に無い',
  '本人の教義の表明のみが根拠。運用実績の数字は材料内に無い。2026年11月4日にも同じ原則が返信で再述された')

NEW = [
 '| 195 | Sandcastle v1 は、ソフトウェアファクトリー構築のための基盤として提示された。6種の組み込みハーネスか自前ハーネス、主要サンドボックス事業者との統合、Inngest/Trigger.dev 向けテンプレート、HITL と AFK 実行に対応し、mattpocock/skills の全スキルが Agent() 関数として呼び出せる | 2026-11-01: Sandcastle v1 のピッチを投稿 | x-sandcastle-v1-pitch-skills-as-agent-functions-2026-11-01 | 本人申告のみ | ピッチの表明のみ。v1 の出荷と、スキルが Agent() として呼び出せる仕様の実物確認は未実施 | Sandcastle の v1 リリースと仕様の実物を照合する |',
 '| 196 | Claude Code の Auto Mode は、権限処理だけでなくシステムプロンプトへ指示を注入して動作を AFK 寄りにし、本人のスキルを乱す（本人の主張） | 2026-04-26: Auto Mode の指示注入に気づき批判した／2026-04-26: 設計判断としては両面あり得ると補足／2026-05-24: スキルの HITL チェックポイントがすべて壊れてほぼ使い物にならなくなると述べた | x-claude-code-auto-mode-injects-instructions-2026-04-26、x-auto-mode-design-tradeoff-2026-04-26、x-auto-mode-breaks-hitl-checkpoints-2026-05-24 | 本人申告のみ | Auto Mode の内部動作についての本人の主張と体験のみ。製品側の公式情報での照合は未実施 | Anthropic の公式ドキュメント・変更履歴で、Auto Mode のシステムプロンプトへの指示注入の有無を照合する |',
 '| 197 | 単一ドメインを扱う長命のオーケストレータスレッド（おそらく /chief-of-staff スキル付き）と、サンドボックス実行役を持つソフトウェアファクトリーを接続する組み合わせを試行している。各エージェントは時間をかけて wiki を構築するので、会話履歴を捨ててハーネスを切り替えることができる | 2026-11-03: 組み合わせの試行を投稿し、長命スレッドの運用と、エージェントが wiki を構築する仕組みを自己返信で述べた（自己引用による再提示を含む） | x-long-running-orchestrator-thread-software-factory-combo-2026-11-03、x-long-running-threads-single-domain-2026-11-03、x-agents-build-wiki-drop-history-switch-harnesses-2026-11-03、x-quote-agents-build-wiki-2026-11-03 | 本人申告のみ | 試行の表明のみ。運用の成果や問題点の実測は材料内に無い | 試行の継続と、/chief-of-staff スキル・software-factory スキルの実物との照合 |',
 '| 198 | /retro スキルの効果を評価した第三者の実証研究（Treude・Baltes、arXiv:2610.34938、2026-10-26）が存在し、SWE-bench Verified 30件で /retro の提案125件を分類し、24件を実装、12件のハーネス変更を評価した。本人はこれを「史上最高の issue レポート」と評し、/retro の変更自体を /retro する必要があると述べた | 2026-11-03: 本人が論文へのリンク付きで投稿し、自己返信で論文の結論部を引用した | x-retro-skill-paper-arxiv-2026-11-03、arxiv-retro-harness-self-evolve-2610-34938、x-retro-the-retro-changes-2026-11-03 | 独立裏付けあり | 論文の実在と概要は arXiv の原典で確認した。評価結果（12件の変更の効果）の再現検証は未実施 | 論文の評価結果の内訳を精読し、主張 #173（/retro の定義）の照合に使う |',
 '| 199 | コード可読性は「人間が必要時に飛び込んで理解できること」と「人間のドメイン言語と一致すること」に帰着し、それ自体は nicety で necessity ではない。エージェントにとっての「読みやすさ」は検証可能性（verifiability）であり、モジュールは検証しやすさで判断すべきで、循環的複雑度と関数の大きさはエージェントには関係ない | 2026-11-04: 可読性の前提を再考する長文を投稿し、steering files＝context injectors、ドメイン言語の一致を返信で補足／2026-11-05: CRAP は検証可能性の部分だけが有用だと述べた | x-readability-reconsidered-verifiability-2026-11-04、x-steering-files-context-injectors-2026-11-04、x-agents-read-code-faster-domain-language-2026-11-04、x-quote-fundamentals-shoulders-of-giants-2026-11-04、x-crap-verifiability-only-useful-2026-11-05 | 本人申告のみ | 立場の表明のみ。効果の実測は材料内に無い | 本人の記事・辞典（AI Coding Dictionary）で、可読性と検証可能性の定義がどう具体化されるか確認する |',
 '| 200 | 自分のスキルを、ソフトウェアファクトリーで使えるよう npm などのレジストリへ出す版を作っている。エージェントごとに動的にし、版を固定（pin）できる形にする | 2026-11-04: レジストリ配信の構想を画像付きで投稿／2026-11-04: ファクトリー側が現状のまま npx skills add で取り込むのは構わないと補足 | x-skills-to-npm-registries-plan-2026-11-04、x-factories-npx-skills-add-fine-2026-11-04 | 本人申告のみ | 構想の表明のみ。レジストリでの実際の公開は未確認 | npm 等のレジストリで @ai-hero/skills 相当のパッケージが公開されたか確認する |',
 '| 201 | AI ツールへの支出は CC Ultra の月額 £180 のみだと述べた | 2026-11-03: 「CC Ultra 月額 £180、それだけだ」と表明／2026-11-06: 「£180/month on CC Ultra」と返信で再述（台帳行 2118455347342123095） | x-cc-ultra-180-pounds-only-2026-11-03 | 本人申告のみ | 本人の表明のみ。支払いの実物の確認は対象外 | 本人のその後の費用の表明で金額の推移を確認する |',
 '| 202 | 状態を1箇所だけに置くことはエージェントに有益（決定空間を制限する）が、状態は実際には URL やサーバなど複数箇所に住むため、その現実に対応する Effect system が必要であり、状態が複雑になるほど「1箇所」方式は効かなくなる | 2026-11-02: Redux 的枠組みの復権と「状態は1箇所」の投稿／2026-11-02: 状態は複数箇所に住むため Effect system が要るという自己返信／2026-11-02: 複雑な状態では効かないという返信 | x-redux-comeback-state-in-one-place-2026-11-02、x-state-lives-multiple-places-effect-system-2026-11-02、x-complex-state-redux-approach-breaks-down-2026-11-02 | 本人申告のみ | 立場の表明のみ。Foldkit 等の具体的な枠組みの実物評価は材料内に無い（同日に Foldkit への問いが複数ある） | Foldkit や Effect 系についての言及の継続と、スキル・コースへの具体化を確認する |',
 '| 203 | 第二子が生まれる時に、このプラットフォーム（X）を丸1か月休む計画だと述べた。2018年以来、このプラットフォームを毎日チェックしてきた | 2026-11-02: 休止計画を自己返信で投稿 | x-month-off-platform-second-child-2026-11-02 | 本人申告のみ | 計画の表明のみ。実施時期は不明 | 休止が実施されたか、前方キャッチアップと月次確認で追う |',
]
# fix: remove accidental newline inside #197 row
NEW[2] = NEW[2].replace(' |\n', ' |')
lines.extend(NEW)
open(PATH, 'w').write('\n'.join(lines) + '\n')
print('claims rows now:', sum(1 for l in lines if l.startswith('| ') and l.split('|')[1].strip().isdigit()))
