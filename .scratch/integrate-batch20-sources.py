# 統合バッチ20: 情報源の追加46件＋arXiv論文1件、スキル12件の初出日確定、「Matt Pocock AI」対応関係の再確認追記
import json, re

PATH = 'data/sources.json'
doc = json.load(open(PATH))
src = doc['sources']
by = {s['id']: s for s in src}

def add(sid, title, typ, url, note, grade=1, verified_on='2026-11-08'):
    assert sid not in by, sid
    s = {'grade': grade, 'id': sid, 'note': note, 'title': title, 'type': typ, 'url': url, 'verified_on': verified_on}
    src.append(s); by[sid] = s

X = 'https://x.com/mattpocockuk/status/'
TAIL = '個別ページで ID・時刻・全文を確認（2026-11-08、X 遡行 2026 年 11 月分）。リンクなし'
TAIL_R = '個別ページで ID・時刻・全文を確認（2026-11-08、X 遡行の回収便で要旨未記録分を確定）。リンクなし'

# ---- 11月1日〜4日の実質38件 ----
add('x-sandcastle-v1-pitch-skills-as-agent-functions-2026-11-01','X 投稿：Sandcastle v1 のピッチ（スキルが Agent() 関数になる）','本人のX（投稿）',X+'2116805878187794740',
 '2026-11-01 17:13 の投稿。Sandcastle v1 のピッチ: ソフトウェアファクトリー構築を助ける。6種の組み込みハーネス（Claude Code、Codex 等）か自前ハーネスを使え、主要サンドボックス事業者（Daytona、Vercel、E2B 等）と統合し、Inngest/Trigger.dev 向けの durable なファクトリー用テンプレートを同梱する。HITL（Slack・Discord）と AFK 実行の両方に対応する。そして repo の全スキルが Agent()、すなわちそのワークフローを呼び出す関数になり、CodeReview()、ImplementSpec()、Retro()、ImproveCodebaseArchitecture() が使える。自分のスキルを、自分が用意したインフラと既に使うサービスへ差し込む形。'+TAIL)
add('x-ai-replies-bad-profile-pictures-notifications-2026-11-02','X 投稿：AI 返信の質の低さと通知の見方の変化','本人のX（投稿）',X+'2116925366669312413',
 '2026-11-02 01:08 の投稿。このプラットフォームの AI 返信は質がひどく、通知を確認する代わりに、知っている人のプロフィール画像を探して投稿をたどるようになったと述べた。'+TAIL)
add('x-month-off-platform-second-child-2026-11-02','X 返信：第二子誕生時にプラットフォームを1か月休む計画','本人のX（返信）',X+'2116925681649193036',
 '2026-11-02 01:09 の自分宛て返信。第二子が生まれる時にこのプラットフォームを丸1か月休む計画だと述べ、2018年以来このプラットフォームを毎日チェックしてきたと付け加えた。'+TAIL)
add('x-allowlist-easier-than-denylist-2026-11-02','X 返信：allowlist の方が簡単かもしれない','本人のX（返信）',X+'2116933675862372410',
 '2026-11-02 01:41 の返信（@Nateemerson 宛て）。denylist より allowlist の方が簡単かもしれないと述べた。'+TAIL)
add('x-redux-comeback-state-in-one-place-2026-11-02','X 投稿：Redux 的枠組みの復権と「状態は1箇所」','本人のX（投稿）',X+'2116988157933560144',
 '2026-11-02 05:18 の投稿。Redux や Redux 的な枠組みの復権が必要かもしれないと述べ、状態を1箇所だけに置くことはエージェントにとって有益で、エージェントの決定空間を制限するとした。'+TAIL)
add('x-state-lives-multiple-places-effect-system-2026-11-02','X 返信：状態は複数箇所に住むため Effect system が要る','本人のX（返信）',X+'2116989261551436046',
 '2026-11-02 05:22 の自分宛て返信。状態は実際には URL やサーバなど複数箇所に常に住んでいるため、その現実に対応して働く Effect system が必要だと述べた。'+TAIL)
add('x-complex-state-redux-approach-breaks-down-2026-11-02','X 返信：状態が複雑なほど「1箇所」方式は効かない','本人のX（返信）',X+'2117156247493280024',
 '2026-11-02 16:25 の返信（@jamonholmgren 宛て）。状態が複雑になればなるほど、状態を1箇所に置く方式はうまく機能しなくなると述べた。'+TAIL)
add('x-foldkit-aha-moment-ask-2026-11-02','X 投稿：Foldkit の「aha」体験を募集','本人のX（投稿）',X+'2117157362700058671',
 '2026-11-02 16:30 の投稿。Foldkit について「aha（腑に落ちた）」と感じた瞬間が何だったかを尋ねた。'+TAIL)
add('x-state-transitions-visibility-question-2026-11-02','X 返信：状態遷移の可視性への問い','本人のX（返信）',X+'2117173172038438938',
 '2026-11-02 17:33 の返信（@elianiva_ 宛て）。状態遷移は reducer の形より可視的に見えるようになるのかと問うた（Foldkit の議論）。'+TAIL)
add('x-edits-cheap-bad-code-expensive-2026-11-02','X 返信：編集は安く悪いコードは高い','本人のX（返信）',X+'2117175291659583775',
 '2026-11-02 17:41 の返信（@austeane・@RimasXYZ 宛て）。編集は安いが悪いコードは高い、という方向性に同意した。'+TAIL)
add('x-foldkit-html-update-efficiency-question-2026-11-02','X 返信：HTML 更新の効率と selectors への問い','本人のX（返信）',X+'2117177234263777372',
 '2026-11-02 17:49 の返信（@elianiva_ 宛て）。HTML の更新は効率的に保てるのか、selectors はどう扱われるのかと問うた（Foldkit の議論）。'+TAIL)
add('x-foldkit-dev-tools-agent-access-question-2026-11-02','X 返信：Foldkit の dev tools へのエージェントのアクセス','本人のX（返信）',X+'2117245007447142710',
 '2026-11-02 22:18 の返信（@elianiva_ 宛て）。エージェントは Foldkit の dev tools にどうアクセスするのか、Solid の dev tools のようなものかと問うた。'+TAIL)
add('x-building-streaming-platform-free-time-2026-11-03','X 投稿：空き時間にストリーミング・プラットフォームを自作','本人のX（投稿）',X+'2117359735007748127',
 '2026-11-03 05:54 の投稿。少し空き時間ができたのでストリーミング・プラットフォームを自作していると述べた。'+TAIL)
add('x-understanding-language-of-feature-2026-11-03','X 返信：機能の言語を理解すると機能を理解できる','本人のX（返信）',X+'2117368426813329777',
 '2026-11-03 06:29 の自分宛て返信。機能の「言語」を理解すると、その機能自体を理解できるようになると述べた。'+TAIL)
add('x-cc-ultra-180-pounds-only-2026-11-03','X 返信：CC Ultra 月額 £180 が支出のすべて','本人のX（返信）',X+'2117503565887574143',
 '2026-11-03 15:26 の返信（@itsindishere 宛て）。事実の表明として、自分は CC Ultra に月額 £180 を払っているだけで、それがすべてだと述べた。2026-11-06 の返信（2118455347342123095）でも同額を再述している。'+TAIL)
add('x-model-sota-enough-job-is-environment-2026-11-03','X 返信：モデルは SOTA なら気にしない、自分の仕事は環境の改善','本人のX（返信）',X+'2117566834639855962',
 '2026-11-03 19:37 の返信（@MNeverOff・@itsindishere 宛て）。どのモデルかは、それが SOTA である限りあまり気にしない。自分の仕事は、モデルが動作する環境をより良くすることだと述べた。'+TAIL)
add('x-long-running-orchestrator-thread-software-factory-combo-2026-11-03','X 投稿：長命オーケストレータスレッドとソフトウェアファクトリーの組み合わせを試行','本人のX（投稿）',X+'2117570433134313951',
 '2026-11-03 19:51 の投稿。2方式の組み合わせを試行していると述べた: (1) 単一ドメインを扱うローカルで長命なオーケストレータスレッド（おそらく /chief-of-staff スキルを付ける）、(2) それをソフトウェアファクトリーに接続し、ファクトリー側で実装役をサンドボックス内で動かす。人間は平易な言葉でオーケストレータとだけ話す。'+TAIL)
add('x-switch-models-clear-winner-x-is-bubble-2026-11-03','X 返信：勝敗が明らかになれば乗り換える、X はバブル','本人のX（返信）',X+'2117570656329924863',
 '2026-11-03 19:52 の返信（@MNeverOff・@itsindishere 宛て）。勝者と敗者が本当に明らかになれば乗り換えるが、その明らかさは Opus 時代でも無かった。X はバブルだと述べた。'+TAIL)
add('x-long-running-threads-single-domain-2026-11-03','X 返信：単一ドメインの長命スレッド運用が気に入っている','本人のX（返信）',X+'2117570847548268820',
 '2026-11-03 19:53 の自分宛て返信。単一ドメインをカバーする長命のスレッドを回す形がとても気に入っている（「私の Cohort 005 エージェントに話しかける」感覚）と述べた。'+TAIL)
add('x-agents-build-wiki-drop-history-switch-harnesses-2026-11-03','X 返信：各エージェントが wiki を構築し、履歴を捨ててハーネスを切り替えられる','本人のX（返信）',X+'2117571010660581804',
 '2026-11-03 19:54 の自分宛て返信。各エージェントは時間をかけて wiki を構築するので、会話履歴全体を捨ててハーネスを切り替えることができる。各エージェントは自分の skill pack を知っており、/implement-spec や /retro を実行できると述べた。'+TAIL)
add('x-opus-4-7-to-5-sota-enough-2026-11-03','X 返信：Opus 4.7〜5 は「SOTA enough」だった','本人のX（返信）',X+'2117575163952963658',
 '2026-11-03 20:10 の返信。Opus 4.7 から 5 は悪くなく、その間ずっと「SOTA enough（十分に最先端）」だと考えていたと述べた。'+TAIL)
add('x-ignore-model-release-noise-durable-things-2026-11-03','X 返信：モデルリリースのノイズを無視し durable なものへ','本人のX（返信）',X+'2117575353115803658',
 '2026-11-03 20:11 の返信。モデルリリースのノイズを無視することには利点があり、durable（長く残る）なものに関心を向けられると述べた。'+TAIL)
add('x-retro-skill-paper-arxiv-2026-11-03','X 投稿：/retro スキルの効果を評価した論文（arXiv）','本人のX（投稿）',X+'2117588845864575397',
 '2026-11-03 21:04 の投稿。「史上最高の issue レポートだと思う」と述べ、自分の /retro スキルの効果を評価した論文へのリンクを付けた。リンク先: https://arxiv.org/pdf/2610.34938（展開済み。Treude・Baltes「How Do Coding-Agent Harnesses Self-Evolve?」、arXiv:2610.34938v1、2026-10-26）。個別ページで ID・時刻・全文を確認（2026-11-08、X 遡行 2026 年 11 月分）。')
add('arxiv-retro-harness-self-evolve-2610-34938','論文：How Do Coding-Agent Harnesses Self-Evolve?（arXiv:2610.34938）','第三者（学術論文）','https://arxiv.org/pdf/2610.34938',
 'Treude・Baltes の実証研究（arXiv:2610.34938v1、2026-10-26）。SWE-bench Verified 30件で Pocock の /retro スキルが生成した提案125件を分類し、24件を実装、12件のハーネス変更を評価した。Pocock 本人が 2026-11-03 の投稿で「自分の /retro スキルの効果を評価した論文」としてリンクした。リンク先は 2026-11-08 の遡行で開いてタイトル・著者・版を確認した。')
add('x-retro-the-retro-changes-2026-11-03','X 返信：/retro の変更自体を /retro する必要がある','本人のX（返信）',X+'2117589185825829324',
 '2026-11-03 21:06 の自分宛て返信。arXiv:2610.34938 を引用し、ハーネスの自己進化には、加えた変更が後のタスクに実際に役立つかを確立する仕組みと、役立たなかった変更を見直し除去する仕組みが必要で、「我々は /retro の変更が実際に差を生んだかを /retro する必要がある」と述べた。'+TAIL)
add('x-running-system-observability-over-time-2026-11-03','X 返信：稼働系では時間を通じた observability','本人のX（返信）',X+'2117590024971542700',
 '2026-11-03 21:09 の返信（@oviava 宛て）。稼働中のシステムについては、時間を通じた observability であり、予防できたバグを数えて追跡していると述べた。'+TAIL)
add('x-quote-agents-build-wiki-2026-11-03','X 引用：エージェントが wiki を構築する件を自己引用','本人のX（引用）',X+'2117595712682594388',
 '2026-11-03 21:32 の引用投稿（@BenjieMalinao 宛ての返信として）。外側の本文は引用リンクのみで、自分の投稿 2117571010660581804（各エージェントが wiki を構築する件）を引用した。リンク先: https://x.com/mattpocockuk/status/2117571010660581804（展開済み）。個別ページで ID・時刻・全文を確認（2026-11-08、X 遡行 2026 年 11 月分）。')
add('x-zach-lloyd-must-follow-factory-talk-2026-11-04','X 投稿：Zach Lloyd を must follow に追加','本人のX（投稿）',X+'2117930875287679098',
 '2026-11-04 19:44 の投稿。@zachlloydtweets を must follow リストに加えたと述べ、ソフトウェアファクトリーについての彼の講演は素晴らしく、自分の考えるベストプラクティスの多くと一致していたとした。'+TAIL)
add('x-zach-lloyd-factory-talk-link-2026-11-04','X 返信：Zach Lloyd の講演動画へのリンク','本人のX（返信）',X+'2117931117701455996',
 '2026-11-04 19:45 の自分宛て返信。「The talk:」とだけ書いて YouTube カードを付けた。リンク先: https://www.youtube.com/watch?v=tUPPVhBBcoM（展開済み。Zach Lloyd（Warp）「Software Engineering Is Becoming Factory Engineering」、AI Engineer World\'s Fair、20分36秒。2026-11-08 の遡行でリンク先を開いて確認）。個別ページで ID・時刻・全文を確認（2026-11-08、X 遡行 2026 年 11 月分）。')
add('x-skills-repo-15-stars-from-most-starred-2026-11-04','X 投稿：skills リポジトリが世界最多スターまであと15','本人のX（投稿）',X+'2117947025354539286',
 '2026-11-04 20:48 の投稿。mattpocock/skills がスキル系リポジトリで世界最多スターまであと15スター、すべてのリポジトリの中では歴代13位にあと少しだと述べ、リポジトリへのリンクを付けた。リンク先: https://github.com/mattpocock/skills（展開済み。カード表示 311k スター。2026-11-08 の遡行でリンク先を開いて確認）。個別ページで ID・時刻・全文を確認（2026-11-08、X 遡行 2026 年 11 月分）。')
add('x-skills-to-npm-registries-plan-2026-11-04','X 投稿：スキルを npm 等のレジストリへ出す構想','本人のX（投稿）',X+'2117948553381515721',
 '2026-11-04 20:54 の投稿、画像付き。ソフトウェアファクトリーで使えるよう、自分のスキルを npm などのレジストリへ出す版を作っていると述べた。エージェントごとに動的にし、版を固定（pin）できる形にする。添付画像は `import { codeReview } from "@ai-hero/skills"` のようにスキルを関数として import するコード例。リンク先: https://x.com/mattpocockuk/status/2117948553381515721/photo/1（添付画像自体）。個別ページで ID・時刻・全文と画像内容を確認（2026-11-08、X 遡行 2026 年 11 月分）。')
add('x-readability-reconsidered-verifiability-2026-11-04','X 投稿：コード可読性の前提の再考（検証可能性）','本人のX（投稿）',X+'2117953152376799498',
 '2026-11-04 21:12 の投稿（長文）。コード可読性についての自分の前提を長年再考してきたとし、可読性は (1) 人間が必要な時に飛び込んで理解できること、(2) コードが人間のドメイン言語を使うこと、に帰着すると述べた。可読性は nicety で necessity ではなく、エージェントにとっての「読みやすさ」は verifiability（検証可能性）である。モジュールは読みやすさでなく検証しやすさで判断し、独立にテスト・検証できるよう設計すべきで、性能のために可読性を少し犠牲にしてよい。循環的複雑度と関数の大きさはエージェントには関係ない。'+TAIL)
add('x-steering-files-context-injectors-2026-11-04','X 返信：steering files は context injectors','本人のX（返信）',X+'2117954669112918283',
 '2026-11-04 21:18 の返信（@KarifYuval 宛て）。AGENTS.md などは context injectors として考えるべきで、それらが操るコードの隣に住む steering files だと述べた。'+TAIL)
add('x-agents-read-code-faster-domain-language-2026-11-04','X 返信：エージェントの「読みやすさ」は違う、ドメイン言語は揃える','本人のX（返信）',X+'2117955132537327896',
 '2026-11-04 21:20 の返信（@codinsonn 宛て）。エージェントは人間よりはるかに速くコードを処理するので「読みやすい」の意味が違い、ただし変数名・関数名に使うドメイン言語は人間と揃える必要があると述べた。'+TAIL)
add('x-subeditor-rebuttal-2026-11-04','X 返信：subeditor ではないという完結した反論','本人のX（返信）',X+'2117955294752043234',
 '2026-11-04 21:21 の返信（@giacomomasseron 宛て）。可読性の議論に対する完結した反論（相手は自分の subeditor ではないという趣旨）。'+TAIL)
add('x-larkinn-extraordinary-observe-this-2026-11-04','X 返信：TheLarkInn への称賛と「観察すべき」','本人のX（返信）',X+'2117972392651706780',
 '2026-11-04 22:29 の返信（@TheLarkInn 宛て）。尋常でない称賛を述べ、これは観察すべきことだと述べた。'+TAIL)
add('x-factories-npx-skills-add-fine-2026-11-04','X 返信：ファクトリーが npx skills add するのは構わない','本人のX（返信）',X+'2117973548199285010',
 '2026-11-04 22:33 の返信（@AlemTuzlak 宛て）。ファクトリー側が自分のスキルを今のまま npx skills add で取り込むのは構わないと述べた（レジストリ配信構想への補足）。'+TAIL)
add('x-quote-fundamentals-shoulders-of-giants-2026-11-04','X 引用：基礎は依然重要（巨人の肩）','本人のX（引用）',X+'2117974152095183275',
 '2026-11-04 22:36 の引用投稿。自分の可読性についての投稿 2117953152376799498 を引用し、ソフトウェアの基礎理解は依然として重要で、我々は巨人の肩の上に立っているが、世界は変わったと述べた。リンク先: https://x.com/mattpocockuk/status/2117953152376799498（展開済み）。個別ページで ID・時刻・全文を確認（2026-11-08、X 遡行 2026 年 11 月分）。')
add('x-one-way-door-prs-human-review-every-one-2026-11-04','X 返信：one-way door の PR は全件人間がレビューすべき','本人のX（返信）',X+'2117980688058343700',
 '2026-11-04 23:02 の返信（@PyrosAI 宛て）。人間は one-way door（一度通ると戻れない）の PR をすべてレビューすべきであり、産業によって一方通行ドアの多さは違う。ユーザーがいることも助けになると述べた。'+TAIL)

# ---- Apr/May 格上げ8件の情報源 ----
add('x-afk-agents-qa-planning-parallel-2026-04-26','X 返信：AFK エージェント Q&A への回答（並行化と計画）','本人のX（返信）',X+'2048284586241646938',
 '2026-04-26 15:14 の返信（@hunvreus 宛て、AFK エージェントについての Q&A スレッド）。(1) 先の計画はあまり立てられず、タスクあたりのトークンを増やせば（レビュー段階の追加等で）長くなるだろうが、AFK でもレイテンシは懸念。(2) 計画/QA と実装の並行化は自分にとって非常に大きかった。(3) nightshift のコードを丸ごと捨てることは非常に稀で、計画に力を入れるため大抵は揃っており、本当に悪い計画の時だけ捨てる。'+TAIL_R)
add('x-prototypes-as-assets-grill-shared-understanding-2026-04-26','X 返信：プロトタイプを AFK エージェントの資産にし、grill で共有理解へ','本人のX（返信）',X+'2048287245501681708',
 '2026-04-26 15:25 の返信（@hunvreus 宛て）。計画から抜け出してプロトタイプを作り、repo にコミットして AFK エージェントの資産として使うこと、共有理解が得られるまで grill すること、未知の未知を洗い出すため早くコードに行きたいことを述べた。'+TAIL_R)
add('x-claude-code-auto-mode-injects-instructions-2026-04-26','X 引用：Claude Code の Auto Mode はシステムプロンプトへ指示を注入する','本人のX（引用）',X+'2048387101981323409',
 '2026-04-26 22:01 の投稿（自分の 4月24日の投稿「/grill-me を使っても Opus 4.7 がすぐ実装に飛ぶ」を引用）。何が起きているか分かったとし、Auto Mode は権限を処理するだけでなく、システムプロンプトへ指示を注入してより AFK 寄りにする。それは馬鹿げており、すべきではなく、自分のスキルをすべて乱している。フロー全体を所有していないことの代償だと述べた。'+TAIL_R)
add('x-auto-mode-design-tradeoff-2026-04-26','X 返信：Auto Mode の設計判断は両面あり得る','本人のX（返信）',X+'2048388134811889818',
 '2026-04-26 22:06 の自分宛て返信（2048387101981323409 への続き）。もちろんこれは両面から議論できる設計判断であり、AFK 化を試みなければ「auto mode」らしく感じられなくなる（利用者が確認し続けなければならないため）という面もある。自分はたまたま、テーブルに面した側のコインを好むのだと述べた。'+TAIL_R)
add('x-coding-standards-hide-from-implementer-review-agent-2026-05-21','X 返信：コーディング規約は実装時に見せず、レビューエージェントに課させる','本人のX（返信）',X+'2057394144633352511',
 '2026-05-21 18:32 の返信（@dannybster 宛て）。コツは、実装時にコーディング規約を見せないこと（混乱させ、instruction budget を圧迫する）。代わりにレビューエージェントを立てて規約を課す責任を持たせると、ずっと命中率が高いと述べた。'+TAIL_R)
add('x-grill-me-to-prd-combined-rushed-2026-05-24','X 返信：エージェントに行き先を見せるな（/grill-me と /to-prd の結合の自戒）','本人のX（返信）',X+'2058460552272269797',
 '2026-05-24 17:10 の返信（@petermekh 宛て）。助言は「するな」。エージェントが行き先を見れば見るほど、そのセッションの現在の目標から集中が外れる。以前は /grill-me と /to-prd を結合していたが、準備が整う前に PRD 作成を急がせることが多かったと述べた。'+TAIL_R)
add('x-evals-not-unit-tests-data-through-system-2026-05-24','X 返信：Evals は単体テストではない','本人のX（返信）',X+'2058511722705457451',
 '2026-05-24 20:33 の返信（@rodrigoelias 宛て）。Evals は単体テストではなく、そのメンタルモデルは本当に悪い。Evals はシステムに大量のデータを流し込む仕組みにすぎないと述べた。'+TAIL_R)
add('x-auto-mode-breaks-hitl-checkpoints-2026-05-24','X 返信：Auto Mode はスキルの HITL チェックポイントを壊す','本人のX（返信）',X+'2058526891678564550',
 '2026-05-24 21:33 の返信（@bcherny 宛て）。（Auto Mode が）スキル内の HITL チェックポイントをすべて壊してしまい、ほぼ使い物にならなくなると述べた。'+TAIL_R)

# ---- スキル12件の初出日（現行パスの最古コミット、2026-11-08 実測） ----
SKILL_DATES = {
 'github-skills-git-guardrails-claude-code': ('2026-04-28', '一括追加コミット 62f43a18 による初出'),
 'github-skills-migrate-to-shoehorn': ('2026-04-28', '一括追加コミット 62f43a18 による初出'),
 'github-skills-scaffold-exercises': ('2026-04-28', '一括追加コミット 62f43a18 による初出'),
 'github-skills-setup-pre-commit': ('2026-04-28', '一括追加コミット 62f43a18 による初出'),
 'github-skills-writing-beats': ('2026-05-06', '一括コミット ff3ee1dd による初出'),
 'github-skills-writing-fragments': ('2026-05-06', '一括コミット ff3ee1dd による初出'),
 'github-skills-writing-shape': ('2026-05-06', '一括コミット ff3ee1dd による初出'),
 'github-skills-loop-me': ('2026-06-24', '移動コミットが最古であり、現行パスでの初出日。旧パスでの初出がこれより早い可能性がある'),
 'github-skills-claude-handoff': ('2026-07-02', '追加コミットによる初出'),
 'github-skills-setup-ts-deep-modules': ('2026-07-10', '改名コミットが最古であり、現行パスでの初出日。旧パスでの初出がこれより早い可能性がある'),
 'github-skills-chief-of-staff': ('2026-10-05', '追加コミットによる初出'),
 'github-skills-software-factory': ('2026-10-31', '追加コミットによる初出'),
}
for sid, (date, how) in SKILL_DATES.items():
    s = by[sid]
    m = re.search(r'公開日は未確認（[^）]*）', s['note'])
    assert m, sid
    s['note'] = s['note'][:m.start()] + f'初出は {date}（mattpocock/skills の現行パスの最古コミットで実測、2026-11-08。{how}）' + s['note'][m.end():]

# ---- 「Matt Pocock AI」動画2本目の言及先の再確認（2026-11-08） ----
s = by['youtube-ai-UwdEMAs42MM']
s['note'] += ' 2026-11-08 に非ブラウザの4経路（公式 RSS、Invidious API、チャンネルページの ytInitialData、チャンネル内検索）で再確認したところ、チャンネル現行一覧は Videos 2件・Shorts 0件・Streams 0件のままで、worktrees を主題とする動画は一覧に無い。あわせて RSS の時刻では本動画（2026-02-23 09:35Z）はもう1本（WHt67PZjHtk、10:41Z）より約66分早く、単純な「前回動画＝もう1本」という対応も成り立たない。言及先との対応は未確認のまま（試した経路はこの再確認をもって全経路記録済み）。'

with open(PATH, 'w') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
print('sources total now', len(src))
