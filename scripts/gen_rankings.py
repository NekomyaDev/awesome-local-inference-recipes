#!/usr/bin/env python3
"""Generate data/rankings.json from data/recipes.json. Run: python3 scripts/gen_rankings.py"""
import json
from pathlib import Path
from rankings import build_rankings

R = Path(__file__).resolve().parent.parent


def main():
    rows = json.load(open(R / 'data/recipes.json', encoding='utf-8'))
    out = build_rankings(rows)
    path = R / 'data/rankings.json'
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    s = out['omlx_collapse']['summary']
    print(
        f"written data/rankings.json (as_of={out['as_of']}, "
        f"omlx={s['total_omlx']} -> visible={s['visible_count']}, collapsed={s['collapsed_count']}, "
        f"regressions={s['regression_groups']})"
    )


if __name__ == '__main__':
    main()
