"""Reaudit field-by-field literal mismatch and crossed typed identities, separate from CI."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from shapely.geometry import box
from zks_geometry import import_svg
from zks_profiles import ProfileManager

ROOT = Path(__file__).resolve().parents[2]
manager = ProfileManager(json.loads((ROOT / "config-inicial.json").read_text(
    encoding="utf-8"))["profiles"])
svg = (ROOT / "calibracion/CAL-01.svg").read_text(encoding="utf-8")
drawing = import_svg(svg)
region = box(0, 0, 6, 6)
counts = Counter()


def fixture(pid, family, process, technique, mask):
    context = dict(provider="provider-A", channel="custom", material="PBT", mold="mold-A",
                   revision="rev-A", editor="editor-A", editorVersion="1",
                   editorConfiguration="config-A", markingMethod=technique)
    args = dict(physical_orientation="normal", layout_pitch_mm=(1, 17),
                evidence_context=context, optical=dict(sourceSvg=svg, intent="monochrome",
                led="north", polarity="positive", confirmMask=mask))
    identity = dict(context, profileId=pid, profile=family, process=process, variant="1u-standard",
                    surface="top", orientation="normal", layoutPitchMm=(1, 17),
                    sourceSha256=sha256(svg.encode()).hexdigest(), intent="monochrome",
                    led="north", polarity="positive", confirmMask=mask)
    record = dict(context=identity, status="accepted", method="editor", source="readout-A",
                  observation="synthetic", date="2026-12-30", measurementMm=3,
                  scaleReference=dict(schemaVersion=2, kind="editor_dimension", unit="mm",
                  observationSource="readout-A", targetId="width", editorFieldId="width-mm",
                  reportedValueMm=3))
    return args, record


def signature(output):
    evidence = output["digitalEvidence"]
    return (evidence["status"], tuple((r["status"], r.get("measurementMm"))
                                    for r in evidence["applicable"]))


def run(group, label, expected, action):
    try:
        actual = action()
    except Exception as exc:
        actual = f"{type(exc).__name__}: {exc}"
    ok = actual == expected
    counts[group, ok] += 1
    print(group, label, "PASS" if ok else "FAIL", repr(expected), repr(actual), sep=" | ")


def both(pid, args, records):
    before = repr((args, records))
    history = repr(records)
    selection = manager.resolve_selection(pid, evidence_history=records, **args)
    result = manager.evaluate_drawing(selection, drawing, safe_region=region)
    assert repr((args, records)) == before
    assert result["containment"] == "valid" and drawing.original_svg == svg
    for obj in (selection, result):
        assert repr(obj["digitalEvidence"]["history"]) == history
        assert not obj["productionAllowed"] and obj["calibrationStatus"] == "unverified"
        assert obj["evidence"]["physical"] == "unverified"
        assert len(obj["digitalEvidence"]["context"]) == 21
    return signature(selection), signature(result)


positive = ("accepted", (("accepted", 3),))
negative = ("unverified", ())
combinations = [
    ("LP-01", "MBK", "dye-sub", "dye-sub", False),
    ("LP-02", "MBK", "shine-through", "laser", True),
    ("LP-03", "LPF", "dye-sub", "dye-sub", False),
    ("LP-04", "LPF", "laser-opaque", "laser", True),
    ("LP-05", "LPF", "shine-through", "laser", True),
]

# Every identity field gets an otherwise identical record with a well-typed unequal value.
# Literal oracles, not generated from PM output. Values are synthetic identifiers, not real pitch or materials.
for pid, family, process, technique, mask in combinations:
    args, record = fixture(pid, family, process, technique, mask)
    changes = dict(provider="provider-B", channel="stock", material="ABS", mold="mold-B",
                   revision="rev-B", editor="editor-B", editorVersion="2",
                   editorConfiguration="config-B", markingMethod="laser" if technique == "dye-sub" else "dye-sub",
                   profileId="LP-03" if pid == "LP-01" else "LP-01",
                   profile="LPF" if family == "MBK" else "MBK",
                   process="shine-through" if process == "dye-sub" else "dye-sub",
                   variant="homing", surface="side", orientation="rotated", layoutPitchMm=(17, 1),
                   sourceSha256=sha256((svg + "\n").encode()).hexdigest(), intent="multicolor",
                   led="south", polarity="negative", confirmMask=not mask)
    assert set(changes) == set(record["context"]) and len(changes) == 21
    run("literal-control", pid, (positive, positive), lambda: both(pid, args, [record]))
    for field, value in changes.items():
        altered = deepcopy(record)
        altered["context"][field] = value
        run("literal-mismatch", f"{pid}/{field}", (negative, negative),
            lambda: both(pid, args, [altered]))

# Malformed pitch on both reconstructed and historic sides: matching values alone must not establish relevance.
pid = "LP-02"
args, record = fixture(*combinations[1])
for name, value in [("bool-x", (True, 17)), ("bool-y", (1, True)), ("np-int", (np.int64(1), 17)),
                    ("np-float", (1, np.float64(17))), ("list", [1, 17]), ("array", np.array([1, 17])),
                    ("zero", (0, 17)), ("negative", (-1, 17)), ("nan", (float("nan"), 17)),
                    ("inf", (1, float("inf"))), ("overflow", (10**400, 17)), ("length", (1,))]:
    def crossed():
        selection = manager.resolve_selection(pid, evidence_history=[record], **args)
        selection["layoutPitchMm"]["value"] = value
        selection["digitalEvidence"]["history"][0]["context"]["layoutPitchMm"] = value
        selection["digitalEvidence"].update(status="accepted", applicable=[record])
        before = repr(selection)
        result = manager.evaluate_drawing(selection, drawing, safe_region=region)
        assert repr(selection) == before and result["containment"] == "valid"
        assert repr(result["digitalEvidence"]["history"]) == repr(selection["digitalEvidence"]["history"])
        assert not result["productionAllowed"] and result["evidence"]["physical"] == "unverified"
        return signature(result)
    run("crossed-pitch", name, negative, crossed)

# Optional null text and pitch are legal for dye-sub, not equivalent to absent key/typed garbage.
pid = "LP-01"
args, record = fixture(*combinations[0])
args["layout_pitch_mm"] = None
record["context"]["layoutPitchMm"] = None
for field in ("led", "polarity"):
    args["optical"][field] = None
    record["context"][field] = None
run("null", "three-null control", (positive, positive), lambda: both(pid, args, [record]))
for field in ("led", "polarity", "layoutPitchMm"):
    for mode in ("absent", "wrong-type"):
        altered = deepcopy(record)
        if mode == "absent":
            del altered["context"][field]
        else:
            altered["context"][field] = np.array([None])
        run("null", f"{field}/{mode}", (negative, negative), lambda: both(pid, args, [altered]))

# A valid negative cannot be overwritten by an incompatible acceptance (and vice versa).
pid = "LP-02"
args, record = fixture(*combinations[1])
rejected = dict(record, status="rejected")
for method in ("editor", "screenshot"):
    rejected = dict(rejected, method=method)
    good = dict(record, method=method)
    wrong = deepcopy(good)
    wrong["context"]["confirmMask"] = 1
    for order, ordered in enumerate(([wrong, rejected], [rejected, wrong]), 1):
        expected = ("rejected", (("rejected", 3),))
        run("mixed", f"{method}/valid rejected/order-{order}", (expected, expected), lambda: both(pid, args, ordered))
    wrong["status"] = "rejected"
    for order, ordered in enumerate(([wrong, good], [good, wrong]), 1):
        run("mixed", f"{method}/valid accepted/order-{order}", (positive, positive), lambda: both(pid, args, ordered))

for group in sorted({group for group, _ in counts}):
    print(group, "PASS", counts[group, True], "FAIL", counts[group, False])
total = sum(counts.values())
failed = sum(n for (group, ok), n in counts.items() if not ok)
print("TOTAL", total, "PASS", total - failed, "FAIL", failed)
raise SystemExit(bool(failed))
