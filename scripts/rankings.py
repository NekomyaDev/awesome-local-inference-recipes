"""Shared deterministic ranking, lens, and oMLX display-collapse engine.

Single source of truth for README (EN/ZH/JA) and Explore UI (`data/rankings.json`).
Does not modify `data/recipes.json` and never deletes or archives rows.
"""
from __future__ import annotations

import collections
import datetime as dt
import re
from typing import Any

from dataset_constants import DATA_ASOF
import hardware_index

BITS = ('1bit', 'ternary', '2bit', '3bit', '4bit', '5bit', '6bit', '8bit', 'bf16')
VERIFIED_LEVELS = ('实测', '官方')
CLAIMED_LEVELS = ('宣称',)

OMLX_VER_RE = re.compile(r'oMLX\s*v?(\d+\.\d+(?:\.\d+)?)', re.I)
OMLX_PROTO_RE = re.compile(r'(\d+K)\s*提示[、,]\s*(\d+[×x])\s*批次', re.I)

QUANT_LT3_RE = re.compile(
    r'(?:\b(?:1(?:\.\d+)?[- ]?bit|ternary|1\.58\s*bpw|iq1_[a-z0-9]+|iq2_[a-z0-9]+|q2_[a-z0-9]+|[12]\.\d+\s*bpw|2bpw)\b|均\s*[12](?:\.\d+)?|2\s*[–—-]\s*[3-8]\s*bit)',
    re.I,
)
QUANT_3_RE = re.compile(
    r'(?:\b(?:3[- ]?bit|iq3_[a-z0-9]+|q3_[a-z0-9]+|3(?:\.\d+)?\s*bpw|3bit)\b|均\s*3(?:\.\d+)?)',
    re.I,
)
QUANT_GE4_RE = re.compile(
    r'(?<![–—-])\b(?:nvfp4|mxfp4|fp4|int4|w4a\d+|iq4_[a-z0-9]+|q4_[a-z0-9]+|q5_[a-z0-9]+|q6_[a-z0-9]+|q8_[a-z0-9]+|'
    r'fp8|int8|bf16|fp16|[4568][- ]?bit|[4568](?:\.\d+)?\s*bpw|4bit|5bit|6bit|8bit)\b',
    re.I,
)

DRAFT_OFF_PRIMARY_RE = re.compile(
    r'(?:不开草稿|无草稿|关草稿|无\s*MTP|MTP\s*关|MTP\s*off|draft\s*off|no\s+draft|without\s+draft|no\s+speculative|不开投机)',
    re.I,
)
HEADLINE_ACCEL_RE = re.compile(
    r'(?:DMTP|MTP|DSpark|DFlash|DSpine|投机解码|草稿)[^。；;]{0,30}作主值',
    re.I,
)
HEADLINE_PLAIN_RE = re.compile(
    r'(?:不开草稿|无草稿|关草稿|无\s*MTP|MTP\s*关)[^。；;]{0,30}作主值',
    re.I,
)
MTP_TEXT_RE = re.compile(r'\b(?:DMTP|MTP[- ]?\d+|MTP\s*开|原生\s*MTP)\b', re.I)
SPEC_TEXT_RE = re.compile(r'\b(?:DSpark|DFlash\d*|DSpine|FR-Spec|--spec\s+[1-9]|投机解码|起草)\b', re.I)

RUNS_RE = re.compile(
    r'(?:(?:最后\s*)?(\d+)\s*(?:次(?:中位|平均|运行|一致|重复)?|runs|iterations|repeats)|'
    r'(?:median|avg|average)\s+of\s+(?:the\s+last\s+)?(\d+))',
    re.I,
)
BPW_NUM_RE = re.compile(r'(?<![\d.])(\d+(?:\.\d+)?)\s*bpw\b', re.I)
REPRO_NEG_RE = re.compile(
    r'未(?:经)?独立复现|没有独立复现|尚无独立复现|无独立复现|复现门槛|难以复现|无法复现|未复现|待复现|复现步骤|'
    r'not\s+independently\s+reproduced|reproduction\s+steps|how\s+to\s+reproduce|hard\s+to\s+reproduce',
    re.I,
)
REPRO_AFFIRM_RE = re.compile(
    r'(?:独立复现|复现了|复现\s+\S+\s*recipe|同配方(?:实测|复现)|用同一[^。；;]{0,20}配方|repeat\s+of\s+the\s+same|independent\s+reproduction|reproduced\s+by)',
    re.I,
)
RAW_LOG_RE = re.compile(r'results\.json|needles\.json|原始|日志|raw\s+(?:log|data|json)|local-ai-registry/pull', re.I)

SPARK_COUNT_RE = re.compile(r'(?<![\d.])(\d)\s*[×x]\s*(?:nvidia\s+|asus\s+ascent\s+|asus\s+)?(?:dgx\s+spark|gb10|gx10)', re.I)
DEVICE_VARIANT_RE = re.compile(
    r'\b(RTX\s+PRO\s+6000|RTX\s+\d{4}(?:\s+(?:Ti|SUPER))?|RX\s+\d{4}\s*(?:XTX|XT|GRE)?|'
    r'R9700|MI\d{2,3}[A-Z]?|V100|P40|A100|H100|Arc\s+(?:Pro\s+)?[A-Z]?\d{2,3}[A-Z]?|'
    r'M[1-9]\s+(?:Pro|Max|Ultra)|Ryzen\s+AI\s+Max\+?\s*\d{3}|Strix\s+Halo)\b',
    re.I,
)
SPARK_MIXED_RE = re.compile(r'RTX|EPYC|3090|4090|5090|Acer|GN100|Mac|\+', re.I)
COST_DISCRETE = ('NVIDIA 消费级', 'AMD', '二手数据中心卡')
COST_WHOLE = ('Mac', 'DGX Spark')
COST_SYS_RE = re.compile(r'Strix Halo|Ryzen AI Max|Mac\b|Mac mini|iPhone|iPad|Samsung|AI TOP ATOM|GB10', re.I)
COST_CARD_RE = re.compile(r'RTX|Radeon|\bRX\s*\d|R9700|Tesla|CMP|\bArc\b|\bMI\d{2,3}\b|V100|P40', re.I)
COST_CMP_RE = re.compile(r'\s/|/\s|\svs\s', re.I)


def parse_date(s: str | None) -> dt.date | None:
    if not s:
        return None
    try:
        return dt.date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def age_days(r: dict[str, Any], asof: dt.date) -> int | None:
    d = parse_date(r.get('date'))
    if d is None:
        return None
    return max(0, (asof - d).days)


def freshness_band(r: dict[str, Any], asof: dt.date) -> str:
    age = age_days(r, asof)
    if age is None:
        return 'undated'
    if age <= 30:
        return 'current'
    if age <= 90:
        return 'stale'
    return 'historical'


def is_current_record(r: dict[str, Any], asof: dt.date) -> bool:
    age = age_days(r, asof)
    return age is not None and age <= 90


def is_omlx_feed(r: dict[str, Any]) -> bool:
    return 'omlx.ai' in (r.get('source_url') or '').lower()


def omlx_version(r: dict[str, Any]) -> tuple[tuple[int, ...] | None, str | None]:
    blob = ' '.join(
        str(r.get(k) or '') for k in ('engine_raw', 'engine_note', 'metric', 'source_note', 'quant')
    )
    m = OMLX_VER_RE.search(blob)
    if not m:
        return None, None
    vstr = m.group(1)
    return tuple(int(p) for p in vstr.split('.')), vstr


def omlx_protocol(r: dict[str, Any]) -> str:
    m = OMLX_PROTO_RE.search(r.get('metric') or '')
    if m:
        return f'{m.group(1).upper()}/{m.group(2).lower().replace("x", "×")}'
    return 'unknown'


def single_stream_confirmed(r: dict[str, Any]) -> bool:
    if r.get('archived') or r.get('superseded_by'):
        return False
    if r.get('category') != 'text':
        return False
    tok = r.get('tok_s')
    if tok is None or tok <= 0:
        return False
    conc = str(r.get('concurrency') or '').strip()
    if not conc or conc.startswith(('未写', '未注明')) or re.match(r'^(?:unknown|not\s+stated)\b', conc, re.I):
        return False
    return hardware_index.single_stream(r)


def quant_tier(r: dict[str, Any]) -> str:
    tags = set(r.get('tags') or ())
    present = [b for b in BITS if b in tags]
    if present:
        lo = min(BITS.index(b) for b in present)
        if lo <= 2:
            return '<3bit'
        if lo == 3:
            return '3bit'
        return '>=4bit'
    q = str(r.get('quant') or '')
    if not q:
        return 'unknown'
    bpws = [float(m.group(1)) for m in BPW_NUM_RE.finditer(q)]
    if bpws:
        lo_bpw = min(bpws)
        if lo_bpw < 3.0:
            return '<3bit'
        if lo_bpw < 4.0:
            return '3bit'
        return '>=4bit'
    if QUANT_LT3_RE.search(q):
        return '<3bit'
    if QUANT_3_RE.search(q):
        return '3bit'
    if QUANT_GE4_RE.search(q):
        return '>=4bit'
    return 'unknown'


def decoding_mode(r: dict[str, Any]) -> str:
    """Return 'plain', 'mtp', 'speculative', or 'unknown'. Never infer 'plain' from missing tags."""
    metric = str(r.get('metric') or '')
    metric_en = str(r.get('metric_en') or '')
    quant = str(r.get('quant') or '')
    cmd = str(r.get('launch_command') or '')
    tags = set(r.get('tags') or ())

    # Explicit headline disambiguation (handles pairs like comm-15013 vs comm-15014)
    if HEADLINE_PLAIN_RE.search(metric):
        return 'plain'
    if HEADLINE_ACCEL_RE.search(metric):
        if 'DMTP' in metric or 'MTP' in metric:
            return 'mtp'
        return 'speculative'

    # Standardized oMLX feed writes explicit MTP / DFlash switch states
    if is_omlx_feed(r):
        blob_om = f'{metric} {quant}'
        if 'MTP/DFlash 开关为关' in blob_om or ('MTP 关' in blob_om and 'DFlash 开' not in blob_om):
            return 'plain'
        if 'MTP 开' in blob_om:
            return 'mtp'
        if 'DFlash 开' in blob_om or ('speculative' in tags and 'MTP' not in tags):
            return 'speculative'
        if 'MTP' in tags:
            return 'mtp'
        return 'unknown'

    # Explicit draft-off in text/command when headline isn't accelerated
    combined = f'{metric} {metric_en} {quant} {cmd}'
    if DRAFT_OFF_PRIMARY_RE.search(combined) and 'MTP' not in tags and 'speculative' not in tags:
        return 'plain'

    if 'MTP' in tags or MTP_TEXT_RE.search(combined):
        return 'mtp'
    if 'speculative' in tags or SPEC_TEXT_RE.search(combined):
        return 'speculative'
    return 'unknown'


def run_count(r: dict[str, Any]) -> int:
    blob = f"{r.get('metric') or ''} {r.get('metric_en') or ''}"
    best = 0
    for m in RUNS_RE.finditer(blob):
        n = int(m.group(1) or m.group(2) or 0)
        if 2 <= n <= 500:
            best = max(best, n)
    return best


def repro_count(r: dict[str, Any]) -> int:
    note = str(r.get('source_note') or '')
    if re.search(r'未(?:经)?独立复现|没有独立复现|尚无独立复现|无独立复现|not\s+independently\s+reproduced', note, re.I):
        return 0
    blob = f"{r.get('metric') or ''} {r.get('metric_en') or ''} {note}"
    cleaned = REPRO_NEG_RE.sub('', blob)
    return 1 if REPRO_AFFIRM_RE.search(cleaned) else 0


def evidence_badges(r: dict[str, Any]) -> list[str]:
    badges: list[str] = []
    blob = f"{r.get('metric') or ''} {r.get('metric_en') or ''} {r.get('source_note') or ''} {r.get('source_url') or ''}"
    if r.get('source_level') in VERIFIED_LEVELS and RAW_LOG_RE.search(blob):
        badges.append('raw_log')
    if r.get('launch_command'):
        badges.append('repro_cmd')
    if repro_count(r) > 0:
        badges.append('independent_repro')
    if run_count(r) >= 2:
        badges.append('multi_run')
    return badges


def price_basis(r: dict[str, Any]) -> str | None:
    if r.get('hardware_cost_usd') is None:
        return None
    hw = str(r.get('hardware') or '')
    ct = str(r.get('hardware_cost_text') or '')
    fam = str(r.get('hardware_family') or '')
    if COST_CMP_RE.search(hw):
        return None
    if '仅显卡' in ct or 'card only' in ct.lower():
        return 'gpu'
    if fam in COST_WHOLE or '整机' in ct or COST_SYS_RE.search(hw):
        return 'sys'
    if fam in COST_DISCRETE or COST_CARD_RE.search(hw):
        return 'gpu'
    return 'sys'


def norm_hardware_key(hw: str | None) -> str:
    s = re.sub(r'\s+', ' ', str(hw or '').strip())
    return s


KEEP_QUAL_RE = re.compile(r'abliterated|reap|全量|非\s*flash', re.I)


def norm_model_key(m: str | None) -> str:
    s_m = str(m or '')
    def _strip(match):
        return match.group(0) if KEEP_QUAL_RE.search(match.group(0)) else ''
    return re.sub(r'\s*[（(][^）)]*[）)]', _strip, s_m).strip().lower()


def spark_count(hw: str | None) -> int | None:
    s = str(hw or '')
    m = SPARK_COUNT_RE.search(s)
    if m:
        return int(m.group(1))
    if re.search(r'dgx\s+spark|gb10|gx10', s, re.I):
        # Check if a leading device count precedes any Spark/GX10 machine name
        m2 = re.search(r'(?<![\d.])([2-9])\s*[×x]\s*[^（(,+]*?(?:spark|gb10|gx10)', s, re.I)
        if m2:
            return int(m2.group(1))
        return 1
    return None


def exact_device_variant(hw: str | None) -> str | None:
    m = DEVICE_VARIANT_RE.search(str(hw or ''))
    if not m:
        return None
    v = re.sub(r'\s+', ' ', m.group(1).strip()).lower()
    if v in ('strix halo', 'ryzen ai max+ 395', 'ryzen ai max 395'):
        return 'strix halo'
    return v


def tie_break_key(r: dict[str, Any]) -> tuple[Any, ...]:
    lvl = 0 if r.get('source_level') == '实测' else (1 if r.get('source_level') == '官方' else 2)
    d = parse_date(r.get('date')) or dt.date.min
    return (lvl, -repro_count(r), -run_count(r), -d.toordinal(), str(r.get('id') or ''))


def rank_fastest_key(r: dict[str, Any]) -> tuple[Any, ...]:
    return (-(r.get('tok_s') or 0.0),) + tie_break_key(r)


def row_summary(r: dict[str, Any], asof: dt.date) -> dict[str, Any]:
    return {
        'id': r['id'],
        'model': r['model'],
        'model_en': (r.get('en') or {}).get('model') or r['model'],
        'hardware': r['hardware'],
        'hardware_en': (r.get('en') or {}).get('hardware') or r['hardware'],
        'engine': r['engine'],
        'quant': r.get('quant'),
        'quant_en': (r.get('en') or {}).get('quant') or r.get('quant'),
        'quant_tier': quant_tier(r),
        'decoding': decoding_mode(r),
        'tok_s': r.get('tok_s'),
        'date': r.get('date'),
        'age_days': age_days(r, asof),
        'freshness': freshness_band(r, asof),
        'source_level': r['source_level'],
        'source_url': r['source_url'],
        'hardware_cost_usd': r.get('hardware_cost_usd'),
        'price_basis': price_basis(r),
        'badges': evidence_badges(r),
        'single_stream': single_stream_confirmed(r),
    }


def compute_omlx_collapse(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute reversible display-layer collapse metadata for active omlx.ai text rows only."""
    om = [
        r for r in rows
        if not r.get('archived') and is_omlx_feed(r) and r.get('category') == 'text' and r.get('tok_s')
    ]
    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = collections.defaultdict(list)
    for r in om:
        key = (
            r['model'],
            norm_hardware_key(r.get('hardware')),
            r.get('quant') or '',
            r.get('engine') or '',
            decoding_mode(r),
            omlx_protocol(r),
            'ss' if single_stream_confirmed(r) else str(r.get('concurrency') or ''),
            r['source_level'],
        )
        grouped[key].append(r)

    groups_out: dict[str, dict[str, Any]] = {}
    collapsed_to: dict[str, str] = {}
    visible_count = 0
    collapsed_count = 0
    regression_groups = 0
    multi_groups = 0

    for members in grouped.values():
        if len(members) == 1:
            visible_count += 1
            continue
        multi_groups += 1
        # Speed+recency Pareto frontier: a is dominated by b if b is >= tok_s and >= date with one strictly better;
        # exact ties on (tok_s, date) keep the row with higher completeness / smallest ID.
        frontier: list[dict[str, Any]] = []
        folded: list[dict[str, Any]] = []
        for a in members:
            da = parse_date(a.get('date'))
            dom = False
            for b in members:
                if a is b:
                    continue
                db = parse_date(b.get('date'))
                if da is None or db is None:
                    continue
                if b['tok_s'] >= a['tok_s'] and db >= da:
                    if b['tok_s'] > a['tok_s'] or db > da:
                        dom = True
                        break
                    # Exact tie on tok_s and date: keep smallest ID
                    if b['id'] < a['id']:
                        dom = True
                        break
            if dom:
                folded.append(a)
            else:
                frontier.append(a)

        # Guarantee newest dated and fastest are always on the frontier
        dated = [x for x in members if parse_date(x.get('date')) is not None]
        fastest = min(members, key=lambda x: (-x['tok_s'], -(parse_date(x.get('date')) or dt.date.min).toordinal(), x['id']))
        newest = (
            min(dated, key=lambda x: (-parse_date(x['date']).toordinal(), -x['tok_s'], x['id']))
            if dated else fastest
        )
        frontier_ids = {x['id'] for x in frontier}
        for must in (fastest, newest):
            if must['id'] not in frontier_ids:
                frontier.append(must)
                frontier_ids.add(must['id'])
                folded = [x for x in folded if x['id'] != must['id']]

        # Regression detection: newest dated row strictly slower than an older dated row in same group
        regression = False
        older_faster_id = None
        if len(dated) > 1:
            nd = parse_date(newest['date'])
            older_faster = [
                x for x in dated
                if parse_date(x['date']) < nd and x['tok_s'] > newest['tok_s']
            ]
            if older_faster:
                regression = True
                older_faster_id = min(older_faster, key=lambda x: (-x['tok_s'], x['id']))['id']
                regression_groups += 1

        frontier.sort(key=lambda x: (-x['tok_s'], -(parse_date(x.get('date')) or dt.date.min).toordinal(), x['id']))
        folded.sort(key=lambda x: (-(parse_date(x.get('date')) or dt.date.min).toordinal(), -x['tok_s'], x['id']))

        visible_count += len(frontier)
        collapsed_count += len(folded)

        if folded or regression:
            primary_id = frontier[0]['id']
            groups_out[primary_id] = {
                'visible': [x['id'] for x in frontier],
                'collapsed': [x['id'] for x in folded],
                'fastest_id': fastest['id'],
                'newest_id': newest['id'],
                'regression': regression,
                'older_faster_id': older_faster_id,
                'total': len(members),
            }
            for x in folded:
                collapsed_to[x['id']] = primary_id

    return {
        'summary': {
            'total_omlx': len(om),
            'groups': len(grouped),
            'multi_groups': multi_groups,
            'visible_count': visible_count,
            'collapsed_count': collapsed_count,
            'regression_groups': regression_groups,
        },
        'groups': groups_out,
        'collapsed_to': collapsed_to,
    }


def _pick_latest_feed(pool: list[dict[str, Any]], asof: dt.date, limit: int = 3) -> list[dict[str, Any]]:
    dated = [r for r in pool if parse_date(r.get('date')) is not None and r.get('category') == 'text' and r.get('tok_s')]
    dated.sort(
        key=lambda r: (
            -parse_date(r['date']).toordinal(),
            0 if single_stream_confirmed(r) else 1,
            -(r.get('tok_s') or 0.0),
            *tie_break_key(r),
        )
    )
    picked: list[dict[str, Any]] = []
    seen_setups: set[tuple[str, str, str, str]] = set()
    for r in dated:
        setup = (
            norm_model_key(r['model']),
            norm_hardware_key(r.get('hardware')),
            str(r.get('engine') or ''),
            str(r.get('quant') or ''),
        )
        if setup in seen_setups:
            continue
        seen_setups.add(setup)
        picked.append(row_summary(r, asof))
        if len(picked) >= limit:
            break
    return picked


def _best_row(pool: list[dict[str, Any]], asof: dt.date) -> dict[str, Any] | None:
    if not pool:
        return None
    best = min(pool, key=rank_fastest_key)
    return row_summary(best, asof)


def _compute_cost_value(
    verified_ss_90d: list[dict[str, Any]],
    asof: dt.date,
    fixed_hardware: bool,
) -> dict[str, Any]:
    if fixed_hardware:
        return {'eligible': False, 'reason': 'fixed_hardware', 'cheapest_ge20': None, 'best_value': None}
    priced = [r for r in verified_ss_90d if r.get('hardware_cost_usd') and price_basis(r)]
    if len(priced) < 2:
        return {'eligible': False, 'reason': 'insufficient_priced_rows', 'cheapest_ge20': None, 'best_value': None}

    # Group by (exact model revision, quant_tier, decoding_mode, price_basis) and require >=2 distinct hardware configs
    buckets: dict[tuple[str, str, str, str], list[dict[str, Any]]] = collections.defaultdict(list)
    for r in priced:
        qt = quant_tier(r)
        dm = decoding_mode(r)
        if qt == 'unknown' or dm == 'unknown':
            continue
        key = (norm_model_key(r['model']), qt, dm, price_basis(r) or '')
        buckets[key].append(r)

    comparable: list[dict[str, Any]] = []
    for members in buckets.values():
        hw_set = {norm_hardware_key(x.get('hardware')) for x in members}
        if len(hw_set) >= 2:
            comparable.extend(members)

    if not comparable:
        return {'eligible': False, 'reason': 'no_comparable_hardware_pair', 'cheapest_ge20': None, 'best_value': None}

    best_val_row = min(
        comparable,
        key=lambda r: (-(r['tok_s'] * 1000.0 / r['hardware_cost_usd']), r['hardware_cost_usd'], *tie_break_key(r)),
    )
    ge20 = [r for r in comparable if r['tok_s'] >= 20]
    cheapest_row = (
        min(ge20, key=lambda r: (r['hardware_cost_usd'], -r['tok_s'], *tie_break_key(r)))
        if ge20 else None
    )
    return {
        'eligible': True,
        'reason': 'ok',
        'cheapest_ge20': row_summary(cheapest_row, asof) if cheapest_row else None,
        'best_value': row_summary(best_val_row, asof),
    }


def compute_scope(
    pool: list[dict[str, Any]],
    asof: dt.date,
    *,
    fixed_hardware: bool = False,
) -> dict[str, Any]:
    text_rows = [r for r in pool if not r.get('archived') and r.get('category') == 'text' and r.get('tok_s')]
    counts = collections.Counter(r['source_level'] for r in pool if not r.get('archived'))
    dates = sorted(r['date'] for r in pool if not r.get('archived') and parse_date(r.get('date')))

    verified_all = [r for r in text_rows if r['source_level'] in VERIFIED_LEVELS and not hardware_index.selfrep(r)]
    claimed_all = [r for r in text_rows if r['source_level'] in CLAIMED_LEVELS]

    v_ss = [r for r in verified_all if single_stream_confirmed(r)]
    v_ss_90 = [r for r in v_ss if is_current_record(r, asof)]
    c_ss = [r for r in claimed_all if single_stream_confirmed(r)]
    c_ss_90 = [r for r in c_ss if is_current_record(r, asof)]

    v_ge4_90 = [r for r in v_ss_90 if quant_tier(r) == '>=4bit']
    v_ge4_all = [r for r in v_ss if quant_tier(r) == '>=4bit']
    v_3_90 = [r for r in v_ss_90 if quant_tier(r) == '3bit']
    v_lt3_90 = [r for r in v_ss_90 if quant_tier(r) == '<3bit']

    by_mode = {
        m: _best_row([r for r in v_ge4_90 if decoding_mode(r) == m], asof)
        for m in ('plain', 'mtp', 'speculative', 'unknown')
    }
    by_mode_all = {
        m: _best_row([r for r in v_ge4_all if decoding_mode(r) == m], asof)
        for m in ('plain', 'mtp', 'speculative', 'unknown')
    }

    return {
        'coverage': {
            'total': sum(counts.values()),
            'text_total': len(text_rows),
            'measured': counts.get('实测', 0),
            'official': counts.get('官方', 0),
            'claimed': counts.get('宣称', 0),
            'relayed': counts.get('转述', 0),
            'earliest_date': dates[0] if dates else None,
        },
        'latest': {
            'verified': _pick_latest_feed(verified_all, asof, limit=3),
            'claimed': _pick_latest_feed(claimed_all, asof, limit=3),
        },
        'fastest': {
            'verified': {
                'highest_recorded_90d': _best_row(v_ss_90, asof),
                'highest_recorded_all_time': _best_row(v_ss, asof),
                'fastest_ge4bit_90d': _best_row(v_ge4_90, asof),
                'fastest_ge4bit_all_time': _best_row(v_ge4_all, asof),
                'fastest_ge4bit_by_mode_90d': by_mode,
                'fastest_ge4bit_by_mode_all_time': by_mode_all,
                'fastest_3bit_90d': _best_row(v_3_90, asof),
                'fastest_lt3bit_90d': _best_row(v_lt3_90, asof),
            },
            'claimed': {
                'highest_recorded_90d': _best_row(c_ss_90, asof),
                'highest_recorded_all_time': _best_row(c_ss, asof),
                'fastest_ge4bit_90d': _best_row([r for r in c_ss_90 if quant_tier(r) == '>=4bit'], asof),
            },
        },
        'cost_value': _compute_cost_value(v_ss_90, asof, fixed_hardware=fixed_hardware),
    }


def _chip_label(r: dict[str, Any]) -> str | None:
    for c in hardware_index.CHIPS:
        if c.tag:
            continue
        if r in hardware_index.speed_rows(hardware_index.chip_rows([r], c), c):
            return c.label
    return None


def _build_chip_map(rows: list[dict[str, Any]]) -> dict[str, str]:
    cmap: dict[str, str] = {}
    for c in hardware_index.CHIPS:
        if c.tag:
            continue
        for r in hardware_index.speed_rows(hardware_index.chip_rows(rows, c), c):
            cmap.setdefault(r['id'], c.label)
    return cmap


def surpassed_annotation(
    r: dict[str, Any],
    active_rows: list[dict[str, Any]],
    chip_map: dict[str, str] | None = None,
) -> dict[str, Any] | None:
    """Return surpassed-number metadata if a higher verified single-stream text result exists on the same model+hardware."""
    if r.get('category') != 'text' or not r.get('tok_s'):
        return None
    mk = norm_model_key(r['model'])
    sc = spark_count(r.get('hardware'))
    get_chip = (lambda x: chip_map.get(x['id'])) if chip_map is not None else _chip_label
    r_chip = None if sc is not None else (get_chip(r) if hardware_index.single(r) else None)
    r_var = None if sc is not None else exact_device_variant(r.get('hardware'))
    if sc is None and (r_chip is None or r_var is None):
        return None

    cands: list[dict[str, Any]] = []
    for o in active_rows:
        if o['id'] == r['id']:
            continue
        if o.get('source_level') not in VERIFIED_LEVELS or hardware_index.selfrep(o):
            continue
        if not single_stream_confirmed(o):
            continue
        if norm_model_key(o['model']) != mk or o['tok_s'] <= r['tok_s']:
            continue
        if sc is not None:
            if SPARK_MIXED_RE.search(r.get('hardware') or ''):
                continue
            if spark_count(o.get('hardware')) != sc:
                continue
            if SPARK_MIXED_RE.search(o.get('hardware') or ''):
                continue
        else:
            if not hardware_index.single(o) or get_chip(o) != r_chip:
                continue
            if exact_device_variant(o.get('hardware')) != r_var:
                continue
        cands.append(o)

    if not cands:
        return None

    best = min(cands, key=rank_fastest_key)
    qt_r, qt_b = quant_tier(r), quant_tier(best)
    dm_r, dm_b = decoding_mode(r), decoding_mode(best)
    ss_r = single_stream_confirmed(r)
    comparable = (
        ss_r
        and qt_r != 'unknown' and qt_r == qt_b
        and dm_r != 'unknown' and dm_r == dm_b
    )
    return {
        'kind': 'comparable' if comparable else 'higher_recorded',
        'by_id': best['id'],
        'tok_s': best['tok_s'],
        'engine': best['engine'],
        'source_level': best['source_level'],
        'date': best.get('date'),
        'source_url': best['source_url'],
    }


def _two_spark(r: dict[str, Any]) -> bool:
    hw = str(r.get('hardware') or '')
    return spark_count(hw) == 2 and not re.search(r'RTX|Mac|\+|EPYC', hw)


def _four_spark(r: dict[str, Any]) -> bool:
    hw = str(r.get('hardware') or '')
    return spark_count(hw) == 4 and not re.search(r'RTX|Mac|\+|EPYC', hw)


def _one_spark(r: dict[str, Any]) -> bool:
    hw = str(r.get('hardware') or '')
    return spark_count(hw) == 1 and hardware_index.single_device(hw, r.get('tags') or ())


def _single_5090(r: dict[str, Any]) -> bool:
    hw = str(r.get('hardware') or '')
    return 'RTX 5090' in hw and hardware_index.single_device(hw, r.get('tags') or ())


def _mac_m5_max(r: dict[str, Any]) -> bool:
    hw = str(r.get('hardware') or '')
    return bool(re.search(r'M5 Max', hw)) and not re.search(r'RTX|\+', hw)


def _mac_m4_max(r: dict[str, Any]) -> bool:
    hw = str(r.get('hardware') or '')
    return bool(re.search(r'M4 Max', hw)) and not re.search(r'RTX|\+', hw)


def _two_pro_6000(r: dict[str, Any]) -> bool:
    hw = str(r.get('hardware') or '')
    return bool(re.search(r'2\s*[×x]\s*RTX PRO 6000', hw, re.I)) and not re.search(r'Mac|\+', hw)


MODEL_SCOPES: list[tuple[str, str, str]] = [
    ('qwen4', 'Qwen4', r'qwen4'),
    ('mistral-5', 'Mistral 5', r'mistral[ -]?5\b'),
    ('nemochonk', 'NemoChonk', r'nemochonk'),
    ('muse-glimmer', 'Muse-Glimmer', r'muse[- ]glimmer'),
    ('glm-5.3', 'GLM-5.3', r'glm[- ]5\.3'),
    ('inkling-2', 'Inkling 2', r'inkling[ -]?2'),
    ('deepseek-v4.1', 'DeepSeek-V4.1', r'deepseek[ -]?v4\.1'),
    ('lfm3', 'LFM3', r'lfm3'),
]

HARDWARE_SCOPES: list[tuple[str, str, str, str, Any]] = [
    ('rtx-5090-1x', '1× RTX 5090', '单张 RTX 5090', 'RTX 5090 ×1', _single_5090),
    ('dgx-spark-2x', '2× DGX Spark', '2× DGX Spark', 'DGX Spark ×2', _two_spark),
    ('dgx-spark-1x', '1× DGX Spark', '单台 DGX Spark', 'DGX Spark ×1', _one_spark),
    ('mac-m5-max', 'Apple M5 Max', 'Apple M5 Max', 'Apple M5 Max', _mac_m5_max),
    ('mac-m4-max', 'Apple M4 Max', 'Apple M4 Max', 'Apple M4 Max', _mac_m4_max),
]

HIGHLIGHT_SCOPES: list[dict[str, Any]] = [
    {
        'key': 'deepseek-v4.1-2x-spark',
        'label_en': 'DeepSeek-V4.1 × 2× DGX Spark',
        'label_zh': 'DeepSeek-V4.1 × 2× DGX Spark',
        'label_ja': 'DeepSeek-V4.1 × 2× DGX Spark',
        'query': 'DeepSeek-V4.1',
        'model_pat': r'deepseek[ -]?v4\.1',
        'hw_fn': _two_spark,
    },
    {
        'key': 'deepseek-v4.1-4x-spark',
        'label_en': 'DeepSeek-V4.1 × 4× DGX Spark',
        'label_zh': 'DeepSeek-V4.1 × 4× DGX Spark',
        'label_ja': 'DeepSeek-V4.1 × 4× DGX Spark',
        'query': 'DeepSeek-V4.1',
        'model_pat': r'deepseek[ -]?v4\.1',
        'hw_fn': _four_spark,
    },
    {
        'key': 'glm-5.3-2x-pro-6000',
        'label_en': 'GLM-5.3 × 2× RTX PRO 6000',
        'label_zh': 'GLM-5.3 × 2× RTX PRO 6000',
        'label_ja': 'GLM-5.3 × 2× RTX PRO 6000',
        'query': 'GLM-5.3',
        'model_pat': r'glm[- ]5\.3',
        'hw_fn': _two_pro_6000,
    },
    {
        'key': 'qwen4-all',
        'label_en': 'Qwen4 (all hardware)',
        'label_zh': 'Qwen4（全硬件）',
        'label_ja': 'Qwen4（全ハードウェア）',
        'query': 'Qwen4',
        'model_pat': r'qwen4',
        'hw_fn': None,
    },
    {
        'key': 'qwen3.8-flash-5090',
        'label_en': 'Qwen3.8-Flash-Next × 1× RTX 5090',
        'label_zh': 'Qwen3.8-Flash-Next × 单张 RTX 5090',
        'label_ja': 'Qwen3.8-Flash-Next × RTX 5090 ×1',
        'query': 'Qwen3.8-Flash-Next',
        'model_pat': r'qwen3\.8[- ]flash[- ]next',
        'hw_fn': _single_5090,
    },
    {
        'key': 'm5-max-flagship',
        'label_en': 'Apple M5 Max (all models)',
        'label_zh': 'Apple M5 Max（全模型）',
        'label_ja': 'Apple M5 Max（全モデル）',
        'query': 'M5 Max',
        'model_pat': None,
        'hw_fn': _mac_m5_max,
    },
]


def build_rankings(rows: list[dict[str, Any]], asof_str: str = DATA_ASOF) -> dict[str, Any]:
    asof = parse_date(asof_str)
    assert asof is not None, f'Invalid snapshot date: {asof_str}'
    active = [r for r in rows if not r.get('archived')]

    # Compute lenses BEFORE collapsing
    global_scope = compute_scope(active, asof, fixed_hardware=False)

    models_out: dict[str, Any] = {}
    for slug, label, pat in MODEL_SCOPES:
        rx = re.compile(pat, re.I)
        pool = [r for r in active if rx.search(r['model'])]
        if not pool:
            continue
        sc = compute_scope(pool, asof, fixed_hardware=False)
        sc['slug'] = slug
        sc['label'] = label
        sc['query'] = label
        models_out[slug] = sc

    hw_out: dict[str, Any] = {}
    for slug, label_en, label_zh, label_ja, fn in HARDWARE_SCOPES:
        pool = [r for r in active if fn(r)]
        sc = compute_scope(pool, asof, fixed_hardware=True)
        sc['slug'] = slug
        sc['label_en'] = label_en
        sc['label_zh'] = label_zh
        sc['label_ja'] = label_ja
        hw_out[slug] = sc

    highlights_out: list[dict[str, Any]] = []
    for h in HIGHLIGHT_SCOPES:
        rx = re.compile(h['model_pat'], re.I) if h['model_pat'] else None
        fn = h['hw_fn']
        pool = [
            r for r in active
            if (rx is None or rx.search(r['model'])) and (fn is None or fn(r))
        ]
        sc = compute_scope(pool, asof, fixed_hardware=(fn is not None))
        highlights_out.append({
            'key': h['key'],
            'label_en': h['label_en'],
            'label_zh': h['label_zh'],
            'label_ja': h['label_ja'],
            'query': h['query'],
            'row_ids': [r['id'] for r in pool],
            'scope': sc,
        })

    # Precompute surpassed annotations for X-sourced rows (used by Popular on X & Explore)
    verified_ss = [
        r for r in active
        if r.get('source_level') in VERIFIED_LEVELS and not hardware_index.selfrep(r) and single_stream_confirmed(r)
    ]
    chip_map = _build_chip_map(active)
    surpassed_out: dict[str, Any] = {}
    for r in active:
        if r.get('x_post') or 'x.com/' in (r.get('source_url') or ''):
            ann = surpassed_annotation(r, verified_ss, chip_map=chip_map)
            if ann:
                surpassed_out[r['id']] = ann

    # Display-layer collapse for omlx.ai only
    omlx_collapse = compute_omlx_collapse(active)

    # Compact per-row canonical metadata for 100% Python-JS parity on live filtered Explore views
    # Format: id -> [qt_idx, dm_idx, ss_bool, fr_idx, badge_mask, repro_cnt, run_cnt]
    qt_i = {'>=4bit': 0, '3bit': 1, '<3bit': 2, 'unknown': 3}
    dm_i = {'plain': 0, 'mtp': 1, 'speculative': 2, 'unknown': 3}
    fr_i = {'current': 0, 'stale': 1, 'historical': 2, 'undated': 3}
    bd_i = {'raw_log': 1, 'repro_cmd': 2, 'independent_repro': 4, 'multi_run': 8}
    row_meta: dict[str, list[int]] = {}
    for r in active:
        if r.get('category') != 'text' or not r.get('tok_s'):
            continue
        bmask = 0
        for b in evidence_badges(r):
            bmask |= bd_i.get(b, 0)
        row_meta[r['id']] = [
            qt_i[quant_tier(r)],
            dm_i[decoding_mode(r)],
            1 if single_stream_confirmed(r) else 0,
            fr_i[freshness_band(r, asof)],
            bmask,
            repro_count(r),
            run_count(r),
        ]

    return {
        'schema_version': 2,
        'as_of': asof_str,
        'freshness_days': {'current': 30, 'record': 90},
        'global': global_scope,
        'highlights': highlights_out,
        'models': models_out,
        'hardware': hw_out,
        'surpassed': surpassed_out,
        'omlx_collapse': omlx_collapse,
        'row_meta': row_meta,
    }
