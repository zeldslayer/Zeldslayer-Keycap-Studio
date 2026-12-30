"""Ratified FO-D01–06 via public selection/evaluation only; synthetic observations."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest

from shapely.geometry import box, Polygon
from zks_geometry import import_svg, GeometryError
from zks_profiles import ProfileManager

ROOT = Path(__file__).resolve().parents[1]


class ProfileFOTests(unittest.TestCase):
    def setUp(self):
        self.manager = ProfileManager(json.loads(
            (ROOT / "config-inicial.json").read_text(encoding="utf-8"))["profiles"])
        self.svg = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
        self.drawing = import_svg(self.svg)
        self.optical = dict(sourceSvg=self.svg, intent="monochrome", led="north",
                            polarity="positive", confirmMask=True)
        self.context = dict(provider="synthetic-A", channel="custom", material="ABS",
                            mold="m1", revision="r1", editor="synthetic-editor",
                            editorVersion="v1", editorConfiguration="cfg1", markingMethod="laser")
        identity = dict(self.context, profileId="LP-02", profile="MBK", process="shine-through",
                        variant="1u-standard", surface="top", orientation="normal", layoutPitchMm=None,
                        sourceSha256=sha256(self.svg.encode()).hexdigest(), led="north",
                        polarity="positive", intent="monochrome", confirmMask=True)
        self.record = dict(context=identity, status="accepted", method="screenshot",
                           observation="synthetic observation", source="capture-01", date="2026-12-30",
                           measurementMm=4)

    def resolve(self, records=(), **kwargs):
        args = dict(physical_orientation="normal", optical=self.optical,
                    evidence_context=self.context, evidence_history=records)
        args.update(kwargs)
        return self.manager.resolve_selection("LP-02", **args)

    def test_FO_T12_T13_T14_invalid_identity_fails_explicitly_in_both_operations(self):
        for field in ("variant", "surface"):
            for value in (2, [], {}, True, 1.5, "", "   "):
                with self.subTest(field=field, value=value):
                    with self.assertRaisesRegex(ValueError, field):
                        self.resolve(**{field: value})
                    selection = self.resolve()
                    selection[field] = value
                    with self.assertRaisesRegex(ValueError, field):
                        self.manager.evaluate_drawing(selection, self.drawing, safe_region=box(0, 0, 6, 6))
            missing = self.resolve()
            del missing[field]
            with self.assertRaisesRegex(ValueError, field):
                self.manager.evaluate_drawing(missing, self.drawing)

    def test_FO_T11_T14_T15_null_identity_is_preserved_without_evaluation(self):
        default = self.resolve()
        self.assertTrue(default["draftEligible"])
        for field, label in (("variant", "not_in_catalogue"), ("surface", "informational")):
            with self.subTest(field=field):
                matching = deepcopy(self.record)
                matching["context"][field] = None
                s = self.resolve([matching], **{field: None})
                self.assertIsNone(s[field])
                self.assertEqual(s["variantStatus"], label)
                self.assertFalse(s["draftEligible"])
                self.assertEqual(s["digitalEvidence"]["status"], "unverified")
                valid_region = self.manager.evaluate_drawing(s, self.drawing, safe_region=box(0, 0, 6, 6),
                                                             allow_reposition=True)
                self.assertEqual(valid_region["evaluationReason"], "selection_ineligible")
                self.assertIsNone(valid_region["containment"])
                self.assertIsNone(valid_region["placement"]["candidateGeometry"])
                self.assertFalse(valid_region["productionAllowed"])
                self.assertEqual(valid_region["digitalEvidence"]["status"], "unverified")
                self.assertEqual(self.manager.evaluate_drawing(s, self.drawing)["evaluationReason"], "region_absent")
                with self.assertRaises(GeometryError):
                    self.manager.evaluate_drawing(s, self.drawing, safe_region=Polygon())
                s["draftEligible"] = True
                with self.assertRaisesRegex(ValueError, "eligibility"):
                    self.manager.evaluate_drawing(s, self.drawing)
        for field, label in (("variant", "not_in_catalogue"), ("surface", "informational")):
            unknown = self.resolve(**{field: "  custom-unknown  "})
            self.assertEqual(unknown[field], "  custom-unknown  ")
            self.assertEqual(unknown["variantStatus"], label)
            self.assertFalse(unknown["draftEligible"])
            result = self.manager.evaluate_drawing(unknown, self.drawing, safe_region=box(0, 0, 6, 6))
            self.assertEqual(result["evaluationReason"], "selection_ineligible")
            self.assertIsNone(result["containment"])

    def artifact(self, **changes):
        value = dict(schemaVersion=2, kind="metric_artifact", unit="mm",
                     observationSource="capture-01", targetId="art-width",
                     artifactId="ruler-01", featureId="span-6mm",
                     referenceLengthMm=6, referenceSpanPx=180, targetSpanPx=120)
        value.update(changes)
        return value

    def readout(self, **changes):
        value = dict(schemaVersion=2, kind="editor_dimension", unit="mm",
                     observationSource="capture-01", targetId="art-width",
                     editorFieldId="reported-width-mm", reportedValueMm=4)
        value.update(changes)
        return value

    def observe(self, scale, method="screenshot", measurement=4, status="accepted"):
        record = dict(self.record, scaleReference=scale, method=method,
                      measurementMm=measurement, status=status)
        history = deepcopy([record])
        s = self.resolve([record])
        evidence = s["digitalEvidence"]
        self.assertEqual(evidence["history"], history)
        self.assertEqual([record], history)
        self.assertFalse(s["productionAllowed"])
        self.assertEqual(s["calibrationStatus"], "unverified")
        self.assertEqual(s["evidence"]["physical"], "unverified")
        obs = evidence["applicable"][0]
        return evidence["status"], obs.get("measurementMm")

    def test_FO_T01_T02_T03_T04_structured_provenance_and_consistency(self):
        for label in ("screen", "pantalla", "screen width", "2x", "DPI 96"):
            with self.subTest(label=label):
                self.assertEqual(self.observe(dict(kind="metric_artifact" if label == "DPI 96" else "editor_dimension", unit="mm",
                                                   reference=label, length=4)), ("relative", None))
        self.assertEqual(self.observe(self.artifact()), ("accepted", 4))
        for method in ("screenshot", "editor"):
            with self.subTest(method=method):
                self.assertEqual(self.observe(self.readout(), method=method), ("accepted", 4))
                expected = ("relative", None) if method == "screenshot" else ("accepted", None)
                self.assertEqual(self.observe(self.readout(reportedValueMm=6), method=method), expected)
                self.assertEqual(self.observe(self.artifact(), method=method, measurement=5), expected)
        # The artifact ratio is checked in decimal arithmetic, not binary float multiplication.
        self.assertEqual(self.observe(self.artifact(referenceLengthMm=0.3, referenceSpanPx=3,
                                                     targetSpanPx=1), measurement=0.1), ("accepted", 0.1))

    def test_FO_T05_T07_closed_schema_and_literal_provenance(self):
        for maker in (self.artifact, self.readout):
            valid = maker()
            for key in valid:
                missing = dict(valid)
                del missing[key]
                with self.subTest(kind=valid["kind"], missing=key):
                    self.assertEqual(self.observe(missing), ("relative", None))
            for changes in ({"schemaVersion": True}, {"schemaVersion": 2.0}, {"schemaVersion": 3},
                            {"kind": []}, {"unit": "px"}, {"reference": []}, {"extra": 1},
                            {"observationSource": "Capture-01"}, {"observationSource": "capture-01 "},
                            {"targetId": "unknown"}, {"targetId": "  "}, {"targetId": None}):
                with self.subTest(kind=valid["kind"], changes=changes):
                    self.assertEqual(self.observe(maker(**changes)), ("relative", None))
        for maker, ids in ((self.artifact, ("artifactId", "featureId")), (self.readout, ("editorFieldId",))):
            for key in ids:
                for value in ("unknown", "", None, 2, []):
                    with self.subTest(key=key, value=value):
                        self.assertEqual(self.observe(maker(**{key: value})), ("relative", None))
        self.assertEqual(self.observe(self.artifact(editorFieldId="field")), ("relative", None))
        self.assertEqual(self.observe(self.readout(artifactId="ruler")), ("relative", None))
        self.assertEqual(self.observe(self.artifact(reference="screen")), ("accepted", 4))
        self.assertEqual(self.observe(self.readout(reference=None)), ("accepted", 4))

    def test_FO_T05_nontext_discriminator_and_unit_degrade_without_exception(self):
        import numpy as np
        for key, values in (("kind", (np.array(["editor_dimension"]), np.array(["x", "y"]))),
                            ("unit", (np.array(["mm"]), np.array(["x", "y"])))):
            for value in values:
                with self.subTest(key=key, value=value):
                    record = dict(self.record, scaleReference=self.readout(**{key: value}))
                    d = self.resolve([record])["digitalEvidence"]
                    self.assertEqual(d["status"], "relative")
                    self.assertIsNone(d["applicable"][0]["measurementMm"])
                    np.testing.assert_array_equal(d["history"][0]["scaleReference"][key], value)

    def test_FO_T06_T08_finite_numbers_signed_target_and_no_inference(self):
        for key in ("referenceLengthMm", "referenceSpanPx", "targetSpanPx", "reportedValueMm"):
            maker = self.readout if key == "reportedValueMm" else self.artifact
            for val in (float("inf"), float("-inf"), float("nan"), True, "4", 10**400):
                with self.subTest(key=key, value=val):
                    self.assertEqual(self.observe(maker(**{key: val})), ("relative", None))
        for key in ("referenceLengthMm", "referenceSpanPx"):
            for val in (0, -1):
                self.assertEqual(self.observe(self.artifact(**{key: val})), ("relative", None))
        for value, span in ((0, 0), (-4, -120)):
            self.assertEqual(self.observe(self.artifact(targetSpanPx=span), measurement=value), ("accepted", value))
            self.assertEqual(self.observe(self.readout(reportedValueMm=value), measurement=value), ("accepted", value))
        for val in (float("inf"), float("nan"), True, "4", 10**400):
            self.assertEqual(self.observe(self.readout(), measurement=val), ("relative", None))
            self.assertEqual(self.observe(self.readout(), method="editor", measurement=val), ("accepted", None))
        self.assertEqual(self.observe(self.readout(), measurement=None), ("accepted", None))
        for method in ("editor", "screenshot"):
            record = dict(self.record, scaleReference=self.readout(), method=method)
            del record["measurementMm"]
            obs = self.resolve([record])["digitalEvidence"]["applicable"][0]
            if method == "screenshot":
                self.assertIsNone(obs["measurementMm"])
            else:
                self.assertNotIn("measurementMm", obs)
            self.assertEqual(obs["status"], "accepted")

    def test_FO_T09_legacy_and_status_aggregation_remain_contextual(self):
        legacy = dict(unit="mm", kind="metric_artifact", length=6, reference="synthetic ruler")
        self.assertEqual(self.observe(legacy), ("relative", None))
        self.assertEqual(self.observe(legacy, method="editor"), ("accepted", None))
        legacy_editor = dict(unit="mm", kind="editor_dimension", length=6, reference="synthetic editor mm readout")
        self.assertEqual(self.observe(legacy_editor), ("relative", None))
        self.assertEqual(self.observe(legacy_editor, method="editor"), ("accepted", None))
        for status in ("rejected", "relative", "inconclusive"):
            self.assertEqual(self.observe(legacy, status=status), (status, None))
            self.assertEqual(self.observe(self.readout(), status=status), (status, 4))
        first = dict(self.record, scaleReference=self.readout())
        second = dict(first, status="rejected")
        for records in ([first, second], [second, first]):
            d = self.resolve(records)["digitalEvidence"]
            self.assertEqual(d["status"], "inconclusive")
            self.assertEqual(d["history"], records)

    def test_FO_T10_evaluation_recomputes_applicability_and_retains_master(self):
        record = dict(self.record, scaleReference=self.readout())
        selection = self.resolve([record])
        selection["digitalEvidence"]["status"] = "rejected"
        selection["digitalEvidence"]["applicable"][0]["measurementMm"] = 100
        for region, expected in ((box(0, 0, 6, 6), "valid"), (box(0, 0, 2, 2), "outside")):
            result = self.manager.evaluate_drawing(selection, self.drawing, safe_region=region)
            self.assertEqual(result["containment"], expected)
            self.assertEqual(result["digitalEvidence"]["status"], "accepted")
            self.assertEqual(result["digitalEvidence"]["applicable"][0]["measurementMm"], 4)
            self.assertFalse(result["productionAllowed"])
            self.assertEqual(result["evidence"]["physical"], "unverified")
            self.assertEqual(self.drawing.original_svg, self.svg)
        selection["digitalEvidence"]["context"]["editorVersion"] = "changed"
        result = self.manager.evaluate_drawing(selection, self.drawing, safe_region=box(0, 0, 6, 6))
        self.assertEqual(result["digitalEvidence"]["status"], "unverified")
        self.assertEqual(result["digitalEvidence"]["history"], [record])
        self.assertEqual(result["containment"], "valid")
        self.assertFalse(result["productionAllowed"])
        selection = self.resolve([dict(record, measurementMm=5)])
        selection["digitalEvidence"]["status"] = "accepted"
        selection["digitalEvidence"]["applicable"][0]["status"] = "accepted"
        selection["digitalEvidence"]["applicable"][0]["measurementMm"] = 5
        result = self.manager.evaluate_drawing(selection, self.drawing, safe_region=box(0, 0, 6, 6))
        self.assertEqual(result["digitalEvidence"]["status"], "relative")
        self.assertIsNone(result["digitalEvidence"]["applicable"][0]["measurementMm"])
        self.assertEqual(result["digitalEvidence"]["history"][0]["measurementMm"], 5)
        self.assertEqual(result["containment"], "valid")
        self.assertFalse(result["productionAllowed"])
