# Contributing

Please read the [Code of Conduct](CODE_OF_CONDUCT.md) first. · [中文](#中文) · [日本語](#日本語)

## Scope

This list is for setups that one person, a home or office desktop user, or a small studio can build. Datacenter setups are out of scope. Used datacenter cards in a desktop PC are in scope. A setup is in scope only when it meets all of these conditions:

- The hardware costs $30,000 or less.
- It uses at most 4 machines. Budget is the main limit: a multi-machine setup, or a setup with more than 4 GPUs in total, is in scope when the hardware cost stays at $30,000 or less. Example: 2 machines with 4× RTX 3060 each (8 GPUs in total) are in scope when they stay under budget.
- It runs on ordinary home or office power: about 2 kW in total, from up to two ordinary outlets, with no special wiring. If you use two outlets, put them on separate circuits. One US 120 V / 15 A circuit gives about 1.44 kW continuous. One Japanese 100 V / 15 A outlet is rated at about 1.5 kW.
- It uses no rack, no SXM or HGX server board, no custom liquid-cooling loop and no server liquid cooling. A DIY SXM2-to-PCIe adapter build that fits in a desktop is in scope. A consumer GPU with a factory all-in-one (AIO) liquid cooler is in scope.
- It uses at most one desktop-class network switch.
- It uses no modded GPU. A modded GPU has changed hardware, for example changed memory. Examples are an RTX 4090D with 48GB memory and a CMP 170HX with changed memory. Recipes for modded GPUs that are already in the list stay until a later review. A stock GPU with a firmware or driver unlock is in scope, for example the gpu-unlock kernel module that removes the FP16 limit on Ampere cards. These recipes get the `gpu-unlock` tag.

A setup that fails one condition is out of scope, even when it costs less than $30,000. We record the price on the date that we add the recipe. When the price goes up later, we update only the price note (`hardware_cost_text`). We do not remove the recipe.

`python3 scripts/scope_rules.py` lists the recipes that fail the cost or hardware-type check. Reviewers check the machine count by reading the source. Add `⚠️超$30k` to `hardware_cost_text` when the price on the date of inclusion is over $30,000. This includes a lower bound computed from prices published on that date. Do not add the mark for a later price rise. Reviewers check power and the network switch by reading the source.

## Add a recipe
1. Easiest: open a **[Recipe submission](../../issues/new?template=recipe.yml)** issue. Or fork → branch → append to `data/recipes.json` (fields: `schema/recipe.schema.json`, template: `submit.html`).
2. `node scripts/validate.mjs` must pass (CI runs it on every PR).
3. When you add or change an `engine` value, run `python3 scripts/normalize_engines.py` and `python3 scripts/tag_recipes.py`. Then regenerate the READMEs and site pages: `python3 scripts/gen_all.py`. CI fails when a generated file is not up to date. Maintainers: after a data update, run `python3 scripts/gen_all.py --images` to also render the README charts and the site screenshots. CI does not check the image files.
4. Link the original source; for your own runs include the command and output.
5. No estimates, no invented values: unknown → `null`. Link and summarize, don't copy posts.
6. Source level: official / measured / claimed (see [docs/sources.md](docs/sources.md)). The relayed level applies only to recipes added before rule 7. Some authors test their own engine or recipe and do not meet the official conditions below. Such a result is measured only when the author publishes the raw benchmark data and the reproduction steps. If one of these is missing, use claimed. An llm-speed result (a signed run, a model page, an @llmspeed post or a blog median) is claimed, because it has no raw data for each run. It is measured only when a different original source publishes raw files for each run and the reproduction steps for the main value. A result from a single public run is measured only when the author is credible, for example an account with a real following, a long GitHub history or starred projects, maintainer status, or replies that confirm the run. If the author is not credible, use claimed, unless the result meets the raw-record rule that follows. A result is also measured, even when the author has no track record, when it consists of complete raw records that a tool wrote and that are protected by hashes or a pinned commit. A pinned commit counts in place of a hash manifest only if it is merged into the main line (for example a tag or release commit that is an ancestor of the default branch), or if the maintainer recomputed the digest of the raw files when fetching them and wrote it into the row. The head commit of an unmerged pull request never counts. Examples: a `strata bench run` folder (results.json, engine log excerpt and outputs.jsonl) with a SHA256SUMS file that covers the whole folder, or a folder pinned to a merged commit; a registry lab-run JSON at a merged commit, where the maintainer recomputes the sha256 of the JSON and it matches the digest in the recipe proof. A results.json alone, with no hashes and no qualifying pinned commit, is claimed. The raw-record rule applies to recipes added or changed from 2026-11-28, including the condition on pinned commits. Official also covers figures that a big lab publishes, and figures that an engine author or KOL publishes when the author has original work (for example their own engine, fork or recipe), a real following and public credibility (for example many followers, a starred project, a long GitHub history or maintainer status). The Strata author is one such engine author: figures that the Strata author publishes in Strata releases or notes are official. Figures that Strata users report follow the normal rules. Incomplete test data, or an author who is not credible (unless the raw-record rule above applies), gives claimed. The test data is incomplete when the source does not give, for example, the quant, the engine version, the test method or the number of simultaneous requests, or does not say whether the model fits fully in VRAM. Such a figure is claimed even when its author counts as official. Add such a recipe as claimed. Do not leave it out, as long as it meets the scope rules and rule 7. These two rules apply to recipes added or changed from 2026-11-26.
7. Use only an original source. The original source is the post, page, release note or issue from the person or team that ran the test. It must give the measured numbers. Do not use a relayed report (a repost, summary or article that quotes the result of a different person) as the source. If you find a relayed report, find the original source of the relayed report and link that source. If you cannot find an original source with measured numbers, do not add the recipe.
8. Inclusion focus (from 2026-10-27). Add these recipes first. First: a recipe for a new model or new hardware, in the first few weeks after launch. Second: a recipe for a non-mainstream combination. Examples are multi-GPU, multi-machine, AMD and Apple mixed, and budget builds. Merge a new result into an existing entry only when the tester, the machine, the model and the engine are all the same. The merged entry keeps the newest reliable value as its main value, with that date and source link, and lists older values and sources briefly in the notes. A routine repeat by a different tester (a new result for a model × engine × hardware combination that is already in the list) stays a separate entry. Do not merge it into another tester's entry. The inclusion focus above decides whether to add it. The scope rules and rule 7 apply to every recipe.
9. Agents: do not edit `data/hw_index.json` or `.claude/skills/` by hand. `python3 scripts/gen_all.py` writes them. Edit the skill only in `.agents/skills/`. A new download host must go into `data/trusted_domains.json` before the index can show it as a link. See [AGENTS.md](AGENTS.md).
10. Field rules. `tok_s` is the speed of one request at a time (single stream). A total over several requests at once goes in the notes, never in `tok_s`. When the source does not say how many requests ran at once, write `未写` (English text: `not stated`) in `concurrency`. `context` is the configured context limit, or `null`. Do not infer an engine or model version that the source does not state. A row that keeps part of the model in system RAM (offload) states the RAM size in `hardware`. Chinese text writes 解码 / 预填充 / 智能体, not decode / prefill / agent, does not use 并发, and does not put 。 directly after a URL. `python3 -m unittest discover tests` checks the Chinese text rules, and CI runs `python3 scripts/check_near_dupes.py`, which fails when one source is added twice under different ids.  Put a space (or a full-width bracket or punctuation mark) after every URL in free text: `python3 scripts/check_urls.py` fails when a URL runs into the next word. `data/prices.json` is a dated price snapshot (`as_of`, `next_review`, and a `status` for each item); it is reviewed every two weeks. Refreshing it never changes `hardware_cost_usd`. The weekly link check (`.github/workflows/linkcheck.yml`) checks every URL in recipes.json (free text included), prices.json and sources.json. Only X and Reddit may answer 403 or 429; every other host must answer 2xx.

Maintainers: the Hugging Face candidate import process is in [docs/sources.md](docs/sources.md).

## 中文
### 收录范围

本清单只收个人、家用或办公桌面用户、小型工作室能搭起来的配置。数据中心配置不收录。装在桌面 PC 里的二手数据中心卡可以收录。配置必须同时满足以下条件：

- 硬件总价不超过 3 万美元。
- 整机不超过 4 台。预算是主要限制：多机配置，或合计超过 4 张 GPU 的配置，只要硬件总价不超过 3 万美元，就可以收录。例如：2 台机器各装 4 张 RTX 3060（合计 8 张 GPU），总价在预算内时可以收录。
- 用普通家用或办公室电源即可运行：总功率约 2 kW 以内，最多分接两个普通插座，不需要专门布线。用两个插座时，两个插座要在不同电路上。美国一路 120 V / 15 A 电路持续供电约 1.44 kW；日本一个 100 V / 15 A 插座额定约 1.5 kW。
- 不用机架，不用 SXM 或 HGX 服务器主板，不用分体式水冷或服务器液冷。装得进桌面机箱的 DIY SXM2 转 PCIe 转接方案可以收录。出厂自带一体式水冷（AIO）的消费级显卡可以收录。
- 暂不收录魔改显卡，即改过硬件（例如改过显存）的显卡，例如 48GB 显存的 RTX 4090D、改过显存的 CMP 170HX。库里已有的魔改显卡条目暂时保留，以后再复核。原厂显卡只用固件或驱动解锁时可以收录，例如解除 Ampere 卡 FP16 限速的 gpu-unlock 内核模块。这类条目加 `gpu-unlock` 标签。
- 最多用一台桌面级网络交换机。

不满足任一条件的配置不收录，即使总价低于 3 万美元。价格按收录当天记录。之后涨价时，只更新价格说明（`hardware_cost_text`），不删除条目。

`python3 scripts/scope_rules.py` 会列出未通过价格或硬件类型检查的条目。整机数量由审核人对照来源确认。收录当天的价格超过 3 万美元时，在 `hardware_cost_text` 里加 `⚠️超$30k`。用当天公开价格算出的下限超过 3 万美元时也加。之后涨价不加这个标记。功率和网络交换机由审核人对照来源确认。

### 添加配方
1. 最简单：提一个「Recipe submission」issue；或 Fork 后在 `data/recipes.json` 追加记录。
2. `node scripts/validate.mjs` 必须通过（PR 会自动跑 CI）。
3. 新增或修改 `engine` 时，先运行 `python3 scripts/normalize_engines.py` 和 `python3 scripts/tag_recipes.py`。然后运行 `python3 scripts/gen_all.py` 重新生成三份 README 和网站页面。生成的文件不是最新时，CI 会失败。维护者：每次更新数据后，运行 `python3 scripts/gen_all.py --images`，同时重画 README 图表和网站截图。CI 不检查图片文件。
4. 附原始来源链接；自测请附命令与输出。
5. 不估算、不编造，未知写 `null`；只留链接与摘要。
6. 来源等级：官方 / 实测 / 宣称，详见 [docs/sources.md](docs/sources.md)。「转述」只用于第 7 条之前收录的条目。引擎或配方作者测试自己的引擎或配方、又不符合下面的官方条件时，只有公开原始测试数据和复现步骤才记为实测。缺少其中一项，记为宣称。llm-speed 的结果（签名跑分、模型页、@llmspeed 帖子或博客中位数）记为宣称，因为没有每次运行的原始数据。只有另一个原始来源为主值公开每次运行的原始文件和复现步骤时，才记为实测。只有一次公开运行的结果，只有作者可信时才记为实测，例如有真实关注者的账号、长期的 GitHub 记录或有星标的项目、维护者身份，或有回复确认这次运行。作者不可信时，记为宣称，符合下面的原始记录规则的除外。由工具生成、带哈希或固定了提交的完整原始记录，即使作者没有可查的历史，也记为实测。固定提交只有在已并入主线（例如属于默认分支历史的标签或发布提交），或维护者取数时重算了原始文件的摘要并写进条目时，才能代替哈希清单。尚未合并的 PR 的头提交一律不算。例如：带覆盖整个目录的 SHA256SUMS 的 strata bench run 结果目录（results.json、引擎日志摘录和 outputs.jsonl），或固定到已并入主线的提交的同类目录；已并入主线的提交里的 registry lab 运行 JSON，且维护者重算该 JSON 的 sha256，与配方 proof 里的摘要一致。只有 results.json、没有哈希也没有符合条件的固定提交时，记为宣称。原始记录规则适用于 2026-11-28 起新增或修改的条目，包括对固定提交的这项条件。大型实验室公布的数字也记为官方。引擎作者或 KOL 有原创工作（例如自己的引擎、分支或配方），并且有足够的关注者和公信力（例如关注者多、项目有星标、长期的 GitHub 记录或维护者身份）时，他们公布的数字也记为官方。Strata 作者就是这样的引擎作者：Strata 作者在 Strata 发布说明或文档中公布的数字记为官方。Strata 用户报告的数字按普通规则处理。测试数据不全或作者可信度不够时，一律记为宣称（符合上面的原始记录规则的除外）。来源没有写清量化、引擎版本、测试方法或同时处理的请求数，或者没有说明模型是否全部放在显存里，都算测试数据不全。这时即使作者够得上官方，也记为宣称。这样的条目记为宣称收录，只要符合收录范围和第 7 条，就不要跳过。这两条规则适用于 2026-11-26 起新增或修改的条目。
7. 只用原始来源。原始来源是做测试的人或团队自己发的帖子、页面、发布说明或 issue，并且要给出实测数字。不要用转述（转发、汇总或引用别人结果的文章）作来源。看到转述时，先找到它的原始来源，再链接原始来源。找不到带实测数字的原始来源时，不收录。
8. 收录重点（2026-10-27 起）。优先收录：新模型或新硬件发布后几周内的配方；非主流组合，例如多卡、多机、AMD 与 Apple 混搭、预算受限的配置。只有测试者、机器、模型和引擎都相同时，才把新结果合并进已有条目：保留最新的可靠数值作主值，写明它的日期和来源链接，旧数值和来源简要写进备注。其他测试者的常规重复配方（库里已有的「模型 × 引擎 × 硬件」组合的新结果）单独成条，不并入别人的条目；是否收录按上面的收录重点决定。收录范围和第 7 条适用于所有配方。
9. 智能体：不要手改 `data/hw_index.json` 和 `.claude/skills/`，它们由 `python3 scripts/gen_all.py` 生成。技能只在 `.agents/skills/` 里修改。新的下载域名要先加入 `data/trusted_domains.json`，索引才会把它显示为链接。详见 [AGENTS.md](AGENTS.md)。
10. 字段规则。`tok_s` 只写一次处理一个请求的速度（单流）；同时处理多个请求的合计速度写进备注，不写进 `tok_s`。来源没写同时处理几个请求时，`concurrency` 写 `未写`（英文写 `not stated`）。`context` 写配置的上下文上限，没有就写 `null`。来源没写的引擎或模型版本不要推断。把部分模型放在系统内存里（offload）的条目，要在 `hardware` 里写明内存大小。中文字段写 解码 / 预填充 / 智能体，不写 decode / prefill / agent，不用“并发”，URL 后面不直接接“。”。`python3 -m unittest discover tests` 会检查这些中文写法；CI 还会运行 `python3 scripts/check_near_dupes.py`，同一来源用不同 id 重复收录时会失败。自由文本里每个 URL 后面要接空格（或全角括号、标点）：URL 和后面的字连在一起时，`python3 scripts/check_urls.py` 会失败。`data/prices.json` 是带日期的价格快照（`as_of`、`next_review`，每项有 `status`），每两周核对一次。更新它不会改动 `hardware_cost_usd`。每周链接检查（`.github/workflows/linkcheck.yml`）检查 recipes.json（含自由文本）、prices.json 和 sources.json 里的全部 URL；只有 X 和 Reddit 可以返回 403 或 429，其他网站必须返回 2xx。

维护者：Hugging Face 候选条目的导入流程见 [docs/sources.md](docs/sources.md)。

## 日本語
### 収録範囲

このリストは、個人、家庭やオフィスのデスクトップ利用者、小規模スタジオが組める構成だけを収録します。データセンター構成は対象外です。デスクトップ PC に載せた中古データセンター GPU は対象です。次の条件をすべて満たす構成だけを収録します：

- ハードウェアの合計価格が 3 万ドル以下。
- マシンは 4 台まで。予算が主な制限です。マルチマシン構成や、GPU 合計が 4 枚を超える構成でも、ハードウェア合計が 3 万ドル以下なら収録します。例：マシン 2 台に各 4 枚の RTX 3060（合計 8 枚）は、予算内なら収録対象です。
- 一般的な家庭用・オフィス用の電源で動く：合計約 2 kW 以内で、ふつうのコンセント 2 口までに分けてよく、専用の配線工事は不要。2 口を使うときは、別々の回路のコンセントにする。米国の 120 V / 15 A 回路 1 本は連続で約 1.44 kW、日本の 100 V / 15 A コンセント 1 口は定格で約 1.5 kW。
- ラック、SXM / HGX サーバーボード、カスタムループ水冷、サーバー用液冷を使わない。デスクトップに収まる DIY の SXM2→PCIe 変換構成は対象。メーカー出荷時から簡易水冷（AIO）付きのコンシューマー GPU も対象。
- 改造 GPU は当面対象外。ハードウェアを変更した GPU（例：メモリを変更した GPU）のことです。例：48GB メモリの RTX 4090D、メモリを変更した CMP 170HX。リストにすでにある改造 GPU のレシピは、後の見直しまで残します。市販の GPU にファームウェアまたはドライバーのロック解除だけを使った構成は対象です。例：Ampere カードの FP16 制限を外す gpu-unlock カーネルモジュール。このレシピには `gpu-unlock` タグを付けます。
- ネットワークスイッチはデスクトップ型 1 台まで。

1 つでも満たさない構成は、3 万ドル未満でも対象外です。価格は収録日の価格を記録します。後で値上がりしても、価格メモ（`hardware_cost_text`）だけを更新し、レシピは削除しません。

`python3 scripts/scope_rules.py` は、価格またはハードウェア種別のチェックに通らないレシピを一覧表示します。マシン台数は、レビュー担当者が出典を読んで確認します。収録日の価格が 3 万ドルを超えるときは、`hardware_cost_text` に `⚠️超$30k` を付けます。収録日の公開価格から計算した下限が 3 万ドルを超えるときも付けます。後の値上がりでは付けません。電力とネットワークスイッチは、レビュー担当者が出典を読んで確認します。

### レシピの追加
1. いちばん簡単なのは「Recipe submission」の issue を立てることです。または Fork して `data/recipes.json` に追記してください。
2. `node scripts/validate.mjs` が通ること（PR では CI が自動で実行します）。
3. `engine` を追加・変更したときは、先に `python3 scripts/normalize_engines.py` と `python3 scripts/tag_recipes.py` を実行してください。次に `python3 scripts/gen_all.py` で 3 つの README とサイトのページを再生成してください。生成ファイルが最新でないと CI が失敗します。メンテナー：データを更新したら `python3 scripts/gen_all.py --images` を実行し、README のグラフとサイトのスクリーンショットも描き直してください。CI は画像ファイルを確認しません。
4. 元の出典へのリンクを付けてください。自分で計測した場合はコマンドと出力も。
5. 推定や創作はしないでください。不明な値は `null` に。投稿の全文転載はせず、リンクと要約だけにします。
6. 出典レベル：公式 / 実測 / 主張（[docs/sources.md](docs/sources.md) を参照）。「伝聞」は第 7 項より前に収録したレシピだけに使います。エンジンまたはレシピの作者が自分のエンジンまたはレシピを計測し、後述の公式の条件を満たさない場合、生のベンチマークデータと再現手順を公開したときだけ実測にします。どちらかがない場合は主張にします。llm-speed の結果（署名付きベンチマーク、モデルページ、@llmspeed の投稿、ブログの中央値）は、実行ごとの生データがないため主張にします。別の原典が主な値について実行ごとの生ファイルと再現手順を公開している場合だけ実測にします。公開された実行が 1 回だけの結果は、作者が信頼できる場合だけ実測にします。たとえば実際のフォロワーがいるアカウント、長い GitHub の履歴やスターの付いたプロジェクト、メンテナーの立場、またはその実行を確認する返信がある場合です。作者が信頼できない場合は、後述の生の記録の規則を満たす場合を除き、主張にします。ツールが生成し、ハッシュまたは固定されたコミットで保護された完全な生の記録は、作者に確認できる実績がなくても実測にします。固定コミットがハッシュ一覧の代わりになるのは、メインラインに取り込まれている場合（たとえばデフォルトブランチの履歴に含まれるタグやリリースのコミット）、またはメンテナーが取得時に生ファイルのダイジェストを再計算して行に書いた場合だけです。未マージのプルリクエストの HEAD コミットは決して認められません。たとえば、フォルダ全体を覆う SHA256SUMS を伴う strata bench run の結果フォルダ（results.json、エンジンログの抜粋、outputs.jsonl）、またはマージ済みコミットに固定された同様のフォルダ、マージ済みコミット上の registry の lab 実行 JSON で、メンテナーがその JSON の sha256 を再計算し、レシピの proof のダイジェストと一致するものです。results.json だけで、ハッシュも条件を満たす固定コミットもない場合は主張にします。生の記録の規則は、固定コミットに関する条件も含め、2026-11-28 以降に追加または変更したレシピに適用します。大規模な研究所が公開した数値も公式にします。エンジンの作者や KOL が独自の成果（たとえば自作のエンジン、フォーク、レシピ）を持ち、十分なフォロワーと社会的な信頼（たとえば多くのフォロワー、スターの付いたプロジェクト、長い GitHub の履歴、メンテナーの立場）がある場合、その人が公開した数値も公式にします。Strata の作者はこうしたエンジン作者の一人です。Strata の作者が Strata のリリースノートや文書で公開した数値は公式にします。Strata のユーザーが報告した数値は通常の規則に従います。テストデータが足りない場合や、作者が信頼できない場合は、一律に主張にします（上記の生の記録の規則を満たす場合を除きます）。出典が量子化、エンジンのバージョン、計測方法、同時に処理するリクエスト数のどれかを書いていない場合や、モデルがすべて VRAM に載っているかを書いていない場合は、テストデータが足りないとみなします。この場合は、作者が公式の条件を満たしていても主張にします。こうしたレシピは主張として収録します。収録範囲と第 7 項を満たしていれば、除外しないでください。この 2 つの規則は、2026-11-26 以降に追加または変更したレシピに適用します。
7. 元の出典だけを使ってください。元の出典とは、テストを実行した人またはチームが自分で出した投稿、ページ、リリースノート、issue で、計測した数値を示すものです。伝聞（他の人の結果を引用した再投稿、まとめ、記事）を出典にしないでください。伝聞を見つけたら、その元の出典を探し、元の出典にリンクしてください。計測した数値のある元の出典が見つからないときは、収録しません。
8. 収録の重点（2026-10-27 から）。次のレシピを優先して追加してください：新しいモデルまたは新しいハードウェアの発売後数週間以内のレシピ、および主流ではない組み合わせ（例：マルチ GPU、マルチマシン、AMD と Apple の混在、予算を抑えた構成）。テスター、マシン、モデル、エンジンがすべて同じ場合にだけ、新しい結果を既存のエントリに統合してください。統合したエントリは最新の信頼できる値を主な値とし、その日付と出典リンクを書き、古い値と出典は備考に簡潔に残します。別のテスターによる定型の重複レシピ（リストにすでにある「モデル × エンジン × ハードウェア」の組み合わせの新しい結果）は別のエントリとし、他のテスターのエントリには統合しません。追加するかどうかは上記の収録の重点で判断します。収録範囲と第 7 項は、すべてのレシピに適用します。
9. エージェント：`data/hw_index.json` と `.claude/skills/` を手で編集しないでください。`python3 scripts/gen_all.py` が書き出します。スキルは `.agents/skills/` だけで編集してください。新しいダウンロード用ホストは、先に `data/trusted_domains.json` に追加しないとリンクとして表示されません。詳しくは [AGENTS.md](AGENTS.md) を参照。
10. 項目のルール。`tok_s` には 1 リクエストずつ処理したときの速度（シングルストリーム）だけを書きます。複数リクエストを同時に処理した合計速度は備考に書き、`tok_s` には書きません。出典に同時リクエスト数が書かれていない場合は、`concurrency` に `未写`（英語のテキストでは `not stated`）と書きます。`context` には設定したコンテキスト上限を書き、なければ `null` にします。出典に書かれていないエンジンやモデルのバージョンは推測しないでください。モデルの一部をシステム RAM に置く（オフロード）レシピは、`hardware` に RAM の容量を書きます。中国語のテキストでは decode / prefill / agent ではなく 解码 / 预填充 / 智能体 と書き、「并发」は使わず、URL の直後に「。」を置きません。`python3 -m unittest discover tests` がこの中国語の書き方を確認し、CI は `python3 scripts/check_near_dupes.py` も実行します。同じ出典が別の id で 2 回追加されていると失敗します。自由記述の URL の後には必ずスペース（または全角の括弧・句読点）を置きます。URL が次の語とつながっていると `python3 scripts/check_urls.py` が失敗します。`data/prices.json` は日付付きの価格スナップショット（`as_of`、`next_review`、各項目の `status`）で、2 週間ごとに見直します。更新しても `hardware_cost_usd` は変わりません。毎週のリンクチェック（`.github/workflows/linkcheck.yml`）は recipes.json（自由記述を含む）、prices.json、sources.json のすべての URL を確認します。403 や 429 を許容するのは X と Reddit だけで、ほかのサイトは 2xx を返す必要があります。

メンテナー向け：Hugging Face の候補エントリーの取り込み手順は [docs/sources.md](docs/sources.md) にあります。
