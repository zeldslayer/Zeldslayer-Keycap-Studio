"""V5 behavior through the already ratified Profile Manager seam S-P."""
import hashlib
import json
from pathlib import Path
import unittest

from shapely.geometry import box
from zks_geometry import import_svg, GeometryError
from zks_profiles import ProfileManager

ROOT = Path(__file__).resolve().parents[1]


class ProfileOpticsTests(unittest.TestCase):
    def setUp(self):
        self.manager = ProfileManager(json.loads(
            (ROOT / "config-inicial.json").read_text(encoding="utf-8"))["profiles"])
        self.color = (ROOT / "calibracion/CAL-09.svg").read_text(encoding="utf-8")
        self.mono = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")

    def test_T15_multicolor_intent_and_master_are_retained_without_conversion(self):
        original = (ROOT / "calibracion/CAL-09.svg").read_bytes()
        for profile, mode in (("LP-01", "opaque_art"), ("LP-03", "opaque_art"),
                              ("LP-02", "transmissive_mask"), ("LP-04", "opaque_mask"),
                              ("LP-05", "transmissive_mask")):
            with self.subTest(profile=profile):
                selected = self.manager.resolve_selection(profile, optical={
                    "sourceSvg": self.color, "intent": "multicolor"})
                optical = selected["optical"]
                self.assertEqual(optical["mode"], mode)
                self.assertEqual(optical["sourceSvg"], self.color)
                self.assertEqual(optical["intent"], "multicolor")
                self.assertEqual(optical["maskDecisionRequired"], mode != "opaque_art")
                self.assertFalse(optical["localMulticolorRender"])
                self.assertEqual(selected["calibrationStatus"], "unverified")
                self.assertFalse(selected["productionAllowed"])
                with self.assertRaises(GeometryError):
                    import_svg(optical["sourceSvg"])
        self.assertEqual((ROOT / "calibracion/CAL-09.svg").read_bytes(), original)
        with self.assertRaises(ValueError):
            self.manager.resolve_selection("LP-02", optical={
                "sourceSvg": self.color, "intent": "multicolor", "confirmMask": True})
        selected = self.manager.resolve_selection("LP-02", optical={
            "sourceSvg": self.mono, "intent": "monochrome", "confirmMask": True})
        self.assertFalse(selected["optical"]["maskDecisionRequired"])
        self.assertEqual(selected["optical"]["sourceSvg"], self.mono)

    def test_T16_LED_and_polarity_are_metadata_not_physical_predictions(self):
        for led in ("north", "south", "neutral", "manual", None):
            with self.subTest(led=led):
                selected = self.manager.resolve_selection("LP-05", optical={
                    "sourceSvg": self.mono, "intent": "monochrome", "led": led,
                    "polarity": None})
                optical = selected["optical"]
                self.assertEqual(optical["led"], led)
                self.assertIsNone(optical["polarity"])
                self.assertEqual(optical["polarityStatus"], "unverified")
                self.assertIsNone(optical["lightDistribution"])
                self.assertIsNone(selected["mechanicalCompatibility"])
                self.assertEqual(optical["sourceSvg"], self.mono)
        selected = self.manager.resolve_selection("LP-02", optical={
            "sourceSvg": self.mono, "intent": "monochrome", "led": "north",
            "polarity": "positive", "confirmMask": True})
        self.assertEqual(selected["optical"]["polarityStatus"], "caller_provided")
        self.assertEqual(selected["optical"]["sourceSvg"], self.mono)
        with self.assertRaises(ValueError):
            self.manager.resolve_selection("LP-05", optical={
                "sourceSvg": self.mono, "intent": "monochrome", "led": "automatic"})

    def _digital_fixture(self):
        # Synthetic provenance and literal context, NOT observations of a supplier.
        optical = {"sourceSvg": self.mono, "intent": "monochrome",
                   "led": "north", "polarity": "positive", "confirmMask": True}
        context = {"provider": "synthetic-A", "channel": "custom", "material": "ABS",
                   "mold": "mold-A", "revision": "r1", "editor": "synthetic-editor",
                   "editorVersion": "v1", "editorConfiguration": "settings-A",
                   "markingMethod": "laser"}
        identity = dict(context, profileId="LP-02", profile="MBK", process="shine-through",
                        variant="1u-standard", surface="top", orientation="normal",
                        led="north", polarity="positive", intent="monochrome", confirmMask=True,
                        sourceSha256=hashlib.sha256(self.mono.encode("utf-8")).hexdigest(),
                        layoutPitchMm=None)
        history = [{"context": identity, "status": "accepted", "method": "editor",
                    "observation": "synthetic acceptance", "source": "test fixture",
                    "date": "2026-12-29"}]
        return optical, context, history

    def test_T17_evidence_applies_only_to_exact_context_and_history_is_preserved(self):
        from copy import deepcopy
        optical, context, history = self._digital_fixture()
        original = deepcopy(history)
        def resolve(profile="LP-02", **overrides):
            args = dict(physical_orientation="normal", optical=optical,
                        evidence_context=context, evidence_history=history)
            args.update(overrides)
            return self.manager.resolve_selection(profile, **args)
        exact = resolve()
        self.assertEqual(exact["digitalEvidence"]["status"], "accepted")
        self.assertEqual(exact["digitalEvidence"]["applicable"], history)
        self.assertEqual(exact["evidence"]["physical"], "unverified")
        self.assertEqual(exact["evidence"]["custom"], "listed")
        self.assertEqual(exact["calibrationStatus"], "unverified")
        for key in context:
            for value in ("different", None, "unknown"):
                with self.subTest(key=key, value=value):
                    changed = resolve(evidence_context=dict(context, **{key: value}))
                    self.assertEqual(changed["digitalEvidence"]["status"], "unverified")
                    self.assertEqual(changed["digitalEvidence"]["applicable"], [])
                    self.assertEqual(changed["digitalEvidence"]["history"], original)
        for options in ({"physical_orientation": "quarter-turn"},
                        {"physical_orientation": None}, {"variant": "homing"},
                        {"surface": "side"}, {"layout_pitch_mm": (18, 17)},
                        {"optical": dict(optical, polarity=None)},
                        {"optical": dict(optical, led="south")},
                        {"optical": dict(optical, sourceSvg=self.mono + "\n")}):
            with self.subTest(options=options.keys()):
                self.assertEqual(resolve(**options)["digitalEvidence"]["status"], "unverified")
        self.assertEqual(resolve("LP-05")["digitalEvidence"]["status"], "unverified")
        self.assertEqual(resolve("LP-04")["digitalEvidence"]["status"], "unverified")
        self.assertEqual(resolve("LP-01", optical=dict(optical, confirmMask=False))
                         ["digitalEvidence"]["status"], "unverified")
        exact["digitalEvidence"]["history"][0]["context"]["material"] = "modified"
        self.assertEqual(history, original)
        self.assertEqual(resolve()["digitalEvidence"]["status"], "accepted")
        incomplete = deepcopy(history)
        incomplete[0]["context"]["provider"] = None
        self.assertEqual(resolve(evidence_context=dict(context, provider=None),
                                 evidence_history=incomplete)["digitalEvidence"]["status"], "unverified")

    def test_T18_unscaled_screenshot_and_rejection_are_contextual_not_metric(self):
        from copy import deepcopy
        optical, context, history = self._digital_fixture()
        screenshot = deepcopy(history[0])
        screenshot.update(method="screenshot", observation="visible relative proportions",
                          measurementMm=4, scaleReference=None)
        def resolve(records, ctx=context):
            return self.manager.resolve_selection(
                "LP-02", physical_orientation="normal", optical=optical,
                evidence_context=ctx, evidence_history=records)
        observed = resolve([screenshot])
        digital = observed["digitalEvidence"]
        self.assertEqual(digital["status"], "relative")
        self.assertIsNone(digital["applicable"][0]["measurementMm"])
        self.assertEqual(digital["history"], [screenshot])
        self.assertIsNone(observed["minStrokeMm"])
        self.assertIsNone(observed["minGapMm"])
        self.assertIsNone(observed["registrationToleranceMm"])
        self.assertEqual(observed["evidence"]["physical"], "unverified")
        rejection = dict(screenshot, status="rejected", observation="synthetic import error")
        self.assertEqual(resolve([rejection])["digitalEvidence"]["status"], "rejected")
        self.assertEqual(resolve([rejection], dict(context, editorVersion="v2"))
                         ["digitalEvidence"]["status"], "unverified")
        self.assertEqual(resolve([])["digitalEvidence"]["status"], "unverified")
        self.assertEqual(resolve([history[0], rejection])["digitalEvidence"]["status"], "inconclusive")

    def test_T19_digital_acceptance_containment_and_production_are_independent(self):
        optical, context, history = self._digital_fixture()
        drawing = import_svg(self.mono)
        selected = self.manager.resolve_selection(
            "LP-02", physical_orientation="normal", optical=optical,
            evidence_context=context, evidence_history=history)
        result = self.manager.evaluate_drawing(selected, drawing, safe_region=box(0, 0, 6, 6))
        self.assertEqual(result["containment"], "valid")
        self.assertEqual(result["regionScope"], "experimental")
        self.assertEqual(result["digitalEvidence"]["status"], "accepted")
        self.assertEqual(result["calibrationStatus"], "unverified")
        self.assertEqual(result["evidence"]["physical"], "unverified")
        self.assertEqual(result["evidence"]["custom"], "listed")
        self.assertFalse(result["productionAllowed"])
        self.assertEqual(result["optical"]["sourceSvg"], self.mono)
        self.assertEqual(drawing.canvas_mm, (6, 6))
        self.assertEqual(drawing.original_svg, self.mono)
        outside = self.manager.evaluate_drawing(selected, drawing, safe_region=box(0, 0, 2, 2))
        self.assertEqual(outside["containment"], "outside")
        self.assertEqual(outside["digitalEvidence"]["status"], "accepted")
        self.assertFalse(outside["productionAllowed"])
        unrelated = import_svg((ROOT / "calibracion/CAL-02.svg").read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            self.manager.evaluate_drawing(selected, unrelated, safe_region=box(0, 0, 12, 12))
        color = self.manager.resolve_selection("LP-01", optical={
            "sourceSvg": self.color, "intent": "multicolor"})
        with self.assertRaises(ValueError):
            self.manager.evaluate_drawing(color, drawing, safe_region=box(0, 0, 6, 6))
        # Stale/edited result fields are not accepted as a new observation.
        selected["digitalEvidence"]["status"] = "certified"
        selected["physicalOrientation"]["value"] = "quarter-turn"
        selected["productionAllowed"] = True
        result = self.manager.evaluate_drawing(selected, drawing, safe_region=box(0, 0, 6, 6))
        self.assertEqual(result["digitalEvidence"]["status"], "unverified")
        self.assertFalse(result["productionAllowed"])

    def test_T17_T18_no_applicability_for_unknown_variant_or_non_editor_provenance(self):
        from copy import deepcopy
        optical, context, history = self._digital_fixture()
        def resolve(records, variant="1u-standard"):
            return self.manager.resolve_selection("LP-02", variant=variant,
                physical_orientation="normal", optical=optical,
                evidence_context=context, evidence_history=records)
        unknown = deepcopy(history)
        unknown[0]["context"]["variant"] = "invented"
        self.assertEqual(resolve(unknown, "invented")["digitalEvidence"]["status"], "unverified")
        physical = deepcopy(history)
        physical[0]["method"] = "physical"
        self.assertEqual(resolve(physical)["digitalEvidence"]["status"], "unverified")
        measured = dict(history[0], measurementMm=4, scaleReference=None)
        result = resolve([measured])["digitalEvidence"]
        self.assertIsNone(result["applicable"][0]["measurementMm"])
        self.assertEqual(result["history"], [measured])

    def test_T18_zoom_or_text_is_not_an_explicit_metric_reference(self):
        optical, context, history = self._digital_fixture()
        def observe(scale, measurement=4):
            record = dict(history[0], method="screenshot", scaleReference=scale,
                          measurementMm=measurement)
            return self.manager.resolve_selection("LP-02", physical_orientation="normal",
                optical=optical, evidence_context=context, evidence_history=[record])["digitalEvidence"]
        for scale in ("zoom 200%", "mm", {"unit": "px", "length": 4, "reference": "screen"},
                      {"unit": "mm", "length": 0, "reference": "screen"}):
            with self.subTest(scale=scale):
                observed = observe(scale)
                self.assertEqual(observed["status"], "relative")
                self.assertIsNone(observed["applicable"][0]["measurementMm"])
                self.assertEqual(observed["history"][0]["scaleReference"], scale)
        # Explicit caller reference, not an independently verified scale or fabrication tolerance.
        metric = dict(schemaVersion=2, unit="mm", reference="synthetic ruler",
                      kind="metric_artifact", observationSource=history[0]["source"],
                      targetId="art-width", artifactId="ruler-01", featureId="span-6mm",
                      referenceLengthMm=6, referenceSpanPx=180, targetSpanPx=120)
        self.assertEqual(observe(metric)["applicable"][0]["measurementMm"], 4)
        self.assertIsNone(observe(metric, float("inf"))["applicable"][0]["measurementMm"])
