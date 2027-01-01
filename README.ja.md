<h1 align="center">ローカル推論レシピ集 <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a></h1>

<p align="center">あなたのハードウェアで、実際どれくらいの速度が出る？出典付きのローカル AI レシピ 16227 件（うち実測 613 件）。650 ドルの GPU から 3 万ドルの構成まで。</p>

<p align="center"><a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <b>日本語</b></p>

> **⚠️ 2026 年 11 月のハードウェア価格：** 11 月に DDR5 と GDDR7 のメモリ価格が急騰し（64GB の DDR5 キットは最低約 $900、中央値約 $1,330）、新品・中古の GPU と DDR5 の自作機も値上がりしました（中古 RTX 4090 の落札価格は約 $3,282、10 月初めは約 $2,214）。メモリがはんだ付けされたマシン（Mac Studio、Strix Halo、DGX Spark）はその月の値動きが小さめです。レシピの価格は追加日の公開価格です。最新の相場は[価格スナップショット](data/prices.json)（2026-12-01 時点、次回見直し 2026-12-15）を参照してください。

<p align="center"><a href="https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=ja"><img src="https://img.shields.io/badge/recipes-16227-0891B2?style=flat-square" alt="16227 recipes"></a> <a href="https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?level=%E5%AE%9E%E6%B5%8B&lang=ja"><img src="https://img.shields.io/badge/%E5%AE%9F%E6%B8%AC-613-16A34A?style=flat-square" alt="613 実測"></a> <img src="https://img.shields.io/badge/data%20as%20of-2026--12--31-4B5563?style=flat-square" alt="data as of 2026-12-31"> <a href="https://github.com/raytone-lab/awesome-local-inference-recipes/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/raytone-lab/awesome-local-inference-recipes/validate.yml?branch=main&style=flat-square&label=validate" alt="validate"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/code-MIT-22C55E?style=flat-square" alt="MIT"></a> <a href="LICENSE-DATA"><img src="https://img.shields.io/badge/data-CC%20BY%204.0-22C55E?style=flat-square" alt="CC BY 4.0"></a> <a href="https://github.com/raytone-lab/awesome-local-inference-recipes/stargazers"><img src="https://img.shields.io/github/stars/raytone-lab/awesome-local-inference-recipes?style=flat-square" alt="GitHub stars"></a> <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-7C3AED?style=flat-square" alt="PRs welcome"></a></p>

<p align="center"><a href="https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=ja"><b>エクスプローラー</b></a> · <a href="recipes/README.ja.md"><b>レシピガイド</b></a> · <a href="docs/getting-started.ja.md"><b>はじめに</b></a> · <a href="https://raytone-lab.github.io/awesome-local-inference-recipes/submit.html?lang=ja"><b>レシピを投稿</b></a></p>

<p align="center"><img src="docs/hero.ja.png" width="860" alt="棒グラフ：モデル規模別（Dense ≥27B・大型 MoE 総 ≥100B・中型 MoE 総 <100B／アクティブ ≥5B・小型 MoE アクティブ <5B、アクティブパラメータ表示、公式パラメータカードのあるモデルのみ）に、ハードウェア $1,000 あたりの tok/s で並べた実測テキスト構成（ハードウェア分類で色分け）"></p>

### X tok/s ってどれくらい速い？

<p align="center"><a href="https://raytone-lab.github.io/awesome-local-inference-recipes/speed.html?lang=ja"><img src="docs/speed-feel.gif" width="860" alt="トークン出力速度のデモ：10、20、50、100、200、500 tok/s と人の黙読速度の比較（アニメーション内の文字は英語）"></a></p>

<p align="center">同じ回答を実際の Qwen3 トークンで 10 / 20 / 50 / 100 / 200 / 500 tok/s（対数間隔）で表示し、黙読の速さ（英語で約 5 tok/s、Brysbaert 2019）やクラウド API の中央値（Artificial Analysis）と比較。 <a href="https://raytone-lab.github.io/awesome-local-inference-recipes/speed.html?lang=ja"><b>インタラクティブ版を試す →</b></a></p>

**レシピ 16227 件**（うち実測 613 件；テキスト 16167 · 画像 28 · 動画・音声 32）· **ハードウェア 6 分類** · **エンジン 243 種** · **モデルファミリー 42 系統** · すべての数字に出典リンク · 予算 **3 万ドルまで**

### 注目の記録

| 記録                | モデル · エンジン                                           | ハードウェア                                       | 結果                | 出典                                                                  |
| ----------------- | ---------------------------------------------------- | -------------------------------------------- | ----------------- | ------------------------------------------------------------------- |
| Mac 1 台で最速        | Nemotron-3.5-Lightning-30B-A3B · TensorFold（投機的デコード） | Apple M5 Max 128GB                           | **279.7 tok/s** ✅ | [出典](https://github.com/sybil-solutions/local-ai-registry/pull/638) |
| RTX 5090 1 枚で最速   | Qwen3.8-27B · TensorFold（投機的デコード）                    | 1× RTX 5090                                  | **538.1 tok/s** ✅ | [出典](https://x.com/BobClawblaw/status/2114570274511405354)          |
| AMD デバイス 1 台で最速   | Qwen3.8-Flash-Next · Strata                          | 1× Radeon AI PRO R9700 32GB + Ryzen 7 7800X… | **109.9 tok/s** ✅ | [出典](https://www.reddit.com/r/LocalLLM/comments/1xly1o0/)           |
| 中古データセンター GPU で最速 | Qwen3.8-Flash-Next · Strata                          | 2× Tesla V100 32GB PCIe                      | **120 tok/s** ✅   | [@rewin123](https://x.com/rewin123/status/2108669905616736529)      |
| DGX Spark 1 台で最速  | Qwen3.8-Flash-Next · TensorFold（投機的デコード）             | 1× DGX Spark · 約 6,950 ドル                    | **130.1 tok/s** ✅ | [出典](https://x.com/Leoskie_L/status/2115262189506535697)            |
| 実測でいちばん安い構成       | Qwen3.8-Flash-Next · Strata                          | AMD Instinct MI50 32GB · 約 734 ドル            | **36.8 tok/s** ✅  | [出典](https://www.reddit.com/r/LocalLLaMA/comments/1x5vfs2/)         |

<sub>データから自動で算出し、「ハードウェア別」の ⚡ と同じ規則を使います：デスクトップ機 1 台での実測（✅）最速の 1 ストリーム テキスト生成結果（ノート PC、タブレット、混在構成、マルチ GPU 構成は除外）。中古データセンター GPU は枚数を問いません。いちばん安い構成は、実測レシピのうち公開ハードウェア価格が最も低いものです。行ごとにモデルとエンジンは異なります。「投機的デコード」はドラフトモデルまたは MTP を使った結果です。価格はレシピ追加日の公開価格です。</sub>

## 目次

- [凡例](#凡例)
- [収録範囲](#収録範囲)
- [よくある質問](#よくある質問)
- [実測ハイライト（モデル × ハードウェア）](#実測ハイライトモデル--ハードウェア)
- [最新の結果](#最新の結果)
- [最近のモデル](#最近のモデル)
- [X で話題のレシピ](#x-で話題のレシピ)
- [ハードウェア別](#ハードウェア別)
- [モデルファミリー別](#モデルファミリー別)
- [エンジン別](#エンジン別)
- [第 1 段階 · 2,500 ドルまで](#第-1-段階--2500-ドルまで)
- [第 2 段階 · 2,500〜7,000 ドル](#第-2-段階--25007000-ドル)
- [第 3 段階 · 7,000〜14,000 ドル](#第-3-段階--700014000-ドル)
- [第 4 段階 · 14,000〜30,000 ドル](#第-4-段階--1400030000-ドル)
- [価格非公開](#価格非公開)
- [エンジンとツール](#エンジンとツール)
- [関連リスト・ベンチマーク](#関連リストベンチマーク)
- [ライセンス](#ライセンス)

## 凡例

| 出典レベル      | 意味                                                    | 表記                                                   |
| ---------- | ----------------------------------------------------- | ---------------------------------------------------- |
| 🏛️ **公式** | 開発元やベンダーが公表した数字                                       | **モデル** · エンジン `量子化` — ハードウェア → **主要な数字** レベル \[出典\] |
| ✅ **実測**   | 投稿者本人が計測（ログやスクリーンショットあり）。エンジンまたはレシピの作者は生データと再現手順も公開する | **tok/s** は 1 ストリームの生成速度（プリフィルや合計値は含まない）             |
| 🔁 **伝聞**  | 他人の結果の引用。元の投稿で確認を                                     | 価格帯は公開されている最安のハードウェア価格（米ドル）で区分                       |
| 📣 **主張**  | 見込み値で、再現条件なし                                          | 不明な値は推定しません                                          |

## 収録範囲

このリストは、個人、家庭やオフィスのデスクトップ利用者、小規模スタジオが組める構成だけを収録します。データセンター構成は対象外です。デスクトップ PC に載せた中古データセンター GPU は対象です。

次の条件をすべて満たす構成だけを収録します：

- ハードウェアの合計価格が 3 万ドル以下。
- マシンは 4 台まで。予算が主な制限です。マルチマシン構成や、GPU 合計が 4 枚を超える構成でも、ハードウェア合計が 3 万ドル以下なら収録します。例：マシン 2 台に各 4 枚の RTX 3060（合計 8 枚）は、予算内なら収録対象です。
- 一般的な家庭用・オフィス用の電源で動く：合計約 2 kW 以内で、ふつうのコンセント 2 口までに分けてよく、専用の配線工事は不要。2 口を使うときは、別々の回路のコンセントにする。米国の 120 V / 15 A 回路 1 本は連続で約 1.44 kW、日本の 100 V / 15 A コンセント 1 口は定格で約 1.5 kW。
- ラック、SXM / HGX サーバーボード、カスタムループ水冷、サーバー用液冷を使わない。デスクトップに収まる DIY の SXM2→PCIe 変換構成は対象。メーカー出荷時から簡易水冷（AIO）付きのコンシューマー GPU も対象。
- ネットワークスイッチはデスクトップ型 1 台まで。
- 改造 GPU は当面対象外。ハードウェアを変更した GPU（例：メモリを変更した GPU）のことです。例：48GB メモリの RTX 4090D、メモリを変更した CMP 170HX。リストにすでにある改造 GPU のレシピは、後の見直しまで残します。市販の GPU にファームウェアまたはドライバーのロック解除だけを使った構成は対象です。例：Ampere カードの FP16 制限を外す gpu-unlock カーネルモジュール。このレシピには `gpu-unlock` タグを付けます。

1 つでも満たさない構成は、3 万ドル未満でも対象外です。

価格は収録日の価格を記録します。後で値上がりしても、価格メモ（`hardware_cost_text`）だけを更新し、レシピは削除しません。

`python3 scripts/scope_rules.py` は、価格またはハードウェア種別のチェックに通らないレシピを一覧表示します。マシン台数は、レビュー担当者が出典を読んで確認します。

## よくある質問

データ時点 2026-12-31。各回答は、デスクトップ機 1 台での実測最速の 1 ストリーム テキスト生成結果です（ノート PC、タブレット、混在構成、マルチ GPU 構成は除外）。「ハードウェア別」の ⚡ と同じ値です。✅ = 投稿者本人の実測。回答ごとにモデルは異なります。

**RTX 5090 1 枚でローカル LLM はどれくらい速い？**  
実測最速：**538.1 tok/s** — Qwen3.8-27B · TensorFold、1× RTX 5090（✅ 実測、2026-10-26、[出典](https://x.com/BobClawblaw/status/2114570274511405354)）。このハードウェアのレシピ 148 件、うち実測 39 件。

**RTX 4090 1 枚でローカル LLM はどれくらい速い？**  
実測最速：**121 tok/s** — Qwen3.8-27B · DFlash、RTX 4090 24GB（✅ 実測、日付不明、[出典](https://x.com/yume_arasaki/status/2100595901006008791)）。このハードウェアのレシピ 47 件、うち実測 6 件。

**RTX 3090 1 枚でローカル LLM はどれくらい速い？**  
実測最速：**384 tok/s** — LFM3-1.7B · llama.cpp、RTX 3090 24GB（✅ 実測、2026-10-28、[出典](https://x.com/Layton_Gott/status/2115244678056464384)）。このハードウェアのレシピ 85 件、うち実測 17 件。

**Mac Studio M3 Ultra でローカル LLM はどれくらい速い？**  
実測最速：**130 tok/s** — Qwen3.8-Flash-Next · TensorFold、Mac Studio M3 Ultra（✅ 実測、日付不明、[出典](https://x.com/ivanfioravanti/status/2104183112611614780)）。このハードウェアのレシピ 958 件、うち実測 8 件。

**NVIDIA DGX Spark 1 台でローカル LLM はどれくらい速い？**  
実測最速：**130.1 tok/s** — Qwen3.8-Flash-Next · TensorFold、1× DGX Spark（✅ 実測、2026-10-28、[出典](https://x.com/Leoskie_L/status/2115262189506535697)）。このハードウェアのレシピ 152 件、うち実測 36 件。

**AMD Strix Halo（Ryzen AI Max+ 395）でローカル LLM はどれくらい速い？**  
実測最速：**98 tok/s** — Recursive Flint 40B-A2.5B · Halogen、AMD Ryzen AI Max+ 395 128GB（✅ 実測、2026-10-23、[出典](https://www.reddit.com/r/StrixHalo/comments/1xcxjpv/)）。このハードウェアのレシピ 76 件、うち実測 9 件。

**2,500 ドル以下で実測最速の構成は？**  
実測最速：**162 tok/s** — LFM2.5-24B-A2B · llama.cpp、RTX 5060 Ti 16GB（✅ 実測、2026-10-15、[出典](https://x.com/niklaslenz_ai/status/2110469931011612895)）。この予算内のレシピ 50 件、うち実測 22 件。


## 実測ハイライト（モデル × ハードウェア）

2026-12-31 時点のスナップショット（現行記録ウィンドウ：90日；単一ストリーム確認済みのテキスト生成のみ）。**最高記録**（量子化不問・未記載含む）と **最速 ≥4-bit** を併記し、超低ビットや量子化未記載の結果が ≥4-bit 基準を隠さないようにしています。実測/公式と主張は厳密に分離しています。

| モデル × ハードウェア                                                                                                                                 | 最高記録（✅/🏛️）                                                                                                                                     | 最速 ≥4-bit（✅/🏛️）                                                                                                                                                                              | 根拠の内訳                  |
| -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| [DeepSeek-V4.1 × 2× DGX Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=deepseek-v4.1-2x-spark&lang=ja) | **95 tok/s** ✅ · TensorFold (`量子化未記載` · モード未記載) · 2026-10-03（>30日） ([出典](https://x.com/Urthoo/status/2106426248759005362))                      | **31.8 tok/s** ✅ · TideLM (`≥4-bit` · モード未記載) · 2026-10-27（>30日） · 複数回 ([出典](https://forums.developer.nvidia.com/t/tidelm-deepseek-v4-1-flash-native-mxfp4-weights-on-two-dgx-sparks/387014)) | 実測 19 · 公式 0 · 主張 7    |
| [DeepSeek-V4.1 × 4× DGX Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=deepseek-v4.1-4x-spark&lang=ja) | **136 tok/s** ✅ · spark-ds41f (`≥4-bit` · モード未記載) · 2026-11-01（>30日） · 独立再現・複数回 ([出典](https://x.com/machigurixmeru/status/2116835181558694130)) | **136 tok/s** ✅ · spark-ds41f (`≥4-bit` · モード未記載) · 2026-11-01（>30日） · 独立再現・複数回 ([出典](https://x.com/machigurixmeru/status/2116835181558694130))                                               | 実測 12 · 公式 1 · 主張 8    |
| [GLM-5.3 × 2× RTX PRO 6000](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=glm-5.3-2x-pro-6000&lang=ja)       | **236.2 tok/s** ✅ · vLLM (`≥4-bit` · MTP) · 2026-12-24 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/782))              | **236.2 tok/s** ✅ · vLLM (`≥4-bit` · MTP) · 2026-12-24 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/782))                                                            | 実測 2 · 公式 0 · 主張 1     |
| [Qwen4（全ハードウェア）](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=qwen4-all&lang=ja)                            | **165.8 tok/s** ✅ · Strata (`3-bit` · MTP) · 2026-12-11 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/710))             | **139.5 tok/s** ✅ · llama.cpp (`≥4-bit` · MTP) · 2026-12-04 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/628))                                                       | 実測 8 · 公式 0 · 主張 7361  |
| [Qwen3.8-Flash-Next × RTX 5090 ×1](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=qwen3.8-flash-5090&lang=ja) | **500.4 tok/s** ✅ · Basalt (`<3-bit` · MTP) · 2026-11-07（>30日） · 複数回 ([出典](https://x.com/witcheer/status/2120154520843882651))                  | **354 tok/s** 🏛️ · Basalt (`≥4-bit` · MTP) · 2026-10-24（>30日） ([出典](https://www.reddit.com/r/LocalLLaMA/comments/1xdlunp/))                                                                  | 実測 15 · 公式 1 · 主張 10   |
| [Apple M5 Max（全モデル）](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=m5-max-flagship&lang=ja)                  | **279.7 tok/s** ✅ · TensorFold (`≥4-bit` · MTP) · 2026-12-04 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/638))        | **279.7 tok/s** ✅ · TensorFold (`≥4-bit` · MTP) · 2026-12-04 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/638))                                                      | 実測 37 · 公式 4 · 主張 2395 |

## 最新の結果

根拠レーンごとに最新 3 件の異なる構成を表示します（2026-12-31 時点）。最新は日付順のフィードであり性能評価ではありません。30日超の項目には経過表示を付けます。

**実測 / 公式**

- **236.2 tok/s** ✅ GLM-5.3-Flash · vLLM (`≥4-bit` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (SM1… · 2026-12-24 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/782))
- **76.5 tok/s** ✅ DeepSeek-V4.1-Flash-1214 · pico-dgx-ds4 (`量子化未記載` · 投機的デコード) — 4x DGX Spark (GB10, dual 200G Conne… · 2026-12-24 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/784))
- **15.6 tok/s** ✅ Qwen3.8-Flash-Next · b70-exl3 (`≥4-bit` · MTP) — 1x Intel Arc Pro B70 32GB (Chestnut… · 2026-12-24 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/787))

**主張（未検証）**

- **217.1 tok/s** 📣 Qwen3.6-35B-A3B · qwen36-35b-a3b-exl3 (`3-bit` · 投機的デコード) — 1× NVIDIA RTX 5060 Ti 16GB (USB4 eG… · 2026-12-31 ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/829))
- **118.4 tok/s** 📣 Nemotron-Labs-Cascade-3-30B-A3B · b5060-exl3 (`3-bit` · 投機的デコード) — 1× NVIDIA RTX 5060 Ti 16GB (USB4 eG… · 2026-12-31 ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/826))
- **60.5 tok/s** 📣 Qwen3.5-9B · llama.cpp (`≥4-bit` · モード未記載) — 1× Intel Arc B580 12GB · 2026-12-31 ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/827))


## 最近のモデル

このリストにある最近のモデル（共有ランキングスナップショット 2026-12-31 時点）。実測・公式・主張の件数を明示し、主張結果で実測欄を補完しません。

| モデル                                                                                                                 | 根拠内訳（✅ / 🏛️ / 📣） | 最も古い日付     | 最速の実測または公式                                                                                                                                                                                                                                                                                                                                                                                                                            | 最速の主張（未検証）                                                                                                                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------- | ------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Mistral 5](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Mistral%205&lang=ja)       | 0 / 0 / 10         | 2026-12-23 | 該当する実測・公式記録はまだありません                                                                                                                                                                                                                                                                                                                                                                                                                   | **65.7 tok/s** 📣 Mistral 5 Nano · Nosia Nano (`量子化未記載` · モード未記載) — 1x NVIDIA DGX Spark (GB10 128GB uni… · 2026-12-28 ([出典](https://x.com/JRB_AI/status/2137447708818624950))                                     |
| [NemoChonk](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=NemoChonk&lang=ja)         | 4 / 0 / 76         | 2026-12-18 | **327.7 tok/s** ✅ NemoChonk-Nano-95B-A7B-Preview · vLLM (`量子化未記載` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (SM1… · 2026-12-18 · 生ログ・複数回 ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/735)) · ≥4-bit: **65.3 tok/s** ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/753))                                                                                                                           | **390.9 tok/s** 📣 NemoChonk-Nano-95B-A7B-Preview · vLLM (`量子化未記載` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (TP=… · 2026-12-20 ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/757))               |
| [Qwen4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Qwen4&lang=ja)                 | 8 / 0 / 7361       | 2026-12-04 | **165.8 tok/s** ✅ Qwen4-35B-A3B · Strata (`3-bit` · MTP) — RTX 3090 24GB (Chestnut USB dock) +… · 2026-12-11 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/710)) · ≥4-bit: **139.5 tok/s** ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/628))                                                                                                                                              | **376 tok/s** 📣 Qwen4-35B-A3B · llama.cpp (tandem.cpp fork) (`≥4-bit` · MTP) — 1x RTX 5090 32GB + 128GB host RAM · 2026-12-29 ([出典](https://github.com/ewhacc/tandem.cpp/releases/tag/v0.8.0))                   |
| [Inkling 2](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Inkling%202&lang=ja)       | 23 / 5 / 1591      | 2026-11-17 | **268 tok/s** 🏛️ Inkling 2 Mini · YASAKANI (`量子化未記載` · 投機的デコード) — 1× RTX 5090 32GB · 2026-11-23（>30日） · 生ログ・複数回 ([出典](https://github.com/yasakani-dev/yasakani/blob/380e8c33d4b8aff6f62c065f113aad0d607b13e5/README.md#L177-L188)) · ≥4-bit: **161.3 tok/s** ([出典](https://github.com/RobertDingenouts/Strata/tree/b9ddcad541bf434a4304dc80516125bbd16ecca4/docs/bench-results/2026-11-23-community-rtx-5090-inkling-2-mini-strata)) | **381.2 tok/s** 📣 Inkling-2-Mini · FlashRT (`量子化未記載` · 投機的デコード) — 1× NVIDIA RTX 5090 32GB · 2026-12-30 ([出典](https://x.com/flashRTteam/status/2138230772104671435))                                              |
| [Muse-Glimmer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Muse-Glimmer&lang=ja)   | 0 / 0 / 102        | 2026-10-29 | 該当する実測・公式記録はまだありません                                                                                                                                                                                                                                                                                                                                                                                                                   | **203.4 tok/s** 📣 Muse-Glimmer-1.5-30B · TensorFold (`≥4-bit` · モード未記載) — 1x AMD Radeon AI PRO R9700 32GB (30… · 2026-12-27 ([出典](https://x.com/jayleaton/status/2137171646116958291))                           |
| [LFM3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=LFM3&lang=ja)                   | 12 / 0 / 71        | 2026-10-28 | **384 tok/s** ✅ LFM3-1.7B · llama.cpp (`量子化未記載` · モード未記載) — RTX 3090 24GB · 2026-10-28（>30日） ([出典](https://x.com/Layton_Gott/status/2115244678056464384)) · ≥4-bit: **332.2 tok/s** ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/565))                                                                                                                                                                             | **287.3 tok/s** 📣 LFM3-1.7B · oMLX (`≥4-bit` · 通常デコード) — Mac M4 Max (40-core GPU, 64GB unifi… · 2026-12-12 ([出典](https://omlx.ai/benchmarks/performance/hiesxvyw))                                               |
| [DeepSeek-V4.1](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=DeepSeek-V4.1&lang=ja) | 82 / 7 / 387       | 2026-09-12 | **136 tok/s** ✅ DeepSeek-V4.1-Flash-1017 · spark-ds41f (`≥4-bit` · モード未記載) — 4× DGX Spark (GB10) · 2026-11-01（>30日） · 独立再現・複数回 ([出典](https://x.com/machigurixmeru/status/2116835181558694130))                                                                                                                                                                                                                                        | **147.6 tok/s** 📣 DeepSeek-V4.1-Flash-1017 · Pico (`量子化未記載` · 投機的デコード) — 4x NVIDIA DGX Spark (GB10, 128GB ea… · 2026-11-28（>30日） ([出典](https://github.com/bonellisystems/DeepSeek-V4.1-Flash-Pico-4x-DGX-Spark)) |
| [GLM-5.3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=GLM-5.3&lang=ja)             | 35 / 2 / 236       | 2026-09-02 | **236.2 tok/s** ✅ GLM-5.3-Flash · vLLM (`≥4-bit` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (SM1… · 2026-12-24 · 生ログ ([出典](https://github.com/sybil-solutions/local-ai-registry/pull/782))                                                                                                                                                                                                                                               | **232 tok/s** 📣 GLM-5.3-Flash (`≥4-bit` · 投機的デコード) — 2× RTX PRO 6000 Blackwell Max-Q 96G… · 2026-11-03（>30日） · 複数回 ([出典](https://x.com/richardbechols/status/2117715320051810658))                               |

## X で話題のレシピ

X で反応が多かったレシピ投稿（いいね + リポスト×3 の順。1 投稿 1 件、「主張のみ」は除外。数値は 2026-12-26 時点）。

- **DeepSeek-V4.1-Flash** — 2× DGX Spark → **29 tok/s** ✅ [@0xSero](https://x.com/0xSero/status/2106373861818224907) ♥2447 — 同じモデル・同じハードウェアでより高い記録あり（条件が異なるか未記載）：**95 tok/s** · TensorFold（実測、2026-10-03、[出典](https://x.com/Urthoo/status/2106426248759005362)）
- **Ternary Bonsai 2 27B** — RTX 3060 12GB → **50 tok/s** ✅ [@sudoingX](https://x.com/sudoingX/status/2110451458302943383) ♥800
- **Qwen3.8-Flash-Next** · vLLM — 1× DGX Spark → **48.7 tok/s** ✅ [@MiaAI_lab](https://x.com/MiaAI_lab/status/2101339268203380857) ♥797 — 同じモデル・同じハードウェアでより高い記録あり（条件が異なるか未記載）：**130.1 tok/s** · TensorFold（実測、2026-10-28、[出典](https://x.com/Leoskie_L/status/2115262189506535697)）
- **Inkling 2 Mini** · NanoAttention — Mac → **124.4 tok/s** ✅ [@rachpradhan](https://x.com/rachpradhan/status/2127299710579027989) ♥769
- **Qwen3.8-27B** · SGLang — RTX 5090 / 1× DGX Spark → 206 tok/s / 38 tok/s ✅ [@0xSero](https://x.com/0xSero/status/2089082565906833756) ♥595
- **Qwen3.8-27B** · Splash — Mac M5 Max → **144 tok/s** 🏛️ [@zhijianliu](https://x.com/zhijianliu/status/2101102949158302001) ♥502
- **Qwen3.8-Flash-Next** · Strata — RTX 5090 32GB → **204 tok/s** ✅ [@niklaslenz_ai](https://x.com/niklaslenz_ai/status/2110132306061013386) ♥506 — 同じモデル・同じハードウェアでより高い記録あり（条件が異なるか未記載）：**500.4 tok/s** · Basalt（実測、2026-11-07、[出典](https://x.com/witcheer/status/2120154520843882651)）
- **Qwen3.8-Flash-Next** · Strata — RTX 5090 → **160 tok/s** 🔁 [@yume_arasaki](https://x.com/yume_arasaki/status/2107293459556225446) ♥401 — 同じモデル・同じハードウェアでより高い記録あり（条件が異なるか未記載）：**500.4 tok/s** · Basalt（実測、2026-11-07、[出典](https://x.com/witcheer/status/2120154520843882651)）

## ハードウェア別

デバイスごとのレシピ数と、デスクトップ機 1 台での実測最速の 1 ストリーム tok/s（ノート PC、タブレット、混在構成は除外。マルチ GPU は全構成中の実測最速）。クリックでハードウェアページを開きます。レシピが 5 件未満のデバイスは、絞り込み済みのエクスプローラーが開きます。

| 分類                              | デバイス（レシピ数 · ⚡ 実測最速 tok/s）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Apple&nbsp;シリコン                 | [M5 Pro / M5 Max](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/mac-m5.html) (4037 · ⚡**279.7**) &nbsp;·&nbsp; [M5 Ultra](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=M5%20Ultra&lang=ja) (1618 · ⚡**153.8**) &nbsp;·&nbsp; [M4 Max](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/mac-m4-max.html) (1284 · ⚡**78.7**) &nbsp;·&nbsp; [M4 Pro](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=M4%20Pro&lang=ja) (1261 · ⚡**74**) &nbsp;·&nbsp; [M3 Ultra](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/mac-studio-m3-ultra.html) (966 · ⚡**130**) &nbsp;·&nbsp; [M2 Ultra](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=M2%20Ultra&lang=ja) (340 · ⚡**59.9**)                                                                                                                  |
| NVIDIA&nbsp;RTX                 | [RTX 5090](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/rtx-5090.html) (205 · ⚡**538.1**) &nbsp;·&nbsp; [RTX 3090](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/rtx-3090.html) (134 · ⚡**384**) &nbsp;·&nbsp; [RTX 5060 Ti](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/rtx-5060-ti.html) (82 · ⚡**162**) &nbsp;·&nbsp; [RTX 3060](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=RTX%203060&lang=ja) (80 · ⚡**244**) &nbsp;·&nbsp; [RTX 5070 / 5070 Ti](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=RTX%205070&lang=ja) (76 · ⚡**141.3**) &nbsp;·&nbsp; [RTX PRO 6000](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/rtx-pro-6000.html) (68 · ⚡**300**) &nbsp;·&nbsp; [RTX 4090](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/rtx-4090.html) (64 · ⚡**121**) |
| GB10&nbsp;/&nbsp;DGX&nbsp;Spark | [DGX Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/dgx-spark.html) (297 · ⚡**130.1**)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| AMD                             | [Radeon R9700 / RX 7900](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/amd-radeon.html) (159 · ⚡**109.9**) &nbsp;·&nbsp; [Strix Halo](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/strix-halo.html) (105 · ⚡**98**) &nbsp;·&nbsp; [Instinct MI50](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=MI50&lang=ja) (7 · ⚡**36.8**)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| マルチ&nbsp;GPU・その他                | [マルチ GPU 構成](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=multi-GPU&lang=ja) (355 · ⚡**370**) &nbsp;·&nbsp; [Tesla V100](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=V100&lang=ja) (28 · ⚡**74.7**) &nbsp;·&nbsp; [Tesla P40](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/ja/tesla-p40.html) (11 · ⚡**60.8**) &nbsp;·&nbsp; [iPhone](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=iPhone&lang=ja) (4)                                                                                                                                                                                                                                                                                                                                                                                                                   |

## モデルファミリー別

ファミリー名をクリックすると、絞り込み済みのエクスプローラーが開きます。タグ：[`MoE`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=MoE&lang=ja) 10888, [`speculative`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=speculative&lang=ja) 10355, [`4bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=4bit&lang=ja) 9849, [`MTP`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=MTP&lang=ja) 8445, [`dense`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=dense&lang=ja) 2909, [`8bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=8bit&lang=ja) 1991, [`6bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=6bit&lang=ja) 1438, [`3bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=3bit&lang=ja) 1114, [`long-context`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=long-context&lang=ja) 830, [`2bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=2bit&lang=ja) 641, [`bf16`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=bf16&lang=ja) 496, [`multi-GPU`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=multi-GPU&lang=ja) 355, [`abliterated`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=abliterated&lang=ja) 272, [`offload`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=offload&lang=ja) 242, [`5bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=5bit&lang=ja) 204, [`ternary`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=ternary&lang=ja) 129, [`1bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=1bit&lang=ja) 59, [`few-step`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=few-step&lang=ja) 22, [`gpu-unlock`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=gpu-unlock&lang=ja) 7。`gpu-unlock` タグは、市販の GPU にファームウェアまたはドライバーのロック解除を使った構成です（ハードウェア改造なし）。

| ファミリー                                                                                                                | レシピ数  | テキスト  | 画像  | 動画・音声 |
| -------------------------------------------------------------------------------------------------------------------- | ----- | ----- | --- | ----- |
| [Qwen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Qwen&lang=ja)               | 11077 | 11077 |     |       |
| [Inkling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Inkling&lang=ja)         | 1621  | 1621  |     |       |
| [Gemma](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Gemma&lang=ja)             | 842   | 842   |     |       |
| [DeepSeek](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=DeepSeek&lang=ja)       | 537   | 537   |     |       |
| [GLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=GLM&lang=ja)                 | 305   | 305   |     |       |
| [Ornith](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Ornith&lang=ja)           | 223   | 223   |     |       |
| [LFM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=LFM&lang=ja)                 | 154   | 154   |     |       |
| [Bonsai](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Bonsai&lang=ja)           | 132   | 132   |     |       |
| [Nemotron](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Nemotron&lang=ja)       | 117   | 117   |     |       |
| [Muse](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Muse&lang=ja)               | 108   | 108   |     |       |
| [gpt-oss](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=gpt-oss&lang=ja)         | 107   | 107   |     |       |
| [Hy4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Hy4&lang=ja)                 | 102   | 102   |     |       |
| [NemoChonk](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=NemoChonk&lang=ja)     | 80    | 80    |     |       |
| [Nanbeige](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Nanbeige&lang=ja)       | 66    | 66    |     |       |
| [MiniCPM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=MiniCPM&lang=ja)         | 54    | 54    |     |       |
| [Flint](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Flint&lang=ja)             | 48    | 48    |     |       |
| [ERNIE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=ERNIE&lang=ja)             | 39    | 39    |     |       |
| [Hy](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Hy&lang=ja)                   | 32    | 32    |     |       |
| [Mistral](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Mistral&lang=ja)         | 29    | 29    |     |       |
| [MiniMax H3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=MiniMax%20H3&lang=ja) | 26    |       | 7   | 19    |
| [Caveling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Caveling&lang=ja)       | 22    | 22    |     |       |
| [Llama](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Llama&lang=ja)             | 19    | 19    |     |       |
| [Granite](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Granite&lang=ja)         | 18    | 18    |     |       |
| [Ling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Ling&lang=ja)               | 18    | 18    |     |       |
| [Qwen-Image](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Qwen-Image&lang=ja)   | 17    | 1     | 16  |       |
| [Recursive](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Recursive&lang=ja)     | 17    | 17    |     |       |
| [Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Spark&lang=ja)             | 17    | 17    |     |       |
| [SenseNova](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=SenseNova&lang=ja)     | 16    | 16    |     |       |
| [Qwopus](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Qwopus&lang=ja)           | 15    | 15    |     |       |
| [DaisyRose](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=DaisyRose&lang=ja)     | 13    | 13    |     |       |
| [Edge0](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Edge0&lang=ja)             | 12    | 12    |     |       |
| [MiniMax](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=MiniMax&lang=ja)         | 12    | 12    |     |       |
| [Devstral](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Devstral&lang=ja)       | 11    | 11    |     |       |
| [Mellum](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Mellum&lang=ja)           | 11    | 11    |     |       |
| [Ministral](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Ministral&lang=ja)     | 11    | 11    |     |       |
| [Laguna](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Laguna&lang=ja)           | 10    | 10    |     |       |
| [Kimi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Kimi&lang=ja)               | 6     | 6     |     |       |
| [LTX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=LTX&lang=ja)                 | 6     |       |     | 6     |
| [ACE-Step](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=ACE-Step&lang=ja)       | 4     |       |     | 4     |
| [Flux](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Flux&lang=ja)               | 4     | 1     | 3   |       |
| [Wan](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Wan&lang=ja)                 | 3     |       |     | 3     |
| [Z-Image](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Z-Image&lang=ja)         | 2     |       | 2   |       |
| [Other](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Other&lang=ja)             | 264   | 264   |     |       |

## エンジン別

エンジン名は表記を統一しています（`scripts/normalize_engines.py`）。元の表記は `engine_note` に残しています。

| エンジン                                                                                                                                                                                                     | レシピ数  |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| [oMLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=oMLX&lang=ja)                                                                                                   | 14021 |
| [Strata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata&lang=ja)                                                                                               | 548   |
| [llama.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp&lang=ja)                                                                                         | 362   |
| [TensorFold](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold&lang=ja)                                                                                       | 132   |
| [vLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=vLLM&lang=ja)                                                                                                   | 132   |
| [Splash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Splash&lang=ja)                                                                                               | 61    |
| [Project Maya](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Project%20Maya&lang=ja)                                                                                 | 51    |
| [MLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MLX&lang=ja)                                                                                                     | 49    |
| [SGLang](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SGLang&lang=ja)                                                                                               | 38    |
| [Basalt](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Basalt&lang=ja)                                                                                               | 35    |
| [warpgrid](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=warpgrid&lang=ja)                                                                                           | 29    |
| [llama.cpp (tandem.cpp fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28tandem.cpp%20fork%29&lang=ja)                                             | 27    |
| [ExLlama](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ExLlama&lang=ja)                                                                                             | 23    |
| [TensorRT Edge-LLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorRT%20Edge-LLM&lang=ja)                                                                       | 23    |
| [Ollama](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Ollama&lang=ja)                                                                                               | 22    |
| [PolyStrata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=PolyStrata&lang=ja)                                                                                       | 22    |
| [mlx-serve](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mlx-serve&lang=ja)                                                                                         | 22    |
| [ComfyUI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ComfyUI&lang=ja)                                                                                             | 19    |
| [llama.cpp (PrismML fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28PrismML%20fork%29&lang=ja)                                                   | 18    |
| [MTPLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MTPLX&lang=ja)                                                                                                 | 14    |
| [Radiance](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Radiance&lang=ja)                                                                                           | 13    |
| [Magnitude](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Magnitude&lang=ja)                                                                                         | 10    |
| [Tessera](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tessera&lang=ja)                                                                                             | 10    |
| [edge0](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=edge0&lang=ja)                                                                                                 | 10    |
| [Abyss](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Abyss&lang=ja)                                                                                                 | 9     |
| [RustingStrata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=RustingStrata&lang=ja)                                                                                 | 9     |
| [OXIL](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=OXIL&lang=ja)                                                                                                   | 8     |
| [spark-ds41f](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=spark-ds41f&lang=ja)                                                                                     | 8     |
| [DFlash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=DFlash&lang=ja)                                                                                               | 7     |
| [Halogen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Halogen&lang=ja)                                                                                             | 7     |
| [Mjolnir](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Mjolnir&lang=ja)                                                                                             | 7     |
| [gufo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gufo&lang=ja)                                                                                                   | 7     |
| [sushi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=sushi&lang=ja)                                                                                                 | 7     |
| [Carnelian](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Carnelian&lang=ja)                                                                                         | 6     |
| [Kapitsa](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Kapitsa&lang=ja)                                                                                             | 6     |
| [QEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=QEngine&lang=ja)                                                                                             | 6     |
| [TabbyAPI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TabbyAPI&lang=ja)                                                                                           | 6     |
| [ds4 (DwarfStar)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ds4%20%28DwarfStar%29&lang=ja)                                                                       | 6     |
| [gr8](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gr8&lang=ja)                                                                                                     | 6     |
| [Rapid-MLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Rapid-MLX&lang=ja)                                                                                         | 5     |
| [b5060-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=b5060-exl3&lang=ja)                                                                                       | 5     |
| [llama-modchip](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama-modchip&lang=ja)                                                                                 | 5     |
| [spark-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=spark-engine&lang=ja)                                                                                   | 5     |
| [tona-server](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=tona-server&lang=ja)                                                                                     | 5     |
| [tqLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=tqLLM&lang=ja)                                                                                                 | 5     |
| [Hibana](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Hibana&lang=ja)                                                                                               | 4     |
| [LexiEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LexiEngine&lang=ja)                                                                                       | 4     |
| [MayaInk-AMD](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MayaInk-AMD&lang=ja)                                                                                     | 4     |
| [Radiance (fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Radiance%20%28fork%29&lang=ja)                                                                       | 4     |
| [Tandem-vLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tandem-vLLM&lang=ja)                                                                                     | 4     |
| [YASAKANI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=YASAKANI&lang=ja)                                                                                           | 4     |
| [b70-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=b70-exl3&lang=ja)                                                                                           | 4     |
| [capy-flash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=capy-flash&lang=ja)                                                                                       | 4     |
| [chonk.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=chonk.cpp&lang=ja)                                                                                         | 4     |
| [ninfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ninfer&lang=ja)                                                                                               | 4     |
| [ocak](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ocak&lang=ja)                                                                                                   | 4     |
| [xe-serve](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=xe-serve&lang=ja)                                                                                           | 4     |
| [ArcAngel](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ArcAngel&lang=ja)                                                                                           | 3     |
| [Atomic Engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Atomic%20Engine&lang=ja)                                                                               | 3     |
| [Betelgeuse](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Betelgeuse&lang=ja)                                                                                       | 3     |
| [Brilliance](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Brilliance&lang=ja)                                                                                       | 3     |
| [Ferrite](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Ferrite&lang=ja)                                                                                             | 3     |
| [Gufo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Gufo&lang=ja)                                                                                                   | 3     |
| [Seppia](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Seppia&lang=ja)                                                                                               | 3     |
| [TandemLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TandemLLM&lang=ja)                                                                                         | 3     |
| [amperegen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=amperegen&lang=ja)                                                                                         | 3     |
| [flash-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=flash-engine&lang=ja)                                                                                   | 3     |
| [llama.cpp (agentionai fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28agentionai%20fork%29&lang=ja)                                             | 3     |
| [2stroke](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=2stroke&lang=ja)                                                                                             | 2     |
| [ACE-Step](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ACE-Step&lang=ja)                                                                                           | 2     |
| [ALDRISE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ALDRISE&lang=ja)                                                                                             | 2     |
| [B-Line](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=B-Line&lang=ja)                                                                                               | 2     |
| [BFL reference code](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BFL%20reference%20code&lang=ja)                                                                   | 2     |
| [BigMoeOnEdge](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BigMoeOnEdge&lang=ja)                                                                                   | 2     |
| [BitRun](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BitRun&lang=ja)                                                                                               | 2     |
| [Ember](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Ember&lang=ja)                                                                                                 | 2     |
| [Espetero](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Espetero&lang=ja)                                                                                           | 2     |
| [FastLocalExperts](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FastLocalExperts&lang=ja)                                                                           | 2     |
| [Foundry Local](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Foundry%20Local&lang=ja)                                                                               | 2     |
| [FreeToken](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FreeToken&lang=ja)                                                                                         | 2     |
| [Front_Eagle739 streaming stack](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Front_Eagle739%20streaming%20stack&lang=ja)                                           | 2     |
| [Infernix](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Infernix&lang=ja)                                                                                           | 2     |
| [Kindi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Kindi&lang=ja)                                                                                                 | 2     |
| [L0xRE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=L0xRE&lang=ja)                                                                                                 | 2     |
| [LM Studio](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LM%20Studio&lang=ja)                                                                                       | 2     |
| [LeanSonic](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LeanSonic&lang=ja)                                                                                         | 2     |
| [MLX Swift](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MLX%20Swift&lang=ja)                                                                                       | 2     |
| [NVIDIA Flare](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NVIDIA%20Flare&lang=ja)                                                                                 | 2     |
| [NanoAttention](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NanoAttention&lang=ja)                                                                                 | 2     |
| [Neutrino](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Neutrino&lang=ja)                                                                                           | 2     |
| [Pico](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Pico&lang=ja)                                                                                                   | 2     |
| [REXL3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=REXL3&lang=ja)                                                                                                 | 2     |
| [Sleek](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Sleek&lang=ja)                                                                                                 | 2     |
| [SmallTide](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SmallTide&lang=ja)                                                                                         | 2     |
| [Speedy](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Speedy&lang=ja)                                                                                               | 2     |
| [Strata (Strata-DS fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28Strata-DS%20fork%29&lang=ja)                                                     | 2     |
| [Strata (Strata-rdna3 fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28Strata-rdna3%20fork%29&lang=ja)                                               | 2     |
| [Surogate](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Surogate&lang=ja)                                                                                           | 2     |
| [TandemEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TandemEngine&lang=ja)                                                                                   | 2     |
| [TensorRT Edge-LLM (Embedl fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorRT%20Edge-LLM%20%28Embedl%20fork%29&lang=ja)                                   | 2     |
| [TideLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TideLM&lang=ja)                                                                                               | 2     |
| [WHIRL](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=WHIRL&lang=ja)                                                                                                 | 2     |
| [Xolotl](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Xolotl&lang=ja)                                                                                               | 2     |
| [affinity](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=affinity&lang=ja)                                                                                           | 2     |
| [colibri](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=colibri&lang=ja)                                                                                             | 2     |
| [dmlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dmlx&lang=ja)                                                                                                   | 2     |
| [dspine-hybrid-mlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dspine-hybrid-mlx&lang=ja)                                                                         | 2     |
| [dsx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dsx&lang=ja)                                                                                                     | 2     |
| [hrx-loom](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=hrx-loom&lang=ja)                                                                                           | 2     |
| [inferrax](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inferrax&lang=ja)                                                                                           | 2     |
| [llama.cpp (OpenBMB fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28OpenBMB%20fork%29&lang=ja)                                                   | 2     |
| [mirai-s-ada](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mirai-s-ada&lang=ja)                                                                                     | 2     |
| [pi-splash-server](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=pi-splash-server&lang=ja)                                                                           | 2     |
| [pico-dgx-ds4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=pico-dgx-ds4&lang=ja)                                                                                   | 2     |
| [qwen4-m3pro-turbo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen4-m3pro-turbo&lang=ja)                                                                         | 2     |
| [spark.cu](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=spark.cu&lang=ja)                                                                                           | 2     |
| [strata-mlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=strata-mlx&lang=ja)                                                                                       | 2     |
| [Annul](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Annul&lang=ja)                                                                                                 | 1     |
| [ArcFlash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ArcFlash&lang=ja)                                                                                           | 1     |
| [Athena Engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Athena%20Engine&lang=ja)                                                                               | 1     |
| [Avalon](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Avalon&lang=ja)                                                                                               | 1     |
| [BARE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BARE&lang=ja)                                                                                                   | 1     |
| [BeeLLama-Low](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BeeLLama-Low&lang=ja)                                                                                   | 1     |
| [Bloodling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Bloodling&lang=ja)                                                                                         | 1     |
| [C2Si](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=C2Si&lang=ja)                                                                                                   | 1     |
| [CIRU](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=CIRU&lang=ja)                                                                                                   | 1     |
| [Caldera](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Caldera&lang=ja)                                                                                             | 1     |
| [DUNNO](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=DUNNO&lang=ja)                                                                                                 | 1     |
| [DankAttn](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=DankAttn&lang=ja)                                                                                           | 1     |
| [Dlúth](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Dl%C3%BAth&lang=ja)                                                                                            | 1     |
| [FLE Link](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FLE%20Link&lang=ja)                                                                                         | 1     |
| [FLYX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FLYX&lang=ja)                                                                                                   | 1     |
| [FlashRT](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FlashRT&lang=ja)                                                                                             | 1     |
| [Frankengine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Frankengine&lang=ja)                                                                                     | 1     |
| [Geezuz](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Geezuz&lang=ja)                                                                                               | 1     |
| [Halowin Bubo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Halowin%20Bubo&lang=ja)                                                                                 | 1     |
| [HorizonKV](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=HorizonKV&lang=ja)                                                                                         | 1     |
| [HyperInkling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=HyperInkling&lang=ja)                                                                                   | 1     |
| [HyperQwen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=HyperQwen&lang=ja)                                                                                         | 1     |
| [Inferencer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Inferencer&lang=ja)                                                                                       | 1     |
| [Inkling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Inkling&lang=ja)                                                                                             | 1     |
| [InklingEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=InklingEngine&lang=ja)                                                                                 | 1     |
| [IronMLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=IronMLX&lang=ja)                                                                                             | 1     |
| [JITEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=JITEngine&lang=ja)                                                                                         | 1     |
| [JustFit](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=JustFit&lang=ja)                                                                                             | 1     |
| [Kapitsa 0.2.19 + KFlash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Kapitsa%200.2.19%20%2B%20KFlash&lang=ja)                                                     | 1     |
| [Leo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Leo&lang=ja)                                                                                                     | 1     |
| [LightX2V](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LightX2V&lang=ja)                                                                                           | 1     |
| [LlamAmpere](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LlamAmpere&lang=ja)                                                                                       | 1     |
| [Loom](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Loom&lang=ja)                                                                                                   | 1     |
| [MLX Swift (PrismML fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MLX%20Swift%20%28PrismML%20fork%29&lang=ja)                                                 | 1     |
| [Mantissa](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Mantissa&lang=ja)                                                                                           | 1     |
| [Maya Engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Maya%20Engine&lang=ja)                                                                                   | 1     |
| [MiaAI recipe](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MiaAI%20recipe&lang=ja)                                                                                 | 1     |
| [MiaAI-Lab 2x-DGX-Sparks](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MiaAI-Lab%202x-DGX-Sparks&lang=ja)                                                           | 1     |
| [MoEShift](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MoEShift&lang=ja)                                                                                           | 1     |
| [Mylodon](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Mylodon&lang=ja)                                                                                             | 1     |
| [NInfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NInfer&lang=ja)                                                                                               | 1     |
| [NInfer-all RTX4090](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NInfer-all%20RTX4090&lang=ja)                                                                     | 1     |
| [NInferno](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NInferno&lang=ja)                                                                                           | 1     |
| [NVIDIA Hyperflare](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NVIDIA%20Hyperflare&lang=ja)                                                                       | 1     |
| [NVIDIA Sol](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NVIDIA%20Sol&lang=ja)                                                                                     | 1     |
| [Nest](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Nest&lang=ja)                                                                                                   | 1     |
| [Nosia Nano](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Nosia%20Nano&lang=ja)                                                                                     | 1     |
| [Osaurus](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Osaurus&lang=ja)                                                                                             | 1     |
| [Osmos](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Osmos&lang=ja)                                                                                                 | 1     |
| [PLI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=PLI&lang=ja)                                                                                                     | 1     |
| [Paiton](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Paiton&lang=ja)                                                                                               | 1     |
| [Pyroclast](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Pyroclast&lang=ja)                                                                                         | 1     |
| [Qwentin](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Qwentin&lang=ja)                                                                                             | 1     |
| [RAD](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=RAD&lang=ja)                                                                                                     | 1     |
| [ReVolta](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ReVolta&lang=ja)                                                                                             | 1     |
| [SGLang (Penny Royal fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SGLang%20%28Penny%20Royal%20fork%29&lang=ja)                                               | 1     |
| [Sixi-ASI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Sixi-ASI&lang=ja)                                                                                           | 1     |
| [SonicBoom](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SonicBoom&lang=ja)                                                                                         | 1     |
| [Strata (SirDebugALot Pascal fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28SirDebugALot%20Pascal%20fork%29&lang=ja)                               | 1     |
| [Strata (TCP layer split fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28TCP%20layer%20split%20fork%29&lang=ja)                                     | 1     |
| [Strata (milpster mixed-rocm-cuda fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28milpster%20mixed-rocm-cuda%20fork%29&lang=ja)                     | 1     |
| [Strata (sergqwer fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28sergqwer%20fork%29&lang=ja)                                                       | 1     |
| [Strata (strata-metal fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28strata-metal%20fork%29&lang=ja)                                               | 1     |
| [Strata (syoyo fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28syoyo%20fork%29&lang=ja)                                                             | 1     |
| [Strata (zapabob fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28zapabob%20fork%29&lang=ja)                                                         | 1     |
| [Strigid](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strigid&lang=ja)                                                                                             | 1     |
| [Strim](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strim&lang=ja)                                                                                                 | 1     |
| [Sushi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Sushi&lang=ja)                                                                                                 | 1     |
| [Tarkh](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tarkh&lang=ja)                                                                                                 | 1     |
| [TensorFold (BLACKFURY fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold%20%28BLACKFURY%20fork%29&lang=ja)                                             | 1     |
| [TensorFold (SergiioB fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold%20%28SergiioB%20fork%29&lang=ja)                                               | 1     |
| [TensorFold (mcclanahanaman fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold%20%28mcclanahanaman%20fork%29&lang=ja)                                   | 1     |
| [TorcLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TorcLM&lang=ja)                                                                                               | 1     |
| [Torch](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Torch&lang=ja)                                                                                                 | 1     |
| [Tortoise](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tortoise&lang=ja)                                                                                           | 1     |
| [VoidInfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=VoidInfer&lang=ja)                                                                                         | 1     |
| [XeMaya](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=XeMaya&lang=ja)                                                                                               | 1     |
| [XeStrata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=XeStrata&lang=ja)                                                                                           | 1     |
| [ZINC](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ZINC&lang=ja)                                                                                                   | 1     |
| [arc-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=arc-engine&lang=ja)                                                                                       | 1     |
| [arcint](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=arcint&lang=ja)                                                                                               | 1     |
| [b70-soft-mxfp4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=b70-soft-mxfp4&lang=ja)                                                                               | 1     |
| [delta-inference-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=delta-inference-engine&lang=ja)                                                               | 1     |
| [dsgb10](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dsgb10&lang=ja)                                                                                               | 1     |
| [elpis (ExLlamaV3 patch)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=elpis%20%28ExLlamaV3%20patch%29&lang=ja)                                                     | 1     |
| [exl3xpu](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=exl3xpu&lang=ja)                                                                                             | 1     |
| [gbx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gbx&lang=ja)                                                                                                     | 1     |
| [gufo (mikealanni fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gufo%20%28mikealanni%20fork%29&lang=ja)                                                       | 1     |
| [h3-image-mlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=h3-image-mlx&lang=ja)                                                                                   | 1     |
| [ik_llama.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ik_llama.cpp&lang=ja)                                                                                   | 1     |
| [ik_llama.cpp (Mcniiby fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ik_llama.cpp%20%28Mcniiby%20fork%29&lang=ja)                                             | 1     |
| [inferd](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inferd&lang=ja)                                                                                               | 1     |
| [inkling-2-mini-magneto](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inkling-2-mini-magneto&lang=ja)                                                               | 1     |
| [inkmax](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inkmax&lang=ja)                                                                                               | 1     |
| [invram-run](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=invram-run&lang=ja)                                                                                       | 1     |
| [libosmos](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=libosmos&lang=ja)                                                                                           | 1     |
| [llama.blood](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.blood&lang=ja)                                                                                     | 1     |
| [llama.cpp (Ajay9o9 dspine fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28Ajay9o9%20dspine%20fork%29&lang=ja)                                   | 1     |
| [llama.cpp (Embedl fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28Embedl%20fork%29&lang=ja)                                                     | 1     |
| [llama.cpp (achyudh Adaptive KV Streaming fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28achyudh%20Adaptive%20KV%20Streaming%20fork%29&lang=ja) | 1     |
| [llama.cpp (kanten2 fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28kanten2%20fork%29&lang=ja)                                                   | 1     |
| [llama.cpp (llama-halo-hybrid fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28llama-halo-hybrid%20fork%29&lang=ja)                               | 1     |
| [llama.cpp (mirai-s fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28mirai-s%20fork%29&lang=ja)                                                   | 1     |
| [llama.cpp (pinkmanwest fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28pinkmanwest%20fork%29&lang=ja)                                           | 1     |
| [llama.cpp (vahpetr fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28vahpetr%20fork%29&lang=ja)                                                   | 1     |
| [lxe Rust/CUDA runner](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=lxe%20Rust/CUDA%20runner&lang=ja)                                                               | 1     |
| [maya-ik2](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=maya-ik2&lang=ja)                                                                                           | 1     |
| [mflux](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mflux&lang=ja)                                                                                                 | 1     |
| [moe-cache](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=moe-cache&lang=ja)                                                                                         | 1     |
| [moex](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=moex&lang=ja)                                                                                                   | 1     |
| [mometal](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mometal&lang=ja)                                                                                             | 1     |
| [muse-inference](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=muse-inference&lang=ja)                                                                               | 1     |
| [nemochonk-5070](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=nemochonk-5070&lang=ja)                                                                               | 1     |
| [pulsar-inference-stack](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=pulsar-inference-stack&lang=ja)                                                               | 1     |
| [qwen36-35b-a3b-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen36-35b-a3b-exl3&lang=ja)                                                                     | 1     |
| [qwen38-27b-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen38-27b-exl3&lang=ja)                                                                             | 1     |
| [qwen38-megakernel](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen38-megakernel&lang=ja)                                                                         | 1     |
| [qwengine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwengine&lang=ja)                                                                                           | 1     |
| [rec](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=rec&lang=ja)                                                                                                     | 1     |
| [sparkinfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=sparkinfer&lang=ja)                                                                                       | 1     |
| [stable-diffusion.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=stable-diffusion.cpp&lang=ja)                                                                   | 1     |
| [swizzle-rt](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=swizzle-rt&lang=ja)                                                                                       | 1     |
| [tierlm](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=tierlm&lang=ja)                                                                                               | 1     |
| [uzu](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=uzu&lang=ja)                                                                                                     | 1     |
| [webyIQ](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=webyIQ&lang=ja)                                                                                               | 1     |
| [yasakani](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=yasakani&lang=ja)                                                                                           | 1     |
| [Unspecified](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Unspecified&lang=ja)                                                                                     | 96    |

<p align="center"><img src="docs/budget-tiers.ja.png" width="860" alt="棒グラフ：予算帯ごとの最速テキスト構成（実測と公称）"></p>


## 第 1 段階 · 2,500 ドルまで

*中古の 3090/4090、MI50/V100、Strix Halo、R9700* · 73 件 · 実測、公式、主張・伝聞の順に並べ、同じレベル内では速い順


**📝 テキスト**

- **Qwen3.8-27B** · Geezuz `Q4_K_M` — 2× RTX 3090 → **190 tok/s** ✅ [出典](https://github.com/ohgeebtw/geezuz-qwen3.8-27b-dual-gpu)
- **LFM2.5-24B-A2B** · llama.cpp `Q4` — RTX 5060 Ti 16GB → **162 tok/s** ✅ [出典](https://x.com/niklaslenz_ai/status/2110469931011612895)
- **Qwen3.8-27B** · DFlash `EXL3 4.0bpw + DFlash2 3-bit…` — RTX 4090 24GB → **121 tok/s** ✅ [出典](https://x.com/yume_arasaki/status/2100595901006008791)
- **Qwen3.8-Flash-Next** · Strata `Strata · IQ3_S` — RTX 3090 24GB + 64GB RAM → **120.8 tok/s** ✅ [出典](https://x.com/needmorevram/status/2105050786938118599)
- **Qwen3.8-Flash-Next** · Strata `Q2_0` — AMD Radeon AI PRO R9700 → **100 tok/s** ✅ [出典](https://x.com/TechPractice1/status/2105338176055509376) · [手順](recipes/x-009.ja.md)
- **Qwen3.8-27B** · llama.cpp `llama.cpp + MTP` — AMD RX 7900 XTX → **85.4 tok/s** ✅ [出典](https://x.com/sudoingX/status/2094673741125140658)
- **Qwen3.8-Flash-Next Abliterated** · Strata `GSQ-RCO IQ3_S` — RX 7900 XTX 24GB + 96GB DDR5-6400 + Ryzen 9 9950X → **82.5 tok/s** ✅ [出典](https://github.com/Niko1221/Strata/issues/2938)
- **Qwen3.8-Flash-Next** · Strata `GSQ-RCO IQ3_XXS` — RTX 4090 24GB + RAM → **78.6 tok/s** ✅ [出典](https://x.com/BrianMRey/status/2103789711311413320)
- **Qwen3.8-Flash-Next** · Strata `Gyro-S` — AMD Radeon AI PRO R9700 32GB → **75.56 tok/s** ✅ [出典](https://x.com/doplxyz/status/2112892025607750061)
- **Qwen3.8-27B** · llama.cpp `unsloth Qwen3.8-27B-UD-Q4_K…` — 1× RTX 3090 24GB+ Ryzen 9 5900X + 62GB RAM → **70.9 tok/s** ✅ [出典](https://homebrewserver.club/ollama-vs-llama-cpp-vs-lm-studio-vs-vllm.html)
- *…ほか 54 件は[エクスプローラー](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=ja)で。*

**🖼️ 画像**

- **Qwen-Image 2.1** · ComfyUI `Comfy-Org INT8 · ComfyUI` — RTX 4090 24GB → 8.1 s / 1024²（40 ステップ）；30.2 s / 2048×1152（50 ステップ）；ピーク 16.2GB ✅ [出典](https://x.com/yume_arasaki/status/2102176739359404499) · [手順](recipes/image-001.ja.md)
- **Qwen-Image 2.1** · ComfyUI `ComfyUI` — Mac M4 Pro → 3 分 52 秒 / 枚（768 編集） ✅ [出典](https://x.com/gabeciii/status/2116171024106401889)
- **Z-Image Turbo** · ComfyUI `ComfyUI` — RTX 3090 24GB → 2048px 約 8 s / 枚；別の利用者はウォームアップ後 12 s ✅ [出典](https://x.com/michaelricks/status/2104959036353356058)
- **Qwen-Image 2.1** `INT8` — RTX 3090 → 82–96 s / 2K（公開の領収） 🔁 [出典](https://x.com/yume_arasaki/status/2102176739359404499)

**🎬 動画・音声**

- **MiniMax H3** · ComfyUI `ComfyUI` — RTX 4090 → 5 s クリップ ~91 s；15 s ~8 分；960×544×5s 約 50 s ✅ [出典](https://x.com/yume_arasaki/status/2097790831323427046)
- **MiniMax H3** · ComfyUI `ComfyUI` — RTX 3090 → 11 s 動画 13 分 ✅ [出典](https://x.com/natehalko/status/2103538997146611890)
- **FastH3 V2 / Trim** `FP8` — RTX 4090 24GB → 480p 5s：54.6 / 43.9 s；768p：154.6 / 132.8 s；8GB 制限 Trim 82.0 s 🏛️ [出典](https://haoailab.com/blogs/fasth3-rtx/)
- **MiniMax H3 Ref2VA** · ComfyUI `INT8 DiT+ NVFP4 + Turbo 4-s…` — RTX 4090 24GB → 1344×768×5.16s（24 fps / 124 フレーム）：ウォーム時の実時間約 72 s（初回約 95.2 s）；ピーク VRA… 🏛️ [出典](https://github.com/Kablex/ComfyUI-Ref2VA-VSA)
- **ACE-Step 1.5** — RTX 3090 → 曲全体 <10 s（宣伝投稿） 🔁 [出典](https://x.com/simplifyinAI/status/2091935190335754493)

## 第 2 段階 · 2,500〜7,000 ドル

*RTX 5090 1 枚、DGX Spark 1 台、Mac Studio Max* · 186 件 · 実測、公式、主張・伝聞の順に並べ、同じレベル内では速い順


**📝 テキスト**

- **Qwen3.8-Flash-Next** · Basalt `GSQ-RCO Q2_0` — 1× RTX 5090 32GB + 59GB RAM → **500.4 tok/s** ✅ [出典](https://x.com/witcheer/status/2120154520843882651)
- **LFM2.5-24B-A2B** · llama.cpp `Q4` — RTX 5090 32GB → **351.5 tok/s** ✅ [出典](https://x.com/niklaslenz_ai/status/2110469931011612895)
- **NVIDIA Nemotron 3.5 Bolt 74B-A9B** · llama.cpp `NVIDIA IQ2_XXS 24GB GGUF + …` — RTX 5090 32GB → **343 tok/s** ✅ [出典](https://www.reddit.com/r/LocalLLM/comments/1xap599/)
- **Qwen3.8-Flash-Next** · Basalt `NVIDIA NVFP4+ KV` — RTX 5090 32GB + Core Ultra 9 285K + 247GB DDR5 → **242 tok/s** ✅ [出典](https://www.reddit.com/r/LocalLLaMA/comments/1xcp0mf/)
- **Qwen3.8-Flash-Next** · Strata `Q2_0` — 1× RTX 5090 32GB+ Xeon Gold 5218 → **231.5 tok/s** ✅ [出典](https://github.com/Niko1221/Strata/pull/5875)
- **Qwen3.8-Flash-Next** · Strata `ISTA-DASLab GSQ-RCO IQ3_S` — RTX 5090 32GB + 121GB DDR5 → **227 tok/s** ✅ [出典](https://x.com/lyesbahi/status/2117545259358196187)
- **MiniCPM-V 4.7 35B-A3B** · llama.cpp `Q4_K_M` — RTX 5090 → **208 tok/s** ✅ [出典](https://x.com/Blackwellboy/status/2110717843121881380)
- **Qwen3.8-Flash-Next** · Strata `ISTA-DASLab GSQ-RCO GGUF IQ…` — RTX 5090 32GB → **204 tok/s** ✅ [出典](https://x.com/niklaslenz_ai/status/2110132306061013386)
- **Qwen3.8-Flash-Next** · Strata `GSQ RCO IQ3_XXS` — RTX 5090 32GB+ Ryzen 7 9800X3D + 60.5GB DDR5 → **202.1 tok/s** ✅ [出典](https://github.com/Niko1221/Strata/pull/2165)
- **Qwen3.8-Flash-Next** · Radiance (fork) `Q4` — 2× AMD R9700 32GB + 64GB DDR5 → **176 tok/s** ✅ [出典](https://www.reddit.com/r/LocalLLaMA/comments/1x640u6/)
- *…ほか 156 件は[エクスプローラー](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=ja)で。*

**🖼️ 画像**

- **Qwen-Image 2.1** · TensorFold `TensorFold NVFP4 / FP8 / GG…` — RTX 5090 @450W → 4.53 s / 6.94 s / 13.87 s（1024²，25 ステップ；NVFP4 ピーク 22.9GB；画像と Q6 完全には一… ✅ [出典](https://x.com/niklaslenz_ai/status/2106465941177487871)
- **Qwen-Image 2.1** `int8 · 25 · 1MP` — RTX 5090 32GB → Qwen-Image 2.1 ベースモデル，int8，25 ステップ，1MP：1 枚あたり 5.2 s（最近 200 枚の中央値），約 6… ✅ [出典](https://x.com/MoonlitMaven/status/2109206953507291214)
- **Qwen-Image-2.1-Turbo** `Turbo 8 vs Base 40` — RTX 5090 → 29 s vs 108 s / 枚（2048²） ✅ [出典](https://x.com/niklaslenz_ai/status/2108609693941920176)
- **Z-Image Turbo vs Qwen-Image 2.1** `prompt seed 20` — RTX 5090 → Z-Image 約 2×（絶対時間の記載なし）；品質 Qwen 9:6 勝ち ✅ [出典](https://x.com/princedoesai/status/2109376490009743713)
- **MiniMax-H3-Image** · SGLang `6 · Auto` — 1× DGX Spark → Official SGLang Diffusion cookbook. One DGX Spark, Auto resident nati…（英語） 🏛️ [出典](https://docs.sglang.io/cookbook/diffusion/MiniMax/MiniMax-H3-Image)
- **Qwen-Image 2.1** — RTX 5090 → 13.5 s → 1.9 s / 枚（ベンダー公称） 📣 [出典](https://x.com/fractalyze_io/status/2105207217452695841)
- **Qwen-Image 2.1** `LightX2V / BennyDaBall NVFP…` — RTX 5090 32GB → 5.93 s；NVFP4 6.7 s vs INT8 7.6 s vs BF16 15.6 s（1024²） 🔁 [出典](https://x.com/yume_arasaki/status/2103277400234860878)
- **Qwen-Image 2.1** · SGLang `spark-image-lab BF16 / SGLa…` — 1× DGX Spark → 52.6 s / 1024²；SGLang 表：Spark 35.4 s，4090 18.7 s 🔁 [出典](https://x.com/yume_arasaki/status/2103277400234860878)

**🎬 動画・音声**

- **MiniMax H3** · ComfyUI `ComfyUI + SageAttention` — RTX 5090 → 1280×736×5s：242 s → 168 s ✅ [出典](https://x.com/RKAScope/status/2084359480926503182)
- **MiniMax H3 vs FastH3 Turbo** `seed` — RTX 5090 → 15 s クリップ：11 分 55 秒 vs 2 分 6 秒 ✅ [出典](https://x.com/Sogni_Protocol/status/2097254959729246550)
- **MiniMax H3** · NVIDIA Sol `NVIDIA Sol` — 1× DGX Spark → Sol：480p 5 s 約 68 s（NVIDIA 公表 56 s）；Sol なし >400 s；Sol なし 720p 20 ステップ… ✅ [出典](https://x.com/yume_arasaki/status/2100734364908986511)
- **MiniMax H3 vs LTX-2.3 Eros** `3 prompt` — 1× DGX Spark → 864×480×5s：H3 平均 270 s；LTX 154 s（1.76×） ✅ [出典](https://x.com/YRSM_Simon/status/2084222856972456336)
- **LTX-2.3** · ComfyUI `ComfyUI` — RTX 5090 → 10 s 約 90 s（より弱い GPU 約 6×） ✅ [出典](https://x.com/freshstartsnow/status/2092263835591655773)
- **LTX-2.5** `LoRA` — RTX 5090 → 720p/10 s：61.11 s；1080p/10 s：189.90 s ✅ [出典](https://x.com/PhotogenicWeekE/status/2087298681137701274)
- **FastH3 V2** `NVFP4` — RTX 5090 32GB → 832×480×5s：14.8 s；1344×768×5s：38.6 s（音声あり，エンドツーエンド） 🏛️ [出典](https://haoailab.com/blogs/fasth3-rtx/) · [手順](recipes/video-audio-001.ja.md)
- **FastH3 Trim** `NVFP4` — RTX 5090 → 480p 5s：13.4 s；768p：35.4 s 🏛️ [出典](https://haoailab.com/blogs/fasth3-rtx/)
- **FastH3 V2 / Trim** `NVFP4` — 1× / 2× DGX Spark → 1×：480p 141.4 / 125.8 s，Trim 768p 340.1 s；2×：87.2 / 78.3 s 🏛️ [出典](https://haoailab.com/blogs/fasth3-rtx/)
- **Wan2.1 14B** `97% + 3 + FP8` — RTX 5090 → Wan2.1-T2V-14B 720P：50 ステップ CFG 密なベースライン 4,769 s → 3 ステップCFG なし 18 s（… 🏛️ [出典](https://arxiv.org/abs/2609.23153)
- **MiniMax H3** · LightX2V — RTX 5090 → 768×1344 15s 動画+音声 ≈72 s（定常状態、含まず MP4 書き出し；ベースライン ~26 分） 🏛️ [出典](https://x.com/LightX2V/status/2108769912009424976)
- **ACE-Step 1.5 + LTX-2.3** · ComfyUI `ComfyUI` — 1× DGX Spark → 2 分 05 秒曲一回で生成；+2:28 リップシンク動画エンドツーエンド 32 分 🔁 [出典](https://x.com/yume_arasaki/status/2100734364908986511)

## 第 3 段階 · 7,000〜14,000 ドル

*DGX Spark 2 台、Mac Studio Ultra* · 63 件 · 実測、公式、主張・伝聞の順に並べ、同じレベル内では速い順


**📝 テキスト**

- **Qwen3.8-Flash-Next** · oMLX `unsloth UD-Q6_K_XL` — Mac Studio M5 Ultra 256GB → **141 tok/s** ✅ [出典](https://www.reddit.com/r/LocalLLaMA/comments/1xdp654/)
- **Qwen3.8-Flash-Next 4/8-bit** · mlx-serve `4/8-bit mixed` — Mac Studio M5 Ultra 256GB → **126 tok/s** ✅ [出典](https://x.com/LocalSilicon/status/2106175358160793817)
- **DeepSeek-V4.1-Flash** · TensorFold — 2× DGX Spark → **95 tok/s** ✅ [出典](https://x.com/Urthoo/status/2106426248759005362)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `MiaAI EXL3 2.9bpw+ DSpark` — 2× DGX Spark → **88.7 tok/s** ✅ [出典](https://x.com/atasrb/status/2113681338532253775)
- **GLM-5.3-Flash** · TensorFold `MiaAI_lab EXL3 4 bpw` — 2× DGX Spark → **83 tok/s** ✅ [出典](https://x.com/atasrb/status/2117267112464925027)
- **DeepSeek-V4-Flash (0731 GA)** `FP8` — 2× DGX Spark → **82 tok/s** ✅ [出典](https://x.com/MiaAI_lab/status/2083326111144906836)
- **Ling-3.0-flash** · SGLang `FP8 + FP8 lm_head + MTP3` — 2× DGX Spark → **82 tok/s** ✅ [出典](https://x.com/atasrb/status/2116085996965990514)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `Mia-AiLab EXL3-EAQv1 2.9bpw…` — 2× DGX Spark → **80.7 tok/s** ✅ [出典](https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `bertholomus EXL3 2.5bpw` — 2× DGX Spark → **70.5 tok/s** ✅ [出典](https://x.com/niklaslenz_ai/status/2114094357020385570)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `BobClawblaw TensorFold e2e3…` — Mac Studio M5 Ultra 80C 256GB → **67.5 tok/s** ✅ [出典](https://github.com/BobClawblaw/deepseek-v41-flash-mlx-m5-ultra)
- *…ほか 53 件は[エクスプローラー](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=ja)で。*

## 第 4 段階 · 14,000〜30,000 ドル

*Spark 3〜4 台のクラスター、マルチ GPU ワークステーション* · 50 件 · 実測、公式、主張・伝聞の順に並べ、同じレベル内では速い順


**📝 テキスト**

- **Qwen3.8-27B** · SGLang `NVFP4` — RTX PRO 6000 → **300 tok/s** ✅ [出典](https://x.com/MiaAI_lab/status/2090327658508763516)
- **Qwen3.8-Flash-Next** · TensorFold `NVIDIA FP4 + MTP KV` — 1× RTX PRO 6000 Blackwell 96GB → **271.4 tok/s** ✅ [出典](https://x.com/MiaAI_lab/status/2117202027226783782)
- **Recursive Flint 40B-A2.5B** · llama.cpp `Q8_0 GGUF` — 1× RTX PRO 6000 Blackwell 96GB → **244 tok/s** ✅ [出典](https://www.reddit.com/r/nvidia/comments/1xd0f7x/)
- **Swift-1.5-Qwen3.8-Flash-Next** · ninfer `NVFP4+FP8 · MTP 3` — RTX PRO 6000 Blackwell 96GB @ 600W + 96GB DDR4 + Ryzen 5 56… → **238 tok/s** ✅ [出典](https://demietrich.com/blog/q3.8fn_engine_comparison/)
- **Qwen3.8-Flash-Next** · SGLang (Penny Royal fork) — 1× RTX PRO 6000 Blackwell 96GB → **200 tok/s** ✅ [出典](https://x.com/jhsmith409/status/2117236468871569860)
- **Qwen3.8-Flash-Next** · vLLM `NVFP4 · MTP 2` — RTX PRO 6000 Blackwell 96GB @ 600W + 96GB DDR4 + Ryzen 5 56… → **150 tok/s** ✅ [出典](https://demietrich.com/blog/q3.8fn_engine_comparison/)
- **DeepSeek-V4.1-Flash-1017** · spark-ds41f `1017` — 4× DGX Spark → **136 tok/s** ✅ [出典](https://x.com/machigurixmeru/status/2116835181558694130)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `LakyFx EXL3 3.5bpw` — 3× DGX Spark → **126.1 tok/s** ✅ [出典](https://x.com/laky_fx/status/2113654994847117605)
- **DeepSeek-V4.1-Flash** · TensorFold — 4× DGX Spark → **111 tok/s** ✅ [出典](https://x.com/kevintheo/status/2114654160293433558)
- **Qwen3.8-Flash-Next** · llama.cpp `Unsloth UD-Q4_K_XL · MTP 3` — RTX PRO 6000 Blackwell 96GB @ 600W + 96GB DDR4 + Ryzen 5 56… → **108 tok/s** ✅ [出典](https://demietrich.com/blog/q3.8fn_engine_comparison/)
- *…ほか 40 件は[エクスプローラー](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=ja)で。*

## 価格非公開

1 枚単位で価格が出ているマルチ GPU 構成、メモリ（＝価格）が不明な Mac など、単一の公開価格がないレシピ · 15855 件。上位のテキストレシピ（実測、公式、主張の順。同じレベル内では速い順）：

- **Qwen3.8-27B** · TensorFold `z-lab DFlash2` — 1× RTX 5090 → **538.1 tok/s** ✅ [出典](https://x.com/BobClawblaw/status/2114570274511405354)
- **LFM3-1.7B** · llama.cpp — RTX 3090 24GB → **384 tok/s** ✅ [出典](https://x.com/Layton_Gott/status/2115244678056464384)
- **Qwen3.8-Flash-Next** · QEngine `INT4 AutoRound` — 2× RTX 5090 32GB + Threadripper PRO 3975WX + 251GB RAM → **370 tok/s** ✅ [出典](https://www.reddit.com/r/LocalLLaMA/comments/1xjx0ez/)
- **LFM3-1.7B** · vLLM `KV` — 1× RTX 5080 16GB + Core i9-9900K + 64GB DDR4 → **332.2 tok/s** ✅ [出典](https://github.com/sybil-solutions/local-ai-registry/pull/565)
- **NemoChonk-Nano-95B-A7B-Preview** · vLLM `100%` — 2× RTX PRO 6000 Blackwell 96GB → **327.7 tok/s** ✅ [出典](https://github.com/sybil-solutions/local-ai-registry/pull/735)
- **Qwen3.8-Flash-Next** · vLLM `nvidia 4` — 1× RTX PRO 6000 Blackwell 96GB → **287 tok/s** ✅ [出典](https://www.reddit.com/r/LocalLLM/comments/1xj9ura/)
- **Nemotron-3.5-Lightning-30B-A3B** · TensorFold `TensorFold MLX 4-bit MTP` — Apple M5 Max 128GB → **279.7 tok/s** ✅ [出典](https://github.com/sybil-solutions/local-ai-registry/pull/638)
- **Qwen3.8-Flash-Next** · Strata `Q2_0` — RTX 5090 + Ryzen 9 9950X → **270.7 tok/s** ✅ [出典](https://github.com/Niko1221/Strata/issues/4166)
- **Qwen3.8-27B** · TensorFold `MLX 4-bit + z-lab DFlash2` — 1× RTX 5090 32GB → **268.2 tok/s** ✅ [出典](https://x.com/niklaslenz_ai/status/2114219401679376809)
- **Nemotron 3.5 Bolt 74B-A9B** · TensorFold `IQ2_XXS+ LiLiCorr` — 1× RTX 5090 32GB → **265.5 tok/s** ✅ [出典](https://x.com/niklaslenz_ai/status/2117321446376534247)
- **LFM3-1.7B** · llama.cpp `QAD-Q4_0 KV` — RTX 3060 12GB → **244 tok/s** ✅ [出典](https://x.com/DogukanUrker/status/2115163944788566445)
- **LFM3-VL-2B** · llama.cpp `LiquidAI QAD Q4_0+ mmproj Q…` — Apple M5 Max 128GB → **237.7 tok/s** ✅ [出典](https://github.com/sybil-solutions/local-ai-registry/pull/554)
- *…全 15855 件は[エクスプローラー](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=ja)で見られます。*


## エンジンとツール

| プロジェクト                                                             | ⭐ Star | ライブ                                                                                             | 最終 push    | 概要                                                                                                                              |
| ------------------------------------------------------------------ | ------ | ----------------------------------------------------------------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp)                 | 140.8k | ![stars](https://img.shields.io/github/stars/ggml-org/llama.cpp?style=flat&label=)              | 2026-12-26 | GGUF の定番エンジン（CPU/CUDA/ROCm/Vulkan/Metal）。                                                                                       |
| [vLLM](https://github.com/vllm-project/vllm)                       | 99.6k  | ![stars](https://img.shields.io/github/stars/vllm-project/vllm?style=flat&label=)               | 2026-12-26 | 高スループットな推論サーバー。Spark での MTP や同時実行のレシピに使われています。                                                                                  |
| [Strata](https://github.com/Niko1221/Strata)                       | 69.5k  | ![stars](https://img.shields.io/github/stars/Niko1221/Strata?style=flat&label=)                 | 2026-12-25 | MoE のエキスパートを VRAM・RAM・SSD に分けて載せる推論エンジン。12〜24GB の GPU 向けです。0.2.8 から、12GB 以下の RTX カードでは route prior が既定でオフです。                    |
| [SGLang](https://github.com/sgl-project/sglang)                    | 40.2k  | ![stars](https://img.shields.io/github/stars/sgl-project/sglang?style=flat&label=)              | 2026-12-26 | 推論サービング用フレームワーク。DGX Spark で DFlash2 と組み合わせて使われています。                                                                             |
| [MLX](https://github.com/ml-explore/mlx)                           | 29.6k  | ![stars](https://img.shields.io/github/stars/ml-explore/mlx?style=flat&label=)                  | 2026-12-26 | Apple の配列フレームワーク。Mac のレシピの多くはこれがベース。                                                                                            |
| [oMLX](https://github.com/jundot/omlx)                             | 26.3k  | ![stars](https://img.shields.io/github/stars/jundot/omlx?style=flat&label=)                     | 2026-12-26 | Apple Silicon 向けの MLX サーバー。連続バッチ処理と、KV/SSD の階層キャッシュに対応。                                                                         |
| [ds4 (DwarfStar)](https://github.com/antirez/ds4)                  | 25.3k  | ![stars](https://img.shields.io/github/stars/antirez/ds4?style=flat&label=)                     | 2026-12-26 | DeepSeek 4 Flash/PRO 向けのローカル推論エンジン。Metal・CUDA・ROCm に対応。                                                                         |
| [WebLLM](https://github.com/mlc-ai/web-llm)                        | 19.5k  | ![stars](https://img.shields.io/github/stars/mlc-ai/web-llm?style=flat&label=)                  | 2026-12-12 | WebGPU を使ってブラウザ内で LLM を動かす。                                                                                                     |
| [MNN](https://github.com/alibaba/MNN)                              | 16.9k  | ![stars](https://img.shields.io/github/stars/alibaba/MNN?style=flat&label=)                     | 2026-12-25 | Alibaba のオンデバイス推論エンジン。スマホやエッジ機器で LLM を動かす。                                                                                      |
| [turbo-fieldfare](https://github.com/drumih/turbo-fieldfare)       | 7.5k   | ![stars](https://img.shields.io/github/stars/drumih/turbo-fieldfare?style=flat&label=)          | 2026-11-24 | M シリーズの MacBook で約 2GB のメモリで Gemma 4 26B-A4B を動かす（プロジェクトの説明）。                                                                   |
| [Lemonade](https://github.com/lemonade-sdk/lemonade)               | 6.5k   | ![stars](https://img.shields.io/github/stars/lemonade-sdk/lemonade?style=flat&label=)           | 2026-12-26 | AMD Ryzen AI の NPU/iGPU などで動くローカル LLM サーバー。                                                                                     |
| [DFlash / DFlash 2](https://github.com/z-lab/dflash)               | 6.3k   | ![stars](https://img.shields.io/github/stars/z-lab/dflash?style=flat&label=)                    | 2026-12-02 | ブロック拡散による投機的デコーディング。DFlash 2 は Qwen3.8-27B 用のドラフトモデルを提供。                                                                        |
| [FastVideo](https://github.com/hao-ai-lab/FastVideo)               | 4.9k   | ![stars](https://img.shields.io/github/stars/hao-ai-lab/FastVideo?style=flat&label=)            | 2026-12-25 | 加速動画生成の統一推論・後学習フレームワーク。VSA / FastH3 の上流。                                                                                        |
| [Project Maya](https://github.com/mw00/project-maya)               | 4.5k   | ![stars](https://img.shields.io/github/stars/mw00/project-maya?style=flat&label=)               | 2026-12-26 | GLM-5.3-Flash（リポジトリ表記は 321B MoE）を NVIDIA/AMD の GPU 1〜16 枚で動かす。エンジン・サーバー・ダッシュボード・量子化ツール付き。                                       |
| [Rapid-MLX](https://github.com/raullenchai/Rapid-MLX)              | 4.3k   | ![stars](https://img.shields.io/github/stars/raullenchai/Rapid-MLX?style=flat&label=)           | 2026-12-26 | Apple Silicon 向けの OpenAI/Anthropic 互換 MLX サーバー。MTP デコードと公開コミュニティベンチマークボードあり。                                                    |
| [LightX2V](https://github.com/ModelTC/LightX2V)                    | 3.1k   | ![stars](https://img.shields.io/github/stars/ModelTC/LightX2V?style=flat&label=)                | 2026-12-26 | 動画生成の推論フレームワーク。RTX 5090 での MiniMax H3 の結果あり。                                                                                    |
| [mlx-serve](https://github.com/ddalcu/mlx-serve)                   | 3.0k   | ![stars](https://img.shields.io/github/stars/ddalcu/mlx-serve?style=flat&label=)                | 2026-12-26 | Apple Silicon ネイティブの LLM サーバー（Zig バックエンド＋Swift フロントエンド）。OpenAI/Anthropic API 互換で Python 不要。                                     |
| [TensorFold](https://github.com/ashhart/TensorFold)                | 2.9k   | ![stars](https://img.shields.io/github/stars/ashhart/TensorFold?style=flat&label=)              | 2026-12-26 | OpenAI 互換 API の MoE ランタイム。投機的デコーディング付きで、ComfyUI の MiniMax H3 にも使われています。最新リリースは v1.4.10（2026-12-25）。                             |
| [halogen](https://github.com/peonist-ai/halogen-flash-server)      | 1.7k   | ![stars](https://img.shields.io/github/stars/peonist-ai/halogen-flash-server?style=flat&label=) | 2026-12-24 | Strix Halo 向けにチューニングされた Flash-Next サーバー。                                                                                        |
| [ComfyUI-Ref2VA-VSA](https://github.com/Kablex/ComfyUI-Ref2VA-VSA) | 1.1k   | ![stars](https://img.shields.io/github/stars/Kablex/ComfyUI-Ref2VA-VSA?style=flat&label=)       | 2026-10-17 | ComfyUI ノード：FastVideo の VSA ゲートを MiniMax H3 Ref2VA に移植。作者 RTX 4090 基準はネイティブ約 650s（50 ステップのデンス）→ ウォームアップ約 72s（4 ステップ VSA+Turbo）。 |
| [janas](https://github.com/prabanta-dev/janas)                     | 816    | ![stars](https://img.shields.io/github/stars/prabanta-dev/janas?style=flat&label=)              | 2026-12-16 | 純 C 製の推論エンジン。RAM より大きいモデルを CPU/GPU で実行。32GB ノートで Qwen3-Next-80B が 37 tok/s（ドラフト使用）とプロジェクトは説明。                                   |
| [dflash-mlx](https://github.com/bstnxbt/dflash-mlx)                | 793    | ![stars](https://img.shields.io/github/stars/bstnxbt/dflash-mlx?style=flat&label=)              | 2026-08-20 | Apple Silicon（MLX）で動く DFlash 投機的デコーディング。                                                                                        |
| [VDN-H3](https://github.com/OpenVDN/vdn-minimax-h3)                | 715    | ![stars](https://img.shields.io/github/stars/OpenVDN/vdn-minimax-h3?style=flat&label=)          | 2026-10-05 | MiniMax H3 向け Video Delta Net ハイブリッド注意（窓付き softmax + 線形アダプタ）。T2VA / I2VA / Ref2VA 系。                                            |
| [ComfyUI-VDN-H3](https://github.com/Saganaki22/ComfyUI-VDN-H3)     | 246    | ![stars](https://img.shields.io/github/stars/Saganaki22/ComfyUI-VDN-H3?style=flat&label=)       | 2026-09-12 | MiniMax H3 向け VDN-H3 ハイブリッド注意の ComfyUI ノード。                                                                                     |
| [Paiton](https://github.com/Eliovp-BV/paiton-vllm-plugin)          | 184    | ![stars](https://img.shields.io/github/stars/Eliovp-BV/paiton-vllm-plugin?style=flat&label=)    | 2026-12-25 | R9700 などの AMD Radeon カード向けに調整した vLLM プラグインとランタイム。                                                                               |
| [Halowin Bubo](https://github.com/haloforge-labs/bubo)             | 33     | ![stars](https://img.shields.io/github/stars/haloforge-labs/bubo?style=flat&label=)             | 2026-11-04 | Gufo のフォーク。ネイティブ Windows で AMD HIP を使い、Strix Halo ノート向けに調整。                                                                     |
| [libstrix](https://github.com/asf0/libstrix)                       | 31     | ![stars](https://img.shields.io/github/stars/asf0/libstrix?style=flat&label=)                   | 2026-12-22 | AMD Strix Halo（gfx1151）向けの HIP カーネルと vLLM プラグイン。上流の vLLM で動きます。                                                                 |
| [Strim](https://github.com/megasoft1978/strim-engine)              | 10     | ![stars](https://img.shields.io/github/stars/megasoft1978/strim-engine?style=flat&label=)       | 2026-10-30 | Apple Silicon で Qwen3.8-27B を動かす Swift/MLX エンジン。速度の数値は作者自身によるもの。                                                                |
| [Espetero](https://github.com/JarJarFran/espetero)                 | 4      | ![stars](https://img.shields.io/github/stars/JarJarFran/espetero?style=flat&label=)             | 2026-12-23 | Apple Silicon 向けのネイティブ Metal 推論エンジン。OpenAI・Anthropic・Ollama 互換 API を提供。                                                         |
| [FastH3](https://haoailab.com/blogs/fasth3-rtx/)                   | —      | *（サイト・ブログ）*                                                                                     | —          | Hao AI Lab による 8 ステップ蒸留版 MiniMax H3。RTX 向け（ブログ）。                                                                                |

<sub>⭐ スナップショットは `scripts/update_stars.py` で 2026-12-26T15:13Z（UTC）に更新 · 「ライブ」バッジは表示時に shields.io が描画します。</sub>

## 関連リスト・ベンチマーク

| プロジェクト                                                                      | ⭐ Star | ライブ                                                                                             | 最終 push    | 概要                             |
| --------------------------------------------------------------------------- | ------ | ----------------------------------------------------------------------------------------------- | ---------- | ------------------------------ |
| [Awesome-LLM-Inference](https://github.com/xlite-dev/Awesome-LLM-Inference) | 5.6k   | ![stars](https://img.shields.io/github/stars/xlite-dev/Awesome-LLM-Inference?style=flat&label=) | 2026-12-03 | 推論分野の論文とコードのまとめ。               |
| [awesome-local-llm](https://github.com/rafska/awesome-local-llm)            | 3.2k   | ![stars](https://img.shields.io/github/stars/rafska/awesome-local-llm?style=flat&label=)        | 2026-12-23 | ローカル LLM のプラットフォームとツールのまとめ。    |
| [LocalScore](https://github.com/cjpais/LocalScore)                          | 143    | ![stars](https://img.shields.io/github/stars/cjpais/LocalScore?style=flat&label=)               | 2026-11-27 | 1 GPU 向けの標準化されたベンチマーク CLI。     |
| [llamabench.ai](https://llamabench.ai/)                                     | —      | *（サイト・ブログ）*                                                                                     | —          | llama.cpp のベンチ結果を、起動コマンド付きで掲載。 |
| [llamaperf](https://llamaperf.com/leaderboard)                              | —      | *（サイト・ブログ）*                                                                                     | —          | コミュニティ投稿のリーダーボード（中央値で表示）。      |
| [canirun.ai](https://canirun.ai/)                                           | —      | *（サイト・ブログ）*                                                                                     | —          | 手持ちのハードでモデルが動くか、どれくらいの速度かを推定。  |

<sub>⭐ スナップショットは `scripts/update_stars.py` で 2026-12-26T15:13Z（UTC）に更新 · 「ライブ」バッジは表示時に shields.io が描画します。</sub>

## コントリビュート

1 レシピにつき 1 PR でお願いします。[投稿ページ](https://raytone-lab.github.io/awesome-local-inference-recipes/submit.html?lang=ja)の YAML テンプレートをコピーし、出典に書かれている内容だけを埋めてください（それ以外は `null`）。`node scripts/validate.mjs` でチェックし、元の投稿へのリンクを添えてください。その後 `python3 scripts/gen_all.py` で README とサイトのページをすべて再生成します。新しいモデルや新しいハードウェアの発売後数週間以内のレシピと、主流ではない組み合わせを優先して収録します。テスター、マシン、モデル、エンジンがすべて同じ場合にだけ既存のエントリに統合し、別のテスターによる定型の重複レシピは別のエントリにします。詳しくは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。

ローカル開発：`python3 -m http.server 5190` → `index.html`（トップ）· `explore.html`（絞り込み・並べ替え・散布図）· スキーマは [`schema/recipe.schema.json`](schema/recipe.schema.json)。

AI エージェント向け：スキル [`.agents/skills/local-inference-recipe-finder`](.agents/skills/local-inference-recipe-finder/SKILL.md) がハードウェアを検出し、[`data/hw_index.json`](docs/hw_index.md) からレシピを推薦します。詳しくは [AGENTS.md](AGENTS.md) を参照。

<details><summary>サイトのプレビュー</summary>

<img src="docs/screenshot.ja.png" width="760" alt="サイトのトップページ：レシピ数、エンジン数、実測数、予算帯ごとの最速の実測構成">

</details>

## ライセンス

- コード：[MIT](LICENSE)
- データ（`data/`）：[CC BY 4.0](LICENSE-DATA)。Awesome Local Inference Recipes と、各レシピに記載された元の出典を明記すれば自由に再利用できます。
