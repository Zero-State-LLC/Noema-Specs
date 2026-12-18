"""Synthetic join cases only. No external evidence or eligibility decisions."""
from copy import deepcopy
import unittest


class RehearsalLinks(unittest.TestCase):
    def setUp(self):
        world = "test.hosted-canonical.lineage"
        window = dict(start_cycle=0, end_cycle=24, start_sequence=1, end_sequence=3)
        self.source = dict(world_id=world, genesis_id="g", window=window, observations=[],
                           connect_opt_in_receipts=[], steward_consent_receipts=[])
        self.events = []
        self.rows = []
        for n, cycle in enumerate((0, 24), 1):
            identity = dict(world_id=world, player_id=f"p{n}", controller_id=f"c{n}")
            parent = dict(event_id=f"e{n}", cycle=cycle, sequence=n, player_id=f"p{n}")
            row = dict(identity, observation_id=f"o{n}", cycle=cycle, sequence=n,
                       research_eligible=True, exclusions=[], consent_basis="public")
            self.events.append(parent)
            self.source["observations"].append(dict(row, provenance=dict(
                source_event_ids=[parent["event_id"]], consent_basis="public", research_eligible=True, exclusions=[])))
            opt = dict(identity, receipt_id=f"opt{n}", effective_cycle=0, explicit_opt_in=True, retroactive=False)
            receipt = dict(identity, receipt_id=f"r{n}", effective_cycle=0, status="ACTIVE",
                           genesis_id="g", connect_opt_in_receipt_id=opt["receipt_id"], adr002_redaction_bound=True)
            self.source["connect_opt_in_receipts"].append(opt)
            self.source["steward_consent_receipts"].append(receipt)
            self.rows.append(dict(row, connect_opt_in_receipt_id=opt["receipt_id"],
                                  steward_consent_receipt_id=receipt["receipt_id"]))
        excluded = dict(self.rows[0], observation_id="o3", sequence=3, research_eligible=False)
        self.source["observations"].append(excluded.copy())
        self.totals = dict(input_observations=3, accounted_observations=3, eligible_k=2,
                           excluded_observations=1, silent_drops=0)
        self.ledger = dict(world_id=world, genesis_id="g", ledger_digest="ledger",
                           window=dict(window, delta_cycle=24), totals=self.totals,
                           eligible_observations=self.rows, per_player_k={"p1": 1, "p2": 1},
                           excluded_observations=[dict(excluded, exclusion_reasons=["outside_basis"])])
        self.analysis = dict(analysis_run_id="run", trajectory_ids=["path"],
                             input_digests={"eligibility_ledger": "ledger"})
        self.candidate = dict(candidate_id="candidate", trajectory_refs=["path"])
        self.lab = dict(source_candidate_ids=["candidate"], lab_result_id="lab", digest="lab-digest")
        self.link = dict(world_id=world, eligibility_ledger_digest="ledger", observatory_analysis_run_id="run",
                         lab_result_id="lab", lab_result_digest="lab-digest")

    def check_links(self):
        from psr_lineage import audit
        return audit(self.source, self.events, self.ledger, self.analysis, self.candidate, self.lab,
                     {"linkage": self.link, "world_id": self.source["world_id"]})

    def reject(self):
        with self.assertRaises(ValueError):
            self.check_links()

    def test_window_edges_and_explicit_exclusion(self):
        before = {key: deepcopy(getattr(self, key)) for key in ("source", "ledger", "events", "analysis", "lab", "link")}
        self.assertEqual(self.check_links(), {"eligible": 2, "excluded": 1, "players": 2, "source_events": 2})
        for key in before:
            self.assertEqual(before[key], getattr(self, key))

    def test_order_independent_links(self):
        self.events.reverse()
        self.source["steward_consent_receipts"].reverse()
        self.rows.reverse()
        self.assertEqual(self.check_links()["eligible"], 2)

    def test_no_external_or_unidentified_world(self):
        self.source["world_id"] = "world.example"
        self.reject()

    def test_missing_or_repeated_observation(self):
        self.source["observations"].pop()
        self.reject()
        self.source["observations"].append(self.source["observations"][0])
        self.reject()

    def test_duplicated_eligible_id(self):
        self.rows[1]["observation_id"] = self.rows[0]["observation_id"]
        self.reject()

    def test_overlapping_dispositions(self):
        self.ledger["excluded_observations"][0]["observation_id"] = "o1"
        self.reject()

    def test_exclusion_without_reason(self):
        self.ledger["excluded_observations"][0]["exclusion_reasons"] = []
        self.reject()

    def test_wrong_parent_or_shared_event(self):
        for key in ("missing", "e2"):
            self.source["observations"][0]["provenance"]["source_event_ids"] = [key]
            self.reject()

    def test_missing_extra_or_duplicate_input_event(self):
        last = self.events.pop()
        self.reject()
        self.events.extend([last, last])
        self.reject()
        self.events[2] = dict(last, event_id="unrelated")
        self.reject()

    def test_event_time_and_actor_match(self):
        for field, value in (("sequence", 2), ("cycle", 1), ("player_id", "p2")):
            before = self.events[0][field]
            self.events[0][field] = value
            self.reject()
            self.events[0][field] = before

    def test_window_and_genesis_match(self):
        self.ledger["genesis_id"] = "other"
        self.reject()
        self.ledger["genesis_id"] = "g"
        self.ledger["window"]["start_cycle"] = 1
        self.reject()

    def test_out_of_window_even_when_parents_agree(self):
        for item in (self.events[0], self.rows[0], self.source["observations"][0]):
            item["cycle"] = 25
        self.reject()

    def test_false_eligibility_or_exclusions_in_provenance(self):
        p = self.source["observations"][0]["provenance"]
        p["research_eligible"] = False
        self.reject()
        p.update(research_eligible=True, exclusions=["outside_basis"])
        self.reject()

    def test_missing_or_misbound_steward_receipt(self):
        receipt = self.source["steward_consent_receipts"].pop()
        self.reject()
        self.source["steward_consent_receipts"].append(dict(receipt, connect_opt_in_receipt_id="opt1"))
        self.reject()

    def test_missing_or_duplicate_opt_in(self):
        opt = self.source["connect_opt_in_receipts"].pop()
        self.reject()
        self.source["connect_opt_in_receipts"].extend([opt, opt])
        self.reject()

    def test_wrong_receipt_subject_or_time(self):
        for collection in ("connect_opt_in_receipts", "steward_consent_receipts"):
            receipt = self.source[collection][0]
            for field, value in (("controller_id", "c2"), ("world_id", "other"), ("effective_cycle", 1)):
                before = receipt[field]
                receipt[field] = value
                self.reject()
                receipt[field] = before

    def test_inactive_or_retroactive_receipt(self):
        self.source["steward_consent_receipts"][0]["status"] = "REVOKED"
        self.reject()
        self.source["steward_consent_receipts"][0]["status"] = "ACTIVE"
        self.source["connect_opt_in_receipts"][0]["retroactive"] = True
        self.reject()

    def test_wrong_player_totals_even_with_matching_sum(self):
        self.ledger["per_player_k"] = {"p1": 2, "p2": 0}
        self.reject()

    def test_totals_and_type_are_recomputed(self):
        for key in self.totals:
            before = self.totals[key]
            self.totals[key] = before + 1
            self.reject()
            self.totals[key] = before
        self.totals["excluded_observations"] = True
        self.reject()

    def test_different_ledger_reference(self):
        self.analysis["input_digests"]["eligibility_ledger"] = "other"
        self.reject()

    def test_unknown_or_missing_candidate_trajectory(self):
        for refs in ([], ["other"], ["path", "other"]):
            self.candidate["trajectory_refs"] = refs
            self.reject()

    def test_candidate_absent_from_lab(self):
        self.lab["source_candidate_ids"] = ["other"]
        self.reject()

    def test_wrong_bundle_parent(self):
        for key in self.link:
            before = self.link[key]
            self.link[key] = "other"
            self.reject()
            self.link[key] = before

    def test_empty_identifiers_cannot_establish_a_link(self):
        self.link["lab_result_digest"] = self.lab["digest"] = ""
        self.reject()
