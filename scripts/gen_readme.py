#!/usr/bin/env python3
"""Generate README.md (English), README.zh-CN.md (Chinese) and README.ja.md (Japanese) from data/. Run: python3 scripts/gen_readme.py"""
import json, re
from pathlib import Path
from dataset_constants import BUDGET_TIER_BOUNDS_USD, DATA_ASOF
from scope_text import SCOPE, SEP
import prices as price_snap, ja_text
import hardware_index, rankings as rankings_mod
R = Path(__file__).resolve().parent.parent
ALL_ROWS = json.load(open(R/'data/recipes.json', encoding='utf-8'))
D = [r for r in ALL_ROWS if not r.get('archived')]  # archived rows are kept in the data but not shown
RANKINGS = json.load(open(R/'data/rankings.json', encoding='utf-8')) if (R/'data/rankings.json').exists() else rankings_mod.build_rankings(ALL_ROWS)
NM = sum(1 for r in D if r['source_level'] == '实测')
REPOS = json.load(open(R/'data/repos.json'))
PRICES = json.load(open(R/'data/prices.json'))
BANNER = price_snap.banner(PRICES)
try: UPD = json.load(open(R/'data/repos.meta.json'))['updated_at']
except Exception: UPD = None
HWF_EN = {'NVIDIA 消费级':'NVIDIA consumer','二手数据中心卡':'Used datacenter GPU','其他':'Other'}
HWF_JA = {'NVIDIA 消费级':'NVIDIA コンシューマー','二手数据中心卡':'中古データセンター GPU','其他':'その他'}
PAGES = 'https://raytone-lab.github.io/awesome-local-inference-recipes/'
GUIDES = set(json.load(open(R/'data/guides.json'))) if (R/'data/guides.json').exists() else set()
LVI = {'官方':'🏛️','实测':'✅','转述':'🔁','宣称':'📣'}
XENG = json.load(open(R/'data/x_engagement.json')) if (R/'data/x_engagement.json').exists() else None
XID = re.compile(r'https://(?:x|twitter)\.com/[^/]+/status/(\d+)')
def x_id(r):
    m = XID.search(r.get('source_url') or '')
    return m.group(1) if m else None
def x_metrics(r):
    """Engagement of the row's X post: the refreshed snapshot when it has the post, else the counts stored on the row."""
    i = x_id(r)
    if XENG and i in XENG['posts']:
        p = XENG['posts'][i]
        return {'author': p.get('author') or (r.get('x_post') or {}).get('author'), 'likes': p['likes'], 'reposts': p['reposts']}
    return r.get('x_post')
CJK_CHAR = re.compile(r'[\u3000-\u303f\u3400-\u9fff\uff00-\uffef]')
CJK_OR_CURLY_QUOTE = re.compile(r'[\u3000-\u303f\u3400-\u9fff\uff00-\uffef“”]')
L = {
 'en': dict(file='README.md', tpl='readme_static.en.md',
   tiers=['Tier 1 · up to $2.5k','Tier 2 · $2.5k–7k','Tier 3 · $7k–14k','Tier 4 · $14k–30k'],
   tdesc=['Used 3090/4090, MI50/V100 cards, Strix Halo, R9700','One RTX 5090, one DGX Spark, Mac Studio Max','Two Sparks, Mac Studio Ultra','3–4 Spark clusters, multi-GPU workstations'],
   cats={'text':'📝 Text','image':'🖼️ Image','video-audio':'🎬 Video & Audio'},
   fam='Browse by Model Family', famdesc='Click a family to open the explorer pre-filtered. Tags: {tags}. The `gpu-unlock` tag shows a stock GPU with a firmware or driver unlock (no hardware change).', hwidx='Browse by Hardware', hwdesc='Recipe count and the fastest measured single-stream tok/s on one desktop device for each chip (laptops, tablets and mixed rigs left out; multi-GPU rigs: fastest measured on any rig). Links open the hardware page, or the explorer pre-filtered when a device has fewer than {m} recipes.', th4='| Family | Device (recipes · ⚡ fastest measured tok/s) |', engidx='Browse by Engine', engdesc='Engine names are normalized (`scripts/normalize_engines.py`); original strings are kept in `engine_note`.', th2='| Family | Recipes | Text | Image | Video & Audio |', th3='| Engine | Recipes |',
   hot='Popular on X', hotdesc='Most-engaged recipe posts on X (likes + 3×reposts; one entry per post, claimed-only results left out; counts as of {asof}).',
   unk='Cost Not Published', unkdesc='Multi-card builds priced per card, Macs whose memory (and so price) is not stated, and other rows without a single published price · {n} recipes. Top text recipes (measured first, then official, then claimed; fastest first within each level):',
   guide='guide', gsuf='.md', more='…and {n} more in the [explorer](explore.html).', all='…browse all {n} in the [explorer](explore.html).', count='{n} recipes', order='measured first, then official, then claimed and relayed; fastest first within each level',
   src='source', see='see source', legend='Legend', eng='Engines & Tools', rel='Related Lists & Benchmarks', contrib='Contributing', lic='License',
   th='| Project | ⭐ Stars | Live | Last push | What |', site='*(site/blog)*', desc='desc',
   note='⭐ Snapshot updated {u} (UTC) by `scripts/update_stars.py` · *Live* badges are rendered by shields.io at view time.'),
 'zh': dict(file='README.zh-CN.md', tpl='readme_static.zh-CN.md',
   tiers=['第 1 档 · 2,500 美元以内','第 2 档 · 2,500–7,000 美元','第 3 档 · 7,000–14,000 美元','第 4 档 · 14,000–30,000 美元'],
   tdesc=['二手 3090/4090、MI50/V100、Strix Halo、R9700','单张 RTX 5090、单台 DGX Spark、Mac Studio Max','双 Spark、Mac Studio Ultra','3–4 台 Spark 集群、多卡工作站'],
   cats={'text':'📝 文字','image':'🖼️ 图像','video-audio':'🎬 影音'},
   fam='按模型系列浏览', famdesc='点击系列名即可打开已筛选的配方库。标签：{tags}。`gpu-unlock` 标签表示原厂显卡使用了固件或驱动解锁（无硬件改装）。', hwidx='按硬件浏览', hwdesc='每种设备的配方数，以及单台桌面设备上实测最快的单路 tok/s（不含笔记本、平板和混搭组合；多卡组合取任一组合的实测最快值）。点击打开该硬件页面；配方不足 {m} 条的设备会打开已筛选的配方库。', th4='| 类别 | 设备（配方数 · ⚡ 实测最快 tok/s） |', engidx='按引擎浏览', engdesc='引擎名已统一（`scripts/normalize_engines.py`），原始写法保留在 `engine_note` 字段。', th2='| 系列 | 配方数 | 文字 | 图像 | 影音 |', th3='| 引擎 | 配方数 |',
   hot='X 上的热门配方', hotdesc='X 上互动最多的配方帖（按 点赞 + 3×转发 排序；同一帖子只列一次，不含“宣称”条目；互动数截至 {asof}）。',
   unk='价格未公开', unkdesc='按张计价的多卡组合、未注明内存（因而无法定价）的 Mac 以及其他没有单一公开价格的配方 · 共 {n} 条。靠前的文字配方（先列实测，再列官方，然后是宣称；同一等级内按速度从快到慢）：',
   guide='指南', gsuf='.zh-CN.md', more='……另有 {n} 条，见 [配方库](explore.html)。', all='……全部 {n} 条见 [配方库](explore.html)。', count='共 {n} 条', order='先列实测，再列官方，然后是宣称和转述；同一等级内按速度从快到慢',
   src='来源', see='见来源', legend='图例', eng='引擎与工具', rel='相关榜单与清单', contrib='参与贡献', lic='许可证',
   th='| 项目 | ⭐ Star | 实时 | 最后推送 | 简介 |', site='*（网站/博客）*', desc='desc_zh',
   note='⭐ 快照由 `scripts/update_stars.py` 更新于 {u}（UTC）· 「实时」徽章由 shields.io 在打开页面时实时渲染。'),
 'ja': dict(file='README.ja.md', tpl='readme_static.ja.md',
   tiers=['第 1 段階 · 2,500 ドルまで','第 2 段階 · 2,500〜7,000 ドル','第 3 段階 · 7,000〜14,000 ドル','第 4 段階 · 14,000〜30,000 ドル'],
   tdesc=['中古の 3090/4090、MI50/V100、Strix Halo、R9700','RTX 5090 1 枚、DGX Spark 1 台、Mac Studio Max','DGX Spark 2 台、Mac Studio Ultra','Spark 3〜4 台のクラスター、マルチ GPU ワークステーション'],
   cats={'text':'📝 テキスト','image':'🖼️ 画像','video-audio':'🎬 動画・音声'},
   fam='モデルファミリー別', famdesc='ファミリー名をクリックすると、絞り込み済みのエクスプローラーが開きます。タグ：{tags}。`gpu-unlock` タグは、市販の GPU にファームウェアまたはドライバーのロック解除を使った構成です（ハードウェア改造なし）。', hwidx='ハードウェア別', hwdesc='デバイスごとのレシピ数と、デスクトップ機 1 台での実測最速の 1 ストリーム tok/s（ノート PC、タブレット、混在構成は除外。マルチ GPU は全構成中の実測最速）。クリックでハードウェアページを開きます。レシピが {m} 件未満のデバイスは、絞り込み済みのエクスプローラーが開きます。', th4='| 分類 | デバイス（レシピ数 · ⚡ 実測最速 tok/s） |', engidx='エンジン別', engdesc='エンジン名は表記を統一しています（`scripts/normalize_engines.py`）。元の表記は `engine_note` に残しています。', th2='| ファミリー | レシピ数 | テキスト | 画像 | 動画・音声 |', th3='| エンジン | レシピ数 |',
   hot='X で話題のレシピ', hotdesc='X で反応が多かったレシピ投稿（いいね + リポスト×3 の順。1 投稿 1 件、「主張のみ」は除外。数値は {asof} 時点）。',
   unk='価格非公開', unkdesc='1 枚単位で価格が出ているマルチ GPU 構成、メモリ（＝価格）が不明な Mac など、単一の公開価格がないレシピ · {n} 件。上位のテキストレシピ（実測、公式、主張の順。同じレベル内では速い順）：',
   guide='手順', gsuf='.ja.md', more='…ほか {n} 件は[エクスプローラー](explore.html)で。', all='…全 {n} 件は[エクスプローラー](explore.html)で見られます。', count='{n} 件', order='実測、公式、主張・伝聞の順に並べ、同じレベル内では速い順',
   src='出典', see='出典を参照', legend='凡例', eng='エンジンとツール', rel='関連リスト・ベンチマーク', contrib='コントリビュート', lic='ライセンス',
   th='| プロジェクト | ⭐ Star | ライブ | 最終 push | 概要 |', site='*（サイト・ブログ）*', desc='desc_ja',
   note='⭐ スナップショットは `scripts/update_stars.py` で {u}（UTC）に更新 · 「ライブ」バッジは表示時に shields.io が描画します。'),
}
SPEED={'en':('How fast is X tok/s?','Same answer, real Qwen3 tokens, streamed at 10 / 20 / 50 / 100 / 200 / 500 tok/s (log-spaced) vs. silent reading (≈5 tok/s, Brysbaert 2019), with cloud-API medians from Artificial Analysis for comparison.','Try it interactively →'),
       'zh':('X tok/s 到底有多快？','同一段回答、真实 Qwen3 token，以 10 / 20 / 50 / 100 / 200 / 500 tok/s（对数间隔）输出，对比默读速度（英文约 5 tok/s，Brysbaert 2019）和云端 API 中位速度（Artificial Analysis）。','在线互动体验 →'),
       'ja':('X tok/s ってどれくらい速い？','同じ回答を実際の Qwen3 トークンで 10 / 20 / 50 / 100 / 200 / 500 tok/s（対数間隔）で表示し、黙読の速さ（英語で約 5 tok/s、Brysbaert 2019）やクラウド API の中央値（Artificial Analysis）と比較。','インタラクティブ版を試す →')}
GALT={'en':'Token streaming speed demo: 10, 20, 50, 100, 200 and 500 tokens per second compared with human silent reading pace','zh':'token 输出速度演示：10、20、50、100、200 和 500 tok/s，对比人的默读速度（动图内文字为英文）','ja':'トークン出力速度のデモ：10、20、50、100、200、500 tok/s と人の黙読速度の比較（アニメーション内の文字は英語）'}
IMGSUF={'en':'','zh':'.zh-CN','ja':'.ja'}
BALT={'en':'Bar chart: fastest measured and claimed text setup in each budget tier','zh':'条形图：各预算档最快的实测与宣称文字配置','ja':'棒グラフ：予算帯ごとの最速テキスト構成（実測と公称）'}
def scope_md(lang):
    S=SCOPE[lang]
    return '\n\n'.join([f"## {S['h']}", SEP[lang].join(S['intro']), S['lead'], '\n'.join('- '+i for i in S['items']), *S['outro']])
JA_EN_MARK = '（英語）'
def mark_ja_en(s):
    """JA output shows English source text for some data fields (metric_en, en.*); label it so readers do not take it for a translation."""
    if not s or s.endswith(JA_EN_MARK) or re.search(r'[\u3040-\u30ff\u3400-\u9fff]', s) or not re.search(r'\b[a-z]{4,}\b', s): return s
    return s + JA_EN_MARK
def clip(s,n=90): s=(s or '').replace('|','/').replace('\n',' '); return s if len(s)<=n else s[:n-1]+'…'
def en(s, cjk=CJK_OR_CURLY_QUOTE, strip=' ·+/,'):
    if not s: return s
    s=re.sub(r'（[^）]*）|\([^)]*[\u3400-\u9fff][^)]*\)','',str(s))
    s=' '.join(w for w in re.split(r'\s+',s) if not cjk.search(w))
    return re.sub(r'\s+',' ',s).strip(strip) or None
def slug(s): return re.sub(r'[^\w \-]','',s.lower()).replace(' ','-')
def fmt(n): return f"{n/1000:.1f}k" if n>=1000 else str(n)
def js_length(s): return len(s.encode('utf-16-le'))//2
def _pad(s,w): return s+' '*(w-js_length(s))
def _cells(l):
    l=l.strip()[1:-1]; out=[];cur='';i=0
    while i<len(l):
        c=l[i]
        if c=='\\' and i+1<len(l): cur+=l[i:i+2]; i+=2; continue
        if c=='|': out.append(cur.strip()); cur=''
        else: cur+=c
        i+=1
    out.append(cur.strip()); return out
def align_tables(txt):
    lines=txt.split('\n'); res=[]; i=0
    while i<len(lines):
        if lines[i].startswith('|') and i+1<len(lines) and re.match(r'^\|[\s:|-]+\|$',lines[i+1].strip()):
            j=i
            while j<len(lines) and lines[j].startswith('|'): j+=1
            rows=[_cells(l) for l in lines[i:j]]; n=max(map(len,rows))
            rows=[r+['']*(n-len(r)) for r in rows]
            w=[max(3,max(js_length(r[k]) for k_,r in enumerate(rows) if k_!=1)) for k in range(n)]
            for k_,r in enumerate(rows):
                if k_==1: res.append('| '+' | '.join('-'*w[k] for k in range(n))+' |')
                else: res.append('| '+' | '.join(_pad(r[k],w[k]) for k in range(n))+' |')
            i=j
        else: res.append(lines[i]); i+=1
    return '\n'.join(res)

REPO = 'raytone-lab/awesome-local-inference-recipes'
HL = {
 'en': dict(h1='Awesome Local Inference Recipes', tag='What speed will <b>your</b> hardware actually get? {n} source-backed local AI recipes ({nm} measured), from a ${lo:,} GPU to a $30k rig.',
   lang='<b>English</b> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a>',
   nav=[('Explore live','explore.html'),('Recipe guides','recipes/README.md'),('Getting started','docs/getting-started.md'),('Submit a recipe','submit.html')],
   stats='**{n} recipes** ({nm} measured; {nt} text · {ni} image · {nv} video & audio) · **{hf} hardware families** · **{ne} engines** · **{mf} model families** · every number linked to its source · budget up to **$30k**',
   hd='### Headline numbers', th='| Record | Model · engine | Hardware | Result | Source |',
   lab={'mac':'Fastest on one Mac','5090':'Fastest on one RTX 5090','amd':'Fastest on one AMD device','dc':'Fastest on used datacenter GPUs','spark':'Fastest on one DGX Spark','cheap':'Cheapest measured rig'},
   note='Computed from the data with the same rule as the ⚡ values in Browse by Hardware: the fastest measured (✅) single-stream text result on one desktop device (laptops, tablets, mixed and multi-GPU rigs left out). Used datacenter GPUs allow any card count. The cheapest rig is the lowest published hardware price among measured rows. Models and engines differ between rows; "speculative decoding" marks a result that uses a draft model or MTP. Prices are the published price on the date the recipe was added.',
   spec=' (speculative decoding)',
   warn='**⚠️ Hardware prices, {spike_en}:** DDR5 and GDDR7 memory prices spiked in {spike_en} (a 64GB DDR5 kit is about ${ddr5_lo} lowest, ${ddr5_hi} median), which pushed up new and used GPUs and self-built DDR5 rigs (a used RTX 4090 sells for about ${rtx_now}, against about ${rtx_old} in {old_month_en}). Machines with soldered memory (Mac Studio, Strix Halo, DGX Spark) changed less that month. A recipe shows the published price on the date it was added; current prices are in the [price snapshot](data/prices.json) (as of {asof}, next review {nxt}).',
   alt='Bar chart: top measured text setups per model-size group (dense ≥27B; big MoE ≥100B total; mid MoE <100B total, ≥5B active; small MoE <100B total, <5B active; with active parameters; only models with official parameter cards), ranked by tok/s per $1,000 of hardware, colored by hardware family', cost='≈ ${c:,}'),
 'zh': dict(h1='本地推理配方精选', tag='你的硬件到底能跑多快？{n} 条有出处的本地 AI 配方（其中实测 {nm} 条），从 {lo:,} 美元的显卡到 3 万美元的整机。',
   lang='<a href="README.md">English</a> · <b>简体中文</b> · <a href="README.ja.md">日本語</a>',
   nav=[('在线配方库','explore.html'),('配方指南','recipes/README.zh-CN.md'),('入门指南','docs/getting-started.zh-CN.md'),('提交配方','submit.html')],
   stats='**{n} 条配方**（其中实测 {nm} 条；文字 {nt} · 图像 {ni} · 影音 {nv}）· **{hf} 类硬件** · **{ne} 种引擎** · **{mf} 个模型系列** · 每个数字都有出处 · 预算 **3 万美元以内**',
   hd='### 亮点数据', th='| 记录 | 模型 · 引擎 | 硬件 | 结果 | 来源 |',
   lab={'mac':'单台 Mac 最快','5090':'单张 RTX 5090 最快','amd':'单台 AMD 设备最快','dc':'二手数据中心卡最快','spark':'单台 DGX Spark 最快','cheap':'实测最便宜的配置'},
   note='按数据自动计算，规则与「按硬件浏览」中的 ⚡ 数值相同：单台桌面设备上实测（✅）最快的单路文字生成结果（不含笔记本、平板、混搭和多卡组合）。二手数据中心卡不限张数。最便宜的配置取实测条目中公开硬件价格最低的一条。各行的模型和引擎不同；标注「投机解码」的结果用了草稿模型或 MTP。价格为收录当日的公开价格。',
   spec='（投机解码）',
   warn='**⚠️ {spike_zh}硬件涨价：** {spike_zh} DDR5 和 GDDR7 内存价格大涨（64GB DDR5 套条最低约 ${ddr5_lo}、中位约 ${ddr5_hi}），新旧显卡和自组 DDR5 整机随之上涨（二手 RTX 4090 成交约 ${rtx_now}，{old_month_zh}约 ${rtx_old}）。内存焊在板上的整机（Mac Studio、Strix Halo、DGX Spark）当月变化较小。配方里的价格是收录当日的公开价格；最新行情见 [价格快照](data/prices.json)（截至 {asof}，下次复核 {nxt}）。',
   alt='条形图：按模型规模分组（稠密 ≥27B；大 MoE 总参数 ≥100B；中 MoE 总参数 <100B、激活 ≥5B；小 MoE 激活 <5B；标注激活参数；仅含有官方参数卡的模型），按每 $1000 硬件对应 tok/s 排名的实测文字配置，按硬件类别着色', cost='约 ${c:,}'),
 'ja': dict(h1='ローカル推論レシピ集', tag='あなたのハードウェアで、実際どれくらいの速度が出る？出典付きのローカル AI レシピ {n} 件（うち実測 {nm} 件）。{lo:,} ドルの GPU から 3 万ドルの構成まで。',
   lang='<a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <b>日本語</b>',
   nav=[('エクスプローラー','explore.html'),('レシピガイド','recipes/README.ja.md'),('はじめに','docs/getting-started.ja.md'),('レシピを投稿','submit.html')],
   stats='**レシピ {n} 件**（うち実測 {nm} 件；テキスト {nt} · 画像 {ni} · 動画・音声 {nv}）· **ハードウェア {hf} 分類** · **エンジン {ne} 種** · **モデルファミリー {mf} 系統** · すべての数字に出典リンク · 予算 **3 万ドルまで**',
   hd='### 注目の記録', th='| 記録 | モデル · エンジン | ハードウェア | 結果 | 出典 |',
   lab={'mac':'Mac 1 台で最速','5090':'RTX 5090 1 枚で最速','amd':'AMD デバイス 1 台で最速','dc':'中古データセンター GPU で最速','spark':'DGX Spark 1 台で最速','cheap':'実測でいちばん安い構成'},
   note='データから自動で算出し、「ハードウェア別」の ⚡ と同じ規則を使います：デスクトップ機 1 台での実測（✅）最速の 1 ストリーム テキスト生成結果（ノート PC、タブレット、混在構成、マルチ GPU 構成は除外）。中古データセンター GPU は枚数を問いません。いちばん安い構成は、実測レシピのうち公開ハードウェア価格が最も低いものです。行ごとにモデルとエンジンは異なります。「投機的デコード」はドラフトモデルまたは MTP を使った結果です。価格はレシピ追加日の公開価格です。',
   spec='（投機的デコード）',
   warn='**⚠️ {spike_ja}のハードウェア価格：** {spike_num} 月に DDR5 と GDDR7 のメモリ価格が急騰し（64GB の DDR5 キットは最低約 ${ddr5_lo}、中央値約 ${ddr5_hi}）、新品・中古の GPU と DDR5 の自作機も値上がりしました（中古 RTX 4090 の落札価格は約 ${rtx_now}、{old_month_ja}は約 ${rtx_old}）。メモリがはんだ付けされたマシン（Mac Studio、Strix Halo、DGX Spark）はその月の値動きが小さめです。レシピの価格は追加日の公開価格です。最新の相場は[価格スナップショット](data/prices.json)（{asof} 時点、次回見直し {nxt}）を参照してください。',
   alt='棒グラフ：モデル規模別（Dense ≥27B・大型 MoE 総 ≥100B・中型 MoE 総 <100B／アクティブ ≥5B・小型 MoE アクティブ <5B、アクティブパラメータ表示、公式パラメータカードのあるモデルのみ）に、ハードウェア $1,000 あたりの tok/s で並べた実測テキスト構成（ハードウェア分類で色分け）', cost='約 {c:,} ドル'),
}
MB = {'en': 'measured', 'zh': '实测', 'ja': '実測'}
def hero(lang, E):
    H=HL[lang]; T=L[lang]; byid={r['id']:r for r in D}
    n={c:sum(r['category']==c for r in D) for c in ('text','image','video-audio')}
    lo=min(r['hardware_cost_usd'] for r in D if r['hardware_cost_usd'])
    from urllib.parse import quote as q
    def b(l,r,c): return f"https://img.shields.io/badge/{q(l)}-{q(r)}-{c}?style=flat-square"
    upd=DATA_ASOF
    badges=' '.join([
      f'<a href="{PAGES}explore.html"><img src="{b("recipes",str(len(D)),"0891B2")}" alt="{len(D)} recipes"></a>',
      f'<a href="{PAGES}explore.html?level=%E5%AE%9E%E6%B5%8B"><img src="{b(MB[lang],str(NM),"16A34A")}" alt="{NM} {MB[lang]}"></a>',
      f'<img src="{b("data as of",upd.replace("-","--"),"4B5563")}" alt="data as of {upd}">',
      f'<a href="https://github.com/{REPO}/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/{REPO}/validate.yml?branch=main&style=flat-square&label=validate" alt="validate"></a>',
      f'<a href="LICENSE"><img src="{b("code","MIT","22C55E")}" alt="MIT"></a>',
      f'<a href="LICENSE-DATA"><img src="{b("data","CC BY 4.0","22C55E")}" alt="CC BY 4.0"></a>',
      f'<a href="https://github.com/{REPO}/stargazers"><img src="https://img.shields.io/github/stars/{REPO}?style=flat-square" alt="GitHub stars"></a>',
      '<a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-7C3AED?style=flat-square" alt="PRs welcome"></a>'])
    nav=' · '.join(f'<a href="{u}"><b>{t}</b></a>' for t,u in H['nav'])
    out=[f'<h1 align="center">{H["h1"]} <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a></h1>','',
         f'<p align="center">{H["tag"].format(n=len(D),nm=NM,lo=lo)}</p>','',
         f'<p align="center">{H["lang"]}</p>','','> '+H['warn'].format(**BANNER),'',
         f'<p align="center">{badges}</p>','',f'<p align="center">{nav}</p>','',
         f'<p align="center"><img src="docs/hero{IMGSUF[lang]}.png" width="860" alt="{H["alt"]}"></p>','',
         f'### {SPEED[lang][0]}','',f'<p align="center"><a href="{PAGES}speed.html"><img src="docs/speed-feel.gif" width="860" alt="{GALT[lang]}"></a></p>','',
         f'<p align="center">{SPEED[lang][1]} <a href="{PAGES}speed.html"><b>{SPEED[lang][2]}</b></a></p>','',
         H['stats'].format(n=len(D),nm=NM,nt=n['text'],ni=n['image'],nv=n['video-audio'],hf=len({r["hardware_family"] for r in D}),ne=len({r["engine"] for r in D if r["engine"]!="Unspecified"}),mf=len({r["model_family"] for r in D if r["model_family"]!="Other"})),'',
         H['hd'],'',H['th'],'|---|---|---|---|---|']
    for k,r in hardware_index.headline_rows(D):
        eg=E(r['engine']) if r['engine']!='Unspecified' else ''
        hw=clip(E(r['hardware']) or r['hardware'],44)
        c=f" · {H['cost'].format(c=r['hardware_cost_usd'])}" if r.get('hardware_cost_usd') else ''
        sp=H['spec'] if 'speculative' in r['tags'] else ''
        who=(r.get('x_post') or {}).get('author'); src=f'@{who}' if who else T['src']
        out.append(f"| {H['lab'][k]} | {E(r['model'])}{' · '+eg if eg else ''}{sp} | {hw}{c} | **{r['tok_s']:g} tok/s** {LVI[r['source_level']]} | [{src}]({r['source_url']}) |")
    out+=['',f"<sub>{H['note']}</sub>"]
    return '\n'.join(out)
# Quick-answer hardware: each key reads the rows of one hardware page (hardware_index.HW), filtered by the shared
# single-desktop, single-stream predicate hardware_index.single(), so the answer always equals that chip's ⚡ value.
QA_HARDWARE = [('5090','rtx-5090'),('4090','rtx-4090'),('3090','rtx-3090'),('m3u','mac-studio-m3-ultra'),('spark','dgx-spark'),('strix','strix-halo')]
QAT = {
 'en': dict(h='Quick answers', d='Data as of {d}. Each answer is the fastest measured single-stream text result on one desktop device (laptops, tablets, mixed and multi-GPU rigs left out), the same value as the ⚡ in Browse by Hardware; ✅ = measured by the poster. Models differ between answers.',
   q={'5090':'How fast is a single RTX 5090 for local LLMs?','4090':'How fast is a single RTX 4090 for local LLMs?','3090':'How fast is a single RTX 3090 for local LLMs?',
      'm3u':'How fast is a Mac Studio M3 Ultra for local LLMs?','spark':'How fast is one NVIDIA DGX Spark for local LLMs?','strix':'How fast is an AMD Strix Halo (Ryzen AI Max+ 395) for local LLMs?',
      'b25':'What is the fastest measured setup under $2,500?'},
   a='Fastest measured: **{tok:g} tok/s** — {m}{e} on {hw} ({lv} {lvn}, {dt}, [source]({u})). {n} recipe(s) {scope}, {nm} measured.',
   none='No measured result yet; {n} recipe(s) are claimed/relayed — see the explorer.', lvn='measured', nodate='date not stated', s_hw='for this hardware', s_b='in this budget'),
 'zh': dict(h='快速问答', d='数据截至 {d}。每条回答取单台桌面设备上实测最快的单路文字生成结果（不含笔记本、平板、混搭和多卡组合），与「按硬件浏览」中的 ⚡ 数值一致；✅ = 发帖人实测。不同回答的模型不同。',
   q={'5090':'单张 RTX 5090 跑本地大模型有多快？','4090':'单张 RTX 4090 跑本地大模型有多快？','3090':'单张 RTX 3090 跑本地大模型有多快？',
      'm3u':'Mac Studio M3 Ultra 跑本地大模型有多快？','spark':'一台 NVIDIA DGX Spark 跑本地大模型有多快？','strix':'AMD Strix Halo（Ryzen AI Max+ 395）跑本地大模型有多快？',
      'b25':'2500 美元以内实测最快的配置是什么？'},
   a='实测最快：**{tok:g} tok/s**，{m}{e}，硬件 {hw}（{lv} {lvn}，{dt}，[来源]({u})）。{scope}共 {n} 条配方，其中实测 {nm} 条。',
   none='暂无实测结果；共 {n} 条宣称/转述数据，见配方库。', lvn='实测', nodate='日期未注明', s_hw='该硬件', s_b='该预算内'),
 'ja': dict(h='よくある質問', d='データ時点 {d}。各回答は、デスクトップ機 1 台での実測最速の 1 ストリーム テキスト生成結果です（ノート PC、タブレット、混在構成、マルチ GPU 構成は除外）。「ハードウェア別」の ⚡ と同じ値です。✅ = 投稿者本人の実測。回答ごとにモデルは異なります。',
   q={'5090':'RTX 5090 1 枚でローカル LLM はどれくらい速い？','4090':'RTX 4090 1 枚でローカル LLM はどれくらい速い？','3090':'RTX 3090 1 枚でローカル LLM はどれくらい速い？',
      'm3u':'Mac Studio M3 Ultra でローカル LLM はどれくらい速い？','spark':'NVIDIA DGX Spark 1 台でローカル LLM はどれくらい速い？','strix':'AMD Strix Halo（Ryzen AI Max+ 395）でローカル LLM はどれくらい速い？',
      'b25':'2,500 ドル以下で実測最速の構成は？'},
   a='実測最速：**{tok:g} tok/s** — {m}{e}、{hw}（{lv} {lvn}、{dt}、[出典]({u})）。{scope}のレシピ {n} 件、うち実測 {nm} 件。',
   none='実測結果はまだありません。主張・伝聞 {n} 件はエクスプローラーで。', lvn='実測', nodate='日付不明', s_hw='このハードウェア', s_b='この予算内')}
# Budget-tier lists (and the unpriced list): measured first, then official, then claimed, then relayed; within a level,
# fastest first; the id breaks ties so the order is deterministic.
LEVEL_ORDER = {'实测':0,'官方':1,'宣称':2,'转述':3}

LEVEL_ORDER_EARLY = None
def model_key(m):
    """Model name without parenthetical notes, for matching the same model across rows."""
    return re.sub(r'\s*[（(][^）)]*[）)]', '', m or '').strip().lower()
SPARK_N = re.compile(r'(\d)\s*[×x]\s*(?:nvidia\s+)?(?:dgx\s+spark|gb10)', re.I)
def spark_count(hw):
    m = SPARK_N.search(hw or '')
    if m: return int(m.group(1))
    return 1 if re.search(r'dgx spark|gb10', hw or '', re.I) else None
def chip_label(r):
    for c in hardware_index.CHIPS:
        if c.tag: continue
        if r in hardware_index.speed_rows(hardware_index.chip_rows([r], c), c): return c.label
    return None
def faster_note(r, lang, E):
    """Consume the shared surpassed-number annotation (comparable vs higher_recorded)."""
    ann = (RANKINGS.get('surpassed') or {}).get(r['id'])
    if not ann:
        ann = rankings_mod.surpassed_annotation(r, D)
    if not ann:
        return ''
    eg = E(ann['engine'])
    eg = f" · {eg}" if eg and ann['engine'] != 'Unspecified' else ''
    dt_s = ann.get('date') or {'en': 'date not stated', 'zh': '日期未注明', 'ja': '日付不明'}[lang]
    if ann['kind'] == 'comparable':
        txt = {
            'en': f" — surpassed under comparable conditions: **{ann['tok_s']:g} tok/s**{eg} ({LVI[ann['source_level']]}, {dt_s}, [source]({ann['source_url']}))",
            'zh': f" — 同条件下已有更高记录：**{ann['tok_s']:g} tok/s**{eg}（{'实测' if ann['source_level']=='实测' else '官方'}，{dt_s}，[来源]({ann['source_url']})）",
            'ja': f" — 同条件で上回る記録あり：**{ann['tok_s']:g} tok/s**{eg}（{'実測' if ann['source_level']=='实测' else '公式'}、{dt_s}、[出典]({ann['source_url']})）",
        }
    else:
        txt = {
            'en': f" — higher recorded result on the same model and hardware (conditions differ or unstated): **{ann['tok_s']:g} tok/s**{eg} ({LVI[ann['source_level']]}, {dt_s}, [source]({ann['source_url']}))",
            'zh': f" — 同一模型、同一硬件有更高记录（测试条件不同或未注明）：**{ann['tok_s']:g} tok/s**{eg}（{'实测' if ann['source_level']=='实测' else '官方'}，{dt_s}，[来源]({ann['source_url']})）",
            'ja': f" — 同じモデル・同じハードウェアでより高い記録あり（条件が異なるか未記載）：**{ann['tok_s']:g} tok/s**{eg}（{'実測' if ann['source_level']=='实测' else '公式'}、{dt_s}、[出典]({ann['source_url']})）",
        }
    return txt[lang]


MODE_LAB = {
    'en': {'plain': 'draft-off', 'mtp': 'MTP', 'speculative': 'speculative', 'unknown': 'mode unstated'},
    'zh': {'plain': '常规解码', 'mtp': 'MTP', 'speculative': '投机解码', 'unknown': '解码模式未注明'},
    'ja': {'plain': '通常デコード', 'mtp': 'MTP', 'speculative': '投機的デコード', 'unknown': 'モード未記載'},
}
BADGE_LAB = {
    'en': {'raw_log': 'raw log', 'repro_cmd': 'cmd', 'independent_repro': 'reproduced', 'multi_run': 'multi-run'},
    'zh': {'raw_log': '原始日志', 'repro_cmd': '启动命令', 'independent_repro': '独立复现', 'multi_run': '多次运行'},
    'ja': {'raw_log': '生ログ', 'repro_cmd': 'コマンド', 'independent_repro': '独立再現', 'multi_run': '複数回'},
}
FRESH_LAB = {
    'en': {'current': '', 'stale': ' (>30d)', 'historical': ' (>90d historical)', 'undated': ''},
    'zh': {'current': '', 'stale': '（>30 天）', 'historical': '（>90 天历史）', 'undated': ''},
    'ja': {'current': '', 'stale': '（>30日）', 'historical': '（>90日・過去）', 'undated': ''},
}
HLT = {
    'en': dict(
        h='Measured highlights (model × hardware)',
        d='Snapshot as of {d} (current record window: 90 days; confirmed single-stream text decode only). Both **Highest recorded** (any quant, including unstated) and **Fastest ≥4-bit** are shown side by side so ultra-low-bit or unstated-quant runs never hide ≥4-bit baselines. Measured/Official and Claimed stay strictly separated.',
        th='| Model × hardware | Highest recorded (✅/🏛️) | Fastest ≥4-bit (✅/🏛️) | Evidence coverage |',
        none='no qualifying result',
        src='source',
        cov='{m} measured · {o} official · {c} claimed',
        qt_unk='quant unstated',
    ),
    'zh': dict(
        h='实测亮点（模型 × 硬件）',
        d='快照截至 {d}（当前记录窗口：90 天；仅统计明确单流的文字解码）。同时展示**最高记录**（不限量化，含未注明量化）与**最快 ≥4-bit**，避免超低比特或未注明量化遮住 ≥4-bit 基线。实测/官方与宣称严格分栏。',
        th='| 模型 × 硬件 | 最高记录（✅/🏛️） | 最快 ≥4-bit（✅/🏛️） | 证据覆盖 |',
        none='暂无符合条件的记录',
        src='来源',
        cov='{m} 实测 · {o} 官方 · {c} 宣称',
        qt_unk='量化未注明',
    ),
    'ja': dict(
        h='実測ハイライト（モデル × ハードウェア）',
        d='{d} 時点のスナップショット（現行記録ウィンドウ：90日；単一ストリーム確認済みのテキスト生成のみ）。**最高記録**（量子化不問・未記載含む）と **最速 ≥4-bit** を併記し、超低ビットや量子化未記載の結果が ≥4-bit 基準を隠さないようにしています。実測/公式と主張は厳密に分離しています。',
        th='| モデル × ハードウェア | 最高記録（✅/🏛️） | 最速 ≥4-bit（✅/🏛️） | 根拠の内訳 |',
        none='該当なし',
        src='出典',
        cov='実測 {m} · 公式 {o} · 主張 {c}',
        qt_unk='量子化未記載',
    ),
}
LATEST_T = {
    'en': dict(
        h='Recent results',
        d='Three newest distinct setups per evidence lane (snapshot {d}). Latest is a dated feed, not a performance award; entries older than 30 days carry an age marker.',
        v='**Measured / Official**',
        c='**Claimed (unverified)**',
        none='none yet',
        src='source',
    ),
    'zh': dict(
        h='最新条目',
        d='按证据分栏各展示最近 3 个不同配置（快照 {d}）。「最新」仅按日期展示，不代表速度推荐；超过 30 天的条目会标注时间提示。',
        v='**实测 / 官方**',
        c='**宣称（未经验证）**',
        none='暂无',
        src='来源',
    ),
    'ja': dict(
        h='最新の結果',
        d='根拠レーンごとに最新 3 件の異なる構成を表示します（{d} 時点）。最新は日付順のフィードであり性能評価ではありません。30日超の項目には経過表示を付けます。',
        v='**実測 / 公式**',
        c='**主張（未検証）**',
        none='まだなし',
        src='出典',
    ),
}
RT = {
    'en': dict(
        h='Recent models',
        d='Recently released models in this list, computed from the shared ranking snapshot (as of {d}). Coverage counts show how much of each model is measured vs claimed; claimed results never backfill an empty measured slot.',
        th='| Model | Coverage (✅ / 🏛️ / 📣) | Earliest date | Fastest measured or official | Fastest claimed (unverified) |',
        none='no qualifying measured/official result yet',
        none_c='none yet',
        src='source',
    ),
    'zh': dict(
        h='近期新增模型',
        d='本列表中近期发布的模型，由共享排名快照计算（截至 {d}）。证据覆盖列标明实测、官方与宣称条目数；宣称结果不会填补空的实测栏。',
        th='| 模型 | 证据覆盖（✅ / 🏛️ / 📣） | 最早日期 | 最快实测或官方 | 最快宣称（未经验证） |',
        none='暂无符合条件的实测或官方记录',
        none_c='暂无',
        src='来源',
    ),
    'ja': dict(
        h='最近のモデル',
        d='このリストにある最近のモデル（共有ランキングスナップショット {d} 時点）。実測・公式・主張の件数を明示し、主張結果で実測欄を補完しません。',
        th='| モデル | 根拠内訳（✅ / 🏛️ / 📣） | 最も古い日付 | 最速の実測または公式 | 最速の主張（未検証） |',
        none='該当する実測・公式記録はまだありません',
        none_c='まだなし',
        src='出典',
    ),
}


def _fmt_summary(item, lang, E, show_hw=False):
    if not item:
        return None
    eg = E(item['engine']) if item.get('engine') and item['engine'] != 'Unspecified' else ''
    eg_s = f" · {eg}" if eg else ''
    qt_map = {'>=4bit': '≥4-bit', '3bit': '3-bit', '<3bit': '<3-bit', 'unknown': HLT[lang]['qt_unk']}
    qt_s = qt_map.get(item.get('quant_tier') or 'unknown', HLT[lang]['qt_unk'])
    ml = MODE_LAB[lang].get(item.get('decoding') or 'unknown', '')
    bd = [BADGE_LAB[lang][b] for b in (item.get('badges') or ()) if b in BADGE_LAB[lang]]
    bsep = {'en': ', ', 'zh': '、', 'ja': '・'}[lang]
    bd_s = f" · {bsep.join(bd)}" if bd else ''
    dt_s = item.get('date') or ''
    fr_s = FRESH_LAB[lang].get(item.get('freshness') or 'current', '')
    hw_raw = item['hardware_en'] if lang in ('en', 'ja') else item['hardware']
    hw_s = f" — {clip(E(hw_raw) or hw_raw, 36)}" if show_hw else ''
    mdl_raw = item['model_en'] if lang in ('en', 'ja') else item['model']
    mdl_s = f" {E(mdl_raw) or mdl_raw}" if show_hw else ''
    src_l = HLT[lang]['src']
    return f"**{item['tok_s']:g} tok/s** {LVI[item['source_level']]}{mdl_s}{eg_s} (`{qt_s}` · {ml}){hw_s} · {dt_s}{fr_s}{bd_s} ([{src_l}]({item['source_url']}))"


def measured_highlights(lang, E):
    from urllib.parse import quote
    T = HLT[lang]
    lk = {'en': 'label_en', 'zh': 'label_zh', 'ja': 'label_ja'}[lang]
    out = [f"\n## {T['h']}\n", T['d'].format(d=RANKINGS['as_of']) + '\n', T['th'], '|---|---|---|---|']
    for h in RANKINGS.get('highlights') or ():
        sc = h['scope']
        fv = sc['fastest']['verified']
        hi = fv.get('highest_recorded_90d') or fv.get('highest_recorded_all_time')
        g4 = fv.get('fastest_ge4bit_90d') or fv.get('fastest_ge4bit_all_time')
        cov = sc['coverage']
        c_txt = T['cov'].format(m=cov['measured'], o=cov['official'], c=cov['claimed'])
        hi_s = _fmt_summary(hi, lang, E, show_hw=False) or T['none']
        g4_s = _fmt_summary(g4, lang, E, show_hw=False) or T['none']
        out.append(f"| [{h[lk]}]({PAGES}explore.html?hl={quote(h['key'])}) | {hi_s} | {g4_s} | {c_txt} |")
    return out


def recent_results_feed(lang, E):
    T = LATEST_T[lang]
    gl = RANKINGS['global']['latest']
    out = [f"\n## {T['h']}\n", T['d'].format(d=RANKINGS['as_of']) + '\n']
    for heading, key in ((T['v'], 'verified'), (T['c'], 'claimed')):
        out.append(heading + '\n')
        items = gl.get(key) or []
        if not items:
            out.append(f"- {T['none']}")
        for it in items:
            out.append('- ' + _fmt_summary(it, lang, E, show_hw=True))
        out.append('')
    return out


def recent_models(lang, E):
    from urllib.parse import quote
    T = RT[lang]
    models = list((RANKINGS.get('models') or {}).values())
    models.sort(key=lambda m: (m['coverage'].get('earliest_date') or ''), reverse=True)
    out = [f"\n## {T['h']}\n", T['d'].format(d=RANKINGS['as_of']) + '\n', T['th'], '|---|---|---|---|---|']
    for m in models:
        cov = m['coverage']
        fv = m['fastest']['verified']
        fc = m['fastest']['claimed']
        v_hi = fv.get('highest_recorded_90d') or fv.get('highest_recorded_all_time')
        v_g4 = fv.get('fastest_ge4bit_90d') or fv.get('fastest_ge4bit_all_time')
        c_hi = fc.get('highest_recorded_90d') or fc.get('highest_recorded_all_time')
        v_cell = _fmt_summary(v_hi, lang, E, show_hw=True) or T['none']
        if v_hi and v_g4 and v_g4['id'] != v_hi['id']:
            v_cell += f" · ≥4-bit: **{v_g4['tok_s']:g} tok/s** ([{T['src']}]({v_g4['source_url']}))"
        c_cell = _fmt_summary(c_hi, lang, E, show_hw=True) or T['none_c']
        cov_s = f"{cov['measured']} / {cov['official']} / {cov['claimed']}"
        out.append(f"| [{m['label']}]({PAGES}explore.html?q={quote(m['query'])}) | {cov_s} | {cov.get('earliest_date') or '—'} | {v_cell} | {c_cell} |")
    return out


def tier_key(r): return (LEVEL_ORDER.get(r['source_level'],9), -(r['tok_s'] or 0), r['id'])
def qa_rows(slug):
    """Text rows of one hardware page that pass the shared single-desktop, single-stream predicate."""
    page=hardware_index.BY_SLUG[slug]
    return [r for r in D if r['category']=='text' and re.search(page.pattern,r['hardware']) and hardware_index.single(r)]
def qa(lang, E):
    Q=QAT[lang]; out=[Q['d'].format(d=DATA_ASOF),'']
    def ans(rows,scope):
        m=[r for r in rows if hardware_index.meas_text(r)]
        if not m: return Q['none'].format(n=len(rows))
        r=max(m,key=lambda r:(r['tok_s'],r['id'])); eg=E(r['engine']) if r['engine']!='Unspecified' else ''
        return Q['a'].format(tok=r['tok_s'],m=E(r['model']),e=(' · '+eg) if eg else '',hw=clip(E(r['hardware']) or r['hardware'],60),lv=LVI['实测'],lvn=Q['lvn'],
                             dt=r.get('date') or Q['nodate'],u=r['source_url'],n=len(rows),nm=len(m),scope=Q[scope])
    for k,slug in QA_HARDWARE:
        rows=qa_rows(slug)
        if rows: out.append(f"**{Q['q'][k]}**  \n{ans(rows,'s_hw')}\n")
    b=[r for r in D if r['category']=='text' and r.get('hardware_cost_usd') and r['hardware_cost_usd']<=BUDGET_TIER_BOUNDS_USD[0][1] and hardware_index.single(r)]
    out.append(f"**{Q['q']['b25']}**  \n{ans(b,'s_b')}\n")
    return '\n'.join(out)
def build(lang):
    T=L[lang]; E=(lambda s:en(s)) if lang in ('en','ja') else (lambda s:s)
    def key(r):
        if r['tok_s'] is not None: return f"**{r['tok_s']:g} tok/s**"
        if lang=='zh': m=r.get('metric')
        elif lang=='ja':
            raw=ja_text.metric(r)
            # Clip first, then add （英語）, so the second clip below cannot trim the marker off.
            if ja_text.english_fallback(r) or ja_text.needs_en_mark(raw):
                return mark_ja_en(clip(raw,70)) if raw else T['see']
            m=raw
        else: m=r.get('metric_en') or r['metric']
        if lang=='en' and m and CJK_OR_CURLY_QUOTE.search(m): m=None
        return (clip(m,70) if m else T['see'])
    def ln(r):
        q=E(r['quant']); q=f" `{clip(q,28)}`" if q else ''
        eg=E(r['engine']); eg='' if (not eg or r['engine']=='Unspecified') else f" · {eg}"
        return f"- **{E(r['model'])}**{eg}{q} — {clip(E(r['hardware']) or ({'en':HWF_EN,'ja':HWF_JA}.get(lang,{}).get(r['hardware_family'],r['hardware_family'])),60)} → {key(r)} {LVI.get(r['source_level'],'')} [{T['src']}]({r['source_url']})"+(f" · [{T['guide']}](recipes/{r['id']}{T['gsuf']})" if r['id'] in GUIDES else '')
    out=[];toc=[]
    def sec(t): out.append(f"\n## {t}\n"); toc.append(f"- [{t}](#{slug(t)})")
    pool=[]
    for r in D:
        if r['source_level']=='宣称': continue
        xm=x_metrics(r)
        if not xm or not x_id(r): continue
        if XENG and x_id(r) not in XENG['posts'] and not r.get('x_post'): continue
        pool.append((r,xm))
    # one entry per post: prefer the row that carried the stored counts, then measured, official, relayed, then fastest
    pool.sort(key=lambda t:-(t[1]['likes']+3*t[1]['reposts']))
    best={}
    for r,xm in pool:
        k=x_id(r)
        rank=(0 if r.get('x_post') else 1, LEVEL_ORDER.get(r['source_level'],9), -(r['tok_s'] or 0), r['id'])
        if k not in best or rank<best[k][0]: best[k]=(rank,r,xm)
    hot=[(r,xm) for _,r,xm in sorted(best.values(),key=lambda t:(-(t[2]['likes']+3*t[2]['reposts']),t[1]['id']))][:8]
    sec(QAT[lang]['h']); out.append(qa(lang,E))
    toc.append(f"- [{HLT[lang]['h']}](#{slug(HLT[lang]['h'])})")
    out += measured_highlights(lang, E)
    toc.append(f"- [{LATEST_T[lang]['h']}](#{slug(LATEST_T[lang]['h'])})")
    out += recent_results_feed(lang, E)
    toc.append(f"- [{RT[lang]['h']}](#{slug(RT[lang]['h'])})")
    out += recent_models(lang, E)
    sec(T['hot']); asof=XENG['as_of'] if XENG else max(((r['x_post'] or {}).get('as_of') or '' for r,_ in hot),default=''); out.append(T['hotdesc'].format(asof=asof)+'\n')
    for r,xm in hot:
        eg=E(r['engine']); eg=f" · {eg}" if eg and r['engine']!='Unspecified' else ''
        out.append(f"- **{E(r['model'])}**{eg} — {clip(E(r['hardware']),50)} → {key(r)} {LVI[r['source_level']]} [@{xm['author']}]({r['source_url']}) ♥{xm['likes']}"+faster_note(r,lang,E))
    from collections import Counter
    from urllib.parse import quote
    sec(T['hwidx']); out.append(T['hwdesc'].format(m=hardware_index.MIN_ROWS)+'\n'); out.append(T['th4']); out.append('|---|---|')
    for g,chips in hardware_index.grid(D):
        cells=[f"[{hardware_index.LABELS.get(c.label,{}).get(lang,c.label)}]({hardware_index.chip_link(c,D,PAGES)}) ({n}"+(f" · ⚡**{b['tok_s']:g}**" if b else '')+')' for c,n,b in chips]
        out.append(f"| {hardware_index.GROUPS[g][lang].replace(' ','&nbsp;')} | "+' &nbsp;·&nbsp; '.join(cells)+' |')
    sec(T['fam']); fc=Counter(r['model_family'] for r in D); tc=Counter(t for r in D for t in r['tags'])
    tl=', '.join(f"[`{t}`](explore.html?tag={quote(t)}) {n}" for t,n in tc.most_common())
    out.append(T['famdesc'].format(tags=tl)+'\n'); out.append(T['th2']); out.append('|---|--:|--:|--:|--:|')
    for f,n in sorted(fc.items(),key=lambda x:(x[0]=='Other',-x[1],x[0])):
        cc=[sum(1 for r in D if r['model_family']==f and r['category']==c) or '' for c in ('text','image','video-audio')]
        out.append(f"| [{f}](explore.html?family={quote(f)}) | {n} | "+' | '.join(map(str,cc))+' |')
    sec(T['engidx']); out.append(T['engdesc']+'\n'); out.append(T['th3']); out.append('|---|--:|')
    for e,n in sorted(Counter(r['engine'] for r in D).items(),key=lambda x:(x[0]=='Unspecified',-x[1],x[0])):
        out.append(f"| [{e}](explore.html?engine={quote(e)}) | {n} |")
    out.append(f'\n<p align="center"><img src="docs/budget-tiers{IMGSUF[lang]}.png" width="860" alt="{BALT[lang]}"></p>\n')
    for t,d,(lo,hi) in zip(T['tiers'],T['tdesc'],BUDGET_TIER_BOUNDS_USD,strict=True):
        sec(t); rs=[r for r in D if r['hardware_cost_usd'] is not None and lo<r['hardware_cost_usd']<=hi]
        out.append(f"*{d}* · {T['count'].format(n=len(rs))} · {T['order']}\n")
        for c,ct in T['cats'].items():
            cr=sorted([r for r in rs if r['category']==c],key=tier_key)
            if not cr: continue
            out.append(f"\n**{ct}**\n"); sh=cr[:10] if c=='text' else cr
            out+= [ln(r) for r in sh]
            if len(cr)>len(sh): out.append('- *'+T['more'].format(n=len(cr)-len(sh))+'*')
    unk=[r for r in D if r['hardware_cost_usd'] is None]
    sec(T['unk']); out.append(T['unkdesc'].format(n=len(unk))+'\n')
    out+= [ln(r) for r in sorted([r for r in unk if r['tok_s']],key=tier_key)[:12]]
    out.append('- *'+T['all'].format(n=len(unk))+'*')
    def rtable(s):
        rows=[T['th'],"|---|--:|---|---|---|"]
        for r in sorted([r for r in REPOS if r['section']==s],key=lambda r:-(r.get('stars') or -1)):
            url=r.get('url') or f"https://github.com/{r['repo']}"
            if r.get('repo'): st=fmt(r['stars']) if r.get('stars') is not None else '—'; lv=f"![stars](https://img.shields.io/github/stars/{r['repo']}?style=flat&label=)"; pu=(r.get('pushed_at') or '')[:10] or '—'
            else: st,lv,pu='—',T['site'],'—'
            rows.append(f"| [{r['name']}]({url}) | {st} | {lv} | {pu} | {r[T['desc']]} |")
        return '\n'.join(rows)+(f"\n\n<sub>{T['note'].format(u=UPD)}</sub>" if UPD else '')
    tpl=open(R/'scripts'/T['tpl']).read(); head,tail=tpl.split('<!--RECIPES-->')
    n={c:sum(r['category']==c for r in D) for c in T['cats']}
    toc=[f"- [{x}](#{slug(x)})" for x in (T['legend'],SCOPE[lang]['h'])]+toc+[f"- [{x}](#{slug(x)})" for x in (T['eng'],T['rel'],T['lic'])]
    head=head.replace('{{HERO}}',hero(lang,E)).replace('{{SCOPE}}',scope_md(lang)).replace('{{TOC}}','\n'.join(toc)).replace('{{N}}',str(len(D))).replace('{{NT}}',str(n['text'])).replace('{{NI}}',str(n['image'])).replace('{{NV}}',str(n['video-audio']))
    tail=tail.replace('<!--ENGINES-->',rtable('engines')).replace('<!--RELATED-->',rtable('related'))
    txt=head+'\n'.join(out)+'\n'+tail
    for pg in ('explore.html','submit.html'):
        txt=txt.replace(f'](%s'%pg,f']({PAGES}{pg}').replace(f'href="{pg}','href="'+PAGES+pg)
    txt=localize_site_links(txt,lang)
    txt=align_tables(txt)
    open(R/T['file'],'w').write(txt)
    return T['file']
SITE_LANG={'en':'en','zh':'zh-CN','zh-CN':'zh-CN','ja':'ja'}
def localize_site_links(txt,lang):
    """Point every site link at the README's language. The site picks its language from ?lang=, then localStorage, then the browser,
    so a link without ?lang= can open in another language. Static hw pages have one file per language (hw/, hw/zh-CN/, hw/ja/)."""
    import re
    code=SITE_LANG.get(lang,lang); pre={'en':'','zh-CN':'zh-CN/','ja':'ja/'}[code]
    def fix(m):
        url=m.group(0); path,_,frag=url.partition('#')
        if path.startswith(PAGES+'hw/'):
            rest=path[len(PAGES)+3:]
            if not rest.startswith(('zh-CN/','ja/')): path=PAGES+'hw/'+pre+rest
            return path+('#'+frag if frag else '')
        if re.search(r'[?&]lang=',path): return url
        path+=('&' if '?' in path else '?')+'lang='+code
        return path+('#'+frag if frag else '')
    return re.sub(re.escape(PAGES)+r'[A-Za-z0-9_./-]*\.html(?:\?[^\s)"\'<>#]*)?(?:#[^\s)"\'<>]*)?',fix,txt)

if __name__ == '__main__':
    for lang in L: print('written', build(lang))
