# feature map（機能地図）

このファイルは生成物である。生成は `scripts/generate_feature_map.py` がリポジトリの構造と README・docs から機械的に行う。手で編集しない。
再生成: `python3 scripts/generate_feature_map.py`、照合のみ: 同スクリプトに `--check`。
生成が決定的であるため、コードベースが変化したら再生成して差分を確認する（変化駆動）。あわせて日次確認（lauren-tan-toolstack-freshness-daily）が`--check` で鮮度を点検する。

- 対象リポジトリ: matt-pocock-research
- 収録ファイル数: 93

## 主要機能（README の節見出し）

- 正本（source of truth）（所在: README.md）
- 構成（所在: README.md）
- 信頼性の格付け（定義の正はこの節）（所在: README.md）
- 範囲の要点（所在: README.md）
- 追跡（所在: README.md）
- 復元方法（所在: README.md）

## 機能の一覧（所在別）

### .github

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| actionlint.yaml | `.github/actionlint.yaml` | actionlint の設定。 |
| dependabot.yml | `.github/dependabot.yml` | Dependabot の設定 |
| checks.yml | `.github/workflows/checks.yml` | 検査ワークフロー |

### .pysa-models

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| models.pysa | `.pysa-models/models.pysa` | （説明の抽出対象外） |

### .scratch

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| github-chunk3-state.json | `.scratch/github-chunk3-state.json` | キー: batch_1, batch_2, chunk, criterion, enumerated_at, major_repos |
| github-repos-ledger.json | `.scratch/github-repos-ledger.json` | mattpocock の公開リポジトリ全件台帳。GitHub API /users/mattpocock/repos のページング全件取得で実測。スター降順。 |
| integrate-batch20-claims.py | `.scratch/integrate-batch20-claims.py` | （docstring なし） |
| integrate-batch20-ledger.py | `.scratch/integrate-batch20-ledger.py` | （docstring なし） |
| integrate-batch20-nov.py | `.scratch/integrate-batch20-nov.py` | （docstring なし） |
| integrate-batch20-sources.py | `.scratch/integrate-batch20-sources.py` | （docstring なし） |
| jul-browser-evidence-part1.md | `.scratch/jul-browser-evidence-part1.md` | X遡行 2026年7月 第1便（7月1〜10日）ブラウザ証拠ファイル |
| jul-browser-evidence-part2.md | `.scratch/jul-browser-evidence-part2.md` | 7月第2便 証拠ファイル（7月11〜20日） |
| jul-browser-evidence-part3.md | `.scratch/jul-browser-evidence-part3.md` | 7月第3便 証拠ファイル（7月21〜31日）＋補完便の確定件数 |
| annotation-rules.md | `.scratch/jul-integration/annotation-rules.md` | 7月分統合・注釈ルール（6月分統合バッチ15と同一の方式） |
| annotations-part1.json | `.scratch/jul-integration/annotations-part1.json` | キー: annotations, oos_judgments |
| annotations-part2.json | `.scratch/jul-integration/annotations-part2.json` | キー: annotations, oos_judgments |
| annotations-part3.json | `.scratch/jul-integration/annotations-part3.json` | キー: annotations, oos_judgments |
| assemble.py | `.scratch/jul-integration/assemble.py` | 統合（X 遡行2026年7月分）の組み立て。 |
| build_claims.py | `.scratch/jul-integration/build_claims.py` | docs/claims-audit.md の更新（統合バッチ16）: 既存主張の更新と #152〜#162 の追加、冒頭の履歴文の追記。 |
| build_docs.py | `.scratch/jul-integration/build_docs.py` | 統合バッチ16: 網羅表・未決事項・プロジェクト記録・状態ファイル2件の更新。 |
| build_timeline.py | `.scratch/jul-integration/build_timeline.py` | docs/timeline.md へ2026年7月分の項目を追加する（統合バッチ16）。 |
| excluded.json | `.scratch/jul-integration/excluded.json` | 配列（126件） |
| items-part1.json | `.scratch/jul-integration/items-part1.json` | 配列（323件） |
| items-part2.json | `.scratch/jul-integration/items-part2.json` | 配列（298件） |
| items-part3.json | `.scratch/jul-integration/items-part3.json` | 配列（262件） |
| items.json | `.scratch/jul-integration/items.json` | キー: items, repost_notes |
| overrides.json | `.scratch/jul-integration/overrides.json` | キー: 2072358017966694583, 2082808019465707746 |
| parse_evidence.py | `.scratch/jul-integration/parse_evidence.py` | 7月証拠ファイル3便をパースして items.json を作る。統合（2026年7月分）の作業用。 |
| snowflake_check.py | `.scratch/jul-integration/snowflake_check.py` | snowflake 由来の JST 日時と証拠記載（日・時刻）の照合（7月分）。 |
| build_claims.py | `.scratch/jun-integration/build_claims.py` | 統合バッチ15: docs/claims-audit.md の更新（既存主張の更新と #142〜#150 の追加、冒頭履歴の追記）。 |
| link-liveness-2026-11-08.json | `.scratch/link-liveness-2026-11-08.json` | キー: generated_at, method, results, summary, target_files |
| link-liveness-2026-11-08.md | `.scratch/link-liveness-2026-11-08.md` | リンク途切れ点検（2026-11-08） |
| nov-browser-evidence-part1.md | `.scratch/nov-browser-evidence-part1.md` | X 遡行 2026年11月分 ブラウザ証拠 第1便（11月1日〜4日） |
| nov-browser-evidence-part2.md | `.scratch/nov-browser-evidence-part2.md` | X 遡行 2026年11月分 ブラウザ証拠 第2便（11月5日〜8日の検証と境界窓） |
| recovery-links-evidence-part1.md | `.scratch/recovery-links-evidence-part1.md` | 回収便証拠 第1弾：リンク未確認 1月・2月分42件の個別ページ確定（2026-11-08） |
| recovery-links-evidence-part2.md | `.scratch/recovery-links-evidence-part2.md` | 回収便証拠 第2弾：リンク・要旨未記録 4月26日・5月分42件の確定、10月の残件（2026-11-08） |
| recovery-oct-evidence-part3.md | `.scratch/recovery-oct-evidence-part3.md` | 回収便証拠 追補：10月10日・11日分のID確定（2026-11-08） |
| recovery-oct-evidence-part4.md | `.scratch/recovery-oct-evidence-part4.md` | 回収便証拠 追補2：10月 NOT FOUND 31件の再試行（2026-11-08） |
| recovery-oct-evidence-part5.md | `.scratch/recovery-oct-evidence-part5.md` | 回収便証拠 追補3（最終）：溢れ分のID指定確認と10月6日窓の再走査（2026-11-08） |
| survey-state.json | `.scratch/survey-state.json` | キー: deep_chunk1, foundation, inventory, next_chunks, next_retry, open_caveats |
| third-party-candidates.json | `.scratch/third-party-candidates.json` | 第三者出演の情報源登録候補（oq-005 棚卸し、2026-11-05）。data/sources.json への統合は別工程。本ファイルは候補の保持場所であり、統合時に ID と重複を照合すること。 |
| unconfirmed-github-web-2026-11-08.md | `.scratch/unconfirmed-github-web-2026-11-08.md` | 未確認解消（GitHub・ウェブ側）2026-11-08 |
| unconfirmed-video-2026-11-08.md | `.scratch/unconfirmed-video-2026-11-08.md` | 動画の話者確認の残件棚卸し（2026-11-08） |
| video-candidates.json | `.scratch/video-candidates.json` | キー: candidates, generated, note |
| video-survey-state.json | `.scratch/video-survey-state.json` | キー: method, project, scope, status_by_group, status_counts, survey |
| x-sweep-state.json | `.scratch/x-sweep-state.json` | キー: attempts, completed_through, confirmed_integrated, confirmed_integrated_note, correction, last_dispatch_at |

### data

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| github-ledger.jsonl | `data/github-ledger.jsonl` | （説明の抽出対象外） |
| sources.json | `data/sources.json` | Matt Pocock 調査の情報源一覧。このファイルが単一の正であり、時系列記録（docs/timeline.md）からは id で参照する。格付け（grade）の定義の正は README.md の「信頼性の格付け」。各エントリは実在を確 |
| web-ledger.jsonl | `data/web-ledger.jsonl` | （説明の抽出対象外） |
| x-ledger.jsonl | `data/x-ledger.jsonl` | （説明の抽出対象外） |

### docs

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| capture-conventions.md | `docs/capture-conventions.md` | 取得の共通規約（正本） |
| claims-audit.md | `docs/claims-audit.md` | 主張の監査：Matt Pocock 調査 |
| decision-record-template.md | `docs/decision-record-template.md` | 決定記録テンプレート |
| deep-aihero-articles.md | `docs/deep-aihero-articles.md` | 深掘り第1チャンク：AI Hero 記事の精読記録 |
| deep-aihero-dictionary-sandcastle.md | `docs/deep-aihero-dictionary-sandcastle.md` | 深掘り第1チャンク：AI Coding Dictionary と Sandcastle 文書の精読記録 |
| deep-aihero-skills.md | `docs/deep-aihero-skills.md` | 深掘り第1チャンク：AI Hero とスキルの精読記録 |
| deep-github-thirdparty.md | `docs/deep-github-thirdparty.md` | 深掘り調査：GitHub 主要リポジトリの精読と第三者出演の棚卸し |
| deep-skills-detail.md | `docs/deep-skills-detail.md` | 深掘り第1チャンク：mattpocock/skills と AI Hero スキルカタログの精読記録 |
| non-x-inventory.md | `docs/non-x-inventory.md` | X 以外の棚卸し：Matt Pocock 調査 |
| open-questions.md | `docs/open-questions.md` | 未解決の問い：Matt Pocock 調査 |
| project-record-template.md | `docs/project-record-template.md` | プロジェクト記録テンプレート |
| project-record.md | `docs/project-record.md` | プロジェクト記録：Matt Pocock 調査 |
| readme-template.md | `docs/readme-template.md` | <プロジェクト名> |
| release-qa-procedure.md | `docs/release-qa-procedure.md` | リリースと QA の自動化手順 |
| research-capture-template.md | `docs/research-capture-template.md` | 調査取得の雛形（research-capture-template） |
| research-report-template.md | `docs/research-report-template.md` | 調査レポートテンプレート |
| timeline.md | `docs/timeline.md` | 時系列記録：Matt Pocock |
| video-audio-survey.md | `docs/video-audio-survey.md` | 動画・音声の全件確認（話者特定つき） |
| x-coverage.md | `docs/x-coverage.md` | X 調査の網羅状態：Matt Pocock（@mattpocockuk） |
| x-sweep-procedure.md | `docs/x-sweep-procedure.md` | X 調査の手順（正本） |

### scripts

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| check-suppressions.sh | `scripts/check-suppressions.sh` | !/bin/sh |
| check_doc_accompaniment.py | `scripts/check_doc_accompaniment.py` | 差分連動の文書更新チェック（仕組みの変更に文書の同伴を求める機械検査）。 |
| check_line_counts.py | `scripts/check_line_counts.py` | ファイル行数の決定的チェック（読み手負荷の規約の機械検査）。 |
| check_x_ledger.py | `scripts/check_x_ledger.py` | 調査の台帳（JSONL）の検証。取得の共通規約（docs/capture-conventions.md）の |
| generate_feature_map.py | `scripts/generate_feature_map.py` | リポジトリの構造と README・docs から feature map（機能地図）を生成する。 |
| commit-msg | `scripts/hooks/commit-msg` | （説明の抽出対象外） |
| pre-commit | `scripts/hooks/pre-commit` | （説明の抽出対象外） |
| pre-push | `scripts/hooks/pre-push` | （説明の抽出対象外） |
| install-hooks.sh | `scripts/install-hooks.sh` | !/bin/sh |
| line-count-baseline.json | `scripts/line-count-baseline.json` | キー: exceptions, excluded, hard_cap, over_cap, soft_target, version |
| setup-env.sh | `scripts/setup-env.sh` | !/usr/bin/env bash |
| test_line_counts.py | `scripts/test_line_counts.py` | 行数チェック（scripts/check_line_counts.py）の恒常テスト。 |

### （ルート）

| 機能名 | 所在 | 説明 |
| --- | --- | --- |
| .editorconfig | `.editorconfig` | （説明の抽出対象外） |
| .env.example | `.env.example` | （説明の抽出対象外） |
| .gitignore | `.gitignore` | （説明の抽出対象外） |
| .gitleaksignore | `.gitleaksignore` | （説明の抽出対象外） |
| .pyre_configuration | `.pyre_configuration` | （説明の抽出対象外） |
| .python-version | `.python-version` | （説明の抽出対象外） |
| AGENTS.md | `AGENTS.md` | AGENTS.md（常駐命令）：Matt Pocock 調査 |
| CHANGELOG.md | `CHANGELOG.md` | 変更履歴 |
| README.md | `README.md` | matt-pocock-research |
| pyproject.toml | `pyproject.toml` | Python の標準ツール設定（ruff）。 |
| requirements.txt | `requirements.txt` | （説明の抽出対象外） |

## docs の見出し索引

- 取得の共通規約（正本）（所在: `docs/capture-conventions.md`）
- 主張の監査：Matt Pocock 調査（所在: `docs/claims-audit.md`）
- 決定記録テンプレート（所在: `docs/decision-record-template.md`）
- 深掘り第1チャンク：AI Hero 記事の精読記録（所在: `docs/deep-aihero-articles.md`）
- 深掘り第1チャンク：AI Coding Dictionary と Sandcastle 文書の精読記録（所在: `docs/deep-aihero-dictionary-sandcastle.md`）
- 深掘り第1チャンク：AI Hero とスキルの精読記録（所在: `docs/deep-aihero-skills.md`）
- 深掘り調査：GitHub 主要リポジトリの精読と第三者出演の棚卸し（所在: `docs/deep-github-thirdparty.md`）
- 深掘り第1チャンク：mattpocock/skills と AI Hero スキルカタログの精読記録（所在: `docs/deep-skills-detail.md`）
- X 以外の棚卸し：Matt Pocock 調査（所在: `docs/non-x-inventory.md`）
- 未解決の問い：Matt Pocock 調査（所在: `docs/open-questions.md`）
- プロジェクト記録テンプレート（所在: `docs/project-record-template.md`）
- プロジェクト記録：Matt Pocock 調査（所在: `docs/project-record.md`）
- <プロジェクト名>（所在: `docs/readme-template.md`）
- リリースと QA の自動化手順（所在: `docs/release-qa-procedure.md`）
- 調査取得の雛形（research-capture-template）（所在: `docs/research-capture-template.md`）
- 調査レポートテンプレート（所在: `docs/research-report-template.md`）
- 時系列記録：Matt Pocock（所在: `docs/timeline.md`）
- 動画・音声の全件確認（話者特定つき）（所在: `docs/video-audio-survey.md`）
- X 調査の網羅状態：Matt Pocock（@mattpocockuk）（所在: `docs/x-coverage.md`）
- X 調査の手順（正本）（所在: `docs/x-sweep-procedure.md`）
