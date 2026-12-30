"""Closure findings via the existing S-P selection seam; synthetic evidence only."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest

from zks_profiles import ProfileManager

ROOT = Path(__file__).resolve().parents[1]


class ProfileClosureTests(unittest.TestCase):
    def setUp(self):
        self.manager = ProfileManager(json.loads(
            (ROOT / "config-inicial.json").read_text(encoding="utf-8"))["profiles"])
        self.svg = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
        self.optical = dict(sourceSvg=self.svg, intent="monochrome", led="north",
                            polarity="positive", confirmMask=True)
        self.context = dict(provider="synthetic-A", channel="custom", material="ABS",
                            mold="m1", revision="r1", editor="synthetic-editor",
                            editorVersion="v1", editorConfiguration="cfg1", markingMethod="laser")
        identity = dict(self.context, profileId="LP-02", profile="MBK", process="shine-through",
                        variant="1u-standard", surface="top", orientation="normal",
                        layoutPitchMm=None, sourceSha256=sha256(self.svg.encode("utf-8")).hexdigest(),
                        led="north", polarity="positive", intent="monochrome", confirmMask=True)
        self.history = [dict(context=identity, status="accepted", method="editor",
                             observation="synthetic observation", source="synthetic fixture",
                             date="2026-12-30")]

    def resolve(self, **kwargs):
        args = dict(physical_orientation="normal", optical=self.optical,
                    evidence_context=self.context, evidence_history=self.history)
        args.update(kwargs)
        return self.manager.resolve_selection("LP-02", **args)

    def test_T17_F01_marking_method_is_independent_and_not_inherited_from_stock(self):
        # LP-01.1 §2: stock methods only, no extrapolation to custom.
        expected = {"LP-01": ("dye-sub", ("F01", "F05", "F12")),
                    "LP-02": ("laser", ("F01", "F06")),
                    "LP-03": (None, ()), "LP-04": (None, ()),
                    "LP-05": ("laser", ("F07", "F08"))}
        for profile, (method, refs) in expected.items():
            with self.subTest(profile=profile):
                selected = self.manager.resolve_selection(profile)
                self.assertEqual(selected["stockMarkingMethod"]["value"], method)
                self.assertEqual(selected["stockMarkingMethod"]["refs"], refs)
                self.assertEqual(selected["stockMarkingMethod"]["scope"], "stock_catalogue")
                self.assertIsNone(selected["markingMethod"]["value"])
        exact = self.resolve()
        self.assertEqual(exact["process"], "shine-through")
        self.assertEqual(exact["optical"]["mode"], "transmissive_mask")
        self.assertEqual(exact["markingMethod"]["value"], "laser")
        self.assertEqual(exact["markingMethod"]["status"], "caller_provided")
        self.assertEqual(exact["digitalEvidence"]["status"], "accepted")
        for method in (None, "different-technique"):
            changed = self.resolve(evidence_context=dict(self.context, markingMethod=method))
            self.assertEqual(changed["digitalEvidence"]["status"], "unverified")
            self.assertEqual(changed["digitalEvidence"]["history"], self.history)
            self.assertEqual(changed["optical"]["mode"], "transmissive_mask")
            self.assertFalse(changed["productionAllowed"])
        legacy = deepcopy(self.history)
        del legacy[0]["context"]["markingMethod"]
        no_method = dict(self.context)
        del no_method["markingMethod"]
        result = self.resolve(evidence_context=no_method, evidence_history=legacy)
        self.assertEqual(result["digitalEvidence"]["status"], "unverified")
        self.assertEqual(result["digitalEvidence"]["history"], legacy)
        self.assertIsNone(result["markingMethod"]["value"])

    def test_T17_F01_fixed_technique_combinations_do_not_borrow_other_methods(self):
        for profile, family, process, method, wrong in (
                ("LP-01", "MBK", "dye-sub", "dye-sub", "laser"),
                ("LP-03", "LPF", "dye-sub", "dye-sub", "laser"),
                ("LP-04", "LPF", "laser-opaque", "laser", "dye-sub")):
            for declared, expected in ((method, "accepted"), (wrong, "unverified")):
                with self.subTest(profile=profile, declared=declared):
                    optical = dict(self.optical, confirmMask=profile == "LP-04")
                    context = dict(self.context, markingMethod=declared)
                    record = dict(self.history[0], context=dict(self.history[0]["context"],
                        profileId=profile, profile=family, process=process,
                        confirmMask=profile == "LP-04", markingMethod=declared))
                    result = self.manager.resolve_selection(profile, physical_orientation="normal",
                        optical=optical, evidence_context=context, evidence_history=[record])
                    self.assertEqual(result["digitalEvidence"]["status"], expected)
                    self.assertEqual(result["digitalEvidence"]["history"], [record])
                    self.assertFalse(result["productionAllowed"])

    def test_T17_F02_matching_unknown_identity_never_applies(self):
        for field, value, options in (
                ("provider", "not confirmed", {}),
                ("provider", " NO_CONFIRMADO ", {}),
                ("revision", "not specified", {}),
                ("markingMethod", "desconocido", {}),
                ("orientation", "desconocida", {"physical_orientation": "desconocida"}),
                ("variant", "thumb-unspecified", {"variant": "thumb-unspecified"}),
                ("surface", "invented", {"surface": "invented"}),
                ("channel", "invented", {})):
            with self.subTest(field=field, value=value):
                context = dict(self.context)
                if field in context:
                    context[field] = value
                history = [dict(self.history[0], context=dict(self.history[0]["context"], **{field: value}))]
                original = deepcopy(history)
                result = self.resolve(evidence_context=context, evidence_history=history, **options)
                self.assertEqual(result["digitalEvidence"]["status"], "unverified")
                self.assertEqual(result["digitalEvidence"]["applicable"], [])
                self.assertEqual(result["digitalEvidence"]["history"], original)
                self.assertEqual(history, original)
                self.assertEqual(result["evidence"]["physical"], "unverified")
                self.assertFalse(result["productionAllowed"])
        # A known exact variant can hold an informational observation without draft eligibility.
        record = dict(self.history[0], context=dict(self.history[0]["context"], variant="homing"))
        known = self.resolve(variant="homing", evidence_history=[record])
        self.assertEqual(known["digitalEvidence"]["status"], "accepted")
        self.assertFalse(known["draftEligible"])
        self.assertEqual(known["calibrationStatus"], "unverified")

    def test_T18_F03_metric_scale_requires_explicit_provenance_not_zoom(self):
        for scale in (
                {"unit": "mm", "length": 4, "reference": "zoom 200%"},
                {"unit": "mm", "length": 4, "reference": "zoom 200%", "kind": "metric_artifact"},
                {"unit": "mm", "length": 4, "reference": "200%", "kind": "editor_dimension"},
                {"unit": "mm", "length": 6, "reference": "synthetic ruler"},
                {"unit": "mm", "length": 6, "reference": "synthetic ruler", "kind": "zoom"}):
            with self.subTest(scale=scale):
                record = dict(self.history[0], method="screenshot", scaleReference=scale,
                              measurementMm=4)
                result = self.resolve(evidence_history=[record])["digitalEvidence"]
                self.assertEqual(result["status"], "relative")
                self.assertIsNone(result["applicable"][0]["measurementMm"])
                self.assertEqual(result["history"], [record])
        for kind, reference in (("metric_artifact", "synthetic ruler"),
                                ("editor_dimension", "synthetic editor millimetre readout")):
            scale = dict(schemaVersion=2, unit="mm", reference=reference, kind=kind,
                         observationSource=self.history[0]["source"], targetId="art-width")
            if kind == "metric_artifact":
                scale.update(artifactId="ruler-01", featureId="span-6mm", referenceLengthMm=6,
                             referenceSpanPx=180, targetSpanPx=120)
            else:
                scale.update(editorFieldId="reported-width-mm", reportedValueMm=4)
            record = dict(self.history[0], method="screenshot", scaleReference=scale, measurementMm=4)
            selected = self.resolve(evidence_history=[record])
            self.assertEqual(selected["digitalEvidence"]["status"], "accepted")
            self.assertEqual(selected["digitalEvidence"]["applicable"][0]["measurementMm"], 4)
            self.assertEqual(selected["calibrationStatus"], "unverified")
            self.assertIsNone(selected["minStrokeMm"])
            self.assertFalse(selected["productionAllowed"])
        rejection = dict(self.history[0], status="rejected", method="screenshot",
                         scaleReference={"unit": "mm", "length": 4, "reference": "zoom 200%"},
                         measurementMm=4)
        result = self.resolve(evidence_history=[rejection])["digitalEvidence"]
        self.assertEqual(result["status"], "rejected")
        self.assertIsNone(result["applicable"][0]["measurementMm"])
        self.assertEqual(result["history"], [rejection])

    def test_T17_T19_F01_F02_integration_with_containment_and_placement(self):
        from shapely.geometry import box
        from zks_geometry import import_svg, Offsets

        selected = self.resolve()
        drawing = import_svg(self.svg)
        result = self.manager.evaluate_drawing(selected, drawing, safe_region=box(2, 1, 6, 5),
                                                offsets=Offsets(), allow_reposition=True)
        self.assertEqual(result["containment"], "outside")
        self.assertEqual(result["placement"]["status"], "repositioned")
        self.assertEqual(result["placement"]["additionalOffsetMm"], (1, 0))
        self.assertEqual(result["digitalEvidence"]["status"], "accepted")
        self.assertEqual(result["markingMethod"]["value"], "laser")
        self.assertEqual(result["optical"]["mode"], "transmissive_mask")
        self.assertFalse(result["productionAllowed"])
        self.assertEqual(result["calibrationStatus"], "unverified")
        self.assertEqual(drawing.original_svg, self.svg)
        selected["digitalEvidence"]["context"]["markingMethod"] = "dye-sub"
        stale = self.manager.evaluate_drawing(selected, drawing, safe_region=box(0, 0, 6, 6))
        self.assertEqual(stale["containment"], "valid")
        self.assertEqual(stale["digitalEvidence"]["status"], "unverified")
        self.assertEqual(stale["markingMethod"]["value"], "dye-sub")
        self.assertEqual(stale["digitalEvidence"]["history"], self.history)
        self.assertFalse(stale["productionAllowed"])

    def test_T17_F01_optical_labels_are_not_marking_techniques(self):
        for method in ("shine-through", "transmissive_mask", "opaque_art", "unknown method"):
            with self.subTest(method=method):
                history = [dict(self.history[0], context=dict(self.history[0]["context"], markingMethod=method))]
                result = self.resolve(evidence_context=dict(self.context, markingMethod=method),
                                      evidence_history=history)
                self.assertEqual(result["digitalEvidence"]["status"], "unverified")
                self.assertIsNone(result["markingMethod"]["value"])
                self.assertEqual(result["digitalEvidence"]["history"], history)
        # Recognized alternate technique: independent identity only, not a capability assertion.
        history = [dict(self.history[0], context=dict(self.history[0]["context"], markingMethod="dye-sub"))]
        result = self.resolve(evidence_context=dict(self.context, markingMethod="dye-sub"),
                              evidence_history=history)
        self.assertEqual(result["digitalEvidence"]["status"], "accepted")
        self.assertEqual(result["optical"]["mode"], "transmissive_mask")
        self.assertFalse(result["productionAllowed"])

    def test_T17_F02_explicit_unknown_markers_do_not_establish_identity(self):
        for provider in ("sin confirmar", "no consta", "not known", "?", "N/D",
                         "n.d.", "not available", "—", "sin datos", "no disponible",
                         "unknown provider", "unconfirmed", "por confirmar", "not applicable", "no aplica"):
            with self.subTest(provider=provider):
                history = [dict(self.history[0], context=dict(self.history[0]["context"], provider=provider))]
                result = self.resolve(evidence_context=dict(self.context, provider=provider),
                                      evidence_history=history)["digitalEvidence"]
                self.assertEqual(result["status"], "unverified")
                self.assertEqual(result["applicable"], [])
                self.assertEqual(result["history"], history)

    def test_T18_F03_typed_nonmetric_screen_references_remain_relative(self):
        for reference in ("400 px", "400px", "400 pixels", "200 percent",
                          "escala de pantalla 2x", "magnificación 2x", "aumento 2x",
                          "SVG nominal 4 mm", "200 per cent", "2x magnified"):
            for kind in ("metric_artifact", "editor_dimension"):
                with self.subTest(reference=reference, kind=kind):
                    record = dict(self.history[0], method="screenshot", measurementMm=4,
                                  scaleReference=dict(unit="mm", length=4, reference=reference, kind=kind))
                    result = self.resolve(evidence_history=[record])["digitalEvidence"]
                    self.assertEqual(result["status"], "relative")
                    self.assertIsNone(result["applicable"][0]["measurementMm"])
                    self.assertEqual(result["history"], [record])
        record = dict(self.history[0], method="screenshot", measurementMm=4,
                      observation="zoom 200%", scaleReference=dict(schemaVersion=2, unit="mm",
                      reference="CAL-01 reference ruler", kind="metric_artifact",
                      observationSource=self.history[0]["source"], targetId="art-width",
                      artifactId="ruler-01", featureId="span-6mm", referenceLengthMm=6,
                      referenceSpanPx=180, targetSpanPx=120))
        result = self.resolve(evidence_history=[record])["digitalEvidence"]
        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["applicable"][0]["measurementMm"], 4)
