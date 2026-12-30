"""V3 integration at S-P and CAL characterizations at S-G."""
import json
from pathlib import Path
import unittest

from shapely.geometry import Point, Polygon, box
from zks_geometry import assess_containment, import_svg
from zks_profiles import ProfileManager


ROOT = Path(__file__).resolve().parents[1]


def calibration(name):
    return import_svg((ROOT / "calibracion" / (name + ".svg")).read_text(encoding="utf-8"))


def arc_drawing(path):
    return import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" '
                      f'viewBox="0 0 12 9"><path d="{path}"/></svg>')


class ProfileContainmentTests(unittest.TestCase):
    def setUp(self):
        config = json.loads((ROOT / "config-inicial.json").read_text(encoding="utf-8"))
        self.manager = ProfileManager(config["profiles"])

    def test_T06_containment_is_limited_to_explicit_experimental_region(self):
        drawing = calibration("CAL-01")
        source = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
        region = box(0, 0, 6, 6)
        self.assertEqual(assess_containment(drawing, region), "valid")
        for profile in ("LP-01", "LP-02", "LP-03", "LP-04", "LP-05"):
            with self.subTest(profile=profile):
                selection = self.manager.resolve_selection(profile)
                snapshot = self.manager.resolve_selection(profile)
                result = self.manager.evaluate_drawing(selection, drawing, safe_region=region)
                self.assertEqual(result["containment"], "valid")
                self.assertEqual(result["regionScope"], "experimental")
                self.assertTrue(result["evaluatedRegion"].equals(region))
                self.assertEqual(result["calibrationStatus"], "unverified")
                self.assertFalse(result["productionAllowed"])
                self.assertEqual(selection, snapshot)
                self.assertEqual(self.manager.resolve_selection(profile), snapshot)
                self.assertIsNone(selection["safeRegionMm"])
                self.assertIsNone(selection["containment"])
                self.assertEqual(drawing.original_svg, source)
                self.assertEqual(drawing.bounds_mm, (1, 1, 5, 5))
                self.assertEqual(drawing.area_mm2, 16)

    def test_T06_out_of_scope_selection_is_not_evaluated(self):
        from zks_geometry import GeometryError

        drawing = calibration("CAL-01")
        region = box(0, 0, 6, 6)
        for profile, variant, surface in (
            ("LP-01", "homing", "top"), ("LP-05", "2u-vertical", "top"),
            ("LP-03", "invented", "top"), ("LP-04", "1u-standard", "side"),
        ):
            with self.subTest(profile=profile, variant=variant, surface=surface):
                selection = self.manager.resolve_selection(profile, variant=variant, surface=surface)
                result = self.manager.evaluate_drawing(selection, drawing, safe_region=region)
                self.assertIsNone(result["containment"])
                self.assertIsNone(result["evaluatedRegion"])
                self.assertEqual(result["evaluationReason"], "selection_ineligible")
                self.assertFalse(result["productionAllowed"])
                with self.assertRaises(GeometryError):
                    self.manager.evaluate_drawing(selection, drawing, safe_region=Polygon())
                with self.assertRaises(ValueError):
                    self.manager.evaluate_drawing(dict(selection, draftEligible=True), drawing,
                                                  safe_region=region)
        selection = self.manager.resolve_selection("LP-01")
        incomplete = dict(selection)
        del incomplete["variant"]
        with self.assertRaises(ValueError):
            self.manager.evaluate_drawing(incomplete, drawing, safe_region=region)
        absent = self.manager.evaluate_drawing(selection, drawing)
        self.assertIsNone(absent["containment"])
        self.assertIsNone(absent["evaluatedRegion"])
        self.assertEqual(absent["regionScope"], "absent")
        self.assertEqual(absent["evaluationReason"], "region_absent")

    def test_T07_too_small_rectangle_is_outside_without_modifying_master(self):
        drawing = calibration("CAL-01")
        source = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
        region = box(2, 2, 5, 5)  # width and height 3 < legend's 4
        self.assertEqual(assess_containment(drawing, region), "outside")
        result = self.manager.evaluate_drawing(self.manager.resolve_selection("LP-01"),
                                               drawing, safe_region=region)
        self.assertEqual(result["containment"], "outside")
        self.assertEqual(result["regionScope"], "experimental")
        self.assertTrue(result["evaluatedRegion"].equals(region))
        self.assertFalse(result["productionAllowed"])
        self.assertEqual(drawing.original_svg, source)
        self.assertEqual(drawing.bounds_mm, (1, 1, 5, 5))
        self.assertEqual(drawing.area_mm2, 16)

    def test_T08_hypothetical_exclusion_is_not_replaced_by_bounding_box(self):
        drawing = calibration("CAL-01")
        region = Polygon([(0, 0), (6, 0), (6, 6), (0, 6)],
                         holes=[[(2, 2), (3, 2), (3, 3), (2, 3)]])
        witness = Point(2.5, 2.5)
        self.assertTrue(drawing.geometry.contains(witness))
        self.assertFalse(region.covers(witness))
        self.assertEqual(assess_containment(drawing, region), "outside")
        result = self.manager.evaluate_drawing(self.manager.resolve_selection("LP-05"),
                                               drawing, safe_region=region)
        self.assertEqual(result["containment"], "outside")
        self.assertEqual(result["regionScope"], "experimental")
        self.assertTrue(result["evaluatedRegion"].equals(region))
        self.assertFalse(result["productionAllowed"])

    def test_T09_exact_boundary_contact_does_not_grant_overflow_tolerance(self):
        drawing = calibration("CAL-03")
        self.assertEqual(drawing.bounds_mm, (0, 0, 6, 6))
        self.assertEqual(assess_containment(drawing, box(0, 0, 6, 6)), "valid")
        self.assertEqual(assess_containment(drawing, box(0.001, 0, 6, 6)), "outside")

    def test_T12_uncertain_master_not_replaced_by_approximately_contained_geos_geometry(self):
        drawing = arc_drawing("M1 3 A2 1 0 0 1 5 3 L5 5 L1 5 Z")
        region = box(-10, -10, 10, 10)
        self.assertTrue(region.covers(drawing.geometry))
        self.assertEqual(drawing.topology_status, "unverified")
        self.assertIsNone(drawing.analysis_error.total_bound_mm)
        self.assertEqual(assess_containment(drawing, region), "uncertain")
        result = self.manager.evaluate_drawing(self.manager.resolve_selection("LP-01"),
                                               drawing, safe_region=region)
        self.assertEqual(result["containment"], "uncertain")
        self.assertEqual(result["topologyStatus"], "unverified")
        self.assertIsNone(result["totalBoundMm"])
        self.assertEqual(result["regionScope"], "experimental")
        self.assertFalse(result["productionAllowed"])

    def test_T13_calibration_holes_preserve_area_and_containment(self):
        for name in ("CAL-06a", "CAL-06b"):
            with self.subTest(name=name):
                drawing = calibration(name)
                self.assertEqual(drawing.bounds_mm, (1, 1, 5, 5))
                self.assertEqual(drawing.area_mm2, 12)  # 16 - 4
                self.assertFalse(drawing.geometry.covers(Point(3, 3)))
                self.assertTrue(drawing.geometry.covers(Point(1.5, 1.5)))
                self.assertEqual(assess_containment(drawing, box(0, 0, 6, 6)), "valid")

    def test_T14_calibration_transform_and_units_keep_nominal_position(self):
        for name in ("CAL-07a", "CAL-07b", "CAL-01"):
            with self.subTest(name=name):
                drawing = calibration(name)
                self.assertEqual(drawing.canvas_mm, (6, 6))
                self.assertEqual(drawing.bounds_mm, (1, 1, 5, 5))
                self.assertEqual(drawing.area_mm2, 16)
        drawing = calibration("CAL-08")
        # Independent literal px -> mm conversion; 0.001 mm is digital, not fabrication tolerance.
        expected_canvas = 22.6771653543 * 25.4 / 96
        self.assertNotEqual(expected_canvas, 6)
        for coordinate in drawing.canvas_mm:
            self.assertAlmostEqual(coordinate, expected_canvas, delta=0.001)
        for actual, nominal in zip(drawing.bounds_mm, (1, 1, 5, 5)):
            self.assertAlmostEqual(actual, nominal, delta=0.001)
        self.assertAlmostEqual(drawing.area_mm2, 16 * (expected_canvas / 6)**2, places=6)

    def test_T24_master_containment_and_correspondence_remain_independent(self):
        from fractions import Fraction

        drawing = arc_drawing("M1 3 A2 1 0 0 1 5 3 Z")
        selection = self.manager.resolve_selection("LP-05")
        source = drawing.original_svg
        region = box(1, 2, 5, 3)  # upper half ellipse, center (3,3), radii (2,1)
        self.assertEqual(assess_containment(drawing, region), "valid")
        self.assertEqual(drawing.topology_status, "unverified")
        self.assertIsNone(drawing.analysis_error.total_bound_mm)
        result = self.manager.evaluate_drawing(selection, drawing, safe_region=region)
        self.assertEqual(result["containment"], "valid")
        self.assertEqual(result["topologyStatus"], "unverified")
        self.assertIsNone(result["totalBoundMm"])
        self.assertFalse(result["productionAllowed"])
        self.assertEqual(drawing.original_svg, source)
        # Existing 5f certified affine fixture: convey the exact existing bound, not a new one.
        certified = import_svg('<svg xmlns="http://www.w3.org/2000/svg" width="6mm" height="6mm" '
                               'viewBox="0 0 6 6" ><path transform="rotate(15 3 3)" '
                               'd="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/></svg>')
        self.assertEqual(certified.topology_status, "certified")
        bound = certified.analysis_error.total_bound_mm
        self.assertTrue(0 < bound <= Fraction(1, 1000))
        result = self.manager.evaluate_drawing(selection, certified, safe_region=box(-10, -10, 10, 10))
        self.assertEqual(result["topologyStatus"], "certified")
        self.assertEqual(result["totalBoundMm"], bound)
        self.assertIsInstance(result["totalBoundMm"], Fraction)
        self.assertEqual(result["containment"], "valid")
        self.assertFalse(result["productionAllowed"])
        absent = self.manager.evaluate_drawing(selection, certified)
        self.assertIsNone(absent["containment"])
        self.assertEqual(absent["topologyStatus"], "certified")
        self.assertEqual(absent["totalBoundMm"], bound)
