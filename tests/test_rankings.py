"""Unit tests for shared ranking lenses, oMLX display collapse, and README/Explore consistency."""
import datetime as dt
import json
import sys
import unittest
from pathlib import Path

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'scripts'))
import rankings


def make_row(**kw):
    base = {
        'id': 't-001',
        'category': 'text',
        'model': 'TestModel-70B',
        'quant': 'Q4_K_M',
        'engine': 'llama.cpp',
        'hardware': '1× RTX 5090 32GB',
        'hardware_family': 'NVIDIA 消费级',
        'hardware_cost_text': '$5,400',
        'hardware_cost_usd': 5400,
        'metric': '单流解码 100 tok/s',
        'metric_en': 'single-stream decode 100 tok/s',
        'tok_s': 100.0,
        'concurrency': '单流',
        'context': '32K',
        'launch_command': None,
        'source_url': 'https://example.com/1',
        'source_note': 'tester',
        'source_level': '实测',
        'date': '2026-12-20',
        'model_family': 'Test',
        'tags': ['4bit'],
        'source_id': 'src-1',
    }
    base.update(kw)
    return base


class RankingRulesUnitTests(unittest.TestCase):
    def setUp(self):
        self.asof = dt.date(2026, 12, 25)

    def test_tie_break_order(self):
        # 实测 > 官方 > more repros > more runs > newer date > smallest ID
        r_off = make_row(id='a-001', source_level='官方', tok_s=100, date='2026-12-24')
        r_mea = make_row(id='z-999', source_level='实测', tok_s=100, date='2026-12-01')
        self.assertLess(rankings.rank_fastest_key(r_mea), rankings.rank_fastest_key(r_off))

        r_repro = make_row(id='b-2', source_level='实测', tok_s=100, metric='独立复现 100 tok/s', date='2026-12-01')
        r_plain = make_row(id='a-1', source_level='实测', tok_s=100, metric='100 tok/s', date='2026-12-24')
        self.assertLess(rankings.rank_fastest_key(r_repro), rankings.rank_fastest_key(r_plain))

        r_runs = make_row(id='b-2', source_level='实测', tok_s=100, metric='5 次中位 100 tok/s', date='2026-12-01')
        self.assertLess(rankings.rank_fastest_key(r_runs), rankings.rank_fastest_key(r_plain))

        r_new = make_row(id='b-2', source_level='实测', tok_s=100, date='2026-12-24')
        r_old = make_row(id='a-1', source_level='实测', tok_s=100, date='2026-12-01')
        self.assertLess(rankings.rank_fastest_key(r_new), rankings.rank_fastest_key(r_old))

        r_id1 = make_row(id='a-1', source_level='实测', tok_s=100, date='2026-12-20')
        r_id2 = make_row(id='b-2', source_level='实测', tok_s=100, date='2026-12-20')
        self.assertLess(rankings.rank_fastest_key(r_id1), rankings.rank_fastest_key(r_id2))

    def test_freshness_bands(self):
        self.assertEqual(rankings.freshness_band(make_row(date='2026-12-25'), self.asof), 'current')
        self.assertEqual(rankings.freshness_band(make_row(date='2026-11-25'), self.asof), 'current')
        self.assertEqual(rankings.freshness_band(make_row(date='2026-11-24'), self.asof), 'stale')
        self.assertEqual(rankings.freshness_band(make_row(date='2026-09-26'), self.asof), 'stale')
        self.assertEqual(rankings.freshness_band(make_row(date='2026-09-25'), self.asof), 'historical')
        self.assertEqual(rankings.freshness_band(make_row(date=None), self.asof), 'undated')

    def test_decoding_mode_never_infers_plain_from_missing_tag(self):
        untagged = make_row(tags=['4bit'], metric='单流解码 100 tok/s', metric_en='decode 100 tok/s')
        self.assertEqual(rankings.decoding_mode(untagged), 'unknown')

        draft_off = make_row(
            tags=['MTP'],
            metric='不开草稿写的速度 221.47 作主值。同一行开 DMTP-5 时 344.0',
        )
        self.assertEqual(rankings.decoding_mode(draft_off), 'plain')

        draft_on = make_row(
            tags=['MTP'],
            metric='开 DMTP-5。DMTP-5 写的速度 344.0 作主值。不开草稿写的速度 221.47',
        )
        self.assertEqual(rankings.decoding_mode(draft_on), 'mtp')

    def test_quant_tier_handles_mixed_range_and_null(self):
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant=None)), 'unknown')
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant='EXL3 专家 2–5 bit（均 2.7）')), '<3bit')
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant='1.25-bit')), '<3bit')
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant='EXL3 3.5bpw')), '3bit')
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant='NVFP4')), '>=4bit')

    def test_strict_separate_lanes_and_no_relayed_in_headlines(self):
        rows = [
            make_row(id='c-1', source_level='宣称', tok_s=500, date='2026-12-24'),
            make_row(id='r-1', source_level='转述', tok_s=600, date='2026-12-25'),
        ]
        sc = rankings.compute_scope(rows, self.asof)
        self.assertIsNone(sc['fastest']['verified']['highest_recorded_90d'])
        self.assertEqual(sc['fastest']['claimed']['highest_recorded_90d']['id'], 'c-1')
        self.assertEqual(sc['latest']['verified'], [])
        self.assertEqual(len(sc['latest']['claimed']), 1)

    def test_latest_feed_returns_up_to_3_distinct_setups(self):
        rows = [
            make_row(id='v-1', model='M1', hardware='H1', tok_s=100, date='2026-12-25'),
            make_row(id='v-2', model='M1', hardware='H1', tok_s=90, date='2026-12-24'),  # same setup
            make_row(id='v-3', model='M2', hardware='H2', tok_s=80, date='2026-12-23'),
            make_row(id='v-4', model='M3', hardware='H3', tok_s=70, date='2026-12-22'),
            make_row(id='v-5', model='M4', hardware='H4', tok_s=60, date='2026-12-21'),
        ]
        sc = rankings.compute_scope(rows, self.asof)
        ids = [x['id'] for x in sc['latest']['verified']]
        self.assertEqual(ids, ['v-1', 'v-3', 'v-4'])

    def test_cost_value_hidden_on_fixed_hardware_and_enabled_on_comparable_pair(self):
        r1 = make_row(id='a-1', hardware='1× RTX 5090', hardware_cost_usd=5400, tok_s=200, tags=['4bit', 'MTP'])
        r2 = make_row(id='a-2', hardware='1× RTX 4090', hardware_cost_usd=2000, tok_s=120, tags=['4bit', 'MTP'])
        sc_fixed = rankings.compute_scope([r1, r2], self.asof, fixed_hardware=True)
        self.assertFalse(sc_fixed['cost_value']['eligible'])
        sc_cross = rankings.compute_scope([r1, r2], self.asof, fixed_hardware=False)
        self.assertTrue(sc_cross['cost_value']['eligible'])
        self.assertEqual(sc_cross['cost_value']['best_value']['id'], 'a-2')
        self.assertEqual(sc_cross['cost_value']['cheapest_ge20']['id'], 'a-2')

    def test_omlx_collapse_preserves_newest_fastest_flags_regression_and_ignores_non_omlx(self):
        om_base = dict(
            source_url='https://omlx.ai/benchmarks/performance/abc',
            engine='oMLX',
            source_level='宣称',
            hardware='Mac M5 Max 128GB',
            quant='4bit',
            metric='oMLX v0.8.4，1K 提示、1× 批次，页面写 MTP 开',
            tags=['4bit', 'MTP'],
        )
        # Group with dominated middle row AND a regression on the newest date
        rows = [
            make_row(id='om-1', date='2026-12-01', tok_s=100, **om_base),  # dominated by om-2
            make_row(id='om-2', date='2026-12-10', tok_s=120, **om_base),  # fastest -> kept
            make_row(id='om-3', date='2026-12-20', tok_s=110, **om_base),  # newest (regression!) -> kept
            # Non-oMLX duplicate pair must NOT be collapsed
            make_row(id='non-1', date='2026-12-01', tok_s=50, source_url='https://github.com/a/b'),
            make_row(id='non-2', date='2026-12-10', tok_s=80, source_url='https://github.com/a/c'),
        ]
        res = rankings.compute_omlx_collapse(rows)
        self.assertEqual(res['summary']['total_omlx'], 3)
        self.assertEqual(res['summary']['collapsed_count'], 1)
        self.assertEqual(res['summary']['visible_count'], 2)
        self.assertEqual(res['summary']['regression_groups'], 1)
        self.assertIn('om-1', res['collapsed_to'])
        self.assertNotIn('om-2', res['collapsed_to'])
        self.assertNotIn('om-3', res['collapsed_to'])
        self.assertNotIn('non-1', res['collapsed_to'])
        self.assertNotIn('non-2', res['collapsed_to'])

    def test_surpassed_comparable_vs_higher_recorded(self):
        old_u = make_row(id='u-1', model='DeepSeek-V4.1-Flash', hardware='2× DGX Spark', tok_s=29, quant=None, tags=[], concurrency=None)
        new_u = make_row(id='u-2', model='DeepSeek-V4.1-Flash', hardware='2× DGX Spark', tok_s=95, quant=None, tags=[], concurrency='单流')
        ann1 = rankings.surpassed_annotation(old_u, [old_u, new_u])
        self.assertEqual(ann1['kind'], 'higher_recorded')
        self.assertEqual(ann1['by_id'], 'u-2')

        old_c = make_row(id='c-1', model='DeepSeek-V4.1-Flash', hardware='2× DGX Spark', tok_s=50, quant='MXFP4', tags=['4bit', 'MTP'], concurrency='单流')
        new_c = make_row(id='c-2', model='DeepSeek-V4.1-Flash', hardware='2× DGX Spark', tok_s=90, quant='MXFP4', tags=['4bit', 'MTP'], concurrency='单流')
        ann2 = rankings.surpassed_annotation(old_c, [old_c, new_c])
        self.assertEqual(ann2['kind'], 'comparable')
        self.assertEqual(ann2['by_id'], 'c-2')


    def test_quant_tier_parses_sc_prefixed_bpw(self):
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant='sc_2.60bpw')), '<3bit')
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant='sc_3.60bpw')), '3bit')
        self.assertEqual(rankings.quant_tier(make_row(tags=[], quant='sc_4.25bpw')), '>=4bit')

    def test_repro_badge_rejects_difficulty_and_negations(self):
        hard = make_row(metric='复现门槛很高，单流 165.8 tok/s', source_note='no repeat')
        self.assertNotIn('independent_repro', rankings.evidence_badges(hard))
        affirm = make_row(metric='独立复现同配置 57.2 tok/s')
        self.assertIn('independent_repro', rankings.evidence_badges(affirm))

    def test_price_basis_respects_card_only_precedence(self):
        r = make_row(
            hardware='2× Tesla V100 PCIe 32GB + 双路 Xeon Gold 6240',
            hardware_family='二手数据中心卡',
            hardware_cost_text='≈$1,300（仅显卡）',
            hardware_cost_usd=1300,
        )
        self.assertEqual(rankings.price_basis(r), 'gpu')

    def test_pareto_equal_speed_tie_keeps_newer_and_folds_older(self):
        om = dict(
            source_url='https://omlx.ai/benchmarks/performance/xyz',
            engine='oMLX',
            source_level='宣称',
            hardware='Mac M5 Max 128GB',
            quant='4bit',
            metric='oMLX v0.8.5，1K 提示、1× 批次，页面写 MTP 开',
            tags=['4bit', 'MTP'],
        )
        r_old = make_row(id='comm-1354', date='2026-12-10', tok_s=18.5, **om)
        r_new = make_row(id='comm-2040', date='2026-12-12', tok_s=18.5, **om)
        res = rankings.compute_omlx_collapse([r_old, r_new])
        self.assertIn('comm-1354', res['collapsed_to'])
        self.assertNotIn('comm-2040', res['collapsed_to'])

    def test_omlx_dflash_and_switch_off_modes(self):
        r_df = make_row(
            source_url='https://omlx.ai/benchmarks/performance/df',
            engine='oMLX',
            metric='oMLX v0.8.5，1K 提示、1× 批次，页面写 DFlash 开',
            tags=['4bit', 'speculative'],
        )
        r_off = make_row(
            source_url='https://omlx.ai/benchmarks/performance/off',
            engine='oMLX',
            metric='oMLX v0.8.6，1K 提示、1× 批次，MTP/DFlash 开关为关',
            tags=['4bit'],
        )
        self.assertEqual(rankings.decoding_mode(r_df), 'speculative')
        self.assertEqual(rankings.decoding_mode(r_off), 'plain')

class LiveDatasetRankingsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(R / 'data/recipes.json', encoding='utf-8') as f: cls.recipes = json.load(f)
        with open(R / 'data/rankings.json', encoding='utf-8') as f: cls.rankings = json.load(f)

    def test_deepseek_2x_spark_dual_fastest_preserves_x042_and_ge4bit(self):
        hl = next(h for h in self.rankings['highlights'] if h['key'] == 'deepseek-v4.1-2x-spark')
        fv = hl['scope']['fastest']['verified']
        self.assertEqual(fv['highest_recorded_90d']['id'], 'x-042')
        self.assertEqual(fv['highest_recorded_90d']['tok_s'], 95)
        self.assertEqual(fv['fastest_ge4bit_90d']['id'], 'comm-142')
        self.assertEqual(fv['fastest_ge4bit_90d']['tok_s'], 31.8)

    def test_qwen4_coverage_and_separate_lanes(self):
        q4 = self.rankings['models']['qwen4']
        self.assertEqual(q4['coverage']['measured'], 8)
        self.assertEqual(q4['coverage']['claimed'], 7326)
        self.assertEqual(q4['fastest']['verified']['highest_recorded_90d']['id'], 'comm-4642')
        self.assertNotIn('independent_repro', q4['fastest']['verified']['highest_recorded_90d']['badges'])
        self.assertEqual(q4['fastest']['verified']['fastest_ge4bit_90d']['id'], 'comm-4616')

    def test_highlight_links_and_row_meta_present(self):
        self.assertEqual(self.rankings['schema_version'], 2)
        self.assertGreater(len(self.rankings['row_meta']), 15000)
        for h in self.rankings['highlights']:
            self.assertGreater(len(h['row_ids']), 0, h['key'])
            for fn in ('README.md', 'README.zh-CN.md', 'README.ja.md'):
                txt = (R / fn).read_text(encoding='utf-8')
                self.assertIn(f"explore.html?hl={h['key']}", txt, (fn, h['key']))

    def test_live_edge_rows_classified_accurately(self):
        by_id = {r['id']: r for r in self.recipes}
        self.assertEqual(rankings.quant_tier(by_id['x-302']), '<3bit')
        self.assertEqual(rankings.price_basis(by_id['x-100']), 'gpu')
        self.assertNotIn('comm-1354', self.rankings['omlx_collapse']['groups'])
        self.assertIn('comm-1354', self.rankings['omlx_collapse']['collapsed_to'])
        self.assertNotIn('x-190', self.rankings['surpassed'])

    def test_x028_surpassed_is_higher_recorded_not_comparable(self):
        ann = self.rankings['surpassed'].get('x-028')
        self.assertIsNotNone(ann)
        self.assertEqual(ann['by_id'], 'x-042')
        self.assertEqual(ann['kind'], 'higher_recorded')

    def test_non_omlx_pairs_not_collapsed(self):
        col = self.rankings['omlx_collapse']['collapsed_to']
        for rid in ('comm-15013', 'comm-15014', 'x-035', 'comm-008', 'x-059', 'x-060'):
            self.assertNotIn(rid, col)

    def test_readmes_and_explore_have_no_zuiwen_label_and_match_snapshot(self):
        for fn in ('README.md', 'README.zh-CN.md', 'README.ja.md', 'explore.html', 'app.js'):
            txt = (R / fn).read_text(encoding='utf-8')
            self.assertNotIn('最稳', txt, fn)
        for fn in ('README.md', 'README.zh-CN.md', 'README.ja.md'):
            txt = (R / fn).read_text(encoding='utf-8')
            self.assertIn('**95 tok/s**', txt, fn)
            self.assertIn('**31.8 tok/s**', txt, fn)
            self.assertIn('**165.8 tok/s**', txt, fn)
            self.assertIn('**139.5 tok/s**', txt, fn)


    def test_r2_regression_cases(self):
        by_id = {r['id']: r for r in self.recipes}
        # High #1: 未独立复现 must NOT earn independent_repro badge
        self.assertNotIn('independent_repro', rankings.evidence_badges(by_id['x-303']))
        self.assertNotIn('independent_repro', rankings.evidence_badges(by_id['comm-314']))
        if 'comm-443' in by_id:
            self.assertNotIn('independent_repro', rankings.evidence_badges(by_id['comm-443']))
        # High #2: qualified 未写(...) must NOT pass single_stream_confirmed
        self.assertFalse(rankings.single_stream_confirmed(by_id['text-052']))
        # Medium #4: distinct hardware variants / counts must NOT cross-match in surpassed
        for rid in ('text-044', 'x-333', 'x-403'):
            self.assertNotIn(rid, self.rankings['surpassed'], rid)
        # x-252 (1x DGX Spark) may only match another 1x DGX Spark, never 2x GX10
        if 'x-252' in self.rankings['surpassed']:
            by_row = by_id[self.rankings['surpassed']['x-252']['by_id']]
            self.assertEqual(rankings.spark_count(by_row['hardware']), 1)

if __name__ == '__main__':
    unittest.main()
