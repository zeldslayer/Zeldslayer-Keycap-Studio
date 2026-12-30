"""RV-D01–D06: typed history attribution through the ratified S-P/S-G seams."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest

import numpy as np
from shapely.geometry import box, Polygon
from zks_geometry import import_svg, GeometryError
from zks_profiles import ProfileManager

ROOT = Path(__file__).resolve().parents[1]


class ProfileRV01Tests(unittest.TestCase):
    def setUp(self):
        self.manager = ProfileManager(json.loads(
            (ROOT / "config-inicial.json").read_text(encoding="utf-8"))["profiles"])
        self.svg = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
        self.drawing = import_svg(self.svg)
        self.region = box(0, 0, 6, 6)

    def fixture(self, profile_id="LP-02", family="MBK", process="shine-through",
                technique="laser", confirm=True, pitch=None, method="screenshot"):
        context = dict(provider="synthetic-A", channel="custom", material="ABS",
                       mold="m1", revision="r1", editor="editor-A", editorVersion="v1",
                       editorConfiguration="cfg1", markingMethod=technique)
        led, polarity = ("north", "positive") if process == "shine-through" else (
            None, "positive" if process == "laser-opaque" else None)
        optical = dict(sourceSvg=self.svg, intent="monochrome", led=led,
                       polarity=polarity, confirmMask=confirm)
        args = dict(physical_orientation="normal", layout_pitch_mm=pitch,
                    optical=optical, evidence_context=context)
        identity = dict(context, profileId=profile_id, profile=family, process=process,
                        variant="1u-standard", surface="top", orientation="normal",
                        layoutPitchMm=pitch, sourceSha256=sha256(self.svg.encode()).hexdigest(),
                        led=led, polarity=polarity, intent="monochrome", confirmMask=confirm)
        record = dict(context=identity, status="accepted", method=method,
                      observation="synthetic observation", source="capture-01", date="2026-12-30",
                      measurementMm=4, scaleReference=dict(
                          schemaVersion=2, kind="editor_dimension", unit="mm",
                          observationSource="capture-01", targetId="width",
                          editorFieldId="width-mm", reportedValueMm=4))
        return profile_id, args, record

    def resolve(self, fixture, records):
        profile_id, args, _ = fixture
        return self.manager.resolve_selection(profile_id, evidence_history=records, **args)

    def check_both(self, fixture, records, status, applicable):
        before_history, before_args = repr(records), repr(fixture[1])
        selection = self.resolve(fixture, records)
        self.assertEqual(repr(records), before_history)
        self.assertEqual(repr(fixture[1]), before_args)
        evaluation = self.manager.evaluate_drawing(selection, self.drawing, safe_region=self.region)
        self.assertEqual(repr(records), before_history)
        self.assertEqual(repr(fixture[1]), before_args)
        for output in (selection, evaluation):
            evidence = output["digitalEvidence"]
            self.assertEqual(evidence["status"], status)
            self.assertEqual(evidence["applicable"], applicable)
            # Repr retains numeric/boolean distinctions and is safe for malformed arrays.
            self.assertEqual(repr(evidence["history"]), before_history)
            self.assertFalse(output["productionAllowed"])
            self.assertEqual(output["calibrationStatus"], "unverified")
            self.assertEqual(output["evidence"]["physical"], "unverified")
        return evaluation

    def test_RV_T01_T02_mask_requires_boolean_identity(self):
        for confirm in (True, False):
            fixture = (self.fixture() if confirm else
                       self.fixture(profile_id="LP-01", family="MBK", process="dye-sub",
                                    technique="dye-sub", confirm=False))
            original = fixture[2]
            self.check_both(fixture, [original], "accepted", [original])
            for value in (int(confirm), float(confirm), not confirm, None, str(confirm),
                          [confirm], np.array([confirm, confirm])):
                with self.subTest(confirm=confirm, value=value):
                    record = deepcopy(original)
                    record["context"]["confirmMask"] = value
                    before = repr(record)
                    self.check_both(fixture, [record], "unverified", [])
                    self.assertEqual(repr(record), before)

    def test_RV_T03_T04_pitch_requires_positive_finite_real_tuple(self):
        fixture = self.fixture(pitch=(1, 17))
        for value in ((1, 17), (1.0, 17.0)):
            record = deepcopy(fixture[2])
            record["context"]["layoutPitchMm"] = value
            self.check_both(fixture, [record], "accepted", [record])
        for value in ((True, 17), (1, False), (17, 1), (1, np.nextafter(17., 18.).item()),
                      (0, 17), (-1, 17), (float("nan"), 17), (1, float("inf")),
                      (10**400, 17), ("1", 17), (np.int64(1), 17),
                      (1,), (1, 17, 18), [1, 17], np.array([1, 17]), None):
            with self.subTest(value=value):
                record = deepcopy(fixture[2])
                record["context"]["layoutPitchMm"] = value
                self.check_both(fixture, [record], "unverified", [])
        # Caller list remains accepted by the public API, but history stays a tuple.
        list_input = self.fixture(pitch=(1, 17))
        list_input[1]["layout_pitch_mm"] = [1, 17]
        self.check_both(list_input, [list_input[2]], "accepted", [list_input[2]])
        selection = self.resolve(list_input, [list_input[2]])
        self.assertIs(type(selection["layoutPitchMm"]["value"]), tuple)
        self.assertEqual(selection["layoutPitchMm"]["value"], (1, 17))
        fixture_y = self.fixture(pitch=(17, 1))
        record = deepcopy(fixture_y[2])
        record["context"]["layoutPitchMm"] = (17, True)
        self.check_both(fixture_y, [record], "unverified", [])
        null = self.fixture()
        self.check_both(null, [null[2]], "accepted", [null[2]])
        record = deepcopy(null[2])
        record["context"]["layoutPitchMm"] = (1, 17)
        self.check_both(null, [record], "unverified", [])

    def test_RV_T05_literal_text_keys_and_complete_context(self):
        fixture = self.fixture()
        for key in fixture[2]["context"]:
            if key in ("confirmMask", "layoutPitchMm"):
                continue
            for value in (1, True, ["x"], np.array(["x", "y"])):
                with self.subTest(key=key, value=value):
                    record = deepcopy(fixture[2])
                    record["context"][key] = value
                    self.check_both(fixture, [record], "unverified", [])
        for key, value in (("provider", "Synthetic-A"), ("provider", "synthetic-A "),
                           ("sourceSha256", "0" * 64)):
            record = deepcopy(fixture[2])
            record["context"][key] = value
            self.check_both(fixture, [record], "unverified", [])
        for key in fixture[2]["context"]:
            record = deepcopy(fixture[2])
            del record["context"][key]
            self.check_both(fixture, [record], "unverified", [])
        record = deepcopy(fixture[2])
        record["context"]["extra"] = None
        self.check_both(fixture, [record], "unverified", [])
        record = deepcopy(fixture[2])
        record["context"] = dict(reversed(list(record["context"].items())))
        self.check_both(fixture, [record], "accepted", [record])
        for unknown in (None, "unknown", "sin datos", ""):
            fixture = self.fixture()
            fixture[1]["evidence_context"]["provider"] = unknown
            fixture[2]["context"]["provider"] = unknown
            self.check_both(fixture, [fixture[2]], "unverified", [])

    def test_RV_T06_only_applicable_records_in_aggregate(self):
        fixture = self.fixture()
        good = fixture[2]
        rejected = dict(good, status="rejected")
        for status in ("accepted", "rejected", "relative", "inconclusive"):
            bad = deepcopy(good)
            bad["context"]["confirmMask"] = 1
            bad["status"] = status
            self.check_both(fixture, [bad], "unverified", [])
            for valid in (good, rejected):
                for records in ([bad, valid], [valid, bad]):
                    self.check_both(fixture, records, valid["status"], [valid])
            self.check_both(fixture, [good, bad, rejected], "inconclusive", [good, rejected])

    def test_RV_T07_T08_recompute_and_guard_independence(self):
        fixture = self.fixture(pitch=(1, 17))
        original = fixture[2]
        for region, expected in ((self.region, "valid"), (box(0, 0, 2, 2), "outside"),
                                 (None, None)):
            selection = self.resolve(fixture, [original])
            control = self.manager.evaluate_drawing(selection, self.drawing, safe_region=region)
            self.assertEqual(control["containment"], expected)
            for altered_selection in (False, True):
                selection = self.resolve(fixture, [original])
                if altered_selection:
                    selection["layoutPitchMm"]["value"] = (True, 17)
                else:
                    selection["digitalEvidence"]["history"][0]["context"]["confirmMask"] = 1
                selection["digitalEvidence"].update(status="accepted", applicable=[original])
                selection["evidence"]["physical"] = "accepted"
                before = repr(selection)
                result = self.manager.evaluate_drawing(selection, self.drawing, safe_region=region)
                self.assertEqual(repr(selection), before)
                self.assertEqual(result["containment"], expected)
                self.assertEqual(result["regionScope"], control["regionScope"])
                self.assertEqual(result["digitalEvidence"]["status"], "unverified")
                self.assertEqual(result["digitalEvidence"]["applicable"], [])
                self.assertEqual(repr(result["digitalEvidence"]["history"]),
                                 repr(selection["digitalEvidence"]["history"]))
                self.assertFalse(result["productionAllowed"])
                self.assertEqual(result["calibrationStatus"], "unverified")
                self.assertEqual(result["evidence"]["physical"], "unverified")
                self.assertEqual(result["optical"]["sourceSvg"], self.svg)
                self.assertEqual(self.drawing.original_svg, self.svg)
        record = dict(original, scaleReference=None)
        relative = dict(record, status="relative", measurementMm=None)
        self.check_both(fixture, [record], "relative", [relative])
        for value in ([1, 17], np.array([1, 17]), (np.int64(1), 17), (10**400, 17)):
            selection = self.resolve(fixture, [original])
            selection["layoutPitchMm"]["value"] = value
            result = self.manager.evaluate_drawing(selection, self.drawing, safe_region=self.region)
            self.assertEqual(result["digitalEvidence"]["status"], "unverified")
            self.assertEqual(result["containment"], "valid")

    def test_RV_T09_existing_invalid_input_errors(self):
        fixture = self.fixture()
        selection = self.resolve(fixture, [])
        with self.assertRaises(GeometryError):
            self.manager.evaluate_drawing(selection, self.drawing, safe_region=Polygon())
        with self.assertRaises(GeometryError):
            self.manager.evaluate_drawing(selection, self.svg)
        for key in ("variant", "surface"):
            with self.assertRaisesRegex(ValueError, key):
                self.manager.resolve_selection("LP-02", **{key: 1})
            invalid = dict(selection, **{key: 1})
            with self.assertRaisesRegex(ValueError, key):
                self.manager.evaluate_drawing(invalid, self.drawing)
        invalid_optical = dict(fixture[1]["optical"], confirmMask=1)
        with self.assertRaisesRegex(ValueError, "Mask confirmation"):
            self.manager.resolve_selection("LP-02", optical=invalid_optical)
        invalid = deepcopy(selection)
        invalid["optical"]["confirmMask"] = 1
        with self.assertRaisesRegex(ValueError, "Mask confirmation"):
            self.manager.evaluate_drawing(invalid, self.drawing)

    def test_RV_T10_invalid_record_envelope_and_status_still_raise(self):
        fixture = self.fixture()
        for invalid, message in ((None, "context record"), ([], "context record"),
                                 (dict(fixture[2], context=[]), "context record"),
                                 (dict(fixture[2], status="wrong"), "status")):
            with self.subTest(invalid=invalid):
                with self.assertRaisesRegex(ValueError, message):
                    self.resolve(fixture, [invalid])
                selection = self.resolve(fixture, [])
                selection["digitalEvidence"]["history"] = [invalid]
                with self.assertRaisesRegex(ValueError, message):
                    self.manager.evaluate_drawing(selection, self.drawing)

    def test_RV_T11_all_combinations_and_compatible_methods(self):
        for profile_id, family, process, techniques in (
                ("LP-01", "MBK", "dye-sub", ("dye-sub",)),
                ("LP-02", "MBK", "shine-through", ("dye-sub", "laser")),
                ("LP-03", "LPF", "dye-sub", ("dye-sub",)),
                ("LP-04", "LPF", "laser-opaque", ("laser",)),
                ("LP-05", "LPF", "shine-through", ("dye-sub", "laser"))):
            for technique in techniques:
                for method in ("editor", "screenshot"):
                    with self.subTest(profile=profile_id, technique=technique, method=method):
                        fixture = self.fixture(profile_id, family, process, technique,
                                               process != "dye-sub", (18, 17), method)
                        record = fixture[2]
                        self.check_both(fixture, [record], "accepted", [record])
                        record = dict(record, scaleReference=None)
                        status = "relative" if method == "screenshot" else "accepted"
                        self.check_both(fixture, [record], status,
                                        [dict(record, status=status, measurementMm=None)])
