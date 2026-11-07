# 統合バッチ20: 台帳の機械的更新（リンク確定・要旨補完・リンク途切れ注記・格上げ・新規行追加）
# 実行前に x-ledger.jsonl のバックアップを取ること。冪等ではないため再実行しない。
import json, sys

PATH = 'data/x-ledger.jsonl'
rows = [json.loads(l) for l in open(PATH)]
by = {r['id']: r for r in rows}
assert len(by) == len(rows), 'duplicate ids before'

def set_links(rid, links):
    r = by[rid]
    assert r.get('links') is None, f'{rid} links already set: {r.get("links")}'
    r['links'] = links

def set_gist_if_unrecorded(rid, gist):
    r = by[rid]
    if '未記録' in (r.get('gist') or '') or '未確認' in (r.get('gist') or ''):
        r['gist'] = gist
        return True
    return False

# ---- 1. Jan/Feb 42件のリンク確定（回収便第1弾、2026-11-08 個別ページ確認） ----
JAN_FEB_LINKS = {
 '2006727879464198168': ['https://x.com/mattpocockuk/status/2006695757982659049'],
 '2006983684050792833': ['https://www.anthropic.com/research/effective-harnesses-for-long-running-agents'],
 '2007558471668089073': [],
 '2008142709526344117': ['https://x.com/mattpocockuk/status/2008142709526344117/photo/1'],
 '2008166558175015063': [],
 '2008166696289452202': [],
 '2008167080240005528': [],
 '2008167209386832216': [],
 '2008167350651035784': ['https://x.com/mattpocockuk/status/2008167080240005528'],
 '2008174246837563414': [],
 '2008191307806883982': [],
 '2008873346021413043': ['https://www.youtube.com/watch?v=_IK18goX4X8'],
 '2010274042100711715': ['https://x.com/mattpocockuk/status/2010274042100711715/photo/1'],
 '2010282188768751930': [],
 '2019078909480845776': ['https://github.com/ai-hero-dev/ai-sdk-v6-crash-course/pull/19/changes'],
 '2019377906804265459': ['https://github.com/mattpocock/ai-interviewer/issues/3'],
 '2019525726672941203': ['https://www.anthropic.com/research/building-c-compiler'],
 '2022025401011417152': ['https://factory.strongdm.ai/'],
 '2022036048440856693': ['https://www.aihero.dev/skill-test-driven-development-claude-code'],
 '2022321127154991196': ['https://x.com/mattpocockuk/status/2022320794299138097'],
 '2022322034919768432': ['https://x.com/mattpocockuk/status/2022320794299138097'],
 '2023739657960272177': ['https://agents.md/', 'https://www.aihero.dev/a-complete-guide-to-agents-md'],
 '2023816881195631039': ['https://pglite.dev/docs/filesystems#node-fs'],
 '2023836719381180631': ['https://www.aihero.dev/why-the-anthropic-ralph-plugin-sucks'],
 '2024049839550455891': ['https://www.aihero.dev/newsletter'],
 '2024847708796735609': ['https://www.aihero.dev/a-complete-guide-to-agents-md#why-massive-files-are-a-problem'],
 '2024862927337963595': ['https://github.com/mattpocock/course-video-manager'],
 '2024865161463349553': ['https://x.com/mattpocockuk/status/2024488394429014134'],
 '2024891401708659048': ['https://x.com/mattpocockuk/status/2024586359671812604'],
 '2025258963655172166': ['https://github.com/mattpocock/course-video-manager'],
 '2025282879375237427': ['https://x.com/mattpocockuk/status/2025282456950034807'],
 '2025283152948723776': ['https://www.npmjs.com/package/get-port'],
 '2025311931012120706': ['https://www.aihero.dev/getting-started-with-ralph'],
 '2025645231589175360': ['https://www.totaltypescript.com/need-a-playground'],
 '2025682085868949616': ['https://x.com/mattpocockuk/status/2024874219662905676'],
 '2025685466985476331': ['https://www.aihero.dev/getting-started-with-ralph'],
 '2025929531480039896': ['https://www.aihero.dev/skill-test-driven-development-claude-code'],
 '2026681022700568674': ['https://github.com/mattpocock/course-video-manager'],
 '2026766336727089165': ['https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum'],
 '2026935323951858153': ['https://github.com/mattpocock/course-video-manager'],
 '2027117456876011667': ['https://www.aihero.dev/how-to-make-codebases-ai-agents-love~npyke'],
 '2027650979248607441': ['https://www.aihero.dev/skill-test-driven-development-claude-code'],
}
for rid, links in JAN_FEB_LINKS.items():
    set_links(rid, links)

# 1月5日の本文未確認5件＋画像投稿の要旨確定
set_gist_if_unrecorded('2008166558175015063', '@Adrian173075707・@SumeruChat への返信。各ループ反復で新しいコンテキストウィンドウになると述べた短文（2026-11-08 に個別ページで全文確定）')
set_gist_if_unrecorded('2008166696289452202', '@0xPooka への返信。「Very cool!」という短い反応（2026-11-08 に個別ページで全文確定）')
set_gist_if_unrecorded('2008167080240005528', 'Opus 4.5 以前は Ralph 方式を信頼しなかったが、より単純なアプローチが最良になる転換点にあると述べた（2026-11-08 に個別ページで全文確定）')
set_gist_if_unrecorded('2008167209386832216', '@a_kmrx への返信。「Eh?」という短い反応（2026-11-08 に個別ページで全文確定）')
set_gist_if_unrecorded('2008167350651035784', '自分の投稿 2008167080240005528 への自己返信で @bygregorr へそのリンクを送った（2026-11-08 に個別ページで全文確定）')
r = by['2008142709526344117']
if '画像内容未確認' in (r.get('gist') or '') or '未確認' in (r.get('gist') or ''):
    r['gist'] = '「How it started: Swarms, Orchestrators… / How it\'s going:」の対比投稿。添付画像はシンプソンズのミーム画像（Ralph Wiggum が窓ガラスを突き破って落下する場面）であることを 2026-11-08 に個別ページで確認'

# ---- 2. Apr/May 42件のリンク確定と要旨補完（回収便第2弾） ----
APR_MAY_LINKS = {
 '2048160474823381391': ['https://www.aihero.dev/newsletter'],
 '2048307455713530204': ['https://www.youtube.com/watch?v=hX7yG1KVYhI'],
 '2048381924394111359': ['https://x.com/mattpocockuk/status/2048381924394111359/photo/1'],
}
APR_MAY_IDS = ['2048160474823381391','2048284586241646938','2048287245501681708','2048307455713530204','2048309723481374860','2048381079870919021','2048381924394111359','2048386053694709859','2048387101981323409','2048388134811889818','2048389021814964465',
'2057114140523557163','2057114300523688373','2057114660449521914','2057116767596523630','2057119873969381473','2057121498058440756','2057124426538242475','2057125659177087180','2057151351952441645','2057153599151481286','2057199968373367270','2057380697971527878','2057389920331682102','2057392126602727670','2057394144633352511','2057406375563518213','2057418597819904164','2057495639534010554','2057495699621593591','2057502387355467934','2057560369338433929','2057753507604627647','2057882793485480148','2058273477224710588','2058273651061932084','2058289017364369490','2058460552272269797','2058460694308147513','2058511722705457451','2058511820537713049','2058526891678564550']
for rid in APR_MAY_IDS:
    set_links(rid, APR_MAY_LINKS.get(rid, []))

APR_MAY_GISTS = {
 '2048160474823381391': '自分の投稿への自己返信。course-video-manager の紹介と、ヒントはニュースレターにあるとしてリンクを付けた（2026-11-08 に個別ページで確定）',
 '2048284586241646938': '@hunvreus への返信。AFK エージェント Q&A への回答（計画は遠くまで立てられない、計画/QA と実装の並行化が大きかった、nightshift コードを捨てることは稀）（2026-11-08 に個別ページで確定）',
 '2048287245501681708': '@hunvreus への返信。プロトタイプを作って repo にコミットし AFK エージェントの資産にすること、共有理解が得られるまで grill することを述べた（2026-11-08 に個別ページで確定）',
 '2048307455713530204': '@hunvreus への返信。実コードでのプロトタイピングが良い出力に必須で、自分のやり方は Claude Code UI よりプログラム的な制御が多いと述べた。本人の動画へのカード付き（2026-11-08 に個別ページで確定）',
 '2048309723481374860': '@dcb_147 への返信。推奨書として Philosophy Of Software Design、Pragmatic Programmer、Domain Driven Design の3冊を挙げた（2026-11-08 に個別ページで確定）',
 '2048381079870919021': '@Qodesmith への返信。Markdown を推し、JSON は書式の制限が強く人間が書いたり編集したりしにくいと述べた（2026-11-08 に個別ページで確定）',
 '2048381924394111359': '@NielsRogge への返信。添付画像（グラフを参照してほしいという吹き出しの漫画）のみ（2026-11-08 に個別ページで確定）',
 '2048386053694709859': '「まだ the one は見つかっていないが、これは恋ではない」という短文（2026-11-08 に個別ページで確定）',
 '2048387101981323409': '自分の4月24日の投稿を引用。Claude Code の Auto Mode は権限処理だけでなくシステムプロンプトへ指示を注入して AFK 寄りにし、自分のスキルを乱すので良くないと述べた（2026-11-08 に個別ページで確定）',
 '2048388134811889818': '上記 Auto Mode 投稿への自己返信。設計判断は両面あり得るが、自分は AFK 化しない側を好むと述べた（2026-11-08 に個別ページで確定）',
 '2048389021814964465': '@akoskm への短い返信（2026-11-08 に個別ページで確定）',
 '2057114140523557163': '@ku_ds17868 への返信。転職が頻繁すぎると、自分のミスの結果が返ってくる前に移ってしまい学べないと述べた（2026-11-08 に個別ページで確定）',
 '2057114300523688373': '@ibrinzila への返信。教授戦略には関心があるが難しいと述べた短文（2026-11-08 に個別ページで確定）',
 '2057114660449521914': '@jainmahir_10 への返信。マージ作業は誰も好きでないがエージェントも参加でき、何をいつマージするかは戦略的判断だと述べた（2026-11-08 に個別ページで確定）',
 '2057116767596523630': '@MrNiewiadomski・@ku_ds17868 への返信。ジュニアに戦術的作業が無ければ、教えている間に雇う正当化が難しいと問うた（2026-11-08 に個別ページで確定）',
 '2057119873969381473': '@leowaisblatt への返信。シニア全員が同じ日に削除予定だという冗談（2026-11-08 に個別ページで確定）',
 '2057121498058440756': '@DellaliSalim への返信。「/handoff to /prototype this」のような使い方ができると述べた短文（2026-11-08 に個別ページで確定）',
 '2057124426538242475': '@ReidBKimball への返信。エージェントでコードの周回が速くなると、ミスの結果も速く返り、戦略を学ぶループが加速すると述べた（2026-11-08 に個別ページで確定）',
 '2057125659177087180': '@pythonics00 への返信。爆発半径の小さいプロジェクトで大きな責任の塊を与えるのが良いと述べた（2026-11-08 に個別ページで確定）',
 '2057151351952441645': '@DellaliSalim への返信。大抵のハーネスは disable-model-invocation のコマンドやスキルをそのようには扱えないと述べた（2026-11-08 に個別ページで確定）',
 '2057153599151481286': '@DellaliSalim への返信。現状はそうだが、ハーネス側がコマンド呼び出しに適応することを期待すると述べた（2026-11-08 に個別ページで確定）',
 '2057199968373367270': '@goneflyin への返信。貢献できないジュニアを雇う理由がない（以前は戦術的タスクを投げられた）と述べた（2026-11-08 に個別ページで確定）',
 '2057380697971527878': '@NarekHakobyan への返信。グローバル CLAUDE.md に「Don\'t use the AskUserQuestion tool」と書くよう勧めた（2026-11-08 に個別ページで確定）',
 '2057389920331682102': '@ku_ds17868 への返信。Red Green Refactor（失敗するテストを先に書く TDD）がエージェントに極めて強いシグナルを与えると説明した（2026-11-08 に個別ページで確定）',
 '2057392126602727670': '@robertpiosik への返信。モデルには instruction budget があり、入れる価値のある指示もあると述べた（2026-11-08 に個別ページで確定）',
 '2057394144633352511': '@dannybster への返信。コーディング規約は実装時に見せると混乱し instruction budget を圧迫するので見せず、レビューエージェントを立てて規約を課す方が命中率が高いと述べた（2026-11-08 に個別ページで確定）',
 '2057406375563518213': '@dannybster への返信。開発者へのブリーフィングは絶対最小限に減らすべきだと述べた（2026-11-08 に個別ページで確定）',
 '2057418597819904164': '@fortysevenfx への返信。2番目の会話に1番目の文脈は要らず、必要なら fork を使うと述べた（2026-11-08 に個別ページで確定）',
 '2057495639534010554': '@mmkalmmkal への返信。ラベル追加で実装できる issue だと述べた短文（2026-11-08 に個別ページで確定）',
 '2057495699621593591': '@sebastiankehle への返信。その段階になったらオフにするという短文（2026-11-08 に個別ページで確定）',
 '2057502387355467934': '@robertpiosik・@dexhorthy への返信。比喩は lossy だという応答と、ミュートする旨の予告（2026-11-08 に個別ページで確定）',
 '2057560369338433929': '@ChrisEdwards357・@dannybster への返信。red green refactor のリファクタを別エージェントに分けて行うのだと述べた（2026-11-08 に個別ページで確定）',
 '2057753507604627647': '@rashidkukkady への返信。求める基礎として「ターミナルが使えること」「コードが読めること」の2点を挙げた（2026-11-08 に個別ページで確定）',
 '2057882793485480148': '@filicroval への返信。モジュール形状に触れる全プランニングスキル（/to-prd、/improve-codebase-architecture）へマージすると述べた（2026-11-08 に個別ページで確定）',
 '2058273477224710588': '@innuendo_pibara への返信。尊大で高圧的なコメントへの批判（2026-11-08 に個別ページで確定）',
 '2058273651061932084': '@j4w8n への返信。良いコードベースは変更しやすいもので、バグを早期に捕らえる自動チェックがその大きな部分だと述べた（2026-11-08 に個別ページで確定）',
 '2058289017364369490': '@innuendo_pibara への返信。property based testing は時々有用だと受け入れると述べた（2026-11-08 に個別ページで確定）',
 '2058460552272269797': '@petermekh への返信。エージェントに行き先を見せるなと助言し、/grill-me と /to-prd を結合していたら PRD 作成を急ぎすぎたと自戒した（2026-11-08 に個別ページで確定）',
 '2058460694308147513': '@Ryan_tt1019 への返信。AskUserQuestion やハーネス固有ツールに言及するなという意味だと補足した（2026-11-08 に個別ページで確定）',
 '2058511722705457451': '@rodrigoelias への返信。Evals は単体テストではなく、システムに大量のデータを流す仕組みだと述べた（2026-11-08 に個別ページで確定）',
 '2058511820537713049': '@elfouih への返信。評価付きのスキルは「自分の eval は効く、信じろ」でしかないと述べた（2026-11-08 に個別ページで確定）',
 '2058526891678564550': '@bcherny への返信。スキルの HITL チェックポイントがすべて壊れて、ほぼ使い物にならなくなると述べた（Auto Mode の文脈）（2026-11-08 に個別ページで確定）',
}
for rid, g in APR_MAY_GISTS.items():
    set_gist_if_unrecorded(rid, g)

# ---- 3. 10月23日 2113312308050972941 のリンク確定（回収便第2弾B-2） ----
r = by['2113312308050972941']
r['links'] = ['https://github.com/mattpocock/course-video-manager', 'https://github.com/mattpocock/sandcastle', 'https://github.com/mattpocock/evalite', 'https://github.com/statelyai/xstate']
r['link_note'] = '投稿内の短縮表示リンク4件（cou…、san…、eva…（mostly deprecated now）、xsta…）は 2026-11-08 の回収便で全件展開して確定した: course-video-manager、sandcastle、evalite、statelyai/xstate'

# ---- 4. リンク途切れ3件の注記（2026-11-08 リンク生存点検） ----
r = by['2048858558955913629']
r['link_note'] = ((r.get('link_note') or '') + ' ［リンク途切れ確認 2026-11-08: この /s/ 短縮リンクは HEAD・GET とも 404 で、他の /s/ リンクが正常に解決する中でこの短縮先だけが存在しない（リンク生存点検 .scratch/link-liveness-2026-11-08）］').strip()
r = by['2013936917134389313']
r['link_note'] = ((r.get('link_note') or '') + ' ［リンク途切れ確認 2026-11-08: このファイルパスは 404（リポジトリ自体は存続）。GitHub API のツリー確認では、PRD を書くスキルは現行 .claude/skills/to-prd-project/SKILL.md に改名・移転している］').strip()
r = by['2110819618684354787']
r['links'] = ['https://www.npmjs.com/package/use-effect-reducer']
r['link_note'] = 'カード表示が切り捨てられた URL（npmjs.com/package/use-ef）を記録していたが、npm registry API で use-ef は存在せず（404）、この投稿が指す @DavidKPiano のライブラリは use-effect-reducer（registry で実在確認）であるため、2026-11-08 にリンクを正しい URL へ訂正した'

# ---- 5. Apr/May の格上げ8件（要旨確定により実質的と再判定。情報源は sources 側で追加） ----
UPGRADES = {
 '2048284586241646938': 'x-afk-agents-qa-planning-parallel-2026-04-26',
 '2048287245501681708': 'x-prototypes-as-assets-grill-shared-understanding-2026-04-26',
 '2048387101981323409': 'x-claude-code-auto-mode-injects-instructions-2026-04-26',
 '2048388134811889818': 'x-auto-mode-design-tradeoff-2026-04-26',
 '2057394144633352511': 'x-coding-standards-hide-from-implementer-review-agent-2026-05-21',
 '2058460552272269797': 'x-grill-me-to-prd-combined-rushed-2026-05-24',
 '2058511722705457451': 'x-evals-not-unit-tests-data-through-system-2026-05-24',
 '2058526891678564550': 'x-auto-mode-breaks-hitl-checkpoints-2026-05-24',
}
for rid, sid in UPGRADES.items():
    r = by[rid]
    assert r['substantive'] is False and r['source_id'] is None, rid
    r['substantive'] = True
    r['source_id'] = sid

# ---- 6. 新規行: 10月回収分9件（いずれも断片、実質的でない） ----
NEW_OCT = [
 ('2106040423890186342', '2026-10-03', 'reply', '@ronos_r・@ArielSh への返信。「何が私の代替案だと思っているのか、質問の意味が分からない」という短い応答（2026-11-08 の回収便で個別ページ確定。10月分の当初統合で転記から漏れていた分）'),
 ('2106070104924684703', '2026-10-03', 'reply', '@rustycage_cu への返信。「Yes!」という短い同意（2026-11-08 の回収便で個別ページ確定。10月分の当初統合で転記から漏れていた分）'),
 ('2108587011514961941', '2026-10-10', 'reply', '@ceefryingpan・@poteto への返信。「それに取り組んでから話そう」という短い応答（2026-11-08 の回収便で個別ページ確定。10月10日分の窓表示バグで当初取りこぼしていた分）'),
 ('2108662563995062648', '2026-10-10', 'quote', '@thehypekevin の動画（skills リポジトリのワークフロー解説）への引用。「本当に優れた内容で、必要以上に良くできている。見る価値がある」と推薦した（2026-11-08 の回収便で個別ページ確定）'),
 ('2108663823758447000', '2026-10-10', 'reply', '@rickylim・@ceefryingpan・@poteto への返信。「Caylus は聞いたことがない」という短い応答（2026-11-08 の回収便で個別ページ確定）'),
 ('2108663874975076494', '2026-10-10', 'reply', '@raamcosta・@ceefryingpan・@poteto への返信。「Hell yes」という短い同意（2026-11-08 の回収便で個別ページ確定）'),
 ('2108663898760970655', '2026-10-10', 'reply', '@lumirth・@ceefryingpan・@poteto への返信。「Very much so」という短い同意（2026-11-08 の回収便で個別ページ確定）'),
 ('2108666036061139295', '2026-10-10', 'reply', '自分宛ての返信。「一行スキルは優れた clanker honey trap でもある」という短い付け足し（2026-11-08 の回収便で個別ページ確定）'),
 ('2108883638276575619', '2026-10-10', 'reply', '@asmirkn・@poteto への返信。「scripts rot とはどういう意味か分からない」と尋ねた（2026-11-08 の回収便で個別ページ確定）'),
 ('2108982009582567500', '2026-10-11', 'reply', '@asmirkn・@poteto への返信。「どういう意味で？」という短い問い（2108883638276575619 への後続。2026-11-08 の回収便で個別ページ確定）'),
 ('2108989677579694422', '2026-10-11', 'reply', '@itsmattchan への返信。「どの講演のこと？」という短い問い（2026-11-08 の回収便で個別ページ確定）'),
]
for rid, date, kind, gist in NEW_OCT:
    assert rid not in by, rid
    rows.append({'id': rid, 'date': date, 'kind': kind, 'substantive': False, 'source_id': None, 'gist': gist, 'links': []})
    by[rid] = rows[-1]

with open(PATH, 'w') as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('existing-row mutations done; total rows now', len(rows))
print('links still null:', sum(1 for r in rows if r.get('links') is None))
