"""V4 acceptance at S-P; existing Guard helpers are implementation only."""
import json
from pathlib import Path
import unittest

from shapely.geometry import box, Polygon
from zks_geometry import GeometryError, Offsets, import_svg
from zks_profiles import ProfileManager


ROOT = Path(__file__).resolve().parents[1]


class ProfilePlacementTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / "config-inicial.json").read_text(encoding="utf-8"))
        self.manager = ProfileManager(self.config["profiles"])
        self.source = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
        self.drawing = import_svg(self.source)

    def test_T10_master_offsets_and_dimensions_survive_MBK_LPF_MBK(self):
        offsets = Offsets(anchor=(0.25, 0.5), optical=(0.125, -0.25),
                          manual=(0.125, 0), geometric=(-0.25, 0))
        # Independent sum (+0.25,+0.25) and original bbox [1,1,5,5].
        original_bytes = (ROOT / "calibracion/CAL-01.svg").read_bytes()
        config_bytes = (ROOT / "config-inicial.json").read_bytes()
        for profile in ("LP-01", "LP-05", "LP-01"):
            with self.subTest(profile=profile):
                selected = self.manager.resolve_selection(profile)
                absent = self.manager.evaluate_drawing(selected, self.drawing, offsets=offsets)
                self.assertIsNone(absent["containment"])
                self.assertEqual(absent["placement"]["status"], "not_evaluated")
                self.assertEqual(absent["placement"]["inputOffsets"], offsets)
                self.assertIsNone(absent["placement"]["candidateGeometry"])
                self.assertIsNone(absent["placement"]["additionalOffsetMm"])
                present = self.manager.evaluate_drawing(
                    selected, self.drawing, safe_region=box(0, 0, 6, 6), offsets=offsets)
                proposal = present["placement"]
                self.assertEqual(proposal["status"], "valid")
                self.assertEqual(proposal["inputOffsets"], offsets)
                self.assertEqual(proposal["additionalOffsetMm"], (0, 0))
                self.assertEqual(proposal["containment"], "valid")
                self.assertTrue(proposal["candidateGeometry"].equals(box(1.25, 1.25, 5.25, 5.25)))
                self.assertEqual(proposal["candidateGeometry"].area, 16)
                self.assertEqual(self.drawing.original_svg, self.source)
                self.assertEqual(self.drawing.canvas_mm, (6, 6))
                self.assertTrue(self.drawing.geometry.equals(box(1, 1, 5, 5)))
                self.assertEqual(self.drawing.area_mm2, 16)
                self.assertIsNone(self.manager.resolve_selection(profile)["safeRegionMm"])
                self.assertFalse(present["productionAllowed"])
        self.assertEqual(offsets, Offsets(anchor=(0.25, 0.5), optical=(0.125, -0.25),
                                         manual=(0.125, 0), geometric=(-0.25, 0)))
        self.assertEqual((ROOT / "calibracion/CAL-01.svg").read_bytes(), original_bytes)
        self.assertEqual((ROOT / "config-inicial.json").read_bytes(), config_bytes)
        self.assertEqual(self.config["weightsMm"],
                         {"Thin": 0.2, "Light": 0.3, "Regular": 0.4, "Medium": 0.5, "Bold": 0.6})

    def test_T11_only_authorized_adjustment_proposes_minimal_rectangular_translation(self):
        selected = self.manager.resolve_selection("LP-02")
        region = box(2, 1, 6, 5)  # exact 4x4: shift +1,0
        before = self.manager.evaluate_drawing(selected, self.drawing, safe_region=region)
        self.assertEqual(before["containment"], "outside")
        self.assertNotIn("placement", before)
        refused = self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                                offsets=Offsets())
        self.assertEqual(refused["placement"]["status"], "outside")
        self.assertIsNone(refused["placement"]["candidateGeometry"])
        for offsets, expected in ((Offsets(), (1, 0)), (Offsets(anchor=(0.25, 0)), (0.75, 0))):
            for _ in range(2):
                with self.subTest(offsets=offsets):
                    result = self.manager.evaluate_drawing(
                        selected, self.drawing, safe_region=region, offsets=offsets,
                        allow_reposition=True)
                    proposal = result["placement"]
                    self.assertEqual(result["containment"], "outside")  # original Drawing
                    self.assertEqual(proposal["status"], "repositioned")
                    self.assertEqual(proposal["additionalOffsetMm"], expected)
                    self.assertEqual(proposal["inputOffsets"], offsets)
                    self.assertEqual(proposal["containment"], "valid")
                    self.assertTrue(proposal["candidateGeometry"].equals(box(2, 1, 6, 5)))
                    self.assertEqual(proposal["candidateGeometry"].area, 16)
                    self.assertFalse(result["productionAllowed"])
                    self.assertEqual(result["regionScope"], "experimental")
                    self.assertTrue(self.drawing.geometry.equals(box(1, 1, 5, 5)))
                    self.assertEqual(self.drawing.original_svg, self.source)
        default = self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                                allow_reposition=True)
        self.assertEqual(default["placement"]["additionalOffsetMm"], (1, 0))

    def test_T11_no_fit_irregular_uncertain_and_ineligible_do_not_propose_geometry(self):
        selected = self.manager.resolve_selection("LP-01")
        no_fit = self.manager.evaluate_drawing(selected, self.drawing, safe_region=box(2, 2, 5, 5),
                                               allow_reposition=True)
        self.assertEqual(no_fit["placement"]["status"], "no_fit")
        self.assertIsNone(no_fit["placement"]["candidateGeometry"])
        self.assertIsNone(no_fit["placement"]["additionalOffsetMm"])
        irregular = Polygon([(0, 0), (6, 0), (6, 6), (0, 6)],
                            holes=[[(2, 2), (3, 2), (3, 3), (2, 3)]])
        with self.assertRaises(GeometryError):
            self.manager.evaluate_drawing(selected, self.drawing, safe_region=irregular,
                                          allow_reposition=True)
        curve = import_svg('<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" '
                           'viewBox="0 0 12 9"><path d="M1 3 A2 1 0 0 1 5 3 Z"/></svg>')
        result = self.manager.evaluate_drawing(selected, curve, safe_region=box(1, 2, 5, 3),
                                               allow_reposition=True)
        self.assertEqual(result["containment"], "valid")
        self.assertEqual(result["topologyStatus"], "unverified")
        self.assertIsNone(result["totalBoundMm"])
        self.assertEqual(result["placement"]["status"], "uncertain")
        self.assertIsNone(result["placement"]["candidateGeometry"])
        for selection, region in ((selected, None),
                                  (self.manager.resolve_selection("LP-01", variant="homing"),
                                   box(0, 0, 6, 6))):
            result = self.manager.evaluate_drawing(selection, self.drawing, safe_region=region,
                                                   allow_reposition=True)
            self.assertIsNone(result["containment"])
            self.assertEqual(result["placement"]["status"], "not_evaluated")
            self.assertIsNone(result["placement"]["candidateGeometry"])
        self.assertEqual(self.drawing.original_svg, self.source)
        self.assertTrue(self.drawing.geometry.equals(box(1, 1, 5, 5)))

    def test_T11_collision_unresolved_never_returns_candidate_or_extra_offset(self):
        selected = self.manager.resolve_selection("LP-05")
        region = box(2, 1, 6, 5)
        obstacle = box(5.5, 2, 6, 3)  # intersects required final 4x4 region
        result = self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                               allow_reposition=True, obstacles=(obstacle,))
        self.assertEqual(result["containment"], "outside")
        self.assertEqual(result["placement"]["status"], "collision_unresolved")
        self.assertIsNone(result["placement"]["candidateGeometry"])
        self.assertIsNone(result["placement"]["additionalOffsetMm"])
        self.assertIsNone(result["placement"]["containment"])
        self.assertFalse(result["productionAllowed"])
        # Edge contact counts as collision under the existing conservative contract.
        touching = self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                                 allow_reposition=True,
                                                 obstacles=(box(6, 2, 7, 3),))
        self.assertEqual(touching["placement"]["status"], "collision_unresolved")
        self.assertIsNone(touching["placement"]["candidateGeometry"])
        with self.assertRaises(ValueError):
            self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                          offsets=Offsets(), obstacles=(obstacle,))
        self.assertTrue(self.drawing.geometry.equals(box(1, 1, 5, 5)))

    def test_T10_existing_manual_override_policy_is_preserved_without_mutating_offsets(self):
        offsets = Offsets(anchor=(0.25, 0.5), optical=(0.125, -0.25),
                          manual=(0.125, 0), geometric=(-0.25, 0))
        selected = self.manager.resolve_selection("LP-01")
        region = box(0, 0, 6, 6)
        result = self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                               offsets=offsets, manual_overrides_optical=True)
        proposal = result["placement"]
        self.assertEqual(proposal["status"], "valid")
        self.assertEqual(proposal["inputOffsets"], offsets)
        self.assertTrue(proposal["manualOverridesOptical"])
        # With the optical pair omitted, absolute sum is (+0.125,+0.5).
        self.assertTrue(proposal["candidateGeometry"].equals(box(1.125, 1.5, 5.125, 5.5)))
        self.assertTrue(self.drawing.geometry.equals(box(1, 1, 5, 5)))
        self.assertEqual(self.drawing.original_svg, self.source)

    def test_T11_invalid_placement_inputs_are_rejected_when_operation_is_applicable(self):
        selected = self.manager.resolve_selection("LP-01")
        region = box(0, 0, 6, 6)
        for options in ({"allow_reposition": "yes"},
                        {"manual_overrides_optical": True},
                        {"offsets": (0, 0)}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.manager.evaluate_drawing(selected, self.drawing, safe_region=region, **options)
        with self.assertRaises(GeometryError):
            self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                          offsets=Offsets(anchor=(float("nan"), 0)))
        with self.assertRaises(GeometryError):
            self.manager.evaluate_drawing(selected, self.drawing, safe_region=region,
                                          allow_reposition=True, obstacles=(Polygon(),))
        self.assertTrue(self.drawing.geometry.equals(box(1, 1, 5, 5)))
