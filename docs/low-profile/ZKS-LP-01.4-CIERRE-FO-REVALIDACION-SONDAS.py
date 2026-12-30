"""Sondas de reauditoría separadas, sintéticas, por S-P/S-G. Ejecutar desde raíz."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

from shapely.geometry import box, Polygon
from zks_geometry import import_svg, GeometryError
from zks_profiles import ProfileManager

ROOT = Path(__file__).resolve().parents[2]
manager = ProfileManager(json.loads((ROOT / "config-inicial.json").read_text(encoding="utf-8"))["profiles"])
svg = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
drawing = import_svg(svg)
region = box(0, 0, 6, 6)
counts = Counter()


def compare(group, name, expected, action):
    try:
        actual = action()
    except Exception as exc:
        actual = type(exc).__name__ + ": " + str(exc)
    passed = actual == expected
    counts[group, passed] += 1
    if not passed:
        print("FAIL", group, name, repr(expected), repr(actual), sep=" | ")


def fixture(pid, family, process, technique, confirm, pitch=None):
    optical = dict(sourceSvg=svg, intent="monochrome", led="north",
                   polarity="positive", confirmMask=confirm)
    context = dict(provider="synthetic-A", channel="custom", material="ABS",
                   mold="m1", revision="r1", editor="synthetic-editor",
                   editorVersion="v1", editorConfiguration="cfg1", markingMethod=technique)
    identity = dict(context, profileId=pid, profile=family, process=process, variant="1u-standard",
                    surface="top", orientation="normal", layoutPitchMm=pitch,
                    sourceSha256=sha256(svg.encode()).hexdigest(), led="north", polarity="positive",
                    intent="monochrome", confirmMask=confirm)
    record = dict(context=identity, status="accepted", method="screenshot",
                  observation="synthetic observation", source="capture-01", date="2026-12-30")
    args = dict(physical_orientation="normal", optical=optical, evidence_context=context, layout_pitch_mm=pitch)
    return record, args


def artifact(**changes):
    result = dict(schemaVersion=2, kind="metric_artifact", unit="mm", observationSource="capture-01",
                  targetId="width", artifactId="ruler", featureId="span", referenceLengthMm=0.3,
                  referenceSpanPx=3, targetSpanPx=1)
    result.update(changes)
    return result


def readout(**changes):
    result = dict(schemaVersion=2, kind="editor_dimension", unit="mm", observationSource="capture-01",
                  targetId="width", editorFieldId="width-mm", reportedValueMm=-0.1)
    result.update(changes)
    return result


def evaluate_record(pid, args, record):
    original = deepcopy(record)
    selection = manager.resolve_selection(pid, evidence_history=[record], **args)
    assessment = manager.evaluate_drawing(selection, drawing, safe_region=region)
    results = []
    for obj in (selection, assessment):
        data = obj["digitalEvidence"]
        observation = data["applicable"]
        results.append((data["status"], observation[0].get("measurementMm") if observation else None))
        if data["history"] != [original] or obj["productionAllowed"] or obj["calibrationStatus"] != "unverified":
            return "history or guard changed"
    if record != original or drawing.original_svg != svg or assessment["containment"] != "valid":
        return "master, input or containment changed"
    return tuple(results)


for pid, family, process, technique, confirm in [
    ("LP-01", "MBK", "dye-sub", "dye-sub", False),
    ("LP-02", "MBK", "shine-through", "laser", True),
    ("LP-03", "LPF", "dye-sub", "dye-sub", False),
    ("LP-04", "LPF", "laser-opaque", "laser", True),
    ("LP-05", "LPF", "shine-through", "laser", True),
]:
    rec, args = fixture(pid, family, process, technique, confirm)
    for method in ("editor", "screenshot"):
        for scale, m, expect, name in [
            (artifact(), 0.1, ("accepted", 0.1), "decimal exact 0.1*3=1*0.3"),
            (readout(), -0.1, ("accepted", -0.1), "signed editor readout"),
            (artifact(targetSpanPx=0), 0, ("accepted", 0), "zero target"),
            (artifact(referenceLengthMm=1e308, referenceSpanPx=1e308, targetSpanPx=2), 2,
             ("accepted", 2), "cross products beyond float range"),
            (artifact(), 0.10000000000000002, ("relative" if method == "screenshot" else "accepted", None), "near but unequal decimal"),
            (readout(observationSource="capture-01 "), -0.1,
             ("relative" if method == "screenshot" else "accepted", None), "literal source mismatch"),
            (artifact(extra=None), 0.1, ("relative" if method == "screenshot" else "accepted", None), "closed schema"),
            (readout(), None, ("accepted", None), "no inferred measurement"),
        ]:
            record = dict(rec, method=method, scaleReference=scale, measurementMm=m)
            compare("FO-metric", f"{pid}/{method}/{name}", (expect, expect),
                    lambda: evaluate_record(pid, args, record))

# O01: simultaneously absent axes and noncatalogued literal strings.
for variant, surface, label in [(None, None, "not_in_catalogue"),
                                ("homing", None, "informational"),
                                (None, "foreign", "not_in_catalogue"),
                                ("  alien  ", "  foreign  ", "not_in_catalogue")]:
    def unknown():
        selection = manager.resolve_selection("LP-02", variant=variant, surface=surface)
        assessed = manager.evaluate_drawing(selection, drawing, safe_region=region, allow_reposition=True)
        try:
            manager.evaluate_drawing(selection, drawing, safe_region=Polygon())
        except GeometryError:
            invalid_rejected = True
        else:
            invalid_rejected = False
        return (selection["variant"], selection["surface"], selection["variantStatus"], selection["draftEligible"],
                assessed["containment"], assessed["evaluationReason"], assessed["placement"]["candidateGeometry"],
                assessed["productionAllowed"], invalid_rejected)
    compare("FO-O01", repr((variant, surface)), (variant, surface, label, False, None, "selection_ineligible", None, False, True), unknown)

# T17 crossed identity: expected unverified even if Python numeric equality aliases types.
# The pitch 1 mm is a synthetic identifier stress case, not a recommendation or real layout.
rec, args = fixture("LP-02", "MBK", "shine-through", "laser", True, (1, 17))
for key, value, expected in [
    ("confirmMask", True, "accepted"),
    ("confirmMask", 1, "unverified"),
    ("confirmMask", 1.0, "unverified"),
    ("confirmMask", "true", "unverified"),
    ("layoutPitchMm", (True, 17), "unverified"),
    ("layoutPitchMm", (1, 17), "accepted"),
    ("layoutPitchMm", (2, 17), "unverified"),
]:
    record = dict(rec, scaleReference=readout(), measurementMm=-0.1)
    record["context"] = dict(rec["context"], **{key: value})
    e = (expected, -0.1 if expected == "accepted" else None)
    compare("T17-identity", f"{key}={value!r}", (e, e), lambda: evaluate_record("LP-02", args, record))

# False is equally explicit; not interchangeable with zero.
rec, args = fixture("LP-01", "MBK", "dye-sub", "dye-sub", False)
for value, expected in [(False, "accepted"), (0, "unverified"), (0.0, "unverified")]:
    record = dict(rec, scaleReference=readout(), measurementMm=-0.1)
    record["context"] = dict(rec["context"], confirmMask=value)
    e = (expected, -0.1 if expected == "accepted" else None)
    compare("T17-identity", f"dye-sub confirmMask={value!r}", (e, e),
            lambda: evaluate_record("LP-01", args, record))

for name in sorted({group for group, _ in counts}):
    p, f = counts[name, True], counts[name, False]
    print(name, "PASS", p, "FAIL", f, "TOTAL", p + f)
print("TOTAL", sum(counts.values()), "PASS", sum(v for (g, p), v in counts.items() if p),
      "FAIL", sum(v for (g, p), v in counts.items() if not p))
