"""Verify exact descriptive quotation arithmetic, never compute an overcharge."""
import json
from datetime import date
from fractions import Fraction
from pathlib import Path

def verify():
    root = Path(__file__).resolve().parent
    data = json.loads((root / 'observations.json').read_text())
    assert len(data['accessory_pairs']) == 3
    assert len({r['sku'] for r in data['accessory_pairs']}) == 3
    for r in data['accessory_pairs']:
        f, c = Fraction(r['fairview_unit_usd']), Fraction(r['cedar_unit_usd'])
        assert f / c == Fraction(7, 6)
        assert (f / c - 1) * 100 == Fraction(50, 3)
        assert (1 - c / f) * 100 == Fraction(100, 7)
        for party in ('fairview', 'cedar'):
            assert Fraction(r[party + '_unit_usd']) * r[party + '_qty'] == Fraction(r[party + '_line_usd'])
    assert (date.fromisoformat(data['cedar']['quote_date']) - date.fromisoformat(data['fairview']['quote_date'])).days == 405
    assert data['fairview']['base_model'] != data['cedar']['base_model']
    for key in ('same_scope_price_premium', 'actual_overpayment', 'benefit', 'fraud'):
        assert data['comparison'][key] is None
    assert data['comparison']['fully_qualified_overpricing_comparators'] == 0
    return {'pairs': 3, 'unit_ratio': '7/6', 'line_multiplications_checked': 6, 'gap_days': 405, 'qualified_overpricing_comparators': 0}

if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
