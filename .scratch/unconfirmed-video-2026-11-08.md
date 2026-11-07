# 動画の話者確認の残件棚卸し（2026-11-08）

実施: 2026-11-08（JST）。担当範囲は動画の話者確認の残件3項目のみ。本ファイルが成果物であり、リポジトリ本体（docs/、data/ 等）は変更していない。

所在についての訂正を1点先に記す。全編書き起こしの正本は `.scratch/video-transcripts/`（JSON＝時刻つきセグメント、txt＝テキスト）であり、`.scratch/video-work/chunks/` にあるのは書き起こしではなく、書き起こし生成時に使った音声の分割ファイル（25分ごとの .m4a）である。以下は両方を照合して確認した。

判定方法の留保（全項目共通）: 書き起こしは faster-whisper base によるもので、機械的な話者分離（ダイアリゼーション）は無い。話者の判定は、従来の方法（docs/video-audio-survey.md 第3.3節）と同じく、全編テキストにおける一人称の語りの一貫性、司会・ゲスト等の他話者の手がかりの有無、チャット読み上げの形式に基づく。声紋照合ではない。

## 1. 状態ファイルで done でない対象の全件列挙

対象: `.scratch/video-survey-state.json`（更新日時 2026-11-06T16:47:57+09:00、targets 全335件を機械的に全件走査）。

- status の内訳: **done 334件／duplicate 1件／それ以外 0件**。done でない対象は次の1件のみで、未着手・処理中・失敗などの状態の対象は存在しない。
- duplicate の1件:
  - `ext-podrocket-roundup`（P5-third-party-podcasts、PodRocket: Matt Pocock, Minko Gechev, and next-gen React（roundup）、2023-08-11）。**重複扱い**。本人の発言は 2023-07-31 回の抜粋再利用であり、新規の発言源として扱わず、元回 `ext-podrocket-ts-questions`（PodRocket: Matt Pocock answers your TypeScript questions）の音声確認で兼ねる。元回の status は done で、書き起こしファイル（ext-podrocket-ts-questions.json）も実在する。
- 補助照合: done 334件すべてについて、(a) `analyzed` フラグが true であること、(b) 状態ファイルが指す書き起こしファイルが `.scratch/video-transcripts/` に実在すること、を全件確認した。欠落は0件。
- 参考（targets の外に記録されているもの）:
  - `scope.excluded` の8件（日付留保5件: third-party-react-advanced-2022-typescript-react、third-party-house-of-code、third-party-badass-dev-total-typescript、third-party-epic-web-magic-of-typescript、third-party-egghead-stateful-ui。未確認候補3件: unconfirmed-remix-conf-2022、unconfirmed-aie-europe-2026-ddd-tdd-session、unconfirmed-react-finland-introducing-state-machines）は、設計上音声確認の対象に含めていないものであり、「未完了」ではない。
  - `scope.not_yet_located` の React Advanced London 2026 は、status が `audio_verified` であり未所在ではない（2026-11-06 に録画の公開確認と全編の音声確認まで完了済み）。
  - 新チャンネル「Matt Pocock AI」の状態は別ファイル `.scratch/ai-channel-survey-state.json` が正であり、2件とも done である（第3項で扱う）。

**結論（第1項）: 状態ファイル内で done でない対象は duplicate 扱いの1件のみで、話者確認の未実施・未完了の残件は0件。**

## 2. 100分を超える配信4件の全編話者確認

対象の特定: docs/video-audio-survey.md 第6節の「100分を超える4件（173／117／114／106分）」は、`.scratch/video-candidates.json` と `data/sources.json` の留保（「冒頭・中盤・末尾のサンプリング確認」）が付いた次の4件である。なお本人ライブ配信にはこの他に100分超が1件（2026-04-17、約108分、yt-K-mA3MZ_EzU）あるが、そちらにはサンプリング確認の留保が付いておらず、今回の4件には含めない。

確認手順（4件共通）: 全編書き起こし JSON の全セグメントを読み、(a) セグメントの時刻被覆と無音ギャップ、(b) 10分ごとの全区間の冒頭セグメント、(c) 他話者の強い手がかり（自己紹介・ゲスト紹介・「you're on mute」等）の全編検索、(d) チャット読み上げ・伝聞の手がかりの全編検索、(e) 異常に長いセグメント（15秒以上）の個別確認、を行った。音声分割ファイルは `.scratch/video-work/chunks/yt-<videoId>/` に全件保存されていることも確認した（Ct4vOdh8ma4 は7分割、他3件は各5分割）。

### 2.1 yt-Ct4vOdh8ma4「I'm learning VUEEEEEEEE」（2023-05-05、約173分）

- 書き起こし: `.scratch/video-transcripts/yt-Ct4vOdh8ma4.json`（セグメント2,540件、音声 10,400.1秒、セグメント被覆は 0:00:00〜2:53:20）。
- 全編の区間確認: 10分ごとの全18区間すべてに発話セグメントがあり（各区間46〜221件）、いずれも本人がコーディングしながら一人称で語り、視聴者チャットに応答する単独配信の形式で一貫する。無音ギャップは最大でも14.1秒（0:59:11〜0:59:25、思考中の間）で、12秒以上のギャップはこの1か所のみ。
- 他話者の手がかり: 強い手がかり（ゲスト紹介・他者の自己紹介等）は全編で **0件**。「Discord」は本人が自分の Discord を案内する文脈のみ。2:02付近の猫の乱入は音声の話者ではない（従来記録どおり）。
- **話者を確認した範囲（例外1か所）**: 1:40:22〜1:41:59 の97秒は、セグメントが1件（“Talk to my C-cells.”）しかなく、直前の1:39:50〜1:40:15 に本人が「2分休む（back in two minutes）」と繰り返し宣言している区間と重なるため、**発話の同定ができない休憩区間**として扱う。他の話者の発話もこの区間には確認されない。1:41:59 以降は同じ本人の単独の語りが再開する。
- 結論: **休憩区間（1:40:22〜1:41:59）を除く全編 0:00:00〜2:53:20 で、話者は Matt Pocock 本人の単独配信と確認した。他の話者の音声は全編に無い。**

### 2.2 yt-ttUbH_JAHFI「ENDING EVERY TYPESCRIPT DEBATE in 90 minutes」（2023-02-28、約117分）

- 書き起こし: `.scratch/video-transcripts/yt-ttUbH_JAHFI.json`（セグメント1,867件、音声 7,039.8秒、被覆 0:00:07〜1:57:20）。
- 全編の区間確認: 10分ごとの全12区間すべてに発話があり（各区間101〜224件）、最大ギャップは6.7秒。本人が「TypeScript 最高裁判所」の裁判官役を一人で演じ、論題ごとに一人称で判決を下す形式で全編一貫する。締めも本人の一人語り（“Court's adjourned.”）。
- 他話者の手がかり: 強い手がかりは全編で **0件**。Sebastian、Camilla、Hatted Gentleman 等の人名はチャット参加者の発言を本人が読み上げ・言及するもので、音声の話者ではない。0:19:15 と 0:26:51 の Daniel Rosenwasser への言及は、本人が過去の会話を伝聞で述べるものである。
- 結論: **全編 0:00:07〜1:57:20 の全区間で、話者は Matt Pocock 本人の単独配信と確認した（裁判官役の演出は本人の一人演じ）。他の話者の音声は全編に無い。**

### 2.3 yt-aKTSC4D1GL8「The NPM Library Speedrun - 90 minutes to build, CI, and publish」（2023-02-21、約114分）

- 書き起こし: `.scratch/video-transcripts/yt-aKTSC4D1GL8.json`（セグメント2,013件、音声 6,856.7秒、被覆 0:00:19〜1:54:17。冒頭0:00:00〜0:00:19 は発話なし＝開始処理の区間で、従来記録の「最初の配信が壊れて再開した」経緯に対応する）。
- 全編の区間確認: 10分ごとの全12区間すべてに発話があり（各区間64〜211件）、最大ギャップは6.9秒。本人がライブラリを構築しながら一人称で語り、チャットに応答する単独配信で一貫する。
- 他話者の手がかり: 強い手がかりは全編で **0件**。1:46:33 に「スパム電話がかかってきた」という趣旨の発言があるが、通話相手の音声は書き起こしのどこにも現れない。1:47:28〜1:48:16 の48秒セグメント（“How long?”）は、経過時間を確認する本人の発言の反復の間に待ち時間が挟まったもので、前後とも同一話者である。
- 結論: **全編 0:00:19〜1:54:17 の全区間で、話者は Matt Pocock 本人の単独配信と確認した。他の話者の音声は全編に無い。**

### 2.4 yt-HyqHhjKMnyE「Testing in TypeScript SUCKS - let's make it better」（2023-03-03、約106分）

- 書き起こし: `.scratch/video-transcripts/yt-HyqHhjKMnyE.json`（セグメント1,363件、音声 6,353.3秒、被覆 0:00:06〜1:45:52）。
- 全編の区間確認: 10分ごとの全11区間すべてに発話があり（各区間80〜191件）、最大ギャップは10.6秒。本人がテスト支援ライブラリを作りながら一人称で語り、チャットに応答する単独配信で一貫する。15秒以上の長いセグメントが38件あるが、いずれも作業中の沈黙・相づち（例: 0:45:36〜0:46:11 の “Mm.”）を挟む本人の発話であり、前後の文脈は同一話者である。
- 他話者の手がかり: 強い手がかりは全編で **0件**。1:42:03 の家族の発言への言及（「lasagna を作ると言っていた」という趣旨）は本人の伝聞であり、その人物の音声は現れない。チャット参加者への呼びかけ（“See you soon, Paul.” 等）も本人が読み手として述べるものである。
- 結論: **全編 0:00:06〜1:45:52 の全区間で、話者は Matt Pocock 本人の単独配信と確認した。他の話者の音声は全編に無い。**

**結論（第2項）: 4件とも、全編書き起こしが保存されており（所在は上記のとおり）、サンプリングでしか見ていなかった範囲を含め全編にわたって話者を確認した。4件すべて単独配信であり、司会・対談相手等の他の話者の音声は全編のどこにも無い。唯一の例外は 2.1 の休憩区間97秒で、そこは「発話なし（話者同定の対象外）」と記録するのが正確である。**

## 3. 「Matt Pocock AI」video 2 が言及する先行 worktrees 動画

### 3.1 言及の内容（音声で再確認）

対象: youtube-ai-UwdEMAs42MM「Using Claude Worktrees for INFINITE parallelization」（464秒、2026-02-23 公開）。書き起こし（`.scratch/video-transcripts/ytai-UwdEMAs42MM.txt`）の冒頭で、本人が “in the previous video, I was talking about work trees and parallelization” と述べ、続けて、今日組み込みたいプロセスは “which I shared in a previous previous video” と述べている。すなわち言及は2段で、(i) 直前の動画＝work trees と並列化を話した動画、(ii) さらに前の動画＝プロセス（Idea→PRD→イシュー群→自律エージェント→QA）を共有した動画、である。

### 3.2 同チャンネルの全動画一覧の再取得（2026-11-08、ブラウザ不使用）

チャンネル: Matt Pocock AI（UCnF0jICI79sRaWVzDYn0dfA、@MattPocockAI）。試した経路と結果:

| 経路 | 結果 |
|---|---|
| YouTube 公式 RSS（feeds/videos.xml?channel_id=UCnF0jICI79sRaWVzDYn0dfA） | 取得成功。エントリは **2件のみ**（WHt67PZjHtk、UwdEMAs42MM） |
| Invidious 公開インスタンス API（yt.chocolatemoo53.com の /api/v1/channels/<id>/videos） | 取得成功。**2件**。チャンネル本体 API の latestVideos も同2件 |
| 同インスタンスの shorts／streams 用エンドポイント | 取得成功。いずれも **空（0件）** |
| youtube.com チャンネルページの HTML（curl で取得し ytInitialData を抽出） | /videos の動画 ID は **2件のみ**（WHt67PZjHtk、UwdEMAs42MM） |
| 同インスタンスのチャンネル内検索（q=worktree） | ヒットは UwdEMAs42MM 本人のみ |
| yt-dlp | この環境ではコマンド自体が未導入（`yt-dlp: command not found`）のため未使用。上記の4経路で代替した |

- Videos 一覧の2件: WHt67PZjHtk「My Claude Code Process: Idea, PRD, Kanban, Ralph, QA」（324秒）と UwdEMAs42MM（464秒）。2026-11-06 実測（動画2・Shorts 0・配信0）と変わらない。
- 一覧外の動画1件の発見: チャンネルページ HTML には第3の ID `Yl7JzqqdHiA` が現れるが、これは Home タブの `channelVideoPlayerRenderer`（チャンネルトレーラー）であり、Invidious では `isListed=false`（限定公開）で、題名は「Why This Channel Exists」（77秒、説明文はチャンネルの紹介文）。Videos／Shorts／Streams のいずれの一覧にも含まれず、worktrees を主題とする動画ではない。
- 公開時刻の実測（公式 RSS）: UwdEMAs42MM は 2026-02-23T09:35:59Z、WHt67PZjHtk は同日 10:41:45Z で、**UwdEMAs42MM の方が約66分先に公開されている**。もう一方の動画 WHt67PZjHtk の書き起こし全編でも、並列化への言及は1か所（カンバンの未ブロックタスクを2エージェントで並列に処理できる、という趣旨）だけで、work trees／worktrees への言及は無い。

### 3.3 結論と残る留保

- **結論: 同チャンネル「Matt Pocock AI」の現行の全動画一覧（Videos 2件、Shorts 0件、Streams 0件。限定公開のチャンネルトレーラー1件を加えても3件）に、worktrees を主題とする先行動画は存在しない。** 2026-11-06 実測の留保は、再取得でも変わらなかった。
- 対応関係についての手がかり（同一視はしない）: 本体チャンネル @mattpocockuk には、2026-02-21 公開の「I'm using claude --worktree for everything now」（yt-yv8VZpov8bk）があり、冒頭で worktree とエージェントの並列実行に言及する。公開順では UwdEMAs42MM（2月23日）より前で内容も言及と合うが、別チャンネルの動画であり、UwdEMAs42MM の言う “previous video” がこれを指すかは音声だけでは確定できない。また上記のとおり、WHt67PZjHtk は公開時刻が UwdEMAs42MM より後で worktrees に触れていないため、「previous video」の単純な対応にはならず、「previous previous video」（プロセス共有の動画）との対応も、公開順どおりなら WHt67PZjHtk はむしろ後に公開されているというねじれが残る（収録順と公開順が異なる可能性は否定できない）。
- したがって、従来の留保（対応関係は音声だけでは確定できない）は維持するのが正確であり、本項で新たに確定したのは「同チャンネル一覧に該当動画が無いこと」と「公開時刻の前後関係」の2点である。

## 総括

1. 状態ファイルの未完了は duplicate 扱い1件のみで、話者確認の未実施残件は0件。
2. 100分超のサンプリング4件は、全編書き起こしで全区間の話者を確認し直した。4件とも全編を通じて本人の単独配信であり、他の話者の音声はない（Ct4vOdh8ma4 の休憩97秒のみ発話同定の対象外）。
3. 「Matt Pocock AI」の先行 worktrees 動画は、同チャンネルの現行一覧に存在しないことを、ブラウザを使わない4経路（公式 RSS、Invidious API、チャンネルページ HTML、チャンネル内検索）で再確認した。対応関係そのものは未確定のまま留保として残る。
