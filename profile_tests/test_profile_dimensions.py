"""V2 acceptance: S-P dimensional identity and conservative region input."""
import json
from pathlib import Path
import unittest

from zks_profiles import ProfileManager


ROOT = Path(__file__).resolve().parents[1]


class ProfileDimensionsTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / "config-inicial.json").read_text(encoding="utf-8"))
        self.manager = ProfileManager(self.config["profiles"])

    def test_T02_nominal_reference_and_layout_pitch_are_independent(self):
        # LP-01.1 F01/F02/F03, C02/C03: family-level nominal or reference, not a mold measurement.
        expected = (
            ("LP-01", (17.5, 16.5, 4), (None, None), (18, 17), "Choc V1"),
            ("LP-02", (17.5, 16.5, 4), (None, None), (18, 17), "Choc V1"),
            ("LP-03", (None, None, 4.6), (18.3, 18.3), (19.05, 19.05), "MX cross"),
            ("LP-04", (None, None, 4.6), (18.3, 18.3), (19.05, 19.05), "MX cross"),
            ("LP-05", (None, None, 4.6), (18.3, 18.3), (19.05, 19.05), "MX cross"),
        )
        for profile, envelope, reference, typical_pitch, stem in expected:
            with self.subTest(profile=profile):
                first = self.manager.resolve_selection(profile)
                changed = self.manager.resolve_selection(profile, layout_pitch_mm=(20, 21))
                d = first["dimensions"]
                self.assertEqual(tuple(d[k]["value"] for k in ("xMm", "yMm", "zMm")), envelope)
                self.assertEqual(tuple(d[k]["value"] for k in ("referenceXMm", "referenceYMm")), reference)
                self.assertEqual(d["typicalPitchMm"]["value"], typical_pitch)
                self.assertEqual(d["typicalPitchMm"]["status"], "reference")
                self.assertIn("F03", d["typicalPitchMm"]["refs"])
                self.assertEqual(d["zMm"]["refs"], ("F02",))
                self.assertEqual(d["zMm"]["status"], "nominal")
                for key in ("xMm", "yMm"):
                    self.assertEqual(d[key]["status"], "nominal" if stem == "Choc V1" else "unverified")
                    self.assertEqual(d[key]["refs"], ("F01",) if stem == "Choc V1" else ())
                for key in ("referenceXMm", "referenceYMm"):
                    if stem == "MX cross":
                        self.assertEqual(d[key]["status"], "reference")
                        self.assertEqual(d[key]["refs"], ("C02", "C03"))
                self.assertTrue(all(v["scope"] for v in d.values()))
                self.assertEqual(first["stem"]["value"], stem)
                self.assertIsNone(first["layoutPitchMm"]["value"])
                self.assertEqual(changed["layoutPitchMm"]["value"], (20, 21))
                self.assertEqual(changed["layoutPitchMm"]["status"], "caller_provided")
                self.assertEqual(changed["dimensions"], d)
                self.assertIsNone(changed["mechanicalCompatibility"])
                self.assertIsNone(changed["mold"])
                self.assertIsNone(changed["revision"])
                self.assertEqual(self.manager.catalog()[profile]["dimensions"], d)
        for pitch in ((0, 17), (18, float("inf")), (18,), ("18", 17), (True, 17)):
            with self.subTest(pitch=pitch), self.assertRaises(ValueError):
                self.manager.resolve_selection("LP-01", layout_pitch_mm=pitch)

    def test_T03_variant_and_orientation_do_not_inherit_standard_dimensions(self):
        for profile, variant, units, status in (
            ("LP-01", "homing", 1, "informational"),
            ("LP-02", "1.5u-convex", 1.5, "informational"),
            ("LP-05", "2u-vertical", 2, "informational"),
            ("LP-03", "thumb-unspecified", None, "informational"),
            ("LP-04", "invented", None, "not_in_catalogue"),
        ):
            with self.subTest(profile=profile, variant=variant):
                selected = self.manager.resolve_selection(profile, variant=variant)
                self.assertEqual(selected["variantStatus"], status)
                self.assertFalse(selected["draftEligible"])
                self.assertEqual(selected["sizeU"]["value"], units)
                self.assertIsNone(selected["physicalOrientation"]["value"])
                for key in ("xMm", "yMm", "zMm", "referenceXMm", "referenceYMm"):
                    datum = selected["dimensions"][key]
                    self.assertIsNone(datum["value"])
                    self.assertEqual(datum["status"], "unverified")
                    self.assertEqual(datum["refs"], ())
                self.assertEqual(selected["evidence"]["editor"], "unverified")
                self.assertEqual(selected["evidence"]["physical"], "unverified")
        original = self.manager.resolve_selection("LP-01")
        oriented = self.manager.resolve_selection("LP-01", physical_orientation="quarter-turn")
        self.assertEqual(original["sizeU"]["value"], 1)
        self.assertEqual(original["physicalOrientation"], {
            "value": None, "status": "unverified", "refs": (), "scope": "physical_mounting",
        })
        self.assertEqual(oriented["physicalOrientation"], {
            "value": "quarter-turn", "status": "caller_provided", "refs": ("caller",),
            "scope": "physical_mounting",
        })
        self.assertEqual(oriented["dimensions"], original["dimensions"])
        self.assertIsNone(oriented["mechanicalCompatibility"])

    def test_T05_unknown_regions_and_limits_never_fall_back_to_provisional_values(self):
        from zks_geometry import import_svg

        drawing = import_svg((ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8"))
        for profile in ("LP-01", "LP-02", "LP-03", "LP-04", "LP-05"):
            for variant in ("1u-standard", "homing", "2u-vertical", "invented"):
                with self.subTest(profile=profile, variant=variant):
                    selected = self.manager.resolve_selection(profile, variant=variant)
                    for key in ("topProjectedMm", "topRadiiMm", "drawingAreaMm", "safeRegionMm",
                                "marginMm", "minStrokeMm", "minGapMm", "resolutionMm",
                                "registrationToleranceMm", "repeatabilityMm"):
                        self.assertIn(key, selected)
                        self.assertIsNone(selected[key])
                    self.assertEqual(selected["calibrationStatus"], "unverified")
                    self.assertEqual(selected["regionScope"], "absent")
                    self.assertIsNone(selected["containment"])
                    result = self.manager.evaluate_drawing(selected, drawing)
                    self.assertIsNone(result["containment"])
                    self.assertEqual(result["regionScope"], "absent")
                    self.assertEqual(result["calibrationStatus"], "unverified")
                    self.assertFalse(result["productionAllowed"])

    def test_T20_reject_invalid_region_and_nonadmitted_svg_without_fallback(self):
        from shapely.geometry import Polygon, LineString, Point, box
        from zks_geometry import GeometryError, assess_containment, import_svg

        drawing = import_svg((ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8"))
        selected = self.manager.resolve_selection("LP-01")
        invalid_regions = (Polygon(), Polygon([(0, 0), (2, 2), (0, 2), (2, 0)]),
                           LineString([(0, 0), (6, 6)]), Point(0, 0), "12x12")
        for region in invalid_regions:
            with self.subTest(region=str(region)):
                with self.assertRaises(GeometryError):
                    assess_containment(drawing, region)  # existing S-G behavior
                with self.assertRaises(GeometryError):
                    self.manager.evaluate_drawing(selected, drawing, safe_region=region)
        bad_svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="6mm" height="6mm">'
                   '<path fill="red" d="M1 1h4v4h-4Z"/></svg>')
        with self.assertRaises(GeometryError):
            import_svg(bad_svg)
        with self.assertRaises(GeometryError):
            self.manager.evaluate_drawing(selected, bad_svg)
        with self.assertRaises(GeometryError):
            self.manager.evaluate_drawing(selected, drawing.geometry)
        # No fallback for inconsistent or incomplete combination identity.
        for inconsistent in ({"profileId": "LP-03"}, dict(selected, profile="LPF"),
                             dict(selected, process="shine-through"), dict(selected, profileId="PFF")):
            with self.subTest(selection=inconsistent), self.assertRaises(ValueError):
                self.manager.evaluate_drawing(inconsistent, drawing)
        # V3 supersedes V2's intentional NotImplementedError for a valid explicit region.
        accepted = self.manager.evaluate_drawing(selected, drawing, safe_region=box(0, 0, 6, 6))
        self.assertEqual(accepted["containment"], "valid")
        self.assertEqual(accepted["regionScope"], "experimental")
        self.assertFalse(accepted["productionAllowed"])
        self.assertIsNone(self.manager.resolve_selection("LP-01")["safeRegionMm"])

    def test_T21_historical_provisionals_and_design_values_remain_separate(self):
        # Literal 5f configuration, not a value derived from the selected profile.
        original = (ROOT / "config-inicial.json").read_bytes()
        self.assertEqual(self.config["provisional"], {
            "testAreaMm": [12, 12], "marginMm": 0.5, "geometryToleranceMm": 0.001,
            "weightRatios": {"primary": 1.1, "secondary": 0.85, "icon": 1, "modifier": 1},
        })
        self.assertEqual(self.config["iconMaster"], {
            "widthMm": 6, "heightMm": 6, "viewBox": [0, 0, 24, 24],
            "nominalArtBox": [2, 2, 20, 20],
        })
        self.assertEqual(self.config["sizes"], {
            "S": {"capHeightMm": 2.5, "iconCanvasMm": 4},
            "M": {"capHeightMm": 3.5, "iconCanvasMm": 6},
            "L": {"capHeightMm": 5, "iconCanvasMm": 8},
        })
        self.assertEqual(self.config["weightsMm"], {
            "Thin": 0.2, "Light": 0.3, "Regular": 0.4, "Medium": 0.5, "Bold": 0.6,
        })
        for profile in ("LP-01", "LP-05", "LP-01", "LP-03"):
            selected = self.manager.resolve_selection(profile)
            for key in ("drawingAreaMm", "safeRegionMm", "marginMm", "minStrokeMm", "minGapMm"):
                self.assertIsNone(selected[key])
            self.assertNotIn("provisional", selected)
            self.assertNotIn("geometryToleranceMm", selected)
        self.assertEqual(self.config, json.loads(original))
        self.assertEqual((ROOT / "config-inicial.json").read_bytes(), original)
