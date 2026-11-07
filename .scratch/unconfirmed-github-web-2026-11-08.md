# 未確認解消（GitHub・ウェブ側）2026-11-08

担当: GitHub・ウェブ側の未確認解消（サブエージェント）。本ファイルは統合前の実測記録であり、リポジトリ本体（data/・docs/）は変更していない。統合はメイン側で行う。

実測日: 2026-11-08（JST）。方法: GitHub API は未認証 curl（公開読み取り、`/repos/mattpocock/skills/git/trees/main?recursive=1`、パス別 `commits?path=...&per_page=100`、`/users/mattpocock/repos` 全ページ）。ウェブは公式ページの全文取得＋日付文字列の検索。

## 1. github-skills-* 情報源の「公開日は未確認」の解消

`data/sources.json` で注記に「公開日は未確認」を含む `github-skills-*` 情報源は **12件**だった（依頼時の「約13件」に対し実測12件）。パスはツリー取得（main、truncated=false、全282項目、SKILL.md は計39件）で確定し、各情報源の URL のパスと完全一致した。各パスのコミット履歴は最大でも9件で、`per_page=100` の1ページに収まるため、最古コミットの取りこぼしはない。最古コミットの author date と committer date は全件で一致した。うち3パス（chief-of-staff、software-factory、loop-me）は再取得して値の一致を照合済み。

| 情報源 id | パス | パスのコミット数 | 最古コミット（UTC） | 最古コミット（JST） | 最古コミット SHA | コミット題 |
|---|---|---:|---|---|---|---|
| github-skills-git-guardrails-claude-code | skills/misc/git-guardrails-claude-code/SKILL.md | 2 | 2026-04-28T08:42:34Z | 2026-04-28 17:42 | 62f43a18177be6ec82da242e59ffbc490a4c22ea | Add new skills for TDD, issue management, PRD creation, and productivity tools |
| github-skills-migrate-to-shoehorn | skills/misc/migrate-to-shoehorn/SKILL.md | 1 | 2026-04-28T08:42:34Z | 2026-04-28 17:42 | 62f43a18177be6ec82da242e59ffbc490a4c22ea | 同上 |
| github-skills-scaffold-exercises | skills/misc/scaffold-exercises/SKILL.md | 1 | 2026-04-28T08:42:34Z | 2026-04-28 17:42 | 62f43a18177be6ec82da242e59ffbc490a4c22ea | 同上 |
| github-skills-setup-pre-commit | skills/misc/setup-pre-commit/SKILL.md | 2 | 2026-04-28T08:42:34Z | 2026-04-28 17:42 | 62f43a18177be6ec82da242e59ffbc490a4c22ea | 同上 |
| github-skills-writing-beats | skills/in-progress/writing-beats/SKILL.md | 4 | 2026-05-06T08:26:48Z | 2026-05-06 17:26 | ff3ee1dda50d636b4e25b1ba269d25d6d5784164 | Add prototype skill and related documentation for interactive design exploration |
| github-skills-writing-fragments | skills/in-progress/writing-fragments/SKILL.md | 5 | 2026-05-06T08:26:48Z | 2026-05-06 17:26 | ff3ee1dda50d636b4e25b1ba269d25d6d5784164 | 同上 |
| github-skills-writing-shape | skills/in-progress/writing-shape/SKILL.md | 4 | 2026-05-06T08:26:48Z | 2026-05-06 17:26 | ff3ee1dda50d636b4e25b1ba269d25d6d5784164 | 同上 |
| github-skills-loop-me | skills/in-progress/loop-me/SKILL.md | 3 | 2026-06-24T10:26:57Z | 2026-06-24 19:26 | e95b1813c5b634cbc1484ca972557adcc10614c0 | Move loop-me into in-progress |
| github-skills-claude-handoff | skills/in-progress/claude-handoff/SKILL.md | 9 | 2026-07-02T10:22:35Z | 2026-07-02 19:22 | f8d12710f78752bd720e274b600d926574bb647f | Add claude-handoff skill (in-progress) |
| github-skills-setup-ts-deep-modules | skills/in-progress/setup-ts-deep-modules/SKILL.md | 5 | 2026-07-10T09:10:02Z | 2026-07-10 18:10 | 3ea30afc6852debbe5d6ce2835d9ab64e21ae4fa | Rename to setup-ts-deep-modules; entry-points model over single barrel |
| github-skills-chief-of-staff | skills/in-progress/chief-of-staff/SKILL.md | 8 | 2026-10-05T11:15:40Z | 2026-10-05 20:15 | e47c149e9489bccd6acb41a1fb420ed68a5067e1 | Added experimental chief-of-staff skill |
| github-skills-software-factory | skills/in-progress/software-factory/SKILL.md | 1 | 2026-10-31T14:23:30Z | 2026-10-31 23:23 | 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d | software-factory: glossary skill for designing a factory (#1316) |

留保・注意:

- これは「現行パスに対する最古コミット日」である。GitHub API の `commits?path=` はリネームを遡らないため、**loop-me**（最古コミット自体が「Move loop-me into in-progress」という移動コミット）と **setup-ts-deep-modules**（最古コミットが「Rename to setup-ts-deep-modules」という改名コミット）の2件は、旧パスでの初出がこれより早い可能性がある。この2件は「現行パスでの初出日」として記録すべきで、スキル自体の初公開日と断定しないこと。
- misc の4件は同一の一括追加コミット（62f43a18…）、writing 系の3件も同一の一括コミット（ff3ee1dd…、題は prototype 追加だが API 上この3パスに触れた最古コミットとして返る）で初出している。個別スキルの執筆日ではなく、リポジトリへ一括で現れた日である。
- 上記以外の10件は追加コミットが明示的（"Add ..."、"Added ..."）であり、現行パスでの初出＝公開日として扱える。

## 2. 本人の公開リポジトリ数の再実測

2026-11-08 に `/users/mattpocock/repos?per_page=100&type=owner` を全3ページ取得した。

- **総数 225件**（本人（非 fork）170件、fork 55件、archived 4件）
- archived の4件: canarycare、redux-xstate-poc、xstate-catalogue、xstate-codegen（いずれも本人のリポジトリ）
- 基準との差分: 2026-11-05 実測の台帳（`.scratch/github-repos-ledger.json`、225件。2026-11-04 の棚卸し実測225件と同数）と、名前集合・fork フラグ・archived フラグを全件照合した。
  - 新規追加: **なし**（2026-11-04 以降に作成されたリポジトリも0件）
  - 削除: **なし**
  - 改名: **なし**（追加・削除とも空のため、改名前後の候補ペア自体が存在しない）
  - archived 化・解除: **なし**
- 結論: **225件で不変。差分なし。**

## 3. 第三者出演の日付留保3件の公式ページ再確認

対象は `docs/deep-github-thirdparty.md` 第2.3節の3件。2026-11-08 に公式ページを再取得し、日付表示の有無を確認した。**3件とも公式表示なし**であり、日付を確定できる材料は得られなかった（2026-11-06 の再確認と同じ結論。留保の継続が妥当）。

| 媒体 | 公式ページ | 再確認の方法 | 結果 |
|---|---|---|---|
| Badass.dev（Joel Hooks）「How we Shipped Total Typescript with Matt Pocock」 | https://badass.dev/creating-total-typescript-with-matt-pocock | 書き起こし全文（全2,812行相当）を取得し、「2022」「2023」「Published」を検索 | 日付文字列は本文のどこにも現れない。**公式表示なし** |
| Epic Web Dev（Kent C. Dodds）「The Magic of TypeScript with Matt Pocock」 | https://www.epicweb.dev/bonuses/interviews-with-experts/the-magic-of-typescript-with-matt-pocock | 書き起こし全文（全697行相当）を取得し、「2022」「2023」「October」を検索 | 日付文字列は現れない。**公式表示なし**（従来の「2023-10 頃」はメタ情報由来の推定のままで、公式表示による裏付けは今回も得られなかった） |
| egghead.io「Building Stateful UI Applications with Matt Pocock」（コース Expert React State Management Expert Interviews 内） | egghead.io 側の直接 URL は今回も未取得 | 検索エンジンでレッスン名を検索しても egghead.io の直接ページは返らず、配信先である Class Central のコースページ（https://www.classcentral.com/course/egghead-io-expert-react-state-management-expert-interviews-118094 ）を再取得 | Class Central のシラバスに本レッスンの収録は確認できたが、日付の表示は無い。**公式表示なし**（egghead.io 直接ページにも到達できなかった） |
