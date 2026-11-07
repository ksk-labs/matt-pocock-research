# 統合バッチ20: 2026年11月1日〜4日分63件を台帳へ追加（ブラウザ遡行 第1便、個別ページ検証済み）
import json

PATH = 'data/x-ledger.jsonl'
rows = [json.loads(l) for l in open(PATH)]
by = {r['id']: r for r in rows}

# (id, date, kind, substantive, source_id, gist, links)
NOV = [
 # 11月1日（5件、実質1）
 ('2116630247903006745','2026-11-01','reply',False,None,'@SteveFox231809 への返信。携帯電話にアプリは要らないと述べた短文',[]),
 ('2116805878187794740','2026-11-01','post',True,'x-sandcastle-v1-pitch-skills-as-agent-functions-2026-11-01','Sandcastle v1 のピッチを提示した。ソフトウェアファクトリー構築、6種の組み込みハーネスか自前ハーネス、主要サンドボックス事業者との統合、Inngest/Trigger.dev 向けテンプレート、HITL と AFK 実行、そして repo の全スキルが Agent() 関数として呼び出せること',[]),
 ('2116825538522137046','2026-11-01','reply',False,None,'@sfxnz への返信。できる限り常に /implement-spec を使うと述べた短文',[]),
 ('2116825569262174374','2026-11-01','reply',False,None,'@berwin_singh への返信。「Of course」という短い同意',[]),
 ('2116899057939665093','2026-11-01','reply',False,None,'@rb_l0st0 への返信。「Yep」という短い同意',[]),
 # 11月2日（21件、実質11）
 ('2116925366669312413','2026-11-02','post',True,'x-ai-replies-bad-profile-pictures-notifications-2026-11-02','このプラットフォームの AI 返信は質が低く、通知を見る代わりに知人のプロフィール画像を探すようになったと述べた',[]),
 ('2116925681649193036','2026-11-02','reply',True,'x-month-off-platform-second-child-2026-11-02','自分の投稿への自己返信。第二子が生まれる時にこのプラットフォームを丸1か月休む計画だと述べた。2018年以来毎日チェックしてきた',[]),
 ('2116926444618080309','2026-11-02','reply',False,None,'@Goodnesmbakara への短い返信',[]),
 ('2116926942112797140','2026-11-02','reply',False,None,'@Nateemerson への短い返信',[]),
 ('2116933487592923297','2026-11-02','reply',False,None,'@Nateemerson への短い返信',[]),
 ('2116933675862372410','2026-11-02','reply',True,'x-allowlist-easier-than-denylist-2026-11-02','@Nateemerson への返信。denylist より allowlist の方が簡単かもしれないと述べた',[]),
 ('2116948554904162718','2026-11-02','reply',False,None,'@AlemTuzlak への短い返信',[]),
 ('2116984335190700039','2026-11-02','reply',False,None,'@JaeTask への短い返信',[]),
 ('2116988157933560144','2026-11-02','post',True,'x-redux-comeback-state-in-one-place-2026-11-02','Redux や Redux 的な枠組みの復権が必要かもしれないと投稿した。状態を1箇所だけに置くことはエージェントに有益で、決定空間を制限する',[]),
 ('2116989261551436046','2026-11-02','reply',True,'x-state-lives-multiple-places-effect-system-2026-11-02','自分の投稿への自己返信。状態は実際には URL やサーバなど複数箇所に住むため、その現実に対応する Effect system が必要だと述べた',[]),
 ('2117156247493280024','2026-11-02','reply',True,'x-complex-state-redux-approach-breaks-down-2026-11-02','@jamonholmgren への返信。状態が複雑になるほど、この（状態を1箇所に置く）方式はうまく機能しなくなると述べた',[]),
 ('2117157139412115816','2026-11-02','reply',False,None,'@MichaelArnaldi への返信。JSX が恋しくなるだろうと述べた短文',[]),
 ('2117157362700058671','2026-11-02','post',True,'x-foldkit-aha-moment-ask-2026-11-02','Foldkit についての「aha（腑に落ちた）」体験を投稿で募集した',[]),
 ('2117168596434514126','2026-11-02','reply',False,None,'@MichaelArnaldi への短い返信',[]),
 ('2117168659542229503','2026-11-02','reply',False,None,'@RimasXYZ への返信。自分の巨大なコードベースを書き換えていると述べた短文',[]),
 ('2117172974663164295','2026-11-02','reply',False,None,'@MichaelArnaldi への短い返信',[]),
 ('2117173172038438938','2026-11-02','reply',True,'x-state-transitions-visibility-question-2026-11-02','@elianiva_ への返信。状態遷移は reducer より可視的な形で見えるのかと問うた',[]),
 ('2117175291659583775','2026-11-02','reply',True,'x-edits-cheap-bad-code-expensive-2026-11-02','@austeane・@RimasXYZ への返信。編集は安いが悪いコードは高い、という方向性に同意した',[]),
 ('2117177234263777372','2026-11-02','reply',True,'x-foldkit-html-update-efficiency-question-2026-11-02','@elianiva_ への返信。HTML の更新は効率的に保てるのか、selectors はどうなるのかと問うた',[]),
 ('2117237164031295799','2026-11-02','reply',False,None,'@DavidKPiano への返信。「Mmmm OK」という短い反応',[]),
 ('2117245007447142710','2026-11-02','reply',True,'x-foldkit-dev-tools-agent-access-question-2026-11-02','@elianiva_ への返信。エージェントは Foldkit の dev tools にどうアクセスするのか、Solid のようなものかと問うた',[]),
 # 11月3日（18件、実質14）
 ('2117280357351673984','2026-11-03','reply',False,None,'@mwarger への短い返信',[]),
 ('2117284701236838549','2026-11-03','reply',False,None,'@RhysSullivan・@MichaelArnaldi への短い返信',[]),
 ('2117359735007748127','2026-11-03','post',True,'x-building-streaming-platform-free-time-2026-11-03','空き時間にストリーミング・プラットフォームを自作していると投稿した',[]),
 ('2117368426813329777','2026-11-03','reply',True,'x-understanding-language-of-feature-2026-11-03','自分の投稿への自己返信。機能の言語を理解すると、その機能自体を理解できるようになると述べた',[]),
 ('2117503565887574143','2026-11-03','reply',True,'x-cc-ultra-180-pounds-only-2026-11-03','@itsindishere への返信。事実の表明として、CC Ultra の月額 £180 が自分の（AI ツールの）支出のすべてだと述べた',[]),
 ('2117566834639855962','2026-11-03','reply',True,'x-model-sota-enough-job-is-environment-2026-11-03','@MNeverOff・@itsindishere への返信。モデルは SOTA ならあまり気にせず、自分の仕事はモデルが動く環境を改善することだと述べた',[]),
 ('2117570433134313951','2026-11-03','post',True,'x-long-running-orchestrator-thread-software-factory-combo-2026-11-03','2方式の組み合わせを試行していると投稿した。単一ドメインを扱う長命のオーケストレータスレッド（/chief-of-staff 的）と、サンドボックス実行役を持つソフトウェアファクトリーを接続し、人間は平易な言葉で話す形',[]),
 ('2117570656329924863','2026-11-03','reply',True,'x-switch-models-clear-winner-x-is-bubble-2026-11-03','@MNeverOff・@itsindishere への返信。勝敗が本当に明らかになれば乗り換えるが X はバブルだと述べた',[]),
 ('2117570847548268820','2026-11-03','reply',True,'x-long-running-threads-single-domain-2026-11-03','自分の投稿への自己返信。単一ドメインを扱う長命スレッドの運用が気に入っている（Cohort 005 のエージェントに話しかける感覚）と述べた',[]),
 ('2117571010660581804','2026-11-03','reply',True,'x-agents-build-wiki-drop-history-switch-harnesses-2026-11-03','自分の投稿への自己返信。各エージェントが時間をかけて wiki を構築するので、会話履歴を捨ててハーネスを切り替えられる。各エージェントは skill pack を知り /implement-spec や /retro を実行できると述べた',[]),
 ('2117571516649128241','2026-11-03','reply',False,None,'@Nav0769 への返信。ユーザーが要るという趣旨の短文',[]),
 ('2117575163952963658','2026-11-03','reply',True,'x-opus-4-7-to-5-sota-enough-2026-11-03','Opus 4.7 から 5 は悪くなく「SOTA enough」だと考えていたと述べた',[]),
 ('2117575353115803658','2026-11-03','reply',True,'x-ignore-model-release-noise-durable-things-2026-11-03','モデルリリースのノイズを無視することで、durable なものに関心を向けられると述べた',[]),
 ('2117588046287868277','2026-11-03','reply',False,None,'@MichaelThiessen への返信。「/wait-what」という短い反応',[]),
 ('2117588845864575397','2026-11-03','post',True,'x-retro-skill-paper-arxiv-2026-11-03','史上最高の issue レポートだと述べ、自分の /retro スキルの効果を評価した論文（arXiv）へのリンクを付けた',['https://arxiv.org/pdf/2610.34938']),
 ('2117589185825829324','2026-11-03','reply',True,'x-retro-the-retro-changes-2026-11-03','自分の投稿への自己返信。論文を引用し、ハーネスの自己進化には変更が後のタスクに役立つかの確立と、役立たない変更の修正・除去が必要で、/retro の変更自体を /retro する必要があると述べた',[]),
 ('2117590024971542700','2026-11-03','reply',True,'x-running-system-observability-over-time-2026-11-03','@oviava への返信。稼働中のシステムでは時間を通じた observability が重要で、予防できたバグを追跡していると述べた',[]),
 ('2117595712682594388','2026-11-03','quote',True,'x-quote-agents-build-wiki-2026-11-03','自分の投稿 2117571010660581804（エージェントが wiki を構築する件）を引用した。外側の本文は引用リンクのみ',['https://x.com/mattpocockuk/status/2117571010660581804']),
 # 11月4日（19件、実質12）
 ('2117651842234536067','2026-11-04','reply',False,None,'@rthurJ_ への短い返信',[]),
 ('2117930875287679098','2026-11-04','post',True,'x-zach-lloyd-must-follow-factory-talk-2026-11-04','@zachlloydtweets を must follow に追加すると投稿した。ソフトウェアファクトリーについての講演が、自分の考えるベストプラクティスと一致していたと述べた',[]),
 ('2117931117701455996','2026-11-04','reply',True,'x-zach-lloyd-factory-talk-link-2026-11-04','自分の投稿への自己返信。「The talk:」として Zach Lloyd の講演動画へのリンクを付けた',['https://www.youtube.com/watch?v=tUPPVhBBcoM']),
 ('2117947025354539286','2026-11-04','post',True,'x-skills-repo-15-stars-from-most-starred-2026-11-04','mattpocock/skills がスキル系リポジトリで世界最多スターまであと15、歴代13位だと投稿し、リポジトリへのリンクを付けた',['https://github.com/mattpocock/skills']),
 ('2117948553381515721','2026-11-04','post',True,'x-skills-to-npm-registries-plan-2026-11-04','自分のスキルを npm などのレジストリへ出す構想を投稿した（エージェントごとに動的にし、版を固定できる形）。画像はスキルを関数として import するコード例',['https://x.com/mattpocockuk/status/2117948553381515721/photo/1']),
 ('2117949779565015449','2026-11-04','reply',False,None,'自分の投稿への自己返信。「We did it」という短い喜びの表明',[]),
 ('2117953152376799498','2026-11-04','post',True,'x-readability-reconsidered-verifiability-2026-11-04','コード可読性の前提を再考する長文を投稿した。可読性は「人間が必要時に飛び込んで理解できること」と「人間のドメイン言語と一致すること」に帰着し、それ自体は nicety で necessity ではない。エージェントにとっての読みやすさは verifiability（検証可能性）であり、性能のために可読性を犠牲にしてよく、循環的複雑度や関数の大きさはエージェントには関係ないと述べた',[]),
 ('2117954669112918283','2026-11-04','reply',True,'x-steering-files-context-injectors-2026-11-04','@KarifYuval への返信。AGENTS.md などは context injectors（steering files、コードの隣に住みコードを操るファイル）として考えるべきだと述べた',[]),
 ('2117955132537327896','2026-11-04','reply',True,'x-agents-read-code-faster-domain-language-2026-11-04','@codinsonn への返信。エージェントは人間より速くコードを処理するので「読みやすさ」の意味が違い、ただし変数・関数名のドメイン言語は人間と揃える必要があると述べた',[]),
 ('2117955294752043234','2026-11-04','reply',True,'x-subeditor-rebuttal-2026-11-04','@giacomomasseron への返信。可読性の議論について、自分の subeditor ではないという趣旨の完結した反論',[]),
 ('2117963753807581229','2026-11-04','reply',False,None,'@AlemTuzlak への短い返信',[]),
 ('2117968978609832201','2026-11-04','reply',False,None,'clanker についての冗談の短い返信',[]),
 ('2117972147792429204','2026-11-04','reply',False,None,'@juanpmd への返信。ドメイン言語の件への参照を促した短文',[]),
 ('2117972392651706780','2026-11-04','reply',True,'x-larkinn-extraordinary-observe-this-2026-11-04','@TheLarkInn への返信。尋常でない称賛を述べ、これは観察すべきことだと述べた',[]),
 ('2117973548199285010','2026-11-04','reply',True,'x-factories-npx-skills-add-fine-2026-11-04','@AlemTuzlak への返信。ファクトリー側が自分のスキルを npx skills add で取り込むのは構わないと述べた',[]),
 ('2117974152095183275','2026-11-04','quote',True,'x-quote-fundamentals-shoulders-of-giants-2026-11-04','自分の可読性についての投稿 2117953152376799498 を引用し、ソフトウェアの基礎理解は依然として重要で、我々は巨人の肩の上に立つが世界は変わったと述べた',['https://x.com/mattpocockuk/status/2117953152376799498']),
 ('2117974703809896795','2026-11-04','reply',False,None,'@pureppl・@codinsonn への返信。自分の投稿をもう一度読んでほしいと依頼した短文',[]),
 ('2117980688058343700','2026-11-04','reply',True,'x-one-way-door-prs-human-review-every-one-2026-11-04','@PyrosAI への返信。one-way door の PR はすべて人間がレビューすべきであり、産業によって一方通行ドアの多さは違う。ユーザーがいることも助けになると述べた',[]),
 ('2117986470002938334','2026-11-04','reply',False,None,'@thisiswenzel への返信。「files」という一語の短い返信',[]),
]

for rid, date, kind, sub, sid, gist, links in NOV:
    assert rid not in by, rid
    rows.append({'id': rid, 'date': date, 'kind': kind, 'substantive': sub, 'source_id': sid, 'gist': gist, 'links': links})
    by[rid] = rows[-1]

with open(PATH, 'w') as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
nov = [r for r in rows if r['date'].startswith('2026-11')]
print('total rows', len(rows), '| november rows', len(nov), '| november substantive', sum(1 for r in nov if r['substantive']))
print('total substantive', sum(1 for r in rows if r['substantive']))
