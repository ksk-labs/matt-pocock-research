# 深掘り調査：GitHub 主要リポジトリの精読と第三者出演の棚卸し

調査日: 2026-11-05。担当範囲は2つ。(1) GitHub アカウント mattpocock の公開リポジトリ全件の台帳化と主要リポジトリの README 精読、(2) 第三者媒体への出演・登壇の網羅的な棚卸し（未解決の問い oq-005 への回答）。情報源への登録（data/sources.json への統合）は別工程であり、本書と候補ファイルはその前段の成果物である。

## 1. GitHub リポジトリ

### 1.1 台帳の概要

2026-11-05 に GitHub API（/users/mattpocock/repos、全3ページ）で公開リポジトリ全件を取得した。実測は **225件**で、内訳は本人のリポジトリ170件、fork 55件、archived 4件。2026-11-04 の実測（225件）と一致する。

全件台帳は `.scratch/github-repos-ledger.json` に置く（各件: 名前、URL、説明文、スター数、fork 数、主要言語、fork/archived の別、作成日・更新日・最終プッシュ日、ライセンス、トピック。スター数降順）。本節のスター数はすべて 2026-11-05 の実測値である。

### 1.2 読んだ範囲と読んでいない範囲

- README を取得して精読したのは、スター上位と AI 関連を中心とする **28件**（1.3 節）。このうち fork の5件は、README が上流プロジェクトの内容であり本人の主張ではないことを明記して扱う。
- README の取得を試みたが存在しなかった（404）のは6件: ai-interviewer、ai-sdk-tips、esbuild-node、pkg-demo、total-typescript-monorepo、typescript-node。これらは説明文とメタデータのみで扱う（1.4 節の表に「README なし」と注記）。
- 残りのリポジトリは README を読んでいない。説明文とメタデータからの1行要約のみであり、設計上の主張までは踏み込まない（1.4 節）。

### 1.3 主要リポジトリの精読

#### AI エンジニアリング期（本人の主要作）

- **skills**（スター 313,530）: 「Skills For Real Engineers」。本人の .agents ディレクトリ由来のスキル集。エージェント開発の失敗様式を4つ挙げ、それぞれ対策のスキルを対応させる。(1) 要求とのずれには `/grill-me`、`/grill-with-docs` による「grilling（詰問）セッション」で要件を掘り下げる。(2) エージェントの冗長な出力には、GLOSSARY.md や ADR、DDD のユビキタス言語による「共有言語」で抑える。(3) コードが動かない問題には `/tdd`（red-green-refactor）と `/diagnosing-bugs` のフィードバックループ。(4) コードベースの泥団子化には、Ousterhout の deep modules の考え方に基づく `/improve-codebase-architecture` と `/to-spec`。設計上の主張は、プロセス全体を所有するフレームワーク（GSD、BMAD、Spec-Kit を名指しする）に対して「小さい・適応可能・組み合わせ可能」なスキルを置く点にある。スキルは user-invoked（編成役）と model-invoked（再利用可能な規律）に分類される。導入経路は Claude Code、Codex、Copilot、Gemini 向けプラグイン、または skills.sh。
- **sandcastle**（8,856）: AI コーディングエージェントを隔離されたサンドボックス内で編成（オーケストレーション）する TypeScript ライブラリ。`sandcastle.run()` でエージェントを実行し、ブランチ戦略に従って成果をコミットして本体へ戻す。実行基盤のプロバイダは、Bubblewrap（Linux）／Seatbelt（macOS）のネイティブ隔離、Docker／Podman、Daytona、E2B、Fly Sprites、Modal、Vercel などから選べる。ドキュメントは aihero.dev/sandcastle に置かれる。
- **dictionary-of-ai-coding**（5,365）: AI コーディングの専門用語を平易な英語で解説する辞書。README は dictionary/ 配下の個別ファイルから生成されている。用語の混乱は VC 資金に支えられた経済圏が作り出しているという主張を含む。AI Hero の AI Coding Dictionary と対応する内容。
- **evalite**（1,736）: LLM を使うアプリケーションの評価（eval）を TypeScript ネイティブに書ける、ローカルファーストのツール。ドキュメントは evalite.dev。
- **course-video-manager**（869）: 本人のコース動画の公開運用のための自作ツール。Turborepo／pnpm のモノレポ構成で、Drizzle による DB コアにパッケージ境界を強制し、Remotion でオーバーレイを描画する。同梱の CONTEXT.md は skills の README で「共有言語」の実例として引用されている。
- **ai-engineer-workshop-2026-project**（231）: AI 支援開発ワークショップの教材プロジェクト「Cadence」。mini-Udemy 型のコースプラットフォームを、React Router 7 の SSR、Drizzle／SQLite、Vitest で実装する。Claude Code の利用を前提とする。
- **ai-hero-cli**（149）: AI Hero のコース用リポジトリに事前導入される、演習のブラウザ／ランナー。
- **ai-hero-cli-archived**（44）: 初期の AI 実験 CLI（tsconfig の分析ツール hows-my-tsconfig 等を含む）。名前に archived を含むが、リポジトリの archived フラグは立っていない。
- **harness-claude-code-usage-repro**（36）: Vercel AI SDK の `@ai-sdk/harness-claude-code` において、最終ステップの finish-step の usage がターン全体の累積トークン数を報告してしまう不具合の最小再現リポジトリ。

#### TypeScript 期

- **ts-reset**（8,641）: 「TypeScript のための CSS リセット」。`JSON.parse` や `.json()` の戻り値を `any` ではなく `unknown` にし、`.filter(Boolean)` の型付けを直し、`array.includes` の引数の型を広げるなど、標準 API の型の粗さを一括で補正するライブラリ。
- **ts-error-translator**（2,456）: TypeScript のエラーメッセージを平易な英語に翻訳する VS Code 拡張。README 自体は簡素で、詳細は Total TypeScript のドキュメントへ誘導する構成。
- **zod-fetch**（697）: `createZodFetcher` により、Zod スキーマで検証する型安全かつ実行時安全な fetch を作る小さなライブラリ。

#### XState／Stately 期

- **xstate-catalogue**（835、archived）: プロ品質に設計された、そのまま差し込めるステートマシンのコレクション。
- **sextant**（178）: アプリケーションのフローを図に描き、生成されたコードとして実装するための GUI 開発ツール。
- **xstate-codegen**（254、archived）: コード生成により XState の型安全性を完全に担保するツール。現在は非推奨で、XState 本体の typegen へ統合された。
- **xstate-next-boilerplate**（137）: XState と Next.js のスターター。`useSelector` の性能を重視する。
- **graph-docs-cli**（118）: Markdown ドキュメントから知識グラフを構築し、依存関係の順に沿った学習経路としてドキュメントを辿れるようにする CLI。Stately 期の作。
- **redux-xstate-poc**（99、archived）: Redux の副作用を XState で管理する実験（`createXStateSlice`）。

#### その他（本人）

- **mattpocock**（670）: GitHub プロフィール用リポジトリ。README は実質的に AI Hero のバナーへのリンクのみ。
- **package-tools**（85）: tRPC、Zod、Effect、Next.js などの人気 npm パッケージが採用するツール群の参照リスト。
- **boilersuit**（31）: 初期の作。1つの JSON ファイルから Redux の boilerplate（selector、reducer、action、test）を生成する。
- **tsconfig-creator**（30）: README の本文が Turborepo スターターの定型文のままであり、リポジトリの実態と食い違う。記録上の注意点として残す。
- **slopwatch**（52）: README はタイトルのみで本文がない。

#### fork（README は上流プロジェクトの内容であり、本人の主張ではない）

- **agent-rules-books**（569、fork）: 古典的なソフトウェア工学の書籍から抽出した、Codex／Cursor／Claude Code 向けの AGENTS.md ルールとスキルの集積の fork。
- **node-DeepResearch**（92、fork）: Jina AI による、答えに辿り着くまで検索・閲読・推論を反復するエージェントの fork。
- **chat**（54、fork）: Vercel Chat SDK の fork。
- **agent-browser**（41、fork）: Vercel Labs の AI エージェント向けヘッドレスブラウザ CLI の fork。
- **claude-code**（36、fork）: Anthropic の Claude Code の fork。

### 1.4 その他のリポジトリ（メタデータと説明文のみ、README 未精読）

スター数降順。説明文は GitHub の description をそのまま転記した（要約ではなく原典の転記である点に注意）。全件の詳細は `.scratch/github-repos-ledger.json` を参照。

| リポジトリ | スター | 言語 | 種別 | 説明文（GitHub の description、そのまま） |
|---|---:|---|---|---|
| total-typescript-monorepo | 367 | TypeScript | 本人、README なし | The home of all Matt's internal tooling |
| pkg-demo | 182 | TypeScript | 本人、README なし | （説明文なし） |
| ai-sdk-tips | 131 | TypeScript | 本人、README なし | （説明文なし） |
| typescript-node | 68 | TypeScript | 本人、README なし | （説明文なし） |
| ai-interviewer | 52 | TypeScript | 本人、README なし | （説明文なし） |
| esbuild-node | 52 | TypeScript | 本人、README なし | （説明文なし） |
| tt-package-demo | 50 | TypeScript | 本人 | （説明文なし） |
| use-fsm-reducer | 29 | TypeScript | 本人 | useReducer for state machine enthusiasts |
| turborepo-stately-demo | 28 | JavaScript | 本人 | （説明文なし） |
| make-route-map | 27 | TypeScript | 本人 | Type-safe routing for single-page-applications |
| xstate-sync-to-context | 27 | TypeScript | 本人 | （説明文なし） |
| total-typescript-monorepo-template | 26 | TypeScript | 本人 | （説明文なし） |
| poland-ai-talk | 23 | TypeScript | 本人 | （説明文なし） |
| xstate-test-playwright | 23 | TypeScript | 本人 | （説明文なし） |
| ai | 21 | - | fork | The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for buil |
| debates-stream | 21 | TypeScript | 本人 | （説明文なし） |
| matt-cli | 21 | TypeScript | 本人 | （説明文なし） |
| ralph-workshop-repo-001 | 19 | Shell | 本人 | （説明文なし） |
| react | 18 | - | fork | Cheatsheets for experienced React developers getting started with TypeScript |
| remix | 18 | - | fork | Build Better Websites. Create modern, resilient user experiences with web fundamentals. |
| mcp-server-from-prompts | 17 | TypeScript | 本人 | （説明文なし） |
| ralph-workshop-repo-002 | 17 | TypeScript | 本人 | （説明文なし） |
| rubix-cube | 16 | HTML | 本人 | （説明文なし） |
| total-typescript-cli | 16 | TypeScript | 本人 | （説明文なし） |
| markdown-streaming-demo | 15 | TypeScript | 本人 | （説明文なし） |
| neverthrow | 15 | TypeScript | fork | Type-Safe Errors for JS & TypeScript |
| workshops | 15 | TypeScript | 本人 | （説明文なし） |
| xstate-real-world-app | 15 | TypeScript | 本人 | （説明文なし） |
| figma-xstate-plugin | 13 | TypeScript | 本人 | （説明文なし） |
| xstate-stream-demo-app | 13 | TypeScript | 本人 | A full-stack app built with Next.js, XState, Typescript and GraphQL. |
| my-monorepo | 11 | JavaScript | 本人 | （説明文なし） |
| practice-cli | 11 | JavaScript | 本人 | （説明文なし） |
| website | 11 | - | fork | Repository for hono.dev |
| remotion | 10 | - | fork | 🎥      Make videos programmatically with React |
| bunchee | 9 | - | fork | Zero config bundler for ECMAScript and TypeScript packages |
| mise-en-place | 9 | TypeScript | 本人 | （説明文なし） |
| cohort-002-project | 8 | - | fork | （説明文なし） |
| full-stack-ui | 8 | TypeScript | 本人 | （説明文なし） |
| neverthrow-tutorial | 8 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-cut-down-to-chapters | 8 | TypeScript | 本人 | （説明文なし） |
| react-finland-talk | 8 | TypeScript | 本人 | （説明文なし） |
| use-stick-to-bottom | 8 | TypeScript | fork | A lightweight React Hook intended mainly for AI chat applications, for smoothly sticking to bottom of messages |
| create-t3-turbo-test | 7 | TypeScript | 本人 | （説明文なし） |
| total-typescript-helpers | 7 | TypeScript | 本人 | （説明文なし） |
| matt-product-boilerplate | 6 | TypeScript | 本人 | （説明文なし） |
| new-mattpocock | 6 | CSS | 本人 | （説明文なし） |
| react-day-berlin-react-types | 6 | TypeScript | 本人 | （説明文なし） |
| resumable-stream | 6 | TypeScript | fork | Stream resumption for web streams |
| xstate-sandpack-tutorials | 6 | TypeScript | 本人 | （説明文なし） |
| as-prop-perf-demo | 5 | TypeScript | 本人 | （説明文なし） |
| graphql-rest-contracts | 5 | JavaScript | 本人 | Use graphql as a schema language to define a REST API |
| pro-essentials-cut-down | 5 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-01 | 5 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-05 | 5 | TypeScript | 本人 | （説明文なし） |
| TypeScript-Website | 5 | - | fork | The Website and web infrastructure for learning TypeScript |
| TypeScript-wiki | 5 | - | fork | A repository to make changes to the TypeScript Wiki on GitHub |
| video-ideas | 5 | TypeScript | 本人 | （説明文なし） |
| xstate-command-palette | 5 | TypeScript | 本人 | （説明文なし） |
| ai-sdk-cache | 4 | - | 本人 | （説明文なし） |
| fetch-super-headers | 4 | - | fork | A drop-in replacement for JavaScript `Headers` with type-safe access |
| gql-tada-testing | 4 | TypeScript | 本人 | （説明文なし） |
| project-references-demo | 4 | TypeScript | 本人 | （説明文なし） |
| svelte | 4 | - | fork | Cybernetically enhanced web apps |
| testing-workshop | 4 | - | fork | A workshop for learning how to test JavaScript applications |
| total-typescript-book-045 | 4 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-095 | 4 | TypeScript | 本人 | （説明文なし） |
| vscode-day-talk | 4 | TypeScript | 本人 | （説明文なし） |
| XState-React | 4 | - | fork | adding XState to an app built with create-react-app |
| awesome_xstate | 3 | - | fork | Everything awesome about XState |
| cal.com | 3 | TypeScript | fork | Scheduling infrastructure for absolutely everyone. |
| cohort-005-project-fork-2 | 3 | TypeScript | 本人 | （説明文なし） |
| create-t3-app | 3 | - | fork | The best way to start a full-stack, typesafe Next.js app  |
| cypress-job-search | 3 | JavaScript | 本人 | A simple web scraper built with Cypress and json-server |
| cypress-xstate-demo | 3 | TypeScript | 本人 | （説明文なし） |
| DefinitelyTyped | 3 | - | fork | The repository for high quality TypeScript type definitions. |
| obs-stinger | 3 | TypeScript | 本人 | （説明文なし） |
| partykit | 3 | - | fork | Everything's better with friends.  |
| pro-essentials-workshop-020 | 3 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-085 | 3 | TypeScript | 本人 | （説明文なし） |
| products | 3 | - | fork | 🎧  Skill Recordings products and core-libs |
| total-typescript-book-005 | 3 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-010 | 3 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-060 | 3 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-085 | 3 | TypeScript | 本人 | （説明文なし） |
| tt-upgrader | 3 | TypeScript | 本人 | （説明文なし） |
| turborepo | 3 | - | fork | The High-performance Build System for JavaScript & TypeScript Codebases |
| voicehacker | 3 | JavaScript | 本人 | （説明文なし） |
| wordpress-react-simplified | 3 | JavaScript | 本人 | The simplest imaginable implementation of React with Wordpress. No external dependencies, just the PHP passing |
| workers-sdk | 3 | - | fork | ⛅️ Home to Wrangler, the CLI for Cloudflare Workers® |
| xstate-inspect-storybook-example | 3 | JavaScript | 本人 | （説明文なし） |
| create-t3-turbo | 2 | - | fork | Clean and simple starter repo using the T3 Stack along with Expo React Native |
| currencycloud-js | 2 | - | fork | （説明文なし） |
| day-tracker-typescript | 2 | TypeScript | 本人 | An example app built with typescript, gatsby, redux, react, styled-components. |
| github-issue-templates | 2 | - | fork | :symbols: A collection of GitHub issue and pull request templates |
| jazz-chord-finder | 2 | JavaScript | 本人 | A simple app to find jazz chords on the guitar, made with React, d3.js and SVG |
| kelvin-chat | 2 | TypeScript | 本人 | （説明文なし） |
| multi-step-form | 2 | TypeScript | 本人 | （説明文なし） |
| node-react-mysql-spa | 2 | JavaScript | 本人 | A template for a single-page app powered by node, react and webpack that interfaces with a mysql database. |
| pro-essentials-workshop-010 | 2 | CSS | 本人 | （説明文なし） |
| pro-essentials-workshop-015 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-016.5 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-018 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-028 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-030 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-032 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-040 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-045 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-050 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-060 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-065 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-080 | 2 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-083 | 2 | TypeScript | 本人 | （説明文なし） |
| query | 2 | - | fork | 🤖 Powerful asynchronous state management, server-state utilities and data fetching for TS/JS, React, Solid, Sv |
| react-1 | 2 | - | fork | An implementation of GitHub's Primer Design System using React |
| react-boilerplate | 2 | JavaScript | fork | React boilerplate, with extra support for boilersuit |
| react-typescript-boilerplate | 2 | JavaScript | 本人 | （説明文なし） |
| react-typescript-tutorial-02 | 2 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-03 | 2 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-04 | 2 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-06 | 2 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-07 | 2 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-08 | 2 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-09 | 2 | TypeScript | 本人 | （説明文なし） |
| storybook-components | 2 | JavaScript | 本人 | A compendium of React components using Storybook |
| string-ts | 2 | - | fork | Strongly typed string functions |
| templates | 2 | - | fork | Templates for Intility developers. |
| total-typescript-book-015 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-016.5 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-018 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-020 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-028 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-030 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-032 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-040 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-050 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-065 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-080 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-082 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-083 | 2 | TypeScript | 本人 | （説明文なし） |
| total-typescript-book-090 | 2 | TypeScript | 本人 | （説明文なし） |
| trpc | 2 | - | fork | 🧙‍♀️  Move Fast and Break Nothing. End-to-end typesafe APIs made easy.  |
| turbo-ignore-demo | 2 | JavaScript | 本人 | （説明文なし） |
| twoslash-1 | 2 | - | fork | Markup for generating rich type information in your documentations ahead of time. |
| vscode-twoslash-queries | 2 | - | fork | VS Code extension which adds support for twoslash queries into typescript projects |
| vscode-xstate | 2 | - | 本人 | （説明文なし） |
| xstate | 2 | TypeScript | fork | State machines and statecharts for the modern web. |
| xstate-form-test | 2 | TypeScript | 本人 | （説明文なし） |
| accentlab | 1 | PHP | 本人 | AccentLab: The Ultimate Accent-Learning Platform (work in progress) |
| actions-pr-merge-check | 1 | TypeScript | 本人 | （説明文なし） |
| andrebatista.dev | 1 | TypeScript | 本人 | （説明文なし） |
| aws-serverless-mongo-api | 1 | JavaScript | 本人 | An authorised Rest API created with Node, Serverless and MongoDB |
| boilersuit-raw | 1 | - | 本人 | （説明文なし） |
| bubble-sort | 1 | JavaScript | 本人 | （説明文なし） |
| canarycare | 1 | TypeScript | archived | AngularJS build of front-page of site |
| cdk-recipes | 1 | TypeScript | 本人 | （説明文なし） |
| chess-opening-learner | 1 | TypeScript | 本人 | （説明文なし） |
| crackapack | 1 | JavaScript | 本人 | A booster-opening simulation for the Magic: The Gathering community |
| default_setup | 1 | JavaScript | 本人 | My default setup for new apps. Runs React, Webpack, Jest, Enzyme, and the Airbnb eslint setup. |
| docs-1 | 1 | - | fork | 📄 Documentation for Vue 3 |
| foxginger | 1 | PHP | 本人 | A sample wordpress site for an Indian Takeaway restaurant. |
| frauleinlouise-static | 1 | HTML | 本人 | （説明文なし） |
| freelancer | 1 | PHP | 本人 | A Wordpress theme for freelancers to display their portfolios. |
| gatsby-pomodoro | 1 | JavaScript | 本人 | A pomodoro app written in Gatsby - a React static site generator |
| gatsby-starter-netlify-cms | 1 | JavaScript | 本人 | （説明文なし） |
| gatsby-starter-storybook-mdx | 1 | JavaScript | 本人 | Gatsby starter with storybook and mdx |
| gatsby-test | 1 | JavaScript | 本人 | （説明文なし） |
| graphql-api | 1 | - | fork | GraphQL API for the conference. |
| history | 1 | - | fork | Manage session history with JavaScript |
| jsinspect | 1 | JavaScript | fork | Detect copy-pasted and structurally similar code |
| json-server-wrapper | 1 | JavaScript | 本人 | A simple React wrapper for the popular json-server module. |
| kendo-react-getting-started | 1 | - | fork | Used in the KendoReact documentation |
| kit-extension | 1 | - | fork | （説明文なし） |
| lambda-local-watch | 1 | JavaScript | 本人 | A local dev setup that watches your local lambda functions and executes them with SLS |
| louiseburfitt-new | 1 | JavaScript | 本人 | （説明文なし） |
| mtg-whats-that-do | 1 | JavaScript | fork | A tool for looking up multiple Magic: The Gathering cards in one view. |
| netlify-test | 1 | - | 本人 | （説明文なし） |
| offline-plugin | 1 | JavaScript | fork | Offline plugin  (ServiceWorker, AppCache) for webpack (https://webpack.js.org/) |
| one-coding-test | 1 | TypeScript | 本人 | （説明文なし） |
| pro-essentials-workshop-005 | 1 | TypeScript | 本人 | （説明文なし） |
| race-manager | 1 | JavaScript | 本人 | （説明文なし） |
| react-boilerplate-custom | 1 | JavaScript | 本人 | React boilerplate without immutable, and with several helper functions for managing redux state |
| react-typescript-tutorial-fake | 1 | TypeScript | 本人 | （説明文なし） |
| react-typescript-tutorial-helpers | 1 | TypeScript | 本人 | （説明文なし） |
| redux_default_app | 1 | JavaScript | 本人 | A default redux app with React / Jest / Enzyme and CSS Modules |
| solve-the-format | 1 | JavaScript | 本人 | An experimental project in Node, Express, GraphQL and React |
| storybook-addon-styled-component-theme | 1 | TypeScript | fork | storybook addon |
| tailwindcss-classnames | 1 | - | fork | Functional typed classnames for TailwindCSS |
| tailwindcss-intellisense | 1 | - | fork | Intelligent Tailwind CSS tooling for Visual Studio Code |
| twoslash | 1 | - | fork | You take some Shiki, add a hint of TypeScript compiler, and 🎉 incredible static code samples |
| ui_experiments | 1 | JavaScript | 本人 | （説明文なし） |
| voicehacker-accents | 1 | Java | 本人 | An app for learning phonetics in the British accent. |
| vscode-graphql | 1 | - | fork | VSCode GraphQL extension (autocompletion, go-to definition, syntax highlighting) |
| xstate-inspect-cli | 1 | JavaScript | 本人 | （説明文なし） |
| xstate-inspect-repro | 1 | JavaScript | 本人 | （説明文なし） |
| xstate-test-demo | 1 | - | fork | Demo React project for model-based testing with @xstate/test |
| xstate-tutorial | 1 | - | 本人 | （説明文なし） |
| cohort-005-project-fork-3 | 0 | TypeScript | 本人 | （説明文なし） |

## 2. 第三者出演の棚卸し（oq-005）

### 2.1 検索の経路

既知の3件（2.4 節）を出発点に、次の経路で繰り返し探した。(a) 本人の各チャンネル（AI Hero、Total TypeScript、mattpocock.com）の掲載、(b) 番組側の公式エピソード一覧・アーカイブ（PodRocket のタグ別アーカイブ等）、(c) 検索エンジンによる媒体名・番組名を変えた検索、(d) ポッドキャスト配信サービス（Apple Podcasts、Spotify、Transistor、Podtail、Listen Notes、Everand 等）のエピソード記録、(e) カンファレンス主催側の登壇者・スケジュールページ（GitNation、AI Engineer、revo.js、React Finland 等）、(f) 書き起こし（トランスクリプト）の公開ページ。実在は原則として番組・主催側の公式ページか書き起こしで確認し、確認できなかったものは 2.5 節に分離した。

確認済みは新規24件、既知の登録済み3件と合わせて27件である。ただし、これは「今回の検索経路で到達できた範囲」の棚卸しであり、網羅の完全性までは保証しない。出演の追加発見は月次追跡の対象とする。

格付けの扱い: 候補ファイル（`.scratch/third-party-candidates.json`）では、本人が直接語る媒体（インタビュー、登壇の記録）についても、候補段階では一律で格付け2とした。動画については、README の動画特則により「本人が話していることが音声で確認できれば発言内容は格付け1になりうる」が、音声確認は動画調査側の工程であり、本棚卸しでは行っていないためである。

### 2.2 確認済み（新規、日付確定）

| 媒体 | タイトル | 日付 | 形態 | 確認方法 |
|---|---|---|---|---|
| PodRocket（LogRocket） | XState and Stately with Matt Pocock | 2022-05-04 | 音声 | 番組公式のタグ別アーカイブ（[typescript タグ 2ページ目](https://podrocket.logrocket.com/tags/typescript?page=2)）。個別エピソードの URL は未取得 |
| React Advanced 2022（GitNation） | TypeScript and React: Secrets of a Happy Marriage | 2022-10-24 | 登壇 | 主催 GitNation の公式講演ページ（[gitnation.com](https://gitnation.com/contents/typescript-and-react-secrets-of-a-happy-marriage)）に、登壇者 Matt Pocock、21分、日付「24 Oct, 2022」と明記され、「React Advanced 2022 で発表」と記されている（録画は Vimeo 761390679）。同会議は 2022-10-21（ロンドン現地）と 10-24（リモート）の開催であり、この日付はリモート日に対応する。2026-11-06 の未確認棚卸しで日付が確定したため、第2.3節から移動した |
| PodRocket（LogRocket） | Zod with Matt Pocock | 2023-01-17 | 音声 | 番組公式のタグ別アーカイブ（[typescript タグ 1ページ目](https://podrocket.logrocket.com/tags/typescript?page=1)）。2023-07-04 に再放送回（Repeat）として再配信されているが、同一回の再配信として扱い1件に数える |
| This Month in React（Reactiflux） | Office Hours with Matt Pocock and MapleLeaf | 2023-01-11 | 音声 | 番組公式エピソードページ（[Transistor](https://tmir.transistor.fm/episodes/office-hours-with-matt-pocock-and-mapleleaf)、[Spotify](https://creators.spotify.com/pod/profile/reactiflux/episodes/Office-Hours-with-Matt-Pocock-and-MapleLeaf-e1tbtv8)） |
| Unfiltered Build | Ep. 19: Grab your cloak and wand its TypeScript Wizardry time with Matt Pocock | 2023-02-06 | 音声 | 番組公式エピソードページ（[podcast.unfilteredbuild.com](https://podcast.unfilteredbuild.com/episodes/ep19-typescript-wizardry-matt-pocock/)） |
| This Month in React（Reactiflux） | This Month In React – March 2023 | 2023-04-04 | 音声 | 番組公式のエピソード一覧（[Transistor](https://tmir.transistor.fm/episodes?page=2&per=20)）。通常ホストの代役として Pocock が参加した回 |
| PodRocket（LogRocket） | Matt Pocock answers your TypeScript questions | 2023-07-31 | 音声 | 書き起こしの公開ファイル（[Fireside](https://assets.fireside.fm/file/fireside-images-2024/podcasts/transcripts/3/3911462c-bca2-48c2-9103-610ba304c673/episodes/5/5ad0d6a2-8f2a-40c6-80ca-01aa48508f1a/transcript.txt)）。2023-08-11 の roundup 回でも抜粋が再利用されている（下記） |
| PodRocket（LogRocket） | Matt Pocock, Minko Gechev, and next-gen React | 2023-08-11 | 音声 | 番組公式のタグ別アーカイブ。複数ゲストの発言を再編集した roundup 回であり、Pocock の発言は 2023-07-31 回の抜粋の再利用 |
| Whiskey Web and Whatnot | Ep. 102: TypeScript, React, and API Issues with Matt Pocock | 2023-08-02 | 音声 | 番組公式エピソードページ（[whiskey.fm](https://whiskey.fm/typescript-react-and-api-issues-with-matt-pocock)）と書き起こし。日付は配信サービス側の表示が 8月2〜3日で揺れるため、8月2日を採用し留保とする |
| House of Code（Cory House） | Creating a TypeScript Course with $2.5 Million in Sales with Matt Pocock | 2024-10-23 | 音声 | 配信プラットフォーム Podtail のエピソードページ（[podtail.com](https://podtail.com/fi/podcast/house-of-code/creating-a-typescript-course-with-2-5-million-in-s/)）の Additional Details に「Published: 2024-10-23」と表示されている。これは番組の配信フィード（RSS）の公開日時を転記したものであり、Listen Notes の番組ページの「全6回、2024-10-23 開始」とも整合する。番組自身の書き起こしページ（[Captivate](https://transcripts.captivate.fm/transcript/3b0bf4d0-9731-4bdf-b7d8-e15f31caa469/index.html)）には日付表示が無く、確定根拠は配信フィードの日付表示である。2026-11-06 の未確認棚卸しで日付が確定したため、第2.3節から移動した |
| ConTejas Code（Tejas Kumar） | Matt Pocock: How to Maximize Success with TypeScript and Career | 2024-11-18 | 音声 | 番組公式エピソードページ（[Acast](https://shows.acast.com/contejas-code/episodes/matt-pocock-total-typescript)） |
| JavaScript Jabber | JSJ 660: TypeScript Success: Integration, Type Checking, and Generics | 2024-12-03 | 音声 | 運営元 Top End Devs の公式エピソード一覧（[topenddevs.com](https://topenddevs.com/podcasts/javascript-jabber?p=489&page=5)） |
| React Finland 2021 | Make legacy code delightful with statecharts | 2021-09-01 | 登壇 | カンファレンス公式の登壇者ページ（[react-finland.fi](https://react-finland.fi/2021/speakers/)）と GitNation の人物ページ（[gitnation.com](https://gitnation.com/person/matt_pocock)） |
| React Day Berlin 2023 | React's Most Useful Types | 2023-12-12 | 登壇（リモート） | GitNation の講演ページ（[gitnation.com](https://gitnation.com/contents/typescript-tricks-for-building-better-react-apps)。同ページに React Day Berlin 2023 での発表と明記、Vimeo 888245373） |
| revo.js 2023 | There Is No Such Thing as a 'Generic' | 2023-10 | 登壇 | カンファレンス公式の登壇者ページ（[revojs.ro](https://revojs.ro/2023/speakers/matt-pocock/)）。開催地は Timișoara |
| AI Engineer Europe（London） | It Ain't Broke: Why Software Fundamentals Matter More Than Ever（基調講演） | 2026-04 | 登壇（動画） | AI Engineer 公式チャンネルの動画（[YouTube](https://www.youtube.com/watch?v=v4F1gFy-hqg)）。Pocock 本人は Pragmatic Engineer の対談の中で、この London の講演を「Software Fundamentals Still Matter」と呼んでいる（題名表記の揺れとして併記する） |
| AI Engineer（ワークショップ） | Full Walkthrough: Workflow for AI Coding | 2026-04-24（動画公開日） | 登壇（動画） | AI Engineer 公式の講演ページ（[ai.engineer](https://ai.engineer/talks/-QFHIoCo-Ko)、96分）。どの回（edition）のワークショップかの特定は未了 |
| AI Engineer World's Fair 2026 | Building Great Agent Skills: The Missing Manual | 2026-06-30 | 登壇（動画） | AI Engineer 公式の講演ページ（[ai.engineer](https://ai.engineer/talks/UNzCG3lw6O0)）。本人は家庭の事情で現地に参加できず、収録した講演が使われた |
| AI Engineer Paris 2026 | Fixing the PR Bottleneck | 2026-09-26（ページ上の公開日） | 登壇（動画） | AI Engineer 公式の講演ページ（[ai.engineer](https://ai.engineer/talks/LlgiOCmFG_w)）。Coding Agents & Software Factories トラック |
| React Advanced London 2026 | Why Software Fundamentals Still Matter／Matt Pocock's Q&A | 2026-10-23 | 登壇（現地） | カンファレンス公式スケジュール（[reactadvanced.com](https://reactadvanced.com/schedule-offline)）。講演と Q&A の2枠。同一枠が併催の TechLead Conf 2026 側にも掲載されているが、出演としては1件と数える |
| David Ondrej（YouTube） | Matt Pocock's Agentic Engineering Workflow (just copy him) | 2026-06-18 | 動画（対談） | 動画ページを直接確認（[YouTube](https://www.youtube.com/watch?v=nQwJVHCtDDY)。「David Ondrej x Matt Pocock podcast」と説明される）。日付は第三者の書き起こしリポジトリ由来であり、留保とする |

### 2.3 確認済み（新規、日付に留保あり）

実在と本人の出演は確認できたが、日付を確定できなかったもの。日付を推測で埋めることはしない。

| 媒体 | タイトル | 日付 | 形態 | 確認方法と留保 |
|---|---|---|---|---|
| Badass.dev（Joel Hooks） | How we Shipped Total Typescript with Matt Pocock | 未確定 | 音声／記事 | 本人サイトのページ（[badass.dev](https://badass.dev/creating-total-typescript-with-matt-pocock)）で書き起こし全文を確認。ページに日付の表示がなく、内容からは Total TypeScript の出荷前後の時期としか絞れない。2026-11-06 の未確認棚卸しで再確認した: 記事ページと記事一覧（badass.dev/articles）のいずれにも日付の表示は無く、ポッドキャスト配信プラットフォーム側への掲載も検索で見つからなかった（記事形式のみの公開とみられる）。絞り込みの材料として、同一サイトの関連記事によれば Total TypeScript の pre-release ローンチは2022年12月であり、公開はそれ以降としか言えない。公式表示に日付が無いため留保を継続する。2026-11-08 の回収で公式ページ全文を再取得し「2022」「2023」「Published」を検索したが、日付文字列は現れなかった（試した経路: 公式ページ全文取得×2回、一覧ページ、配信プラットフォーム検索）。留保を継続する |
| Epic Web Dev（Kent C. Dodds） | The Magic of TypeScript with Matt Pocock | 未確定（2023-10 頃とみられる） | 動画／記事（専門家インタビュー） | 公式ページ（[epicweb.dev](https://www.epicweb.dev/bonuses/interviews-with-experts/the-magic-of-typescript-with-matt-pocock)）で書き起こしを確認。日付は取得時のメタ情報からの推定にとどまる。2026-11-06 の未確認棚卸しで再確認した: 公式ページの全文と「Interviews with Experts」一覧ページのいずれにも日付の表示は無い。検索インデックス上のメタ情報では最終更新が2023年10月頃と示され従来の推定と一致するが、これは推定の裏付けにとどまり、公式の日付表示は得られなかった。留保を継続する。2026-11-08 の回収で公式ページ全文を再取得し「2022」「2023」「October」を検索したが、日付文字列は現れなかった。留保を継続する |
| egghead.io | Building Stateful UI Applications with Matt Pocock（コース「Expert React State Management Expert Interviews」内、聞き手 Joel Hooks） | 未確定（XState 期の収録とみられる） | 動画（レッスン） | 収録レッスンの一覧を持つ Class Central のコースページ（[classcentral.com](https://www.classcentral.com/course/egghead-io-expert-react-state-management-expert-interviews-118094)）で確認。egghead.io 側の直接 URL と公開日は未取得。2026-11-06 の未確認棚卸しで再確認した: Class Central のコースページではレッスン一覧に本回が含まれることの確認にとどまり、日付の表示は無い。検索でも egghead.io 側の公開日表示には到達できなかった。公式表示に日付が無いため留保を継続する。2026-11-08 の回収でも egghead.io 側の直接ページには到達できず、Class Central のコースページを再取得してレッスンの収録のみ再確認した（日付表示なし）。留保を継続する |

### 2.4 既知・登録済み（出発点の3件）

いずれも data/sources.json に登録済みであり、本棚卸しの対象外として再掲する。

| 媒体 | タイトル | 日付 | 形態 |
|---|---|---|---|
| The Pragmatic Engineer | AI Skills with Matt Pocock | 2026-09（ポッドキャスト版は Apple Podcasts で 2026-09-17） | 記事／音声 |
| Unhandled Exception Podcast | ep.88 | 2026-07-31 | 音声 |
| The Developer's Journey | ep.4: Imposter Syndrome is Lying to You | 2025-08-04 | 音声（[Acast](https://shows.acast.com/the-developers-journey/episodes/developers-journey-episode-4-matt-pocock)） |

### 2.5 未確認の候補（2026-11-06 の未確認棚卸しで全件決着）

当初は未確認として分離した3件である。2026-11-06 に主催・番組・運営側の公式表示で照合し、全件が決着したため、候補としての扱いは終了した。

- **Remix Conf 2022 での登壇 → 否定が確定し、候補から除外した**: 主催（Remix チーム）公式の開催後まとめ（remix.kit.com の Remix Conf 2022 まとめ）が、同会議（ユタ開催）の全登壇者を列挙している。本編17講演、バックアップ登壇者3名、B-Side Talks 5件のいずれにも Matt Pocock は含まれない（なお同会議のステートマシン講演「State Machines On The Edge」は Erik Rasmussen のものである）。欧州版 Remix Conf Europe 2022 の公式登壇者ページ（GitNation、全15名）にも名前は無い。本人の発言とも整合する: Badass.dev の対談書き起こしで本人は RemixConf を「初めて参加したカンファレンス」と述べており、PodRocket「Zod with Matt Pocock」の書き起こしでも参加者としての言及にとどまる。したがって正式な登壇は無く、参加者として参加したのみである。
- **AI Engineer Europe 2026 の Day 1 セッション「Why DDD and TDD matter more than ever against AI generated slop」 → 実在は確定したが、既登録キーノートと同一講演の別タイトルであり、独立セッションではない**: 主催公式スケジュール（ai.engineer/europe/schedule）では、2026-04-09（Day 1）の Pocock の枠は 17:20 のキーノート「It Ain't Broke: Why Software Fundamentals Matter More Than Ever」（第2.2節、情報源 third-party-aie-europe-2026-keynote）のみであり、同タイトルの独立セッションは存在しない。主催公式 YouTube チャンネルの Day 1 配信の説明欄では、チャプター 08:29:42 の区間がこのタイトルで題されているが、同説明欄の当日のスケジュール表で 5:20pm の枠は「It Ain't Broke」であり、配信開始時刻に 8時間29分を加えると約17:23 となりキーノート枠と一致する。つまりこのタイトルは、同じキーノートに対する公式配信チャプター上の別タイトルである。第三者のセッション分析が記録した Day 1 セッションは本キーノートと同一物であり、別件として数えず、新規の情報源登録もしない（該当情報源のメモへ注記した）。
- **React Finland の登壇者ページにある「Introducing state machines and statecharts」 → Pocock の講演ではないことが確定し、除外した**: React Finland 2021 公式登壇者ページでは、この講演（2021-09-01）は英国出身でアイルランド在住のデザイナーのプロフィールの直下に掲載され、スライドのリンク先は noti.st である。これは Laura Kalbag のプロフィールであり、Kalbag 本人のスライドページにも「React Finland（2021年9月、ヘルシンキ）での発表 by Laura Kalbag」と明記されている（講演の書き起こし内では Farzad と Matt の講演に別人として言及がある）。Full Stack Europe 2023 の公式登壇者ページでも同名講演は Kalbag の講演として掲載されている。同ページでの Pocock の講演は「Make legacy code delightful with statecharts」（第2.2節で登録済み）のみである。

### 2.6 除外したもの

- 検索で同姓同名の別人（英国 South Western Railway の programme director である Matt Pocock）に関する情報が混入するが、別人として除外した。
- 2026-10-02 の Lauren Tan とのライブ配信は、本人のチャンネル側が主催する形式であり、第三者出演には数えない（本人チャンネルの調査側で扱う）。

### 2.7 残る留保

- 2.2・2.3 の各件は `.scratch/third-party-candidates.json` に情報源登録候補として書き出した。data/sources.json への統合（ID の確定、既存登録との重複排除、時系列への反映）は別工程で行う。
- 動画の出演については音声での発言確認を行っていない。格付け1への格上げ可否は動画調査側の音声確認を待つ。
- 日付に留保のあった5件（2.3 節）のうち2件（React Advanced 2022、House of Code）は、2026-11-06 の未確認棚卸しで主催・配信側の公式表示により日付が確定したため 2.2 節へ移動し、情報源のメモの更新と時系列への追加を行った。残る3件（Badass.dev、Epic Web Dev、egghead.io）は、同日に公式表示を再確認したが日付の表示が無く、試した方法を各行に記録したうえで留保を継続する。
