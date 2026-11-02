#!/usr/bin/env python3
"""Build a proposed, additive three-lead projection from reviewed public packets.

This is an offline projection, not acquisition, approval or publication. Existing
historical nodes remain unchanged. Captured selections, issuer statements and
actual government instruments retain different evidence/measurement scopes.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PREFIX = "TL-20261102-"
DAY = "2026-11-02"
BASE = "66e42c07a72eda7b5b8a1cca322540cff4411610"
REPO = "https://github.com/charlie1906clark-del/pipemind-ai"


class Projection:
    def __init__(self):
        self.nodes, self.edges, self.inputs = [], [], {}
        self.current = json.loads((ROOT / "data/graph.json").read_text())
        self.old_nodes = {n["id"]: n for n in self.current["nodes"]
                          if not n["id"].startswith(PREFIX)}
        self.old_edges = [e for e in self.current["edges"]
                          if not e["id"].startswith(PREFIX)
                          and not e["source"].startswith(PREFIX)
                          and not e["target"].startswith(PREFIX)]

    def pin(self, path, expected=None):
        path = Path(path).resolve()
        allowed = (ROOT / "investigations", ROOT / "price-agents")
        if not any(path.is_relative_to(p) for p in allowed):
            raise ValueError("Input escapes approved evidence roots")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if expected is not None and digest != expected:
            raise ValueError("Reviewed bytes changed: " + str(path))
        self.inputs[str(path.relative_to(ROOT))] = digest
        return digest

    def read(self, path):
        self.pin(path)
        return json.loads(Path(path).read_text())

    def node(self, suffix, kind, title, sources=(), status="documented_fact", **properties):
        ident = PREFIX + suffix
        if ident in self.old_nodes or any(n["id"] == ident for n in self.nodes):
            raise ValueError("Duplicate node: " + ident)
        self.nodes.append(dict(id=ident, type=kind, title=title, status=status,
            source_ids=sorted(set(sources)), properties={"visibility": "public", **properties}))
        return ident

    def edge(self, relation, source, target, sources=(), **properties):
        ident = PREFIX + "E-" + hashlib.sha256(f"{relation}|{source}|{target}".encode()).hexdigest()[:20]
        if any(e["id"] == ident for e in self.edges):
            raise ValueError("Duplicate edge: " + ident)
        self.edges.append(dict(id=ident, type=relation, source=source, target=target,
            status="documented_fact", source_ids=sorted(set(sources)),
            properties={"visibility": "public", **properties}))

    def source(self, suffix, title, url, path=None, expected=None, **properties):
        props = {"url": url, "accessed_at": DAY, "source_bytes_archived": False, **properties}
        if path is not None:
            props.update(source_bytes_archived=True,
                snapshot_path=str(Path(path).resolve().relative_to(ROOT)),
                content_sha256=self.pin(path, expected))
        return self.node("SRC-" + suffix, "source", title, status="source", **props)

    def artifact(self, suffix, title, path):
        return self.source(suffix, title, REPO, path,
            source_origin="locally_authored_repository_artifact",
            snapshot_scope="Exact retained local analysis or review receipt; not original webpage bytes",
            network_retrieval_inferred=False)

    def existing(self, ident):
        if ident not in self.old_nodes:
            raise ValueError("Required existing node missing: " + ident)
        return ident

    def attach(self, parent, ident, sources):
        self.edge("includes_observation", parent, ident, sources)

    def review(self, expected):
        path = HERE / "review/review.json"
        self.pin(path, expected)
        self.review_digest = expected
        review = json.loads(path.read_text())
        for item in review["artifacts"]:
            self.pin(ROOT.parents[1] / item["path"], item["sha256"])
        source = self.artifact("REVIEW", "Independent three-lead evidence review receipt", path)
        self.collection = self.node("COLLECTION", "research_collection",
            "Three procurement price and company-chain follow-ups", [source],
            base_commit=BASE, observation_date=DAY,
            selection_basis="Record tractability within the retained corpus, not fraud probability",
            newly_established_fraud=False, paid_loss=None, buyer_benefit=None,
            complete_market_coverage=False, external_model_execution=False)
        self.review_source = source

    def source_registry(self, folder):
        return {s["id"]: s for s in self.read(HERE / folder / "sources.json")["sources"]}

    def prior_inputs(self):
        for folder in ("common-bolt", "special-bolt", "defibrillator"):
            packet = self.read(HERE / folder / "prior-inputs.json")
            for item in packet.get("inputs", packet.get("files", [])):
                self.pin(ROOT.parents[1] / item["path"], item["sha256"])

    def registered_source(self, suffix, row, folder, title=None):
        path = HERE / folder / row["snapshot_path"] if row.get("snapshot_path") else None
        return self.source(suffix, title or row.get("title", row["id"]), row["url"],
            path, row.get("content_sha256"),
            accessed_at=row.get("accessed_at", row.get("observed_at", row.get("observed_on", DAY))),
            publisher=row.get("publisher"),
            source_class=row.get("source_class", row.get("source_kind")),
            locator=row.get("locator"),
            retrieval_scope=row.get("retrieval_scope", row.get("access", row.get("source_kind"))),
            snapshot_scope=row.get("archive_scope", row.get("public_retention_scope")),
            source_limitations=row.get("limits", row.get("scope")),
            original_source_bytes_archived=False)

    def common_bolt(self):
        folder = "common-bolt"
        data = self.read(HERE / folder / "observations.json")
        self.pin(HERE / folder / "REPORT.md")
        rows = self.source_registry(folder)
        summary = self.artifact("COMMON-PACKET", "Common-bolt follow-up observations", HERE / folder / "observations.json")
        lead = self.node("COMMON", "research_collection", "Common bolt: historical price reuse and new business records", [summary],
            nsn="5306016864912", new_government_priced_lines_acquired=data["new_government_priced_lines_acquired"],
            qualified_comparators=data["new_qualified_price_comparators"],
            distinct_buying_offices_in_retained_history=1,
            historical_price_source_date="2026-10-30", actual_cash_traces_acquired=0,
            next_record=data["next_record"])
        self.attach(self.collection, lead, [summary])
        self.edge("follows_existing_case", lead, self.existing("SC-20261030-CASE"), [summary])
        self.edge("reuses_prior_history", lead, self.existing("BOLT-TRACE-20261030"), [summary],
            newly_acquired_history_rows=0)
        refs = {}
        titles = {
            "N2-CB-S-FIELD": "Field Fastener's Cascade acquisition announcement",
            "N2-CB-S-CAPABILITY": "Suburban Bolt company capability statement",
            "N2-CB-S-DEFENSE": "Suburban Bolt's public defence-supply description",
            "N2-CB-S-QSL": "Supplier-hosted DLA qualified-distributor letter",
            "N2-CB-S-CATALOG": "Suburban Bolt current grade-8 product advertisement",
        }
        for ident, title in titles.items():
            refs[ident] = self.registered_source("COMMON-" + ident, rows[ident], folder, title)
        new = {o["id"]: o for o in data["new_observations"]}
        for ident, suffix, title, kind in [
            ("N2-CB-FIELD-ACQUISITION", "CASCADE-ACQUISITION", "Field reports acquisition of Cascade before its retained 2025 award", "corporate_relationship_observation"),
            ("N2-CB-SUBURBAN-IDENTITY", "SUBURBAN-SERVICES", "Suburban identifies itself as a distributor with certification and inventory services", "supplier_identity_record"),
            ("N2-CB-SUBURBAN-QSL", "SUBURBAN-QUALIFICATION", "A 2022 letter states a qualification term covering the retained June 2025 award date", "source_reported_qualification"),
            ("N2-CB-SUBURBAN-OFFER-REJECTED", "SUBURBAN-OFFER-REJECTED", "Suburban's plain-finish advertisement is not a qualified government comparator", "excluded_price_comparator"),
        ]:
            observation = new[ident]
            sources = [refs[s] for s in observation["source_ids"]]
            properties = {k: v for k, v in observation.items() if k not in {"id", "type", "source_ids"}}
            node = self.node(suffix, kind, title, sources, **properties)
            self.attach(lead, node, sources)
            if suffix == "CASCADE-ACQUISITION":
                field = self.node("FIELD", "organization", "Field Fastener — acquisition announcement issuer", sources,
                    identity_scope="Company-issued name and website; no independent registration key acquired")
                derry = self.node("DERRY", "organization", "Derry Enterprises — historically reported acquirer of Field", sources,
                    identity_scope="Named in Field's issuer announcement; current beneficial ownership not established")
                self.edge("issuer_reports_acquisition", field, self.existing("BOLT-SUPPLIER-51Y73"), sources,
                    announcement_date=observation["reported_event_date"],
                    identity_link_basis=observation["award_link_basis"],
                    acquisition_structure_verified=False, actual_money_transfer_verified=False)
                self.edge("issuer_reports_historical_acquisition", derry, field, sources,
                    reported_event_year="1990", current_control_verified=False,
                    actual_money_transfer_verified=False)
                self.edge("records_corporate_relationship", node, field, sources)
                self.edge("adds_dated_corporate_evidence", node, self.existing("BOLT-OWNERSHIP-LIMIT"), sources,
                    prior_registry_observation_not_overwritten=True,
                    current_beneficial_ownership_still_unverified=True)
            else:
                self.edge("concerns_supplier_record", node, self.existing("BOLT-SUPPLIER-7W108"), sources,
                    government_order_supplier_cost_unknown=True)

    def special_bolt(self):
        folder = "special-bolt"
        data = self.read(HERE / folder / "observations.json")
        self.pin(HERE / folder / "REPORT.md")
        rows = self.source_registry(folder)
        summary = self.artifact("SPECIAL-PACKET", "Specialty-bolt follow-up observations", HERE / folder / "observations.json")
        lead = self.node("SPECIAL", "research_collection", "Specialty bolt: two historical award identities with unverified item-price joins", [summary],
            target_nsn="5306004457358", target_part="39-8820-501",
            qualified_comparators=0, actual_payment_verified=False,
            next_records=data["next_records"], comparison_disposition=data["comparison_disposition"])
        self.attach(self.collection, lead, [summary])
        self.edge("examines_documented_line", lead, self.existing("FPP-LINE-SPE4A626PW775-0001"), [summary])
        self.edge("examines_item_identifier", lead, self.existing("FPP-NSN-5306004457358"), [summary])
        award_sources = []
        historical = []
        for observation in data["new_primary_awards"]:
            piid = observation["piid"]
            source = self.registered_source("SPECIAL-" + piid,
                rows[observation["primary_source_id"]], folder)
            award_sources.append(source)
            node = self.node("AWARD-" + piid, "award_observation", piid + ": official aggregate award, item price not verified", [source],
                piid=piid, signed_date=observation["date_signed"],
                awarding_office=observation["awarding_office"],
                recipient_name=observation["recipient_name"], recipient_uei=observation["recipient_uei"],
                cumulative_obligation_usd=observation["obligation_usd"],
                amount_basis="Official aggregate award obligation, not a purchased unit price or cash payment",
                total_outlay=observation["total_outlay"],
                target_nsn_match="unverified", purchased_quantity="unverified", purchased_unit_price="unverified",
                secondary_pointer_arithmetic_does_not_verify_line=True, qualified_benchmark=False)
            self.attach(lead, node, [source])
            historical.append((node, source))
        freedom = self.node("FREEDOM", "reported_business_recipient",
            "Freedom Military Supply and Service Company — two official 2018 award recipients", award_sources,
            uei="PXBXKS1W38L3", upstream_supplier=None, cash_transfers_verified=False,
            beneficial_owner_established=False)
        office = self.node("DLA-OKLAHOMA", "government_office_observation", "DLA Oklahoma City — recorded awarding office", award_sources,
            role="Awarding office in two acquired official 2018 summaries", actual_payment_verified=False)
        for node, source in historical:
            self.edge("reported_recipient", node, freedom, [source], relationship_is_cash_transfer=False)
            self.edge("reported_awarding_office", node, office, [source])
        selected = ROOT / "investigations/federal-price-pilot-2026-10-30/selected/dla-award-page3.txt"
        spec_source = self.source("SPECIAL-APPROVED-SOURCES", "Retained original specialty-bolt approved-source page",
            rows["N2SB-S-PRIOR-ORDER"]["url"], selected,
            accessed_at="2026-10-30", revalidated_at=DAY,
            retrieval_scope="Local reinspection; no new original-document request",
            snapshot_scope="Selected original order page 3 text; not the entire PDF",
            original_source_bytes_archived=False)
        approved = data["approved_manufacturer_list_reinspection"]
        original_dealer_source = self.existing("FPP-TP-S-ORDER")
        continuation_source = self.source("SPECIAL-APPROVED-SOURCES-CONTINUED",
            "Retained original specialty-bolt approved-source continuation page",
            rows["N2SB-S-PRIOR-ORDER"]["url"],
            ROOT / "investigations/federal-price-pilot-2026-10-30/selected/dla-award-page4.txt",
            accessed_at="2026-10-30", revalidated_at=DAY,
            retrieval_scope="Local reinspection; no new original-document request",
            snapshot_scope="Selected original order page 4 text with seven continued approved source entries; not the entire PDF",
            original_source_bytes_archived=False)
        source_pair = [spec_source, continuation_source, original_dealer_source]
        node = self.node("SPECIAL-APPROVED-SOURCES", "contract_term_observation",
            "Original specialty-bolt order lists eight approved source CAGEs and an intended SPS source", source_pair,
            part=approved["part"], approved_source_entries=approved["entries"],
            intended_manufacturer_cage=approved["intended_manufacturer_cage"],
            dealer_cage=approved["dealer_cage"],
            scope=approved["supplier_relationship_scope"],
            approved_sources_are_actual_bidders=False,
            actual_origin_delivery_or_payment_verified=False)
        self.attach(lead, node, source_pair)
        self.edge("qualifies_existing_supplier_trace", node, self.existing("FPP-TP-ORG-SPS"), source_pair,
            actual_money_transfer_verified=False)

    def defibrillator(self):
        folder = "defibrillator"
        data = self.read(HERE / folder / "observations.json")
        self.pin(HERE / folder / "REPORT.md")
        rows = self.source_registry(folder)
        refs = {ident: self.registered_source("DEFIB-" + ident, row, folder,
                    "Defibrillator follow-up source: " + ident)
                for ident, row in rows.items()}
        summary = self.artifact("DEFIB-PACKET", "Defibrillator follow-up observations", HERE / folder / "observations.json")
        lead = self.node("DEFIB", "research_collection", "NIH defibrillator purchase: peer awards and unresolved line comparison", [summary],
            target_piid="75N98026F00268", new_primary_peer_awards=2,
            refreshed_target_awards=1, original_order_clins_acquired=False,
            qualified_price_pairs=data["comparison_gate"]["qualified_price_pairs"],
            actual_target_unit_price=None, next_records=data["next_records"],
            current_disposition=data["current_disposition"])
        self.defib_lead = lead
        self.attach(self.collection, lead, [summary])
        target = self.existing("FPP-AWARD-CONT_AWD_75N98026F00268_7529_36F79720D0041_3600")
        trilla = self.existing("FPP-UEI-GW9FLBWB5625")
        self.edge("refreshes_existing_award", lead, target, [refs["DF-S01"]],
            refreshed_fields="Same exact award; no acquired CLIN, quantity or purchased unit price",
            paid_cash_verified=False, previous_amount_not_added_again=True)
        stryker_sales = self.node("STRYKER-SALES", "reported_business_recipient", "Stryker Sales, LLC — NIH award recipient", [refs["DF-S02"]],
            uei="UJPNLN1M18B3", source_scope="Official award recipient field", actual_cash_receipt_verified=False)
        stryker_corp = self.node("STRYKER-CORPORATION", "source_reported_parent_reference", "Stryker Corporation — award-reported parent", [refs["DF-S02"]],
            uei="LUKNHKAUQG65", beneficial_ownership_verified=False,
            source_scope="Reported parent on this official award summary")
        self.edge("source_reports_parent", stryker_sales, stryker_corp, [refs["DF-S02"]],
            beneficial_ownership_verified=False, actual_money_transfer_verified=False)
        for observation in data["award_observations"]:
            piid = observation["piid"]
            if piid == "75N98026F00268":
                continue
            source = refs[observation["source_id"]]
            node = self.node("AWARD-" + piid, "award_observation", piid + ": official defibrillator-related aggregate award", [source],
                piid=piid, description=observation["description"], signed_date=observation["date_signed"],
                performance_start=observation["performance_start"], performance_end=observation["performance_end"],
                cumulative_obligation_usd=observation["obligation_usd"], amount_basis=observation["amount_basis"],
                awarding_office=observation["awarding_office"], funding_office=observation["funding_office"],
                parent_piid=observation["parent_piid"], solicitation=observation["solicitation"],
                reported_offer_count=observation["reported_offers"], offer_independence_verified=False,
                original_order_lines_acquired=False, paid_cash_verified=False,
                unit_price_usd=None, awarded_quantity=None, qualified_comparator=False)
            self.attach(lead, node, [source])
            recipient = stryker_sales if observation["recipient_uei"] == "UJPNLN1M18B3" else trilla
            self.edge("reported_recipient", node, recipient, [source], relationship_is_cash_transfer=False)
        supplier_label = self.node("STRYKER-OEM-LABEL", "organization_identifier_reference", "Stryker — OEM name in TrillaMed capability statement", [refs["DF-S05"]],
            exact_legal_entity_id_not_supplied_by_statement=True,
            current_transaction_specific_supplier_not_established=True)
        self.edge("names_general_oem_partner", trilla, supplier_label, [refs["DF-S05"]],
            source_scope="Supplier self-description", transaction_specific=False,
            actual_money_transfer_verified=False)
        terms = self.node("TRILLAMED-SCHEDULE", "source_access_observation", "TrillaMed schedule includes product prices; no relevant defibrillator line acquired", [refs["DF-S04"]],
            contract="36F79720D0041", source_scope="Government-hosted supplier schedule",
            pdf_is_terms_only=False, relevant_defibrillator_line_acquired=False,
            dated_target_model_price_verified=False, no_benchmark_inferred_from_other_products=True)
        self.attach(lead, terms, [refs["DF-S04"]])
        pointers = []
        for key in ("possible_requirement", "possible_peer_va_requirement", "possible_peer_nih_requirement"):
            row = data[key]
            pointers.append({k: v for k, v in row.items() if k != "source_ids"})
        boundary_sources = [summary, refs["DF-S06"], refs["DF-S07"], refs["DF-S08"]]
        boundary = self.node("DEFIB-COMPARISON-BOUNDARY", "comparison_gate", "Secondary requirement quantities are not verified awarded quantities", boundary_sources,
            evidence_kind="Secondary discovery pointers, not original awarded line evidence",
            requirement_pointers=pointers,
            target_49_units_join_status="unverified",
            target_total_divided_by_49_permitted=False,
            peer_totals_divided_by_pointer_quantities_permitted=False,
            blocked_reasons=data["comparison_gate"]["blocked_reasons"],
            qualified_price_pairs=0, price_premium=None, recoverable_loss=None, benefit_evidence=None)
        self.attach(lead, boundary, boundary_sources)

    def municipal_quotes(self):
        folder = "municipal-benchmarks"
        data = self.read(HERE / folder / "observations.json")
        self.pin(HERE / folder / "REPORT.md")
        rows = self.source_registry(folder)
        refs = {}
        for ident in ("MUN-S01", "MUN-S02", "MUN-S03"):
            row = rows[ident]
            selected = HERE / folder / row["selected_path"] if row.get("selected_path") else None
            refs[ident] = self.source("MUNICIPAL-" + ident, row["title"], row["url"], selected,
                row.get("selected_sha256"), publisher=row["publisher"],
                accessed_at=row["accessed_at"], source_kind=row["source_kind"],
                source_event_date=row.get("event_date"), locator=row["locator"],
                snapshot_scope=row.get("hash_scope"),
                original_body_sha256=row.get("original_body_sha256"),
                original_source_bytes_archived=False,
                archived_selection_covers_entire_source=False,
                scope=row["scope"])
        packet = self.artifact("MUNICIPAL-PACKET", "Municipal quotation selections and comparison boundaries", HERE / folder / "observations.json")
        quotes = {}
        for key, sid in (("fairview", "MUN-S01"), ("cedar", "MUN-S02")):
            quote = data[key]
            node = self.node("QUOTE-" + quote["quote"], "market_product_observation",
                quote["buyer"] + ": Stryker quotation " + quote["quote"], [refs[sid], packet],
                **quote, source_state="Quoted terms in a public government meeting packet",
                accepted_order_verified=False, invoice_verified=False, paid_cash_verified=False,
                quoted_seller_name_is_not_verified_money_flow=True,
                actual_federal_target_order_join=False)
            self.edge("adds_external_buyer_quote_context", self.defib_lead, node, [refs[sid], packet],
                qualified_target_comparator=False)
            quotes[key] = node
        for pair in data["accessory_pairs"]:
            sources = [refs["MUN-S01"], refs["MUN-S02"], refs["MUN-S03"], packet]
            node = self.node("QUOTE-PAIR-" + pair["sku"], "comparison_gate",
                pair["item"] + ": same printed SKU, different quoted unit prices", sources,
                **pair, same_printed_sku=True, manufacturer_identity_corroborated=True,
                observation_basis="Two quoted unit prices; not verified actual paid prices",
                price_ratio_fairview_to_cedar="7/6",
                fully_matched_overpricing_comparator=False,
                applicable_quantity_date_and_bundle_terms_match="unverified",
                federal_target_order_line_join="unverified",
                price_excess=None, supplier_cost=None, paid_loss=None, buyer_benefit=None)
            self.attach(self.defib_lead, node, sources)
            self.edge("uses_quoted_line", node, quotes["fairview"], [refs["MUN-S01"], packet],
                source_sku=pair["sku"], record_kind="quotation")
            self.edge("uses_quoted_line", node, quotes["cedar"], [refs["MUN-S02"], packet],
                source_sku=pair["sku"], record_kind="quotation")
        comparison = data["comparison"]
        pattern = self.node("MUNICIPAL-QUOTE-PATTERN", "analytical_result",
            "Three accessory quote pairs share a 7:6 ratio; pricing basis remains unresolved", [packet, refs["MUN-S01"], refs["MUN-S02"]],
            **comparison,
            fairview_main_device_sku=data["fairview"]["base_model"],
            cedar_main_device_sku=data["cedar"]["base_model"],
            different_main_device_skus_not_compared=True,
            quote_totals_not_used_as_device_unit_price=True,
            recurring_concealed_markup_established=False,
            next_records=data["next_records"])
        self.attach(self.defib_lead, pattern, [packet, refs["MUN-S01"], refs["MUN-S02"]])

    def validate_and_write(self, output):
        self.pin(Path(__file__))
        spec = importlib.util.spec_from_file_location("three_lead_integrity", ROOT / "engine/integrity.py")
        engine = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(engine)
        engine.validate_graph(dict(version="1.0", as_of=DAY,
            nodes=list(self.old_nodes.values()) + self.nodes,
            edges=self.old_edges + self.edges), public=True)
        if any("money" in n["properties"] for n in self.nodes):
            raise ValueError("This projection must not create additive money measures")
        result = dict(version="1.0", as_of=DAY, base_commit=BASE,
            scope="Three bounded public procurement price questions; not a nationwide fraud ranking",
            independent_producer_review={"path": str((HERE / "review/review.json").relative_to(ROOT)),
                                         "sha256": self.review_digest},
            input_artifacts=[dict(path=p, sha256=d) for p, d in sorted(self.inputs.items())],
            nodes=self.nodes, edges=self.edges)
        output = Path(output)
        output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        print(json.dumps(dict(nodes=len(self.nodes), edges=len(self.edges),
            sources=sum(n["type"] == "source" for n in self.nodes),
            input_pins=len(self.inputs), sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
            prior_nodes_mutated=False, approval_manifest_modified=False)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-sha256", required=True,
        help="Exact frozen producer-review receipt digest; required before projection")
    parser.add_argument("--output", type=Path, default=HERE / "graph-extension.json")
    args = parser.parse_args()
    p = Projection()
    p.review(args.review_sha256)
    p.prior_inputs()
    p.common_bolt()
    p.special_bolt()
    p.defibrillator()
    p.municipal_quotes()
    p.validate_and_write(args.output)


if __name__ == "__main__":
    main()
