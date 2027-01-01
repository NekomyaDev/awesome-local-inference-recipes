<h1 align="center">Awesome Local Inference Recipes <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a></h1>

<p align="center">What speed will <b>your</b> hardware actually get? 16235 source-backed local AI recipes (613 measured), from a $650 GPU to a $30k rig.</p>

<p align="center"><b>English</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a></p>

> **⚠️ Hardware prices, November 2026:** DDR5 and GDDR7 memory prices spiked in November 2026 (a 64GB DDR5 kit is about $900 lowest, $1,330 median), which pushed up new and used GPUs and self-built DDR5 rigs (a used RTX 4090 sells for about $3,282, against about $2,214 in early October). Machines with soldered memory (Mac Studio, Strix Halo, DGX Spark) changed less that month. A recipe shows the published price on the date it was added; current prices are in the [price snapshot](data/prices.json) (as of 2026-12-01, next review 2026-12-15).

<p align="center"><a href="https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=en"><img src="https://img.shields.io/badge/recipes-16235-0891B2?style=flat-square" alt="16235 recipes"></a> <a href="https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?level=%E5%AE%9E%E6%B5%8B&lang=en"><img src="https://img.shields.io/badge/measured-613-16A34A?style=flat-square" alt="613 measured"></a> <img src="https://img.shields.io/badge/data%20as%20of-2026--12--31-4B5563?style=flat-square" alt="data as of 2026-12-31"> <a href="https://github.com/raytone-lab/awesome-local-inference-recipes/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/raytone-lab/awesome-local-inference-recipes/validate.yml?branch=main&style=flat-square&label=validate" alt="validate"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/code-MIT-22C55E?style=flat-square" alt="MIT"></a> <a href="LICENSE-DATA"><img src="https://img.shields.io/badge/data-CC%20BY%204.0-22C55E?style=flat-square" alt="CC BY 4.0"></a> <a href="https://github.com/raytone-lab/awesome-local-inference-recipes/stargazers"><img src="https://img.shields.io/github/stars/raytone-lab/awesome-local-inference-recipes?style=flat-square" alt="GitHub stars"></a> <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-7C3AED?style=flat-square" alt="PRs welcome"></a></p>

<p align="center"><a href="https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=en"><b>Explore live</b></a> · <a href="recipes/README.md"><b>Recipe guides</b></a> · <a href="docs/getting-started.md"><b>Getting started</b></a> · <a href="https://raytone-lab.github.io/awesome-local-inference-recipes/submit.html?lang=en"><b>Submit a recipe</b></a></p>

<p align="center"><img src="docs/hero.png" width="860" alt="Bar chart: top measured text setups per model-size group (dense ≥27B; big MoE ≥100B total; mid MoE <100B total, ≥5B active; small MoE <100B total, <5B active; with active parameters; only models with official parameter cards), ranked by tok/s per $1,000 of hardware, colored by hardware family"></p>

### How fast is X tok/s?

<p align="center"><a href="https://raytone-lab.github.io/awesome-local-inference-recipes/speed.html?lang=en"><img src="docs/speed-feel.gif" width="860" alt="Token streaming speed demo: 10, 20, 50, 100, 200 and 500 tokens per second compared with human silent reading pace"></a></p>

<p align="center">Same answer, real Qwen3 tokens, streamed at 10 / 20 / 50 / 100 / 200 / 500 tok/s (log-spaced) vs. silent reading (≈5 tok/s, Brysbaert 2019), with cloud-API medians from Artificial Analysis for comparison. <a href="https://raytone-lab.github.io/awesome-local-inference-recipes/speed.html?lang=en"><b>Try it interactively →</b></a></p>

**16235 recipes** (613 measured; 16175 text · 28 image · 32 video & audio) · **6 hardware families** · **243 engines** · **42 model families** · every number linked to its source · budget up to **$30k**

### Headline numbers

| Record                          | Model · engine                                                     | Hardware                                     | Result            | Source                                                                  |
| ------------------------------- | ------------------------------------------------------------------ | -------------------------------------------- | ----------------- | ----------------------------------------------------------------------- |
| Fastest on one Mac              | Nemotron-3.5-Lightning-30B-A3B · TensorFold (speculative decoding) | Apple M5 Max 128GB                           | **279.7 tok/s** ✅ | [source](https://github.com/sybil-solutions/local-ai-registry/pull/638) |
| Fastest on one RTX 5090         | Qwen3.8-27B · TensorFold (speculative decoding)                    | 1× RTX 5090                                  | **538.1 tok/s** ✅ | [source](https://x.com/BobClawblaw/status/2114570274511405354)          |
| Fastest on one AMD device       | Qwen3.8-Flash-Next · Strata                                        | 1× Radeon AI PRO R9700 32GB + Ryzen 7 7800X… | **109.9 tok/s** ✅ | [source](https://www.reddit.com/r/LocalLLM/comments/1xly1o0/)           |
| Fastest on used datacenter GPUs | Qwen3.8-Flash-Next · Strata                                        | 2× Tesla V100 32GB PCIe                      | **120 tok/s** ✅   | [@rewin123](https://x.com/rewin123/status/2108669905616736529)          |
| Fastest on one DGX Spark        | Qwen3.8-Flash-Next · TensorFold (speculative decoding)             | 1× DGX Spark · ≈ $6,950                      | **130.1 tok/s** ✅ | [source](https://x.com/Leoskie_L/status/2115262189506535697)            |
| Cheapest measured rig           | Qwen3.8-Flash-Next · Strata                                        | AMD Instinct MI50 32GB · ≈ $734              | **36.8 tok/s** ✅  | [source](https://www.reddit.com/r/LocalLLaMA/comments/1x5vfs2/)         |

<sub>Computed from the data with the same rule as the ⚡ values in Browse by Hardware: the fastest measured (✅) single-stream text result on one desktop device (laptops, tablets, mixed and multi-GPU rigs left out). Used datacenter GPUs allow any card count. The cheapest rig is the lowest published hardware price among measured rows. Models and engines differ between rows; "speculative decoding" marks a result that uses a draft model or MTP. Prices are the published price on the date the recipe was added.</sub>

## Contents

- [Legend](#legend)
- [Scope](#scope)
- [Quick answers](#quick-answers)
- [Measured highlights (model × hardware)](#measured-highlights-model--hardware)
- [Recent results](#recent-results)
- [Recent models](#recent-models)
- [Popular on X](#popular-on-x)
- [Browse by Hardware](#browse-by-hardware)
- [Browse by Model Family](#browse-by-model-family)
- [Browse by Engine](#browse-by-engine)
- [Tier 1 · up to $2.5k](#tier-1--up-to-25k)
- [Tier 2 · $2.5k–7k](#tier-2--25k7k)
- [Tier 3 · $7k–14k](#tier-3--7k14k)
- [Tier 4 · $14k–30k](#tier-4--14k30k)
- [Cost Not Published](#cost-not-published)
- [Engines & Tools](#engines--tools)
- [Related Lists & Benchmarks](#related-lists--benchmarks)
- [License](#license)

## Legend

| Source level     | Meaning                                                                                                             | Format                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| 🏛️ **Official** | vendor or project number                                                                                            | **Model** · Engine `quant` — Hardware → **key number** level \[source\] |
| ✅ **Measured**   | poster ran it, with log or screenshot; an engine or recipe author must also publish raw data and reproduction steps | **tok/s** = single-stream generation (not prefill, not aggregate)       |
| 🔁 **Relayed**   | second-hand, verify upstream                                                                                        | Tiers use the lowest published hardware price (USD)                     |
| 📣 **Claimed**   | projection, no reproduction                                                                                         | Unknown values are never estimated                                      |

## Scope

This list is for setups that one person, a home or office desktop user, or a small studio can build. Datacenter setups are out of scope. Used datacenter cards in a desktop PC are in scope.

A setup is in scope only when it meets all of these conditions:

- The hardware costs $30,000 or less.
- It uses at most 4 machines. Budget is the main limit: a multi-machine setup, or a setup with more than 4 GPUs in total, is in scope when the hardware cost stays at $30,000 or less. Example: 2 machines with 4× RTX 3060 each (8 GPUs in total) are in scope when they stay under budget.
- It runs on ordinary home or office power: about 2 kW in total, from up to two ordinary outlets, with no special wiring. If you use two outlets, put them on separate circuits. One US 120 V / 15 A circuit gives about 1.44 kW continuous. One Japanese 100 V / 15 A outlet is rated at about 1.5 kW.
- It uses no rack, no SXM or HGX server board, no custom liquid-cooling loop and no server liquid cooling. A DIY SXM2-to-PCIe adapter build that fits in a desktop is in scope. A consumer GPU with a factory all-in-one (AIO) liquid cooler is in scope.
- It uses at most one desktop-class network switch.
- It uses no modded GPU. A modded GPU has changed hardware, for example changed memory. Examples are an RTX 4090D with 48GB memory and a CMP 170HX with changed memory. Recipes for modded GPUs that are already in the list stay until a later review. A stock GPU with a firmware or driver unlock is in scope, for example the gpu-unlock kernel module that removes the FP16 limit on Ampere cards. These recipes get the `gpu-unlock` tag.

A setup that fails one condition is out of scope, even when it costs less than $30,000.

We record the price on the date that we add the recipe. When the price goes up later, we update only the price note (`hardware_cost_text`). We do not remove the recipe.

`python3 scripts/scope_rules.py` lists the recipes that fail the cost or hardware-type check. Reviewers check the machine count by reading the source.

## Quick answers

Data as of 2026-12-31. Each answer is the fastest measured single-stream text result on one desktop device (laptops, tablets, mixed and multi-GPU rigs left out), the same value as the ⚡ in Browse by Hardware; ✅ = measured by the poster. Models differ between answers.

**How fast is a single RTX 5090 for local LLMs?**  
Fastest measured: **538.1 tok/s** — Qwen3.8-27B · TensorFold on 1× RTX 5090 (✅ measured, 2026-10-26, [source](https://x.com/BobClawblaw/status/2114570274511405354)). 147 recipe(s) for this hardware, 39 measured.

**How fast is a single RTX 4090 for local LLMs?**  
Fastest measured: **121 tok/s** — Qwen3.8-27B · DFlash on RTX 4090 24GB (✅ measured, date not stated, [source](https://x.com/yume_arasaki/status/2100595901006008791)). 48 recipe(s) for this hardware, 6 measured.

**How fast is a single RTX 3090 for local LLMs?**  
Fastest measured: **384 tok/s** — LFM3-1.7B · llama.cpp on RTX 3090 24GB (✅ measured, 2026-10-28, [source](https://x.com/Layton_Gott/status/2115244678056464384)). 90 recipe(s) for this hardware, 17 measured.

**How fast is a Mac Studio M3 Ultra for local LLMs?**  
Fastest measured: **130 tok/s** — Qwen3.8-Flash-Next · TensorFold on Mac Studio M3 Ultra (✅ measured, date not stated, [source](https://x.com/ivanfioravanti/status/2104183112611614780)). 958 recipe(s) for this hardware, 8 measured.

**How fast is one NVIDIA DGX Spark for local LLMs?**  
Fastest measured: **130.1 tok/s** — Qwen3.8-Flash-Next · TensorFold on 1× DGX Spark (✅ measured, 2026-10-28, [source](https://x.com/Leoskie_L/status/2115262189506535697)). 153 recipe(s) for this hardware, 36 measured.

**How fast is an AMD Strix Halo (Ryzen AI Max+ 395) for local LLMs?**  
Fastest measured: **98 tok/s** — Recursive Flint 40B-A2.5B · Halogen on AMD Ryzen AI Max+ 395 128GB (✅ measured, 2026-10-23, [source](https://www.reddit.com/r/StrixHalo/comments/1xcxjpv/)). 76 recipe(s) for this hardware, 9 measured.

**What is the fastest measured setup under $2,500?**  
Fastest measured: **162 tok/s** — LFM2.5-24B-A2B · llama.cpp on RTX 5060 Ti 16GB (✅ measured, 2026-10-15, [source](https://x.com/niklaslenz_ai/status/2110469931011612895)). 50 recipe(s) in this budget, 22 measured.


## Measured highlights (model × hardware)

Snapshot as of 2026-12-31 (current record window: 90 days; confirmed single-stream text decode only). Both **Highest recorded** (any quant, including unstated) and **Fastest ≥4-bit** are shown side by side so ultra-low-bit or unstated-quant runs never hide ≥4-bit baselines. Measured/Official and Claimed stay strictly separated.

| Model × hardware                                                                                                                             | Highest recorded (✅/🏛️)                                                                                                                                                 | Fastest ≥4-bit (✅/🏛️)                                                                                                                                                                                          | Evidence coverage                       |
| -------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| [DeepSeek-V4.1 × 2× DGX Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=deepseek-v4.1-2x-spark&lang=en) | **95 tok/s** ✅ · TensorFold (`quant unstated` · mode unstated) · 2026-10-03 (>30d) ([source](https://x.com/Urthoo/status/2106426248759005362))                           | **31.8 tok/s** ✅ · TideLM (`≥4-bit` · mode unstated) · 2026-10-27 (>30d) · multi-run ([source](https://forums.developer.nvidia.com/t/tidelm-deepseek-v4-1-flash-native-mxfp4-weights-on-two-dgx-sparks/387014)) | 19 measured · 0 official · 7 claimed    |
| [DeepSeek-V4.1 × 4× DGX Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=deepseek-v4.1-4x-spark&lang=en) | **136 tok/s** ✅ · spark-ds41f (`≥4-bit` · mode unstated) · 2026-11-01 (>30d) · reproduced, multi-run ([source](https://x.com/machigurixmeru/status/2116835181558694130)) | **136 tok/s** ✅ · spark-ds41f (`≥4-bit` · mode unstated) · 2026-11-01 (>30d) · reproduced, multi-run ([source](https://x.com/machigurixmeru/status/2116835181558694130))                                        | 12 measured · 1 official · 8 claimed    |
| [GLM-5.3 × 2× RTX PRO 6000](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=glm-5.3-2x-pro-6000&lang=en)       | **236.2 tok/s** ✅ · vLLM (`≥4-bit` · MTP) · 2026-12-24 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/782))                               | **236.2 tok/s** ✅ · vLLM (`≥4-bit` · MTP) · 2026-12-24 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/782))                                                                      | 2 measured · 0 official · 1 claimed     |
| [Qwen4 (all hardware)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=qwen4-all&lang=en)                      | **165.8 tok/s** ✅ · Strata (`3-bit` · MTP) · 2026-12-11 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/710))                              | **139.5 tok/s** ✅ · llama.cpp (`≥4-bit` · MTP) · 2026-12-04 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/628))                                                                 | 8 measured · 0 official · 7368 claimed  |
| [Qwen3.8-Flash-Next × 1× RTX 5090](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=qwen3.8-flash-5090&lang=en) | **500.4 tok/s** ✅ · Basalt (`<3-bit` · MTP) · 2026-11-07 (>30d) · multi-run ([source](https://x.com/witcheer/status/2120154520843882651))                                | **354 tok/s** 🏛️ · Basalt (`≥4-bit` · MTP) · 2026-10-24 (>30d) ([source](https://www.reddit.com/r/LocalLLaMA/comments/1xdlunp/))                                                                               | 15 measured · 1 official · 10 claimed   |
| [Apple M5 Max (all models)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?hl=m5-max-flagship&lang=en)           | **279.7 tok/s** ✅ · TensorFold (`≥4-bit` · MTP) · 2026-12-04 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/638))                         | **279.7 tok/s** ✅ · TensorFold (`≥4-bit` · MTP) · 2026-12-04 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/638))                                                                | 37 measured · 4 official · 2395 claimed |

## Recent results

Three newest distinct setups per evidence lane (snapshot 2026-12-31). Latest is a dated feed, not a performance award; entries older than 30 days carry an age marker.

**Measured / Official**

- **236.2 tok/s** ✅ GLM-5.3-Flash · vLLM (`≥4-bit` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (SM1… · 2026-12-24 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/782))
- **76.5 tok/s** ✅ DeepSeek-V4.1-Flash-1214 · pico-dgx-ds4 (`quant unstated` · speculative) — 4x DGX Spark (GB10, dual 200G Conne… · 2026-12-24 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/784))
- **15.6 tok/s** ✅ Qwen3.8-Flash-Next · b70-exl3 (`≥4-bit` · MTP) — 1x Intel Arc Pro B70 32GB (Chestnut… · 2026-12-24 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/787))

**Claimed (unverified)**

- **217.1 tok/s** 📣 Qwen3.6-35B-A3B · qwen36-35b-a3b-exl3 (`3-bit` · speculative) — 1× NVIDIA RTX 5060 Ti 16GB (USB4 eG… · 2026-12-31 ([source](https://github.com/sybil-solutions/local-ai-registry/pull/829))
- **118.4 tok/s** 📣 Nemotron-Labs-Cascade-3-30B-A3B · b5060-exl3 (`3-bit` · speculative) — 1× NVIDIA RTX 5060 Ti 16GB (USB4 eG… · 2026-12-31 ([source](https://github.com/sybil-solutions/local-ai-registry/pull/826))
- **60.5 tok/s** 📣 Qwen3.5-9B · llama.cpp (`≥4-bit` · mode unstated) — 1× Intel Arc B580 12GB · 2026-12-31 ([source](https://github.com/sybil-solutions/local-ai-registry/pull/827))


## Recent models

Recently released models in this list, computed from the shared ranking snapshot (as of 2026-12-31). Coverage counts show how much of each model is measured vs claimed; claimed results never backfill an empty measured slot.

| Model                                                                                                               | Coverage (✅ / 🏛️ / 📣) | Earliest date | Fastest measured or official                                                                                                                                                                                                                                                                                                                                                                                                                                          | Fastest claimed (unverified)                                                                                                                                                                                                       |
| ------------------------------------------------------------------------------------------------------------------- | ----------------------- | ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Mistral 5](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Mistral%205&lang=en)       | 0 / 0 / 11              | 2026-12-23    | no qualifying measured/official result yet                                                                                                                                                                                                                                                                                                                                                                                                                            | **65.7 tok/s** 📣 Mistral 5 Nano · Nosia Nano (`quant unstated` · mode unstated) — 1x NVIDIA DGX Spark (GB10 128GB uni… · 2026-12-28 ([source](https://x.com/JRB_AI/status/2137447708818624950))                                   |
| [NemoChonk](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=NemoChonk&lang=en)         | 4 / 0 / 75              | 2026-12-18    | **327.7 tok/s** ✅ NemoChonk-Nano-95B-A7B-Preview · vLLM (`quant unstated` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (SM1… · 2026-12-18 · raw log, multi-run ([source](https://github.com/sybil-solutions/local-ai-registry/pull/735)) · ≥4-bit: **65.3 tok/s** ([source](https://github.com/sybil-solutions/local-ai-registry/pull/753))                                                                                                                                | **390.9 tok/s** 📣 NemoChonk-Nano-95B-A7B-Preview · vLLM (`quant unstated` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (TP=… · 2026-12-20 ([source](https://github.com/sybil-solutions/local-ai-registry/pull/757))                    |
| [Qwen4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Qwen4&lang=en)                 | 8 / 0 / 7368            | 2026-12-04    | **165.8 tok/s** ✅ Qwen4-35B-A3B · Strata (`3-bit` · MTP) — RTX 3090 24GB (Chestnut USB dock) +… · 2026-12-11 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/710)) · ≥4-bit: **139.5 tok/s** ([source](https://github.com/sybil-solutions/local-ai-registry/pull/628))                                                                                                                                                                  | **376 tok/s** 📣 Qwen4-35B-A3B · llama.cpp (tandem.cpp fork) (`≥4-bit` · MTP) — 1x RTX 5090 32GB + 128GB host RAM · 2026-12-29 ([source](https://github.com/ewhacc/tandem.cpp/releases/tag/v0.8.0))                                |
| [Inkling 2](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Inkling%202&lang=en)       | 23 / 5 / 1592           | 2026-11-17    | **268 tok/s** 🏛️ Inkling 2 Mini · YASAKANI (`quant unstated` · speculative) — 1× RTX 5090 32GB · 2026-11-23 (>30d) · raw log, multi-run ([source](https://github.com/yasakani-dev/yasakani/blob/380e8c33d4b8aff6f62c065f113aad0d607b13e5/README.md#L177-L188)) · ≥4-bit: **161.3 tok/s** ([source](https://github.com/RobertDingenouts/Strata/tree/b9ddcad541bf434a4304dc80516125bbd16ecca4/docs/bench-results/2026-11-23-community-rtx-5090-inkling-2-mini-strata)) | **381.2 tok/s** 📣 Inkling-2-Mini · FlashRT (`quant unstated` · speculative) — 1× NVIDIA RTX 5090 32GB · 2026-12-30 ([source](https://x.com/flashRTteam/status/2138230772104671435))                                               |
| [Muse-Glimmer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=Muse-Glimmer&lang=en)   | 0 / 0 / 103             | 2026-10-29    | no qualifying measured/official result yet                                                                                                                                                                                                                                                                                                                                                                                                                            | **203.4 tok/s** 📣 Muse-Glimmer-1.5-30B · TensorFold (`≥4-bit` · mode unstated) — 1x AMD Radeon AI PRO R9700 32GB (30… · 2026-12-27 ([source](https://x.com/jayleaton/status/2137171646116958291))                                 |
| [LFM3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=LFM3&lang=en)                   | 12 / 0 / 71             | 2026-10-28    | **384 tok/s** ✅ LFM3-1.7B · llama.cpp (`quant unstated` · mode unstated) — RTX 3090 24GB · 2026-10-28 (>30d) ([source](https://x.com/Layton_Gott/status/2115244678056464384)) · ≥4-bit: **332.2 tok/s** ([source](https://github.com/sybil-solutions/local-ai-registry/pull/565))                                                                                                                                                                                     | **287.3 tok/s** 📣 LFM3-1.7B · oMLX (`≥4-bit` · draft-off) — Mac M4 Max (40-core GPU, 64GB unifi… · 2026-12-12 ([source](https://omlx.ai/benchmarks/performance/hiesxvyw))                                                         |
| [DeepSeek-V4.1](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=DeepSeek-V4.1&lang=en) | 82 / 7 / 386            | 2026-09-12    | **136 tok/s** ✅ DeepSeek-V4.1-Flash-1017 · spark-ds41f (`≥4-bit` · mode unstated) — 4× DGX Spark (GB10) · 2026-11-01 (>30d) · reproduced, multi-run ([source](https://x.com/machigurixmeru/status/2116835181558694130))                                                                                                                                                                                                                                               | **147.6 tok/s** 📣 DeepSeek-V4.1-Flash-1017 · Pico (`quant unstated` · speculative) — 4x NVIDIA DGX Spark (GB10, 128GB ea… · 2026-11-28 (>30d) ([source](https://github.com/bonellisystems/DeepSeek-V4.1-Flash-Pico-4x-DGX-Spark)) |
| [GLM-5.3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=GLM-5.3&lang=en)             | 35 / 2 / 237            | 2026-09-02    | **236.2 tok/s** ✅ GLM-5.3-Flash · vLLM (`≥4-bit` · MTP) — 2x RTX PRO 6000 Blackwell 96GB (SM1… · 2026-12-24 · raw log ([source](https://github.com/sybil-solutions/local-ai-registry/pull/782))                                                                                                                                                                                                                                                                       | **232 tok/s** 📣 GLM-5.3-Flash (`≥4-bit` · speculative) — 2× RTX PRO 6000 Blackwell Max-Q 96G… · 2026-11-03 (>30d) · multi-run ([source](https://x.com/richardbechols/status/2117715320051810658))                                 |

## Popular on X

Most-engaged recipe posts on X (likes + 3×reposts; one entry per post, claimed-only results left out; counts as of 2026-12-26).

- **DeepSeek-V4.1-Flash** — 2× DGX Spark → **29 tok/s** ✅ [@0xSero](https://x.com/0xSero/status/2106373861818224907) ♥2447 — higher recorded result on the same model and hardware (conditions differ or unstated): **95 tok/s** · TensorFold (✅, 2026-10-03, [source](https://x.com/Urthoo/status/2106426248759005362))
- **Ternary Bonsai 2 27B** — RTX 3060 12GB → **50 tok/s** ✅ [@sudoingX](https://x.com/sudoingX/status/2110451458302943383) ♥800
- **Qwen3.8-Flash-Next** · vLLM — 1× DGX Spark → **48.7 tok/s** ✅ [@MiaAI_lab](https://x.com/MiaAI_lab/status/2101339268203380857) ♥797 — higher recorded result on the same model and hardware (conditions differ or unstated): **130.1 tok/s** · TensorFold (✅, 2026-10-28, [source](https://x.com/Leoskie_L/status/2115262189506535697))
- **Inkling 2 Mini** · NanoAttention — Mac → **124.4 tok/s** ✅ [@rachpradhan](https://x.com/rachpradhan/status/2127299710579027989) ♥769
- **Qwen3.8-27B** · SGLang — RTX 5090 / 1× DGX Spark → 206 tok/s / 38 tok/s ✅ [@0xSero](https://x.com/0xSero/status/2089082565906833756) ♥595
- **Qwen3.8-27B** · Splash — Mac M5 Max → **144 tok/s** 🏛️ [@zhijianliu](https://x.com/zhijianliu/status/2101102949158302001) ♥502
- **Qwen3.8-Flash-Next** · Strata — RTX 5090 32GB → **204 tok/s** ✅ [@niklaslenz_ai](https://x.com/niklaslenz_ai/status/2110132306061013386) ♥506 — higher recorded result on the same model and hardware (conditions differ or unstated): **500.4 tok/s** · Basalt (✅, 2026-11-07, [source](https://x.com/witcheer/status/2120154520843882651))
- **Qwen3.8-Flash-Next** · Strata — RTX 5090 → **160 tok/s** 🔁 [@yume_arasaki](https://x.com/yume_arasaki/status/2107293459556225446) ♥401 — higher recorded result on the same model and hardware (conditions differ or unstated): **500.4 tok/s** · Basalt (✅, 2026-11-07, [source](https://x.com/witcheer/status/2120154520843882651))

## Browse by Hardware

Recipe count and the fastest measured single-stream tok/s on one desktop device for each chip (laptops, tablets and mixed rigs left out; multi-GPU rigs: fastest measured on any rig). Links open the hardware page, or the explorer pre-filtered when a device has fewer than 5 recipes.

| Family                          | Device (recipes · ⚡ fastest measured tok/s)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Apple&nbsp;Silicon              | [M5 Pro / M5 Max](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/mac-m5.html) (4037 · ⚡**279.7**) &nbsp;·&nbsp; [M5 Ultra](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=M5%20Ultra&lang=en) (1618 · ⚡**153.8**) &nbsp;·&nbsp; [M4 Max](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/mac-m4-max.html) (1284 · ⚡**78.7**) &nbsp;·&nbsp; [M4 Pro](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=M4%20Pro&lang=en) (1261 · ⚡**74**) &nbsp;·&nbsp; [M3 Ultra](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/mac-studio-m3-ultra.html) (966 · ⚡**130**) &nbsp;·&nbsp; [M2 Ultra](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=M2%20Ultra&lang=en) (340 · ⚡**59.9**)                                                                                                            |
| NVIDIA&nbsp;RTX                 | [RTX 5090](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/rtx-5090.html) (204 · ⚡**538.1**) &nbsp;·&nbsp; [RTX 3090](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/rtx-3090.html) (138 · ⚡**384**) &nbsp;·&nbsp; [RTX 5060 Ti](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/rtx-5060-ti.html) (84 · ⚡**162**) &nbsp;·&nbsp; [RTX 3060](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=RTX%203060&lang=en) (82 · ⚡**244**) &nbsp;·&nbsp; [RTX 5070 / 5070 Ti](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=RTX%205070&lang=en) (76 · ⚡**141.3**) &nbsp;·&nbsp; [RTX PRO 6000](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/rtx-pro-6000.html) (68 · ⚡**300**) &nbsp;·&nbsp; [RTX 4090](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/rtx-4090.html) (65 · ⚡**121**) |
| GB10&nbsp;/&nbsp;DGX&nbsp;Spark | [DGX Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/dgx-spark.html) (298 · ⚡**130.1**)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| AMD                             | [Radeon R9700 / RX 7900](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/amd-radeon.html) (160 · ⚡**109.9**) &nbsp;·&nbsp; [Strix Halo](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/strix-halo.html) (105 · ⚡**98**) &nbsp;·&nbsp; [Instinct MI50](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=MI50&lang=en) (7 · ⚡**36.8**)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Multi-GPU&nbsp;&&nbsp;other     | [Multi-GPU rigs](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=multi-GPU&lang=en) (355 · ⚡**370**) &nbsp;·&nbsp; [Tesla V100](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=V100&lang=en) (28 · ⚡**74.7**) &nbsp;·&nbsp; [Tesla P40](https://raytone-lab.github.io/awesome-local-inference-recipes/hw/tesla-p40.html) (11 · ⚡**60.8**) &nbsp;·&nbsp; [iPhone](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?q=iPhone&lang=en) (4)                                                                                                                                                                                                                                                                                                                                                                                                   |

## Browse by Model Family

Click a family to open the explorer pre-filtered. Tags: [`MoE`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=MoE&lang=en) 10914, [`speculative`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=speculative&lang=en) 10360, [`4bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=4bit&lang=en) 9853, [`MTP`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=MTP&lang=en) 8440, [`dense`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=dense&lang=en) 2902, [`8bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=8bit&lang=en) 1991, [`6bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=6bit&lang=en) 1438, [`3bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=3bit&lang=en) 1114, [`long-context`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=long-context&lang=en) 822, [`2bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=2bit&lang=en) 640, [`bf16`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=bf16&lang=en) 496, [`multi-GPU`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=multi-GPU&lang=en) 355, [`abliterated`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=abliterated&lang=en) 272, [`offload`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=offload&lang=en) 243, [`5bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=5bit&lang=en) 204, [`ternary`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=ternary&lang=en) 129, [`1bit`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=1bit&lang=en) 59, [`few-step`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=few-step&lang=en) 22, [`gpu-unlock`](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?tag=gpu-unlock&lang=en) 7. The `gpu-unlock` tag shows a stock GPU with a firmware or driver unlock (no hardware change).

| Family                                                                                                               | Recipes | Text  | Image | Video & Audio |
| -------------------------------------------------------------------------------------------------------------------- | ------- | ----- | ----- | ------------- |
| [Qwen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Qwen&lang=en)               | 11084   | 11084 |       |               |
| [Inkling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Inkling&lang=en)         | 1622    | 1622  |       |               |
| [Gemma](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Gemma&lang=en)             | 842     | 842   |       |               |
| [DeepSeek](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=DeepSeek&lang=en)       | 536     | 536   |       |               |
| [GLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=GLM&lang=en)                 | 306     | 306   |       |               |
| [Ornith](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Ornith&lang=en)           | 223     | 223   |       |               |
| [LFM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=LFM&lang=en)                 | 154     | 154   |       |               |
| [Bonsai](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Bonsai&lang=en)           | 132     | 132   |       |               |
| [Nemotron](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Nemotron&lang=en)       | 117     | 117   |       |               |
| [Muse](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Muse&lang=en)               | 109     | 109   |       |               |
| [gpt-oss](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=gpt-oss&lang=en)         | 107     | 107   |       |               |
| [Hy4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Hy4&lang=en)                 | 101     | 101   |       |               |
| [NemoChonk](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=NemoChonk&lang=en)     | 79      | 79    |       |               |
| [Nanbeige](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Nanbeige&lang=en)       | 66      | 66    |       |               |
| [MiniCPM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=MiniCPM&lang=en)         | 54      | 54    |       |               |
| [Flint](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Flint&lang=en)             | 48      | 48    |       |               |
| [ERNIE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=ERNIE&lang=en)             | 39      | 39    |       |               |
| [Hy](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Hy&lang=en)                   | 32      | 32    |       |               |
| [Mistral](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Mistral&lang=en)         | 30      | 30    |       |               |
| [MiniMax H3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=MiniMax%20H3&lang=en) | 26      |       | 7     | 19            |
| [Caveling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Caveling&lang=en)       | 22      | 22    |       |               |
| [Llama](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Llama&lang=en)             | 19      | 19    |       |               |
| [Granite](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Granite&lang=en)         | 18      | 18    |       |               |
| [Ling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Ling&lang=en)               | 18      | 18    |       |               |
| [Qwen-Image](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Qwen-Image&lang=en)   | 17      | 1     | 16    |               |
| [Recursive](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Recursive&lang=en)     | 17      | 17    |       |               |
| [Spark](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Spark&lang=en)             | 17      | 17    |       |               |
| [SenseNova](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=SenseNova&lang=en)     | 16      | 16    |       |               |
| [Qwopus](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Qwopus&lang=en)           | 15      | 15    |       |               |
| [DaisyRose](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=DaisyRose&lang=en)     | 13      | 13    |       |               |
| [Edge0](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Edge0&lang=en)             | 12      | 12    |       |               |
| [MiniMax](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=MiniMax&lang=en)         | 12      | 12    |       |               |
| [Devstral](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Devstral&lang=en)       | 11      | 11    |       |               |
| [Mellum](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Mellum&lang=en)           | 11      | 11    |       |               |
| [Ministral](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Ministral&lang=en)     | 11      | 11    |       |               |
| [Laguna](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Laguna&lang=en)           | 10      | 10    |       |               |
| [Kimi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Kimi&lang=en)               | 6       | 6     |       |               |
| [LTX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=LTX&lang=en)                 | 6       |       |       | 6             |
| [ACE-Step](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=ACE-Step&lang=en)       | 4       |       |       | 4             |
| [Flux](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Flux&lang=en)               | 4       | 1     | 3     |               |
| [Wan](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Wan&lang=en)                 | 3       |       |       | 3             |
| [Z-Image](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Z-Image&lang=en)         | 2       |       | 2     |               |
| [Other](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?family=Other&lang=en)             | 264     | 264   |       |               |

## Browse by Engine

Engine names are normalized (`scripts/normalize_engines.py`); original strings are kept in `engine_note`.

| Engine                                                                                                                                                                                                   | Recipes |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| [oMLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=oMLX&lang=en)                                                                                                   | 14021   |
| [Strata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata&lang=en)                                                                                               | 552     |
| [llama.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp&lang=en)                                                                                         | 364     |
| [TensorFold](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold&lang=en)                                                                                       | 132     |
| [vLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=vLLM&lang=en)                                                                                                   | 132     |
| [Splash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Splash&lang=en)                                                                                               | 61      |
| [Project Maya](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Project%20Maya&lang=en)                                                                                 | 50      |
| [MLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MLX&lang=en)                                                                                                     | 49      |
| [SGLang](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SGLang&lang=en)                                                                                               | 38      |
| [Basalt](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Basalt&lang=en)                                                                                               | 35      |
| [warpgrid](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=warpgrid&lang=en)                                                                                           | 29      |
| [llama.cpp (tandem.cpp fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28tandem.cpp%20fork%29&lang=en)                                             | 27      |
| [ExLlama](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ExLlama&lang=en)                                                                                             | 23      |
| [TensorRT Edge-LLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorRT%20Edge-LLM&lang=en)                                                                       | 23      |
| [Ollama](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Ollama&lang=en)                                                                                               | 22      |
| [PolyStrata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=PolyStrata&lang=en)                                                                                       | 22      |
| [mlx-serve](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mlx-serve&lang=en)                                                                                         | 22      |
| [ComfyUI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ComfyUI&lang=en)                                                                                             | 19      |
| [llama.cpp (PrismML fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28PrismML%20fork%29&lang=en)                                                   | 18      |
| [MTPLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MTPLX&lang=en)                                                                                                 | 14      |
| [Radiance](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Radiance&lang=en)                                                                                           | 13      |
| [Magnitude](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Magnitude&lang=en)                                                                                         | 10      |
| [Tessera](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tessera&lang=en)                                                                                             | 10      |
| [edge0](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=edge0&lang=en)                                                                                                 | 10      |
| [RustingStrata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=RustingStrata&lang=en)                                                                                 | 9       |
| [Abyss](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Abyss&lang=en)                                                                                                 | 8       |
| [OXIL](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=OXIL&lang=en)                                                                                                   | 8       |
| [spark-ds41f](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=spark-ds41f&lang=en)                                                                                     | 8       |
| [DFlash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=DFlash&lang=en)                                                                                               | 7       |
| [Halogen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Halogen&lang=en)                                                                                             | 7       |
| [Mjolnir](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Mjolnir&lang=en)                                                                                             | 7       |
| [gufo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gufo&lang=en)                                                                                                   | 7       |
| [sushi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=sushi&lang=en)                                                                                                 | 7       |
| [Carnelian](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Carnelian&lang=en)                                                                                         | 6       |
| [Kapitsa](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Kapitsa&lang=en)                                                                                             | 6       |
| [QEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=QEngine&lang=en)                                                                                             | 6       |
| [TabbyAPI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TabbyAPI&lang=en)                                                                                           | 6       |
| [ds4 (DwarfStar)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ds4%20%28DwarfStar%29&lang=en)                                                                       | 6       |
| [gr8](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gr8&lang=en)                                                                                                     | 6       |
| [tqLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=tqLLM&lang=en)                                                                                                 | 6       |
| [Rapid-MLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Rapid-MLX&lang=en)                                                                                         | 5       |
| [b5060-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=b5060-exl3&lang=en)                                                                                       | 5       |
| [llama-modchip](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama-modchip&lang=en)                                                                                 | 5       |
| [spark-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=spark-engine&lang=en)                                                                                   | 5       |
| [tona-server](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=tona-server&lang=en)                                                                                     | 5       |
| [Hibana](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Hibana&lang=en)                                                                                               | 4       |
| [LexiEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LexiEngine&lang=en)                                                                                       | 4       |
| [MayaInk-AMD](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MayaInk-AMD&lang=en)                                                                                     | 4       |
| [Radiance (fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Radiance%20%28fork%29&lang=en)                                                                       | 4       |
| [Seppia](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Seppia&lang=en)                                                                                               | 4       |
| [Tandem-vLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tandem-vLLM&lang=en)                                                                                     | 4       |
| [YASAKANI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=YASAKANI&lang=en)                                                                                           | 4       |
| [amperegen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=amperegen&lang=en)                                                                                         | 4       |
| [b70-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=b70-exl3&lang=en)                                                                                           | 4       |
| [capy-flash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=capy-flash&lang=en)                                                                                       | 4       |
| [chonk.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=chonk.cpp&lang=en)                                                                                         | 4       |
| [ninfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ninfer&lang=en)                                                                                               | 4       |
| [ocak](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ocak&lang=en)                                                                                                   | 4       |
| [ArcAngel](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ArcAngel&lang=en)                                                                                           | 3       |
| [Atomic Engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Atomic%20Engine&lang=en)                                                                               | 3       |
| [B-Line](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=B-Line&lang=en)                                                                                               | 3       |
| [Betelgeuse](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Betelgeuse&lang=en)                                                                                       | 3       |
| [Brilliance](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Brilliance&lang=en)                                                                                       | 3       |
| [Ferrite](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Ferrite&lang=en)                                                                                             | 3       |
| [Gufo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Gufo&lang=en)                                                                                                   | 3       |
| [TandemLLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TandemLLM&lang=en)                                                                                         | 3       |
| [flash-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=flash-engine&lang=en)                                                                                   | 3       |
| [llama.cpp (agentionai fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28agentionai%20fork%29&lang=en)                                             | 3       |
| [xe-serve](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=xe-serve&lang=en)                                                                                           | 3       |
| [2stroke](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=2stroke&lang=en)                                                                                             | 2       |
| [ACE-Step](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ACE-Step&lang=en)                                                                                           | 2       |
| [ALDRISE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ALDRISE&lang=en)                                                                                             | 2       |
| [BFL reference code](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BFL%20reference%20code&lang=en)                                                                   | 2       |
| [BigMoeOnEdge](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BigMoeOnEdge&lang=en)                                                                                   | 2       |
| [BitRun](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BitRun&lang=en)                                                                                               | 2       |
| [Ember](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Ember&lang=en)                                                                                                 | 2       |
| [Espetero](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Espetero&lang=en)                                                                                           | 2       |
| [FastLocalExperts](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FastLocalExperts&lang=en)                                                                           | 2       |
| [Foundry Local](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Foundry%20Local&lang=en)                                                                               | 2       |
| [FreeToken](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FreeToken&lang=en)                                                                                         | 2       |
| [Front_Eagle739 streaming stack](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Front_Eagle739%20streaming%20stack&lang=en)                                           | 2       |
| [Infernix](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Infernix&lang=en)                                                                                           | 2       |
| [Kindi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Kindi&lang=en)                                                                                                 | 2       |
| [L0xRE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=L0xRE&lang=en)                                                                                                 | 2       |
| [LM Studio](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LM%20Studio&lang=en)                                                                                       | 2       |
| [LeanSonic](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LeanSonic&lang=en)                                                                                         | 2       |
| [MLX Swift](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MLX%20Swift&lang=en)                                                                                       | 2       |
| [NVIDIA Flare](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NVIDIA%20Flare&lang=en)                                                                                 | 2       |
| [NVIDIA Hyperflare](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NVIDIA%20Hyperflare&lang=en)                                                                       | 2       |
| [NanoAttention](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NanoAttention&lang=en)                                                                                 | 2       |
| [Neutrino](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Neutrino&lang=en)                                                                                           | 2       |
| [Pico](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Pico&lang=en)                                                                                                   | 2       |
| [REXL3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=REXL3&lang=en)                                                                                                 | 2       |
| [Sleek](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Sleek&lang=en)                                                                                                 | 2       |
| [SmallTide](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SmallTide&lang=en)                                                                                         | 2       |
| [Speedy](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Speedy&lang=en)                                                                                               | 2       |
| [Strata (Strata-DS fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28Strata-DS%20fork%29&lang=en)                                                     | 2       |
| [Strata (Strata-rdna3 fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28Strata-rdna3%20fork%29&lang=en)                                               | 2       |
| [Surogate](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Surogate&lang=en)                                                                                           | 2       |
| [TandemEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TandemEngine&lang=en)                                                                                   | 2       |
| [TensorRT Edge-LLM (Embedl fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorRT%20Edge-LLM%20%28Embedl%20fork%29&lang=en)                                   | 2       |
| [TideLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TideLM&lang=en)                                                                                               | 2       |
| [WHIRL](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=WHIRL&lang=en)                                                                                                 | 2       |
| [Xolotl](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Xolotl&lang=en)                                                                                               | 2       |
| [affinity](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=affinity&lang=en)                                                                                           | 2       |
| [colibri](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=colibri&lang=en)                                                                                             | 2       |
| [dmlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dmlx&lang=en)                                                                                                   | 2       |
| [dspine-hybrid-mlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dspine-hybrid-mlx&lang=en)                                                                         | 2       |
| [dsx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dsx&lang=en)                                                                                                     | 2       |
| [hrx-loom](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=hrx-loom&lang=en)                                                                                           | 2       |
| [inferrax](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inferrax&lang=en)                                                                                           | 2       |
| [llama.cpp (OpenBMB fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28OpenBMB%20fork%29&lang=en)                                                   | 2       |
| [mirai-s-ada](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mirai-s-ada&lang=en)                                                                                     | 2       |
| [pi-splash-server](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=pi-splash-server&lang=en)                                                                           | 2       |
| [pico-dgx-ds4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=pico-dgx-ds4&lang=en)                                                                                   | 2       |
| [qwen4-m3pro-turbo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen4-m3pro-turbo&lang=en)                                                                         | 2       |
| [spark.cu](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=spark.cu&lang=en)                                                                                           | 2       |
| [strata-mlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=strata-mlx&lang=en)                                                                                       | 2       |
| [Annul](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Annul&lang=en)                                                                                                 | 1       |
| [ArcFlash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ArcFlash&lang=en)                                                                                           | 1       |
| [Athena Engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Athena%20Engine&lang=en)                                                                               | 1       |
| [Avalon](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Avalon&lang=en)                                                                                               | 1       |
| [BARE](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BARE&lang=en)                                                                                                   | 1       |
| [BeeLLama-Low](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=BeeLLama-Low&lang=en)                                                                                   | 1       |
| [Bloodling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Bloodling&lang=en)                                                                                         | 1       |
| [C2Si](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=C2Si&lang=en)                                                                                                   | 1       |
| [CIRU](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=CIRU&lang=en)                                                                                                   | 1       |
| [Caldera](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Caldera&lang=en)                                                                                             | 1       |
| [DUNNO](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=DUNNO&lang=en)                                                                                                 | 1       |
| [DankAttn](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=DankAttn&lang=en)                                                                                           | 1       |
| [Dlúth](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Dl%C3%BAth&lang=en)                                                                                            | 1       |
| [FLE Link](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FLE%20Link&lang=en)                                                                                         | 1       |
| [FLYX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FLYX&lang=en)                                                                                                   | 1       |
| [FlashRT](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=FlashRT&lang=en)                                                                                             | 1       |
| [Frankengine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Frankengine&lang=en)                                                                                     | 1       |
| [Geezuz](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Geezuz&lang=en)                                                                                               | 1       |
| [Halowin Bubo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Halowin%20Bubo&lang=en)                                                                                 | 1       |
| [HorizonKV](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=HorizonKV&lang=en)                                                                                         | 1       |
| [HyperInkling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=HyperInkling&lang=en)                                                                                   | 1       |
| [HyperQwen](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=HyperQwen&lang=en)                                                                                         | 1       |
| [Inferencer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Inferencer&lang=en)                                                                                       | 1       |
| [Inkling](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Inkling&lang=en)                                                                                             | 1       |
| [InklingEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=InklingEngine&lang=en)                                                                                 | 1       |
| [IronMLX](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=IronMLX&lang=en)                                                                                             | 1       |
| [JITEngine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=JITEngine&lang=en)                                                                                         | 1       |
| [JustFit](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=JustFit&lang=en)                                                                                             | 1       |
| [Kapitsa 0.2.19 + KFlash](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Kapitsa%200.2.19%20%2B%20KFlash&lang=en)                                                     | 1       |
| [Leo](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Leo&lang=en)                                                                                                     | 1       |
| [LightX2V](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LightX2V&lang=en)                                                                                           | 1       |
| [LlamAmpere](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=LlamAmpere&lang=en)                                                                                       | 1       |
| [Loom](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Loom&lang=en)                                                                                                   | 1       |
| [MLX Swift (PrismML fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MLX%20Swift%20%28PrismML%20fork%29&lang=en)                                                 | 1       |
| [Mantissa](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Mantissa&lang=en)                                                                                           | 1       |
| [Maya Engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Maya%20Engine&lang=en)                                                                                   | 1       |
| [MiaAI recipe](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MiaAI%20recipe&lang=en)                                                                                 | 1       |
| [MiaAI-Lab 2x-DGX-Sparks](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MiaAI-Lab%202x-DGX-Sparks&lang=en)                                                           | 1       |
| [MoEShift](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=MoEShift&lang=en)                                                                                           | 1       |
| [Mylodon](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Mylodon&lang=en)                                                                                             | 1       |
| [NInfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NInfer&lang=en)                                                                                               | 1       |
| [NInfer-all RTX4090](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NInfer-all%20RTX4090&lang=en)                                                                     | 1       |
| [NInferno](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NInferno&lang=en)                                                                                           | 1       |
| [NVIDIA Sol](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=NVIDIA%20Sol&lang=en)                                                                                     | 1       |
| [Nosia Nano](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Nosia%20Nano&lang=en)                                                                                     | 1       |
| [Osaurus](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Osaurus&lang=en)                                                                                             | 1       |
| [Osmos](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Osmos&lang=en)                                                                                                 | 1       |
| [PLI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=PLI&lang=en)                                                                                                     | 1       |
| [Paiton](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Paiton&lang=en)                                                                                               | 1       |
| [Pyroclast](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Pyroclast&lang=en)                                                                                         | 1       |
| [Qwentin](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Qwentin&lang=en)                                                                                             | 1       |
| [RAD](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=RAD&lang=en)                                                                                                     | 1       |
| [ReVolta](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ReVolta&lang=en)                                                                                             | 1       |
| [SGLang (Penny Royal fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SGLang%20%28Penny%20Royal%20fork%29&lang=en)                                               | 1       |
| [Sixi-ASI](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Sixi-ASI&lang=en)                                                                                           | 1       |
| [SonicBoom](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=SonicBoom&lang=en)                                                                                         | 1       |
| [Strata (SirDebugALot Pascal fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28SirDebugALot%20Pascal%20fork%29&lang=en)                               | 1       |
| [Strata (TCP layer split fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28TCP%20layer%20split%20fork%29&lang=en)                                     | 1       |
| [Strata (milpster mixed-rocm-cuda fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28milpster%20mixed-rocm-cuda%20fork%29&lang=en)                     | 1       |
| [Strata (sergqwer fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28sergqwer%20fork%29&lang=en)                                                       | 1       |
| [Strata (strata-metal fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28strata-metal%20fork%29&lang=en)                                               | 1       |
| [Strata (syoyo fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28syoyo%20fork%29&lang=en)                                                             | 1       |
| [Strata (zapabob fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strata%20%28zapabob%20fork%29&lang=en)                                                         | 1       |
| [Strigid](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strigid&lang=en)                                                                                             | 1       |
| [Strim](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Strim&lang=en)                                                                                                 | 1       |
| [Sushi](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Sushi&lang=en)                                                                                                 | 1       |
| [Tarkh](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tarkh&lang=en)                                                                                                 | 1       |
| [TensorFold (BLACKFURY fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold%20%28BLACKFURY%20fork%29&lang=en)                                             | 1       |
| [TensorFold (SergiioB fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold%20%28SergiioB%20fork%29&lang=en)                                               | 1       |
| [TensorFold (mcclanahanaman fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TensorFold%20%28mcclanahanaman%20fork%29&lang=en)                                   | 1       |
| [TorcLM](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=TorcLM&lang=en)                                                                                               | 1       |
| [Torch](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Torch&lang=en)                                                                                                 | 1       |
| [Tortoise](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tortoise&lang=en)                                                                                           | 1       |
| [Tundra](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Tundra&lang=en)                                                                                               | 1       |
| [VoidInfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=VoidInfer&lang=en)                                                                                         | 1       |
| [XeMaya](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=XeMaya&lang=en)                                                                                               | 1       |
| [XeStrata](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=XeStrata&lang=en)                                                                                           | 1       |
| [ZINC](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ZINC&lang=en)                                                                                                   | 1       |
| [arc-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=arc-engine&lang=en)                                                                                       | 1       |
| [arcint](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=arcint&lang=en)                                                                                               | 1       |
| [b70-soft-mxfp4](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=b70-soft-mxfp4&lang=en)                                                                               | 1       |
| [delta-inference-engine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=delta-inference-engine&lang=en)                                                               | 1       |
| [dsgb10](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=dsgb10&lang=en)                                                                                               | 1       |
| [elpis (ExLlamaV3 patch)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=elpis%20%28ExLlamaV3%20patch%29&lang=en)                                                     | 1       |
| [exl3xpu](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=exl3xpu&lang=en)                                                                                             | 1       |
| [gbx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gbx&lang=en)                                                                                                     | 1       |
| [gufo (mikealanni fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=gufo%20%28mikealanni%20fork%29&lang=en)                                                       | 1       |
| [h3-image-mlx](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=h3-image-mlx&lang=en)                                                                                   | 1       |
| [ik_llama.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ik_llama.cpp&lang=en)                                                                                   | 1       |
| [ik_llama.cpp (Mcniiby fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=ik_llama.cpp%20%28Mcniiby%20fork%29&lang=en)                                             | 1       |
| [inferd](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inferd&lang=en)                                                                                               | 1       |
| [inkling-2-mini-magneto](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inkling-2-mini-magneto&lang=en)                                                               | 1       |
| [inkmax](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=inkmax&lang=en)                                                                                               | 1       |
| [invram-run](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=invram-run&lang=en)                                                                                       | 1       |
| [libosmos](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=libosmos&lang=en)                                                                                           | 1       |
| [llama.blood](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.blood&lang=en)                                                                                     | 1       |
| [llama.cpp (Ajay9o9 dspine fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28Ajay9o9%20dspine%20fork%29&lang=en)                                   | 1       |
| [llama.cpp (Embedl fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28Embedl%20fork%29&lang=en)                                                     | 1       |
| [llama.cpp (achyudh Adaptive KV Streaming fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28achyudh%20Adaptive%20KV%20Streaming%20fork%29&lang=en) | 1       |
| [llama.cpp (kanten2 fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28kanten2%20fork%29&lang=en)                                                   | 1       |
| [llama.cpp (llama-halo-hybrid fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28llama-halo-hybrid%20fork%29&lang=en)                               | 1       |
| [llama.cpp (mirai-s fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28mirai-s%20fork%29&lang=en)                                                   | 1       |
| [llama.cpp (pinkmanwest fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28pinkmanwest%20fork%29&lang=en)                                           | 1       |
| [llama.cpp (vahpetr fork)](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=llama.cpp%20%28vahpetr%20fork%29&lang=en)                                                   | 1       |
| [lxe Rust/CUDA runner](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=lxe%20Rust/CUDA%20runner&lang=en)                                                               | 1       |
| [maya-ik2](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=maya-ik2&lang=en)                                                                                           | 1       |
| [mflux](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mflux&lang=en)                                                                                                 | 1       |
| [moe-cache](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=moe-cache&lang=en)                                                                                         | 1       |
| [moex](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=moex&lang=en)                                                                                                   | 1       |
| [mometal](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=mometal&lang=en)                                                                                             | 1       |
| [muse-inference](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=muse-inference&lang=en)                                                                               | 1       |
| [nemochonk-5070](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=nemochonk-5070&lang=en)                                                                               | 1       |
| [pulsar-inference-stack](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=pulsar-inference-stack&lang=en)                                                               | 1       |
| [qwen36-35b-a3b-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen36-35b-a3b-exl3&lang=en)                                                                     | 1       |
| [qwen38-27b-exl3](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen38-27b-exl3&lang=en)                                                                             | 1       |
| [qwen38-megakernel](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwen38-megakernel&lang=en)                                                                         | 1       |
| [qwengine](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=qwengine&lang=en)                                                                                           | 1       |
| [rec](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=rec&lang=en)                                                                                                     | 1       |
| [sparkinfer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=sparkinfer&lang=en)                                                                                       | 1       |
| [stable-diffusion.cpp](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=stable-diffusion.cpp&lang=en)                                                                   | 1       |
| [swizzle-rt](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=swizzle-rt&lang=en)                                                                                       | 1       |
| [tierlm](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=tierlm&lang=en)                                                                                               | 1       |
| [uzu](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=uzu&lang=en)                                                                                                     | 1       |
| [webyIQ](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=webyIQ&lang=en)                                                                                               | 1       |
| [yasakani](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=yasakani&lang=en)                                                                                           | 1       |
| [Unspecified](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?engine=Unspecified&lang=en)                                                                                     | 96      |

<p align="center"><img src="docs/budget-tiers.png" width="860" alt="Bar chart: fastest measured and claimed text setup in each budget tier"></p>


## Tier 1 · up to $2.5k

*Used 3090/4090, MI50/V100 cards, Strix Halo, R9700* · 73 recipes · measured first, then official, then claimed and relayed; fastest first within each level


**📝 Text**

- **Qwen3.8-27B** · Geezuz `Q4_K_M` — 2× RTX 3090 → **190 tok/s** ✅ [source](https://github.com/ohgeebtw/geezuz-qwen3.8-27b-dual-gpu)
- **LFM2.5-24B-A2B** · llama.cpp `Q4` — RTX 5060 Ti 16GB → **162 tok/s** ✅ [source](https://x.com/niklaslenz_ai/status/2110469931011612895)
- **Qwen3.8-27B** · DFlash `EXL3 4.0bpw + DFlash2 3-bit…` — RTX 4090 24GB → **121 tok/s** ✅ [source](https://x.com/yume_arasaki/status/2100595901006008791)
- **Qwen3.8-Flash-Next** · Strata `Strata · IQ3_S` — RTX 3090 24GB + 64GB RAM → **120.8 tok/s** ✅ [source](https://x.com/needmorevram/status/2105050786938118599)
- **Qwen3.8-Flash-Next** · Strata `Q2_0` — AMD Radeon AI PRO R9700 → **100 tok/s** ✅ [source](https://x.com/TechPractice1/status/2105338176055509376) · [guide](recipes/x-009.md)
- **Qwen3.8-27B** · llama.cpp `llama.cpp + MTP` — AMD RX 7900 XTX → **85.4 tok/s** ✅ [source](https://x.com/sudoingX/status/2094673741125140658)
- **Qwen3.8-Flash-Next Abliterated** · Strata `GSQ-RCO IQ3_S` — RX 7900 XTX 24GB + 96GB DDR5-6400 + Ryzen 9 9950X → **82.5 tok/s** ✅ [source](https://github.com/Niko1221/Strata/issues/2938)
- **Qwen3.8-Flash-Next** · Strata `GSQ-RCO IQ3_XXS` — RTX 4090 24GB + RAM → **78.6 tok/s** ✅ [source](https://x.com/BrianMRey/status/2103789711311413320)
- **Qwen3.8-Flash-Next** · Strata `Gyro-S` — AMD Radeon AI PRO R9700 32GB → **75.56 tok/s** ✅ [source](https://x.com/doplxyz/status/2112892025607750061)
- **Qwen3.8-27B** · llama.cpp `unsloth Qwen3.8-27B-UD-Q4_K…` — 1× RTX 3090 24GB+ Ryzen 9 5900X + 62GB RAM → **70.9 tok/s** ✅ [source](https://homebrewserver.club/ollama-vs-llama-cpp-vs-lm-studio-vs-vllm.html)
- *…and 54 more in the [explorer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=en).*

**🖼️ Image**

- **Qwen-Image 2.1** · ComfyUI `Comfy-Org INT8 · ComfyUI` — RTX 4090 24GB → 8.1 s / 1024² (40 steps); 30.2 s / 2048×1152 (50 steps); peak 16.2GB ✅ [source](https://x.com/yume_arasaki/status/2102176739359404499) · [guide](recipes/image-001.md)
- **Qwen-Image 2.1** · ComfyUI `ComfyUI` — Mac M4 Pro → 3 min 52 s / image (768 edit) ✅ [source](https://x.com/gabeciii/status/2116171024106401889)
- **Z-Image Turbo** · ComfyUI `ComfyUI` — RTX 3090 24GB → 2048px about 8 s / image; another user 12 s after warm-up ✅ [source](https://x.com/michaelricks/status/2104959036353356058)
- **Qwen-Image 2.1** `INT8` — RTX 3090 → 82–96 s / 2K (public receipt) 🔁 [source](https://x.com/yume_arasaki/status/2102176739359404499)

**🎬 Video & Audio**

- **MiniMax H3** · ComfyUI `ComfyUI` — RTX 4090 → 5 s clip ~91 s; 15 s ~8 minutes; 960×544×5s about 50 s ✅ [source](https://x.com/yume_arasaki/status/2097790831323427046)
- **MiniMax H3** · ComfyUI `ComfyUI` — RTX 3090 → 11 s video 13 minutes ✅ [source](https://x.com/natehalko/status/2103538997146611890)
- **FastH3 V2 / Trim** `FP8` — RTX 4090 24GB → 480p 5s: 54.6 / 43.9 s; 768p: 154.6 / 132.8 s; 8GB limit Trim 82.0 s 🏛️ [source](https://haoailab.com/blogs/fasth3-rtx/)
- **MiniMax H3 Ref2VA** · ComfyUI `INT8 DiT+ NVFP4 + Turbo 4-s…` — RTX 4090 24GB → 1344×768×5.16s (24 fps / 124 frames): warm wall time ~72 s (first run… 🏛️ [source](https://github.com/Kablex/ComfyUI-Ref2VA-VSA)
- **ACE-Step 1.5** — RTX 3090 → Whole song <10 s (promo post) 🔁 [source](https://x.com/simplifyinAI/status/2091935190335754493)

## Tier 2 · $2.5k–7k

*One RTX 5090, one DGX Spark, Mac Studio Max* · 186 recipes · measured first, then official, then claimed and relayed; fastest first within each level


**📝 Text**

- **Qwen3.8-Flash-Next** · Basalt `GSQ-RCO Q2_0` — 1× RTX 5090 32GB + 59GB RAM → **500.4 tok/s** ✅ [source](https://x.com/witcheer/status/2120154520843882651)
- **LFM2.5-24B-A2B** · llama.cpp `Q4` — RTX 5090 32GB → **351.5 tok/s** ✅ [source](https://x.com/niklaslenz_ai/status/2110469931011612895)
- **NVIDIA Nemotron 3.5 Bolt 74B-A9B** · llama.cpp `NVIDIA IQ2_XXS 24GB GGUF + …` — RTX 5090 32GB → **343 tok/s** ✅ [source](https://www.reddit.com/r/LocalLLM/comments/1xap599/)
- **Qwen3.8-Flash-Next** · Basalt `NVIDIA NVFP4+ KV` — RTX 5090 32GB + Core Ultra 9 285K + 247GB DDR5 → **242 tok/s** ✅ [source](https://www.reddit.com/r/LocalLLaMA/comments/1xcp0mf/)
- **Qwen3.8-Flash-Next** · Strata `Q2_0` — 1× RTX 5090 32GB+ Xeon Gold 5218 → **231.5 tok/s** ✅ [source](https://github.com/Niko1221/Strata/pull/5875)
- **Qwen3.8-Flash-Next** · Strata `ISTA-DASLab GSQ-RCO IQ3_S` — RTX 5090 32GB + 121GB DDR5 → **227 tok/s** ✅ [source](https://x.com/lyesbahi/status/2117545259358196187)
- **MiniCPM-V 4.7 35B-A3B** · llama.cpp `Q4_K_M` — RTX 5090 → **208 tok/s** ✅ [source](https://x.com/Blackwellboy/status/2110717843121881380)
- **Qwen3.8-Flash-Next** · Strata `ISTA-DASLab GSQ-RCO GGUF IQ…` — RTX 5090 32GB → **204 tok/s** ✅ [source](https://x.com/niklaslenz_ai/status/2110132306061013386)
- **Qwen3.8-Flash-Next** · Strata `GSQ RCO IQ3_XXS` — RTX 5090 32GB+ Ryzen 7 9800X3D + 60.5GB DDR5 → **202.1 tok/s** ✅ [source](https://github.com/Niko1221/Strata/pull/2165)
- **Qwen3.8-Flash-Next** · Radiance (fork) `Q4` — 2× AMD R9700 32GB + 64GB DDR5 → **176 tok/s** ✅ [source](https://www.reddit.com/r/LocalLLaMA/comments/1x640u6/)
- *…and 156 more in the [explorer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=en).*

**🖼️ Image**

- **Qwen-Image 2.1** · TensorFold `TensorFold NVFP4 / FP8 / GG…` — RTX 5090 @450W → 4.53 s / 6.94 s / 13.87 s (1024², 25 steps; NVFP4 peak 22.9GB; images… ✅ [source](https://x.com/niklaslenz_ai/status/2106465941177487871)
- **Qwen-Image 2.1** `int8 · 25 · 1MP` — RTX 5090 32GB → Qwen-Image 2.1 base model, int8, 25 steps, 1MP: 5.2 s per image (medi… ✅ [source](https://x.com/MoonlitMaven/status/2109206953507291214)
- **Qwen-Image-2.1-Turbo** `Turbo 8 vs Base 40` — RTX 5090 → 29 s vs 108 s / image (2048²) ✅ [source](https://x.com/niklaslenz_ai/status/2108609693941920176)
- **Z-Image Turbo vs Qwen-Image 2.1** `prompt seed 20` — RTX 5090 → Z-Image ~2× faster (no absolute times); quality: Qwen wins 9:6 ✅ [source](https://x.com/princedoesai/status/2109376490009743713)
- **MiniMax-H3-Image** · SGLang `6 · Auto` — 1× DGX Spark → Official SGLang Diffusion cookbook. One DGX Spark, Auto resident nati… 🏛️ [source](https://docs.sglang.io/cookbook/diffusion/MiniMax/MiniMax-H3-Image)
- **Qwen-Image 2.1** — RTX 5090 → 13.5 s → 1.9 s / image (vendor claim) 📣 [source](https://x.com/fractalyze_io/status/2105207217452695841)
- **Qwen-Image 2.1** `LightX2V / BennyDaBall NVFP…` — RTX 5090 32GB → 5.93 s; NVFP4 6.7 s vs INT8 7.6 s vs BF16 15.6 s (1024²) 🔁 [source](https://x.com/yume_arasaki/status/2103277400234860878)
- **Qwen-Image 2.1** · SGLang `spark-image-lab BF16 / SGLa…` — 1× DGX Spark → 52.6 s / 1024²; SGLang table: Spark 35.4 s, 4090 18.7 s 🔁 [source](https://x.com/yume_arasaki/status/2103277400234860878)

**🎬 Video & Audio**

- **MiniMax H3** · ComfyUI `ComfyUI + SageAttention` — RTX 5090 → 1280×736×5s: 242 s → 168 s ✅ [source](https://x.com/RKAScope/status/2084359480926503182)
- **MiniMax H3 vs FastH3 Turbo** `seed` — RTX 5090 → 15 s clip: 11 min 55 s vs 2 min 6 s ✅ [source](https://x.com/Sogni_Protocol/status/2097254959729246550)
- **MiniMax H3** · NVIDIA Sol `NVIDIA Sol` — 1× DGX Spark → Sol: 480p 5 s ≈ 68 s (NVIDIA published 56 s); without Sol >400 s; wit… ✅ [source](https://x.com/yume_arasaki/status/2100734364908986511)
- **MiniMax H3 vs LTX-2.3 Eros** `3 prompt` — 1× DGX Spark → 864×480×5s: H3 average 270 s; LTX 154 s (1.76× faster) ✅ [source](https://x.com/YRSM_Simon/status/2084222856972456336)
- **LTX-2.3** · ComfyUI `ComfyUI` — RTX 5090 → 10 s about 90 s (weaker GPU about 6×) ✅ [source](https://x.com/freshstartsnow/status/2092263835591655773)
- **LTX-2.5** `LoRA` — RTX 5090 → 720p/10 s: 61.11 s; 1080p/10 s: 189.90 s ✅ [source](https://x.com/PhotogenicWeekE/status/2087298681137701274)
- **FastH3 V2** `NVFP4` — RTX 5090 32GB → 832×480×5s: 14.8 s; 1344×768×5s: 38.6 s (with audio, end-to-end) 🏛️ [source](https://haoailab.com/blogs/fasth3-rtx/) · [guide](recipes/video-audio-001.md)
- **FastH3 Trim** `NVFP4` — RTX 5090 → 480p 5s: 13.4 s; 768p: 35.4 s 🏛️ [source](https://haoailab.com/blogs/fasth3-rtx/)
- **FastH3 V2 / Trim** `NVFP4` — 1× / 2× DGX Spark → 1×: 480p 141.4 / 125.8 s, Trim 768p 340.1 s; 2×: 87.2 / 78.3 s 🏛️ [source](https://haoailab.com/blogs/fasth3-rtx/)
- **Wan2.1 14B** `97% + 3 + FP8` — RTX 5090 → Wan2.1-T2V-14B 720P: 50-step CFG dense baseline 4,769 s → 3-step CFG-… 🏛️ [source](https://arxiv.org/abs/2609.23153)
- **MiniMax H3** · LightX2V — RTX 5090 → 768×1344 15s video + audio ≈72 s (steady state, excl. MP4 export; bas… 🏛️ [source](https://x.com/LightX2V/status/2108769912009424976)
- **ACE-Step 1.5 + LTX-2.3** · ComfyUI `ComfyUI` — 1× DGX Spark → 2 min 05 s song generated in one pass; +2:28 lip-sync video end to en… 🔁 [source](https://x.com/yume_arasaki/status/2100734364908986511)

## Tier 3 · $7k–14k

*Two Sparks, Mac Studio Ultra* · 63 recipes · measured first, then official, then claimed and relayed; fastest first within each level


**📝 Text**

- **Qwen3.8-Flash-Next** · oMLX `unsloth UD-Q6_K_XL` — Mac Studio M5 Ultra 256GB → **141 tok/s** ✅ [source](https://www.reddit.com/r/LocalLLaMA/comments/1xdp654/)
- **Qwen3.8-Flash-Next 4/8-bit** · mlx-serve `4/8-bit mixed` — Mac Studio M5 Ultra 256GB → **126 tok/s** ✅ [source](https://x.com/LocalSilicon/status/2106175358160793817)
- **DeepSeek-V4.1-Flash** · TensorFold — 2× DGX Spark → **95 tok/s** ✅ [source](https://x.com/Urthoo/status/2106426248759005362)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `MiaAI EXL3 2.9bpw+ DSpark` — 2× DGX Spark → **88.7 tok/s** ✅ [source](https://x.com/atasrb/status/2113681338532253775)
- **GLM-5.3-Flash** · TensorFold `MiaAI_lab EXL3 4 bpw` — 2× DGX Spark → **83 tok/s** ✅ [source](https://x.com/atasrb/status/2117267112464925027)
- **DeepSeek-V4-Flash (0731 GA)** `FP8` — 2× DGX Spark → **82 tok/s** ✅ [source](https://x.com/MiaAI_lab/status/2083326111144906836)
- **Ling-3.0-flash** · SGLang `FP8 + FP8 lm_head + MTP3` — 2× DGX Spark → **82 tok/s** ✅ [source](https://x.com/atasrb/status/2116085996965990514)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `Mia-AiLab EXL3-EAQv1 2.9bpw…` — 2× DGX Spark → **80.7 tok/s** ✅ [source](https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `bertholomus EXL3 2.5bpw` — 2× DGX Spark → **70.5 tok/s** ✅ [source](https://x.com/niklaslenz_ai/status/2114094357020385570)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `BobClawblaw TensorFold e2e3…` — Mac Studio M5 Ultra 80C 256GB → **67.5 tok/s** ✅ [source](https://github.com/BobClawblaw/deepseek-v41-flash-mlx-m5-ultra)
- *…and 53 more in the [explorer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=en).*

## Tier 4 · $14k–30k

*3–4 Spark clusters, multi-GPU workstations* · 50 recipes · measured first, then official, then claimed and relayed; fastest first within each level


**📝 Text**

- **Qwen3.8-27B** · SGLang `NVFP4` — RTX PRO 6000 → **300 tok/s** ✅ [source](https://x.com/MiaAI_lab/status/2090327658508763516)
- **Qwen3.8-Flash-Next** · TensorFold `NVIDIA FP4 + MTP KV` — 1× RTX PRO 6000 Blackwell 96GB → **271.4 tok/s** ✅ [source](https://x.com/MiaAI_lab/status/2117202027226783782)
- **Recursive Flint 40B-A2.5B** · llama.cpp `Q8_0 GGUF` — 1× RTX PRO 6000 Blackwell 96GB → **244 tok/s** ✅ [source](https://www.reddit.com/r/nvidia/comments/1xd0f7x/)
- **Swift-1.5-Qwen3.8-Flash-Next** · ninfer `NVFP4+FP8 · MTP 3` — RTX PRO 6000 Blackwell 96GB @ 600W + 96GB DDR4 + Ryzen 5 56… → **238 tok/s** ✅ [source](https://demietrich.com/blog/q3.8fn_engine_comparison/)
- **Qwen3.8-Flash-Next** · SGLang (Penny Royal fork) — 1× RTX PRO 6000 Blackwell 96GB → **200 tok/s** ✅ [source](https://x.com/jhsmith409/status/2117236468871569860)
- **Qwen3.8-Flash-Next** · vLLM `NVFP4 · MTP 2` — RTX PRO 6000 Blackwell 96GB @ 600W + 96GB DDR4 + Ryzen 5 56… → **150 tok/s** ✅ [source](https://demietrich.com/blog/q3.8fn_engine_comparison/)
- **DeepSeek-V4.1-Flash-1017** · spark-ds41f `1017` — 4× DGX Spark → **136 tok/s** ✅ [source](https://x.com/machigurixmeru/status/2116835181558694130)
- **DeepSeek-V4.1-Flash-1017** · TensorFold `LakyFx EXL3 3.5bpw` — 3× DGX Spark → **126.1 tok/s** ✅ [source](https://x.com/laky_fx/status/2113654994847117605)
- **DeepSeek-V4.1-Flash** · TensorFold — 4× DGX Spark → **111 tok/s** ✅ [source](https://x.com/kevintheo/status/2114654160293433558)
- **Qwen3.8-Flash-Next** · llama.cpp `Unsloth UD-Q4_K_XL · MTP 3` — RTX PRO 6000 Blackwell 96GB @ 600W + 96GB DDR4 + Ryzen 5 56… → **108 tok/s** ✅ [source](https://demietrich.com/blog/q3.8fn_engine_comparison/)
- *…and 40 more in the [explorer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=en).*

## Cost Not Published

Multi-card builds priced per card, Macs whose memory (and so price) is not stated, and other rows without a single published price · 15863 recipes. Top text recipes (measured first, then official, then claimed; fastest first within each level):

- **Qwen3.8-27B** · TensorFold `z-lab DFlash2` — 1× RTX 5090 → **538.1 tok/s** ✅ [source](https://x.com/BobClawblaw/status/2114570274511405354)
- **LFM3-1.7B** · llama.cpp — RTX 3090 24GB → **384 tok/s** ✅ [source](https://x.com/Layton_Gott/status/2115244678056464384)
- **Qwen3.8-Flash-Next** · QEngine `INT4 AutoRound` — 2× RTX 5090 32GB + Threadripper PRO 3975WX + 251GB RAM → **370 tok/s** ✅ [source](https://www.reddit.com/r/LocalLLaMA/comments/1xjx0ez/)
- **LFM3-1.7B** · vLLM `KV` — 1× RTX 5080 16GB + Core i9-9900K + 64GB DDR4 → **332.2 tok/s** ✅ [source](https://github.com/sybil-solutions/local-ai-registry/pull/565)
- **NemoChonk-Nano-95B-A7B-Preview** · vLLM `100%` — 2× RTX PRO 6000 Blackwell 96GB → **327.7 tok/s** ✅ [source](https://github.com/sybil-solutions/local-ai-registry/pull/735)
- **Qwen3.8-Flash-Next** · vLLM `nvidia 4` — 1× RTX PRO 6000 Blackwell 96GB → **287 tok/s** ✅ [source](https://www.reddit.com/r/LocalLLM/comments/1xj9ura/)
- **Nemotron-3.5-Lightning-30B-A3B** · TensorFold `TensorFold MLX 4-bit MTP` — Apple M5 Max 128GB → **279.7 tok/s** ✅ [source](https://github.com/sybil-solutions/local-ai-registry/pull/638)
- **Qwen3.8-Flash-Next** · Strata `Q2_0` — RTX 5090 + Ryzen 9 9950X → **270.7 tok/s** ✅ [source](https://github.com/Niko1221/Strata/issues/4166)
- **Qwen3.8-27B** · TensorFold `MLX 4-bit + z-lab DFlash2` — 1× RTX 5090 32GB → **268.2 tok/s** ✅ [source](https://x.com/niklaslenz_ai/status/2114219401679376809)
- **Nemotron 3.5 Bolt 74B-A9B** · TensorFold `IQ2_XXS+ LiLiCorr` — 1× RTX 5090 32GB → **265.5 tok/s** ✅ [source](https://x.com/niklaslenz_ai/status/2117321446376534247)
- **LFM3-1.7B** · llama.cpp `QAD-Q4_0 KV` — RTX 3060 12GB → **244 tok/s** ✅ [source](https://x.com/DogukanUrker/status/2115163944788566445)
- **LFM3-VL-2B** · llama.cpp `LiquidAI QAD Q4_0+ mmproj Q…` — Apple M5 Max 128GB → **237.7 tok/s** ✅ [source](https://github.com/sybil-solutions/local-ai-registry/pull/554)
- *…browse all 15863 in the [explorer](https://raytone-lab.github.io/awesome-local-inference-recipes/explore.html?lang=en).*


## Engines & Tools

| Project                                                            | ⭐ Stars | Live                                                                                            | Last push  | What                                                                                                                                                     |
| ------------------------------------------------------------------ | ------- | ----------------------------------------------------------------------------------------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp)                 | 140.8k  | ![stars](https://img.shields.io/github/stars/ggml-org/llama.cpp?style=flat&label=)              | 2026-12-26 | The baseline GGUF engine (CPU/CUDA/ROCm/Vulkan/Metal).                                                                                                   |
| [vLLM](https://github.com/vllm-project/vllm)                       | 99.6k   | ![stars](https://img.shields.io/github/stars/vllm-project/vllm?style=flat&label=)               | 2026-12-26 | High-throughput server; MTP and multi-stream recipes on Spark.                                                                                           |
| [Strata](https://github.com/Niko1221/Strata)                       | 69.5k   | ![stars](https://img.shields.io/github/stars/Niko1221/Strata?style=flat&label=)                 | 2026-12-25 | MoE engine that splits experts across GPU, RAM and SSD for 12–24GB cards. Since 0.2.8, the route prior is off by default on RTX cards with 12GB or less. |
| [SGLang](https://github.com/sgl-project/sglang)                    | 40.2k   | ![stars](https://img.shields.io/github/stars/sgl-project/sglang?style=flat&label=)              | 2026-12-26 | Serving framework; paired with DFlash2 on DGX Spark.                                                                                                     |
| [MLX](https://github.com/ml-explore/mlx)                           | 29.6k   | ![stars](https://img.shields.io/github/stars/ml-explore/mlx?style=flat&label=)                  | 2026-12-26 | Apple's array framework behind most Mac recipes.                                                                                                         |
| [oMLX](https://github.com/jundot/omlx)                             | 26.3k   | ![stars](https://img.shields.io/github/stars/jundot/omlx?style=flat&label=)                     | 2026-12-26 | Apple Silicon MLX server with continuous batching and tiered KV/SSD cache.                                                                               |
| [ds4 (DwarfStar)](https://github.com/antirez/ds4)                  | 25.3k   | ![stars](https://img.shields.io/github/stars/antirez/ds4?style=flat&label=)                     | 2026-12-26 | DeepSeek 4 Flash/PRO local inference engine for Metal, CUDA and ROCm.                                                                                    |
| [WebLLM](https://github.com/mlc-ai/web-llm)                        | 19.5k   | ![stars](https://img.shields.io/github/stars/mlc-ai/web-llm?style=flat&label=)                  | 2026-12-12 | In-browser LLM inference on WebGPU.                                                                                                                      |
| [MNN](https://github.com/alibaba/MNN)                              | 16.9k   | ![stars](https://img.shields.io/github/stars/alibaba/MNN?style=flat&label=)                     | 2026-12-25 | Alibaba on-device inference engine for LLMs on phones and edge devices.                                                                                  |
| [turbo-fieldfare](https://github.com/drumih/turbo-fieldfare)       | 7.5k    | ![stars](https://img.shields.io/github/stars/drumih/turbo-fieldfare?style=flat&label=)          | 2026-11-24 | Gemma 4 26B-A4B inference on M-series MacBooks in about 2 GB of RAM (project claim).                                                                     |
| [Lemonade](https://github.com/lemonade-sdk/lemonade)               | 6.5k    | ![stars](https://img.shields.io/github/stars/lemonade-sdk/lemonade?style=flat&label=)           | 2026-12-26 | Local LLM server for AMD Ryzen AI NPUs/iGPUs and other GPUs.                                                                                             |
| [DFlash / DFlash 2](https://github.com/z-lab/dflash)               | 6.3k    | ![stars](https://img.shields.io/github/stars/z-lab/dflash?style=flat&label=)                    | 2026-12-02 | Block-diffusion speculative decoding; DFlash 2 drafts for Qwen3.8-27B.                                                                                   |
| [FastVideo](https://github.com/hao-ai-lab/FastVideo)               | 4.9k    | ![stars](https://img.shields.io/github/stars/hao-ai-lab/FastVideo?style=flat&label=)            | 2026-12-25 | Unified inference and post-training framework for accelerated video generation; upstream of VSA / FastH3.                                                |
| [Project Maya](https://github.com/mw00/project-maya)               | 4.5k    | ![stars](https://img.shields.io/github/stars/mw00/project-maya?style=flat&label=)               | 2026-12-26 | Runs GLM-5.3-Flash (listed by the repo as 321B MoE) on 1–16 NVIDIA or AMD GPUs; engine, server, dashboard and quant tools.                               |
| [Rapid-MLX](https://github.com/raullenchai/Rapid-MLX)              | 4.3k    | ![stars](https://img.shields.io/github/stars/raullenchai/Rapid-MLX?style=flat&label=)           | 2026-12-26 | OpenAI/Anthropic-compatible MLX server for Apple Silicon with MTP decoding and a public community benchmark board.                                       |
| [LightX2V](https://github.com/ModelTC/LightX2V)                    | 3.1k    | ![stars](https://img.shields.io/github/stars/ModelTC/LightX2V?style=flat&label=)                | 2026-12-26 | Video generation inference framework; MiniMax H3 results on a 5090.                                                                                      |
| [mlx-serve](https://github.com/ddalcu/mlx-serve)                   | 3.0k    | ![stars](https://img.shields.io/github/stars/ddalcu/mlx-serve?style=flat&label=)                | 2026-12-26 | Native Zig/Swift LLM server for Apple Silicon with OpenAI and Anthropic APIs; no Python.                                                                 |
| [TensorFold](https://github.com/ashhart/TensorFold)                | 2.9k    | ![stars](https://img.shields.io/github/stars/ashhart/TensorFold?style=flat&label=)              | 2026-12-26 | OpenAI-compatible MoE runtime with speculative decoding; also used for MiniMax H3 in ComfyUI. Latest release v1.4.10 (2026-12-25).                       |
| [halogen](https://github.com/peonist-ai/halogen-flash-server)      | 1.7k    | ![stars](https://img.shields.io/github/stars/peonist-ai/halogen-flash-server?style=flat&label=) | 2026-12-24 | Flash-Next server tuned for Strix Halo.                                                                                                                  |
| [ComfyUI-Ref2VA-VSA](https://github.com/Kablex/ComfyUI-Ref2VA-VSA) | 1.1k    | ![stars](https://img.shields.io/github/stars/Kablex/ComfyUI-Ref2VA-VSA?style=flat&label=)       | 2026-10-17 | ComfyUI node: FastVideo VSA gate on MiniMax H3 Ref2VA; author RTX 4090 bench ~650s (50-step dense) → ~72s warm (4-step VSA+Turbo).                       |
| [janas](https://github.com/prabanta-dev/janas)                     | 816     | ![stars](https://img.shields.io/github/stars/prabanta-dev/janas?style=flat&label=)              | 2026-12-16 | Pure-C engine for running models larger than RAM on CPU or GPU; claims 37 tok/s for Qwen3-Next-80B on a 32 GB laptop with drafts (project claim).        |
| [dflash-mlx](https://github.com/bstnxbt/dflash-mlx)                | 793     | ![stars](https://img.shields.io/github/stars/bstnxbt/dflash-mlx?style=flat&label=)              | 2026-08-20 | DFlash speculative decoding for MLX on Apple Silicon.                                                                                                    |
| [VDN-H3](https://github.com/OpenVDN/vdn-minimax-h3)                | 715     | ![stars](https://img.shields.io/github/stars/OpenVDN/vdn-minimax-h3?style=flat&label=)          | 2026-10-05 | Video Delta Net hybrid attention on MiniMax H3 (windowed softmax + linear adapters) for T2VA / I2VA / Ref2VA-like runs.                                  |
| [ComfyUI-VDN-H3](https://github.com/Saganaki22/ComfyUI-VDN-H3)     | 246     | ![stars](https://img.shields.io/github/stars/Saganaki22/ComfyUI-VDN-H3?style=flat&label=)       | 2026-09-12 | ComfyUI node for VDN-H3 hybrid attention on MiniMax H3.                                                                                                  |
| [Paiton](https://github.com/Eliovp-BV/paiton-vllm-plugin)          | 184     | ![stars](https://img.shields.io/github/stars/Eliovp-BV/paiton-vllm-plugin?style=flat&label=)    | 2026-12-25 | vLLM plugin and runtimes tuned for AMD Radeon cards such as the R9700.                                                                                   |
| [Halowin Bubo](https://github.com/haloforge-labs/bubo)             | 33      | ![stars](https://img.shields.io/github/stars/haloforge-labs/bubo?style=flat&label=)             | 2026-11-04 | Gufo fork for native Windows with AMD HIP, tuned for Strix Halo laptops.                                                                                 |
| [libstrix](https://github.com/asf0/libstrix)                       | 31      | ![stars](https://img.shields.io/github/stars/asf0/libstrix?style=flat&label=)                   | 2026-12-22 | HIP kernels and a vLLM plugin for AMD Strix Halo (gfx1151); runs on upstream vLLM.                                                                       |
| [Strim](https://github.com/megasoft1978/strim-engine)              | 10      | ![stars](https://img.shields.io/github/stars/megasoft1978/strim-engine?style=flat&label=)       | 2026-10-30 | Swift/MLX engine for Qwen3.8-27B on Apple Silicon; speed numbers are from the author.                                                                    |
| [Espetero](https://github.com/JarJarFran/espetero)                 | 4       | ![stars](https://img.shields.io/github/stars/JarJarFran/espetero?style=flat&label=)             | 2026-12-23 | Native Metal engine for Apple Silicon with OpenAI, Anthropic and Ollama APIs.                                                                            |
| [FastH3](https://haoailab.com/blogs/fasth3-rtx/)                   | —       | *(site/blog)*                                                                                   | —          | Hao AI Lab's 8-step distilled MiniMax H3 for RTX cards (blog).                                                                                           |

<sub>⭐ Snapshot updated 2026-12-26T15:13Z (UTC) by `scripts/update_stars.py` · *Live* badges are rendered by shields.io at view time.</sub>

## Related Lists & Benchmarks

| Project                                                                     | ⭐ Stars | Live                                                                                            | Last push  | What                                                       |
| --------------------------------------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------- | ---------- | ---------------------------------------------------------- |
| [Awesome-LLM-Inference](https://github.com/xlite-dev/Awesome-LLM-Inference) | 5.6k    | ![stars](https://img.shields.io/github/stars/xlite-dev/Awesome-LLM-Inference?style=flat&label=) | 2026-12-03 | Inference papers with code.                                |
| [awesome-local-llm](https://github.com/rafska/awesome-local-llm)            | 3.2k    | ![stars](https://img.shields.io/github/stars/rafska/awesome-local-llm?style=flat&label=)        | 2026-12-23 | Directory of local LLM platforms and tools.                |
| [LocalScore](https://github.com/cjpais/LocalScore)                          | 143     | ![stars](https://img.shields.io/github/stars/cjpais/LocalScore?style=flat&label=)               | 2026-11-27 | Standardized single-GPU benchmark CLI.                     |
| [llamabench.ai](https://llamabench.ai/)                                     | —       | *(site/blog)*                                                                                   | —          | llama.cpp results with full launch commands.               |
| [llamaperf](https://llamaperf.com/leaderboard)                              | —       | *(site/blog)*                                                                                   | —          | Community-reported leaderboard (medians).                  |
| [canirun.ai](https://canirun.ai/)                                           | —       | *(site/blog)*                                                                                   | —          | Estimates whether and how fast a model fits your hardware. |

<sub>⭐ Snapshot updated 2026-12-26T15:13Z (UTC) by `scripts/update_stars.py` · *Live* badges are rendered by shields.io at view time.</sub>

## Contributing

One recipe = one PR. Copy the YAML template from [submit.html](https://raytone-lab.github.io/awesome-local-inference-recipes/submit.html?lang=en), fill only what the source shows (`null` otherwise), run `node scripts/validate.mjs`, and link the post. Then run `python3 scripts/gen_all.py` to regenerate the READMEs and site pages. Add new models and new hardware in the first few weeks after launch, and non-mainstream combinations, first. Merge a new result into an existing entry only for the same tester, machine, model and engine. A routine repeat by a different tester stays a separate entry. See [CONTRIBUTING.md](CONTRIBUTING.md).

Dev: `python3 -m http.server 5190` → `index.html` (landing) · `explore.html` (filter/sort/scatter) · schema in [`schema/recipe.schema.json`](schema/recipe.schema.json).

For AI agents: the skill [`.agents/skills/local-inference-recipe-finder`](.agents/skills/local-inference-recipe-finder/SKILL.md) detects your hardware and recommends recipes from [`data/hw_index.json`](docs/hw_index.md). See [AGENTS.md](AGENTS.md).

<details><summary>Site preview</summary>

<img src="docs/screenshot.png" width="760" alt="Site home page: recipe, engine and measured counts, and the fastest measured setup in each budget tier">

</details>

## License

- Code: [MIT](LICENSE)
- Data (`data/`): [CC BY 4.0](LICENSE-DATA). Reuse it freely with attribution to Awesome Local Inference Recipes and the original sources linked in each recipe.
