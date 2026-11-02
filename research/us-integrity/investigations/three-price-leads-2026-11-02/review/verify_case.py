#!/usr/bin/env python3
"""Offline verification of this reviewed evidence packet, not a fraud classifier.

Rechecks frozen artifacts, actual source-selection joins and exact arithmetic.
It does not turn a hash match or a reconciled amount into proof of a paid price.
Prints JSON; never rewrites reviewed artifacts or accesses the network.
"""
import hashlib
import json
from datetime import date
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASE = HERE.parent
REPO = HERE.parents[4]
CHECKS = []
COUNTS = {"producer_artifact_pins": 0, "prior_input_pins": 0}


def read(path):
    return json.loads(path.read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_path(base, relative):
    path = (base / relative).resolve()
    require(path.is_relative_to(base.resolve()), "Path escapes its declared root")
    return path


def pins(base, entries, count_key=None):
    require(len({r['path'] for r in entries}) == len(entries), "Duplicate artifact pins")
    for row in entries:
        path = safe_path(base, row['path'])
        require(path.is_file(), f"Missing artifact: {path}")
        require(digest(path) == row['sha256'], f"Hash mismatch: {path}")
    if count_key:
        COUNTS[count_key] += len(entries)


def compare_api(independent, producer):
    a, b = read(independent)['selected'], read(producer)
    for field in ('id', 'generated_unique_award_id', 'piid', 'date_signed',
                  'description', 'total_obligation', 'total_outlay', 'period_of_performance'):
        require(a[field] == b[field], f"Independent API disagreement: {a['piid']} {field}")
    for field in ('recipient_name', 'recipient_uei'):
        require(a['recipient'][field] == b['recipient'][field], f"Recipient mismatch: {a['piid']}")
    require(a['awarding_agency'] == b['awarding_agency'], f"Buyer mismatch: {a['piid']}")
    require(a['total_outlay'] is None, "Unknown outlay must remain unknown")
    if 'parent_award' in a:
        require(a['parent_award'] == b['parent_award'], "Parent award mismatch")
    return a


def main():
    require((REPO / 'research/us-integrity').is_dir(), "Cannot locate repository root")
    for lane, name in [('common-bolt', 'manifest.json'), ('special-bolt', 'bundle-manifest.json'),
                       ('defibrillator', 'bundle-manifest.json'), ('municipal-benchmarks', 'manifest.json')]:
        manifest = read(CASE / lane / name)
        pins(CASE / lane, manifest.get('files', manifest.get('artifacts')), 'producer_artifact_pins')
        prior = CASE / lane / 'prior-inputs.json'
        if prior.exists():
            d = read(prior)
            pins(REPO, d.get('inputs', d.get('files')), 'prior_input_pins')
    CHECKS.append('Four producer manifests and all declared prior inputs match exact local bytes')

    cb = read(CASE / 'common-bolt/observations.json')
    old = read(REPO / 'research/us-integrity/investigations/discovery-policy-2026-10-30/pricing/snapshots/selected_evidence.json')
    history = {r['contract_number']: r for r in old['observations']}
    rows = cb['historical_rows_reused']
    require(len(rows) == len({r['piid'] for r in rows}) == len(history) == 7, 'Common history award count')
    for row in rows:
        source = history[row['piid']]
        for new, prior in [('date_signed', 'award_date'), ('cage', 'cage'),
                           ('quantity_as_printed', 'quantity_as_printed'),
                           ('unit_cost_as_printed_usd', 'unit_cost_as_printed')]:
            require(row[new] == source[prior], f"Historical source mismatch: {row['piid']} {new}")
        extended = D(row['quantity_as_printed']) * D(row['unit_cost_as_printed_usd'])
        require(extended == D(row['extended_history_arithmetic_usd']) == D(row['award_summary_cumulative_obligation_usd']), 'History arithmetic')
        for field in ('newly_acquired_original_award', 'historical_ui_verified', 'historical_pack_verified',
                      'historical_terms_verified', 'actual_payment_verified', 'historical_currency_explicit'):
            require(row[field] is False, f"Unverified history promoted: {field}")
    require(sum(D(r['quantity_as_printed']) for r in rows) == D('4279'), 'Common quantity sum')
    require(sum(D(r['extended_history_arithmetic_usd']) for r in rows) == D('4962.02'), 'Common history sum')
    require({r['buyer_office'] for r in rows} == {'DLA AVIATION'}, 'Do not inflate distinct buyer offices')
    cur = cb['current_original_order']
    require(D(cur['quantity']) * D(cur['unit_price_usd']) == D(cur['ordered_total_usd']) == D('824.46'), 'Current common order arithmetic')
    require(cur['actual_payment_verified'] is False, 'Ordered amount is not cash')
    offer = next(r for r in cb['new_observations'] if r['id'] == 'N2-CB-SUBURBAN-OFFER-REJECTED')
    require(offer['sku'] == 'A0060240048' and D(offer['advertised_unit_price']) == D('0.49480'), 'Catalog selection mismatch')
    require(offer['comparison_status'] == 'rejected_as_a_qualified_benchmark' and offer['price_excess'] is None, 'Plain-finish offer promoted')
    require(cb['new_qualified_price_comparators'] == 0, 'Unqualified common benchmark')
    CHECKS.append('Seven reused common-bolt rows match retained RFQ; products, totals and exclusions preserved')

    sb = read(CASE / 'special-bolt/observations.json')
    order = sb['prior_original_order']
    production = D(order['production_quantity']) * D(order['unit_price_usd'])
    require(production == D(order['production_value_usd']) == D('612316.57'), 'Specialty production arithmetic')
    require(production + D(order['first_article_test_usd']) == D(order['ordered_total_usd']) == D('615816.57'), 'Separate first-article amount')
    require(order['actual_payment_verified'] is False, 'Specialty order is not cash')
    require({r['piid'] for r in sb['new_primary_awards']} == {'SPETA618P1329', 'SPETA618P0906'}, 'Specialty peer set')
    for row in sb['new_primary_awards']:
        piid = row['piid']
        api = compare_api(HERE / f'{piid}-independent.json', CASE / f'special-bolt/acquisition/api-{piid}.json')
        require(D(row['obligation_usd']) == D(str(api['total_obligation'])), 'Specialty obligation mismatch')
        require(row['date_signed'] == api['date_signed'] and row['recipient_uei'] == api['recipient']['recipient_uei'], 'Specialty identification mismatch')
        require(D(row['secondary_quantity']) * D(row['secondary_unit_price_usd']) == D(row['secondary_row_product_usd']) == D(row['obligation_usd']), 'Secondary arithmetic reconciliation')
        for field in ('nsn_verified_from_primary', 'quantity_verified_from_primary', 'unit_price_verified_from_primary',
                      'historical_line_terms_verified', 'qualified_benchmark', 'offer_independence_verified'):
            require(row[field] is False, f"Secondary specialty evidence promoted: {field}")
    approved = sb['approved_manufacturer_list_reinspection']
    require({r['cage'] for r in approved['entries']} == {'06950', '17446', '27624', '56878', '81205', '82918', '0E0Z8', '0HDW7'}, 'Approved source list mismatch')
    require(approved['intended_manufacturer_cage'] == '27624' and approved['dealer_cage'] == '745V4', 'Dealer/source confusion')
    CHECKS.append('Two specialty award API projections independently agree; secondary price arithmetic remains unqualified')

    df = read(CASE / 'defibrillator/observations.json')
    require({r['piid'] for r in df['award_observations']} == {'75N98026F00268', '75N98026F00301', '36C25926P0313'}, 'Medical award set')
    for row in df['award_observations']:
        piid = row['piid']
        api_path = CASE / f'defibrillator/award-capture/detail-{piid}.json'
        if piid == '75N98026F00268':
            api = read(api_path)
            require(digest(api_path) == digest(REPO / 'research/us-integrity/investigations/federal-price-pilot-2026-10-30/detail-capture/detail-75N98026F00268.json'), 'Target refresh differs from prior selected record')
        else:
            api = compare_api(HERE / f'{piid}-independent.json', api_path)
        require(D(row['obligation_usd']) == D(str(api['total_obligation'])), 'Medical obligation mismatch')
        require(row['date_signed'] == api['date_signed'] and row['recipient_uei'] == api['recipient']['recipient_uei'], 'Medical ID mismatch')
        require(row['awarded_quantity'] is None and row['unit_price_usd'] is None and row['paid_cash_verified'] is False, 'Medical total used as paid unit price')
    for key in ('possible_requirement', 'possible_peer_va_requirement', 'possible_peer_nih_requirement'):
        row = df[key]
        require(row['evidence_kind'] == 'secondary_requirement_pointer' and bool(row['source_ids']), 'Requirement provenance')
        require(row['original_requirement_content_verified'] is False and row['requirement_content_as_awarded_verified'] is False, 'Requirement upgraded into awarded contents')
    require(df['possible_requirement']['explicit_target_award_join'] is False, 'NIH sources-sought joined without evidence')
    require(df['possible_peer_nih_requirement']['explicit_award_join'] is False, 'Peer notice joined without evidence')
    require(df['possible_peer_va_requirement']['official_award_to_solicitation_id_link'] is True, 'Known VA identifier join lost')
    require(df['comparison_gate']['qualified_price_pairs'] == 0, 'Medical comparison promoted')
    CHECKS.append('Medical target is retained refresh; two new API peers agree; no invented awarded units or price division')

    municipal = read(CASE / 'municipal-benchmarks/observations.json')
    independent = read(HERE / 'municipal-independent-observations.json')
    source_pairs = {r['sku']: r for r in independent['pairs']}
    require(len(municipal['accessory_pairs']) == len(source_pairs) == 3, 'Municipal pair count')
    for row in municipal['accessory_pairs']:
        source = source_pairs[row['sku']]
        for buyer in ('fairview', 'cedar'):
            require(row[f'{buyer}_qty'] == source[f'{buyer}_quantity'], 'Quote quantity transcription')
            require(D(row[f'{buyer}_unit_usd']) == D(source[f'{buyer}_unit_price']), 'Quote unit price transcription')
            require(D(row[f'{buyer}_line_usd']) == D(source[f'{buyer}_extended']), 'Quote line transcription')
            require(D(row[f'{buyer}_qty']) * D(row[f'{buyer}_unit_usd']) == D(row[f'{buyer}_line_usd']), 'Quote extension arithmetic')
        ratio = F(D(row['fairview_unit_usd'])) / F(D(row['cedar_unit_usd']))
        require(ratio == F(7, 6), 'Exact shared quote ratio')
        require((ratio - 1) * 100 == F(50, 3), 'Cedar-denominator percentage')
        require((1 - 1 / ratio) * 100 == F(100, 7), 'Fairview-denominator percentage')
    for buyer in ('fairview', 'cedar'):
        require(municipal[buyer]['quote'] == independent['sources'][buyer]['quote'], 'Quote ID')
        require(municipal[buyer]['quote_date'] == independent['sources'][buyer]['quote_date'], 'Quote date')
    require((date.fromisoformat(municipal['cedar']['quote_date']) - date.fromisoformat(municipal['fairview']['quote_date'])).days == municipal['comparison']['temporal_gap_days'] == 405, 'Quote temporal gap')
    fairview_total = sum(D(x) for x in independent['fairview_full_equipment_extended_values']) + D(independent['fairview_data_solution']) + D(independent['fairview_trade_in']) + D(independent['fairview_freight'])
    require(fairview_total == D(independent['fairview_quote_total']) == D(municipal['fairview']['quote_total_usd']) == D('95252.75'), 'Fairview full quote reconciliation')
    require(municipal['fairview']['base_model'] == '70335-000042' and municipal['cedar']['base_model'] == '70335-000043', 'Different base models must remain distinct')
    require(municipal['comparison']['verified_paid_purchasing_events'] == municipal['comparison']['fully_qualified_overpricing_comparators'] == 0, 'Quote observations promoted into paid comparisons')
    for field in ('same_scope_price_premium', 'actual_overpayment', 'benefit', 'fraud'):
        require(municipal['comparison'][field] is None, 'Unsupported municipal adverse conclusion')
    CHECKS.append('Three municipal quote pairs match independent transcription; six extensions, exact ratios, dates and full Fairview total reconcile')

    receipt = HERE / 'review.json'
    receipt_pin_count = 0
    if receipt.exists():
        receipt_data = read(receipt)
        pins(REPO, receipt_data['artifacts'])
        receipt_pin_count = len(receipt_data['artifacts'])
    print(json.dumps({'status': 'pass', 'scope': 'Case-specific offline evidence and arithmetic checks, not proof of fraud or payment',
                      'checks': CHECKS, 'counts': COUNTS, 'receipt_artifact_pins_verified': receipt_pin_count,
                      'same_sku_quotation_pairs': 3, 'fully_qualified_paid_price_comparators': 0}, indent=2))


if __name__ == '__main__':
    main()
