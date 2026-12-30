"""V1 behavior at the approved S-P seam, independent of the geometry suite."""
import json
from pathlib import Path
import unittest

from zks_profiles import ProfileManager


class ProfileManagerTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "config-inicial.json"
        source = path.read_text(encoding="utf-8")
        self.historical = json.loads(source)["profiles"]
        self.expected_historical = json.loads(source)["profiles"]
        self.manager = ProfileManager(self.historical)

    def test_T01_catalog_adds_exactly_five_combinations_and_preserves_historical(self):
        catalog = self.manager.catalog()
        self.assertEqual(set(catalog), {
            "yuzu-cherry", "yuzu-kam", "yuzu-pbs", "fkcaps-cherry", "fkcaps-xda",
            "LP-01", "LP-02", "LP-03", "LP-04", "LP-05",
        })
        for key, original in self.expected_historical.items():
            self.assertEqual(catalog[key], original)
        expected = {
            "LP-01": ("MBK", "dye-sub"),
            "LP-02": ("MBK", "shine-through"),
            "LP-03": ("LPF", "dye-sub"),
            "LP-04": ("LPF", "laser-opaque"),
            "LP-05": ("LPF", "shine-through"),
        }
        for key, (family, process) in expected.items():
            with self.subTest(profile=key):
                self.assertEqual(catalog[key]["profile"], family)
                self.assertEqual(catalog[key]["process"], process)
                self.assertEqual(catalog[key]["surface"], "top")
                self.assertEqual(catalog[key]["variant"], "1u-standard")
        catalog["yuzu-cherry"]["surface"] = "side"
        self.assertEqual(self.historical, self.expected_historical)
        self.assertEqual(self.manager.catalog()["yuzu-cherry"]["surface"], "top")

    def test_T01_only_standard_top_1u_is_draft_eligible(self):
        for profile_id in ("LP-01", "LP-02", "LP-03", "LP-04", "LP-05"):
            with self.subTest(profile=profile_id):
                selected = self.manager.resolve_selection(profile_id)
                self.assertEqual(selected["profileId"], profile_id)
                self.assertEqual(selected["variant"], "1u-standard")
                self.assertEqual(selected["surface"], "top")
                self.assertTrue(selected["draftEligible"])
                self.assertFalse(self.manager.resolve_selection(
                    profile_id, variant="homing")["draftEligible"])
                self.assertFalse(self.manager.resolve_selection(
                    profile_id, variant="2u-vertical")["draftEligible"])
                self.assertFalse(self.manager.resolve_selection(
                    profile_id, surface="side")["draftEligible"])
        with self.assertRaises(KeyError):
            self.manager.resolve_selection("PFF")
        with self.assertRaises(KeyError):
            self.manager.resolve_selection("MBK-laser-opaque")

    def test_T04_stock_custom_editor_and_physical_evidence_are_distinct(self):
        # Literal evidence from LP-01.1, not inferred from the motor or supplier status.
        expected = {
            "LP-01": ("documented", "not_confirmed", ("F01", "F05", "F12"), ("F09",)),
            "LP-02": ("documented", "listed", ("F01", "F06"), ("F09",)),
            "LP-03": ("not_confirmed", "not_confirmed", ("F02", "F08"), ("F09",)),
            "LP-04": ("not_confirmed", "not_confirmed", ("F07", "F08"), ("F09",)),
            "LP-05": ("documented", "listed", ("F07", "F08"), ("F09",)),
        }
        for profile_id, (stock, custom, stock_refs, custom_refs) in expected.items():
            with self.subTest(profile=profile_id):
                selected = self.manager.resolve_selection(profile_id)
                evidence = selected["evidence"]
                self.assertEqual(evidence["stock"], stock)
                self.assertEqual(evidence["custom"], custom)
                self.assertEqual(evidence["editor"], "unverified")
                self.assertEqual(evidence["physical"], "unverified")
                self.assertEqual(evidence["scope"], "combination_catalogue")
                self.assertEqual(evidence["source"], "ZKS-LP-01.1-AUDITORIA.md")
                self.assertEqual(evidence["stockRefs"], stock_refs)
                self.assertEqual(evidence["customRefs"], custom_refs)
                self.assertFalse(selected["productionAllowed"])
                other = self.manager.resolve_selection(profile_id, variant="2u-vertical")
                self.assertFalse(other["draftEligible"])
                self.assertEqual(other["evidence"]["scope"], "combination_catalogue")
                self.assertEqual(other["evidence"]["editor"], "unverified")
                evidence["editor"] = "verified"
                self.assertEqual(self.manager.resolve_selection(profile_id)["evidence"]["editor"],
                                 "unverified")

    def test_T01_documented_variants_are_informational_with_source_scope(self):
        # LP-01.1, size/variant paragraph: family-level evidence, not per-process availability.
        mbk = {
            "1u-standard": ("F04", "C01"), "homing": ("F04", "F05", "F06", "C01"),
            "1u-convex": ("F04",), "1.5u-convex": ("F04", "C01"),
            "1.5u-concave": ("C01",), "2u-convex": ("F04", "C01"),
            "1.25u": ("F04",), "1.75u": ("F04",), "2.25u": ("F04",),
            "thumb-unspecified": ("F05", "F06"),
        }
        lpf = {
            "1u-standard": ("C03", "C04"), "homing": ("F07", "C03"),
            "thumb-unspecified": ("F07",), "2u-vertical": ("F07", "C03"),
            "2u-horizontal": ("C03",), "1.25u": ("C04",), "1.5u": ("C04",),
            "1.75u": ("C04",), "2u": ("C04",), "2.25u": ("C04",), "2.75u": ("C04",),
        }
        for profile_id, expected in (("LP-01", mbk), ("LP-02", mbk), ("LP-03", lpf),
                                     ("LP-04", lpf), ("LP-05", lpf)):
            with self.subTest(profile=profile_id):
                variants = self.manager.catalog()[profile_id]["variantEvidence"]
                self.assertEqual(variants["scope"], "family_catalogue_not_process")
                self.assertEqual(variants["source"], "ZKS-LP-01.1-AUDITORIA.md")
                self.assertEqual(variants["variants"], expected)
                standard = self.manager.resolve_selection(profile_id)
                self.assertEqual(standard["variantStatus"], "priority_draft")
                for variant in expected.keys() - {"1u-standard"}:
                    result = self.manager.resolve_selection(profile_id, variant=variant)
                    self.assertEqual(result["variantStatus"], "informational")
                    self.assertFalse(result["draftEligible"])
                result = self.manager.resolve_selection(profile_id, variant="invented")
                self.assertEqual(result["variantStatus"], "not_in_catalogue")
                self.assertFalse(result["draftEligible"])
                variants["variants"]["invented"] = ("F04",)
                self.assertEqual(self.manager.catalog()[profile_id]["variantEvidence"]["variants"],
                                 expected)
