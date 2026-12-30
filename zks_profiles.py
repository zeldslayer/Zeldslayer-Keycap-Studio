"""Profile Manager — S-P, independent of the geometry engine."""
from copy import deepcopy
from hashlib import sha256
from fractions import Fraction
import math
import unicodedata


_LOW_PROFILE_COMBINATIONS = {
    "LP-01": ("MBK", "dye-sub", "documented", "not_confirmed", ("F01", "F05", "F12")),
    "LP-02": ("MBK", "shine-through", "documented", "listed", ("F01", "F06")),
    "LP-03": ("LPF", "dye-sub", "not_confirmed", "not_confirmed", ("F02", "F08")),
    "LP-04": ("LPF", "laser-opaque", "not_confirmed", "not_confirmed", ("F07", "F08")),
    "LP-05": ("LPF", "shine-through", "documented", "listed", ("F07", "F08")),
}


# LP-01.1 §2: documented stock technique, never a claim about selected custom context.
_STOCK_MARKING_METHOD = {
    "LP-01": ("dye-sub", ("F01", "F05", "F12")),
    "LP-02": ("laser", ("F01", "F06")),
    "LP-05": ("laser", ("F07", "F08")),
}


# LP-01.1 family-level source inventory; no process-specific availability or dimensions.
_FAMILY_VARIANTS = {
    "MBK": {
        "1u-standard": ("F04", "C01"), "homing": ("F04", "F05", "F06", "C01"),
        "1u-convex": ("F04",), "1.5u-convex": ("F04", "C01"),
        "1.5u-concave": ("C01",), "2u-convex": ("F04", "C01"),
        "1.25u": ("F04",), "1.75u": ("F04",), "2.25u": ("F04",),
        "thumb-unspecified": ("F05", "F06"),
    },
    "LPF": {
        "1u-standard": ("C03", "C04"), "homing": ("F07", "C03"),
        "thumb-unspecified": ("F07",), "2u-vertical": ("F07", "C03"),
        "2u-horizontal": ("C03",), "1.25u": ("C04",), "1.5u": ("C04",),
        "1.75u": ("C04",), "2u": ("C04",), "2.25u": ("C04",), "2.75u": ("C04",),
    },
}


def _datum(value, status, refs, scope):
    return {"value": value, "status": status, "refs": refs, "scope": scope}


def _family_dimensions(family, variant="1u-standard"):
    """LP-01.1 family catalogue data, not dimensions of a verified mold."""
    scope = "family_1u_standard" if variant == "1u-standard" else "selected_variant"
    standard = variant == "1u-standard"
    unknown = lambda: _datum(None, "unverified", (), scope)
    mbk = family == "MBK"
    return {
        "xMm": _datum(17.5, "nominal", ("F01",), scope) if mbk and standard else unknown(),
        "yMm": _datum(16.5, "nominal", ("F01",), scope) if mbk and standard else unknown(),
        "zMm": _datum(4 if mbk else 4.6, "nominal", ("F02",), scope) if standard else unknown(),
        "referenceXMm": unknown() if mbk or not standard else _datum(18.3, "reference", ("C02", "C03"), scope),
        "referenceYMm": unknown() if mbk or not standard else _datum(18.3, "reference", ("C02", "C03"), scope),
        "typicalPitchMm": _datum((18, 17) if mbk else (19.05, 19.05), "reference",
                                 ("F03", "C01") if mbk else ("F03", "C02"), "layout_convention"),
    }


def _variant_size(family, variant):
    refs = _FAMILY_VARIANTS[family].get(variant, ())
    # The documented variant label records units, not millimetres or layout geometry.
    if refs and variant == "homing":
        return _datum(1, "documented", refs, "family_variant_label")
    if refs and variant[0].isdigit():
        return _datum(float(variant.split("u", 1)[0]), "documented", refs, "family_variant_label")
    return _datum(None, "unverified", (), "family_variant_label")


def _layout_pitch(value):
    if value is None:
        return _datum(None, "unverified", (), "keyboard_layout")
    if (not isinstance(value, (tuple, list)) or len(value) != 2
            or any(type(v) not in (int, float) or not math.isfinite(v) or v <= 0 for v in value)):
        raise ValueError("Layout pitch must contain two positive finite millimetre values")
    return _datum(tuple(value), "caller_provided", ("caller",), "keyboard_layout")


def _evaluate_placement(drawing, evaluated_region, offsets, allow_reposition, obstacles,
                        manual_overrides_optical):
    """Keep placement separate from the original Drawing and its assessment."""
    from zks_geometry import Offsets, assess_containment, place_from_master, reposition_rectangle

    if offsets is None:
        offsets = Offsets()
    if not isinstance(offsets, Offsets):
        raise ValueError("Offsets must be the existing Guard Offsets value")
    result = {"inputOffsets": offsets, "manualOverridesOptical": manual_overrides_optical,
              "status": "not_evaluated",
              "containment": None, "candidateGeometry": None, "additionalOffsetMm": None}
    if evaluated_region is None:
        return result
    if drawing.topology_status != "polygonal":
        result["status"] = "uncertain"
        return result
    positioned = place_from_master(drawing, offsets, manual_overrides_optical=manual_overrides_optical)
    if allow_reposition:
        placement = reposition_rectangle(positioned, evaluated_region, obstacles=obstacles)
        result["status"] = placement.status
        if placement.status in ("valid", "repositioned"):
            containment = assess_containment(placement.geometry, evaluated_region)
            if containment == "valid":
                result.update(containment=containment, candidateGeometry=placement.geometry,
                              additionalOffsetMm=placement.offset_mm)
            else:
                result["status"] = "uncertain"
        return result
    containment = assess_containment(positioned, evaluated_region)
    result.update(status=containment, containment=containment)
    if containment == "valid":
        result.update(candidateGeometry=positioned, additionalOffsetMm=(0, 0))
    return result


def _resolve_optical(process, optical):
    """Record caller intent, never transform or validate optical artwork."""
    if not isinstance(optical, dict) or set(optical) - {"sourceSvg", "intent", "confirmMask", "led", "polarity"}:
        raise ValueError("Invalid optical design metadata")
    source, intent = optical.get("sourceSvg"), optical.get("intent")
    if not isinstance(source, str) or not source.strip() or intent not in ("monochrome", "multicolor"):
        raise ValueError("Explicit source SVG and design intent required")
    confirm = optical.get("confirmMask", False)
    mode = {"dye-sub": "opaque_art", "laser-opaque": "opaque_mask",
            "shine-through": "transmissive_mask"}[process]
    if type(confirm) is not bool or (confirm and (intent != "monochrome" or mode == "opaque_art")):
        raise ValueError("Mask confirmation requires an explicit monochrome mask intention")
    led, polarity = optical.get("led"), optical.get("polarity")
    if led not in (None, "north", "south", "neutral", "manual"):
        raise ValueError("Unknown LED position")
    if polarity not in (None, "positive", "negative"):
        raise ValueError("Unknown mask polarity")
    return {"sourceSvg": source, "intent": intent, "mode": mode, "confirmMask": confirm,
            "led": led, "polarity": polarity, "lightDistribution": None,
            "polarityStatus": "unverified" if polarity is None else "caller_provided",
            "maskDecisionRequired": mode != "opaque_art" and not confirm,
            "localMulticolorRender": False}


_CONTEXT_FIELDS = ("provider", "channel", "material", "mold", "revision",
                   "editor", "editorVersion", "editorConfiguration", "markingMethod")


def _known(value):
    if not isinstance(value, str):
        return False
    # Recognize explicit unknown markers without normalizing exact identity values.
    marker = "".join(c for c in unicodedata.normalize("NFKD", value.casefold())
                     if not unicodedata.combining(c))
    marker = " ".join(marker.replace("_", " ").replace("-", " ").split())
    return any(c.isalnum() for c in marker) and marker.strip(" .?!…") not in {
        "unknown", "unverified", "not confirmed", "not verified", "not specified",
        "unspecified", "n/a", "null", "none", "tbd", "pending",
        "desconocido", "desconocida", "no confirmado", "no confirmada",
        "no verificado", "no verificada", "no especificado", "no especificada",
        "sin identificar", "pendiente", "sin confirmar", "no consta",
        "not known", "not available", "n/d", "n.d", "n.a", "sin datos", "no disponible",
        "unknown provider", "unconfirmed", "por confirmar", "not applicable", "no aplica",
    }


def _selected_marking_method(value):
    # Only the two techniques in the ratified combinations are identifiable here.
    # Other declarations remain literal in the observation history, not new capabilities.
    known = value in ("dye-sub", "laser")
    return _datum(value if known else None,
                  "caller_provided" if known else "unverified",
                  ("caller",) if known else (), "selected_context")


def _finite_number(value):
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _metric_reference(value, source, measurement):
    """Check declared v2 provenance and arithmetic, never authenticate or infer a measure."""
    common = {"schemaVersion", "kind", "unit", "observationSource", "targetId"}
    if (not isinstance(value, dict) or type(value.get("schemaVersion")) is not int
            or value["schemaVersion"] != 2 or not isinstance(value.get("unit"), str)
            or value["unit"] != "mm" or not isinstance(value.get("kind"), str)
            or not _known(value.get("observationSource")) or value["observationSource"] != source
            or not _known(value.get("targetId"))
            or (value.get("reference") is not None and not isinstance(value["reference"], str))):
        return False
    kind = value.get("kind")
    if kind == "metric_artifact":
        ids = {"artifactId", "featureId"}
        numbers = {"referenceLengthMm", "referenceSpanPx", "targetSpanPx"}
    elif kind == "editor_dimension":
        ids = {"editorFieldId"}
        numbers = {"reportedValueMm"}
    else:
        return False
    required = common | ids | numbers
    if (not required <= value.keys() or value.keys() - required - {"reference"}
            or not all(_known(value[key]) for key in ids)
            or not all(_finite_number(value[key]) for key in numbers)
            or (measurement is not None and not _finite_number(measurement))):
        return False
    if kind == "metric_artifact" and (value["referenceLengthMm"] <= 0 or value["referenceSpanPx"] <= 0):
        return False
    if measurement is None:
        return True
    # Exact consistency for the available decimal representations, not binary multiplication.
    m = Fraction(str(measurement))
    if kind == "editor_dimension":
        return m == Fraction(str(value["reportedValueMm"]))
    return (m * Fraction(str(value["referenceSpanPx"]))
            == Fraction(str(value["targetSpanPx"])) * Fraction(str(value["referenceLengthMm"])))


def _matching_identity(historical, identity):
    """Compare the existing identity domains before Python value equality."""
    if historical.keys() != identity.keys():
        return False
    if any(v is not None and type(v) is not bool
           for v in (historical["confirmMask"], identity["confirmMask"])):
        return False
    for pitch in (historical["layoutPitchMm"], identity["layoutPitchMm"]):
        if pitch is not None and (not isinstance(pitch, tuple) or len(pitch) != 2
                                  or not all(_finite_number(v) and v > 0 for v in pitch)):
            return False
    for key in identity.keys() - {"confirmMask", "layoutPitchMm"}:
        if any(v is not None and not isinstance(v, str)
               for v in (historical[key], identity[key])):
            return False
    return historical == identity


def _digital_evidence(selection, context, history):
    """Match explicitly supplied observations to one complete design/editor context."""
    if context is None:
        context = {}
    if not isinstance(context, dict) or set(context) - set(_CONTEXT_FIELDS):
        raise ValueError("Invalid evidence context")
    if any(v is not None and not isinstance(v, str) for v in context.values()):
        raise ValueError("Evidence context identifiers must be strings or null")
    optical = selection.get("optical", {})
    source = optical.get("sourceSvg")
    identity = {key: context.get(key) for key in _CONTEXT_FIELDS}
    identity.update({key: selection[key] for key in ("profileId", "profile", "process", "variant", "surface")})
    identity.update(orientation=selection["physicalOrientation"]["value"],
                    layoutPitchMm=selection["layoutPitchMm"]["value"],
                    sourceSha256=sha256(source.encode("utf-8")).hexdigest() if source is not None else None,
                    **{key: optical.get(key) for key in ("led", "polarity", "intent", "confirmMask")})
    required = (*_CONTEXT_FIELDS, "profileId", "profile", "process", "variant", "surface",
                "orientation", "sourceSha256", "intent")
    if selection["process"] != "dye-sub":
        required += ("polarity",)
    if selection["process"] == "shine-through":
        required += ("led",)
    requested_method = {"dye-sub": "dye-sub", "laser-opaque": "laser"}.get(selection["process"])
    complete = (identity["markingMethod"] in ("dye-sub", "laser")
                and (requested_method is None or identity["markingMethod"] == requested_method)
                and selection["variant"] in _FAMILY_VARIANTS[selection["profile"]]
                and selection["variant"] != "thumb-unspecified"
                and selection["surface"] == "top"
                and identity["channel"] in ("stock", "custom")
                and all(_known(identity[key]) for key in required))
    records = deepcopy(list(history))
    applicable = []
    for record in records:
        if not isinstance(record, dict) or not isinstance(record.get("context"), dict):
            raise ValueError("Digital observation requires a context record")
        if record.get("status") not in ("accepted", "rejected", "relative", "inconclusive"):
            raise ValueError("Unsupported digital observation status")
        if (complete and _matching_identity(record["context"], identity)
                and record.get("method") in ("editor", "screenshot") and all(
                _known(record.get(key)) for key in ("observation", "source", "date"))):
            observation = deepcopy(record)
            metric = _metric_reference(record.get("scaleReference"), record["source"],
                                       record.get("measurementMm"))
            if record["method"] == "screenshot":
                observation.setdefault("measurementMm", None)
            if record["method"] == "screenshot" and not metric:
                if observation["status"] == "accepted":
                    observation["status"] = "relative"
                observation["measurementMm"] = None
            if "measurementMm" in observation and not metric:
                observation["measurementMm"] = None
            applicable.append(observation)
    statuses = {record["status"] for record in applicable}
    status = next(iter(statuses)) if len(statuses) == 1 else "inconclusive" if statuses else "unverified"
    return {"context": identity, "history": records, "applicable": applicable,
            "status": status, "scope": "caller_digital_observation"}


def _selection_identifier(value, field):
    if value is not None and (not isinstance(value, str) or not value.strip()):
        raise ValueError(f"Invalid {field}: expected nonempty string or null")
    return value


class ProfileManager:
    def __init__(self, historical_profiles):
        self._historical = deepcopy(historical_profiles)

    def catalog(self):
        """Return historical profiles and LP combination descriptors, not geometry profiles."""
        catalog = deepcopy(self._historical)
        for profile_id, (family, process, stock, custom, stock_refs) in _LOW_PROFILE_COMBINATIONS.items():
            method, method_refs = _STOCK_MARKING_METHOD.get(profile_id, (None, ()))
            catalog[profile_id] = {
                "profile": family, "process": process,
                "stockMarkingMethod": _datum(method, "documented" if method else "unverified",
                                             method_refs, "stock_catalogue"),
                "markingMethod": _selected_marking_method(None),
                "surface": "top", "variant": "1u-standard",
                "dimensions": _family_dimensions(family),
                "sizeU": _variant_size(family, "1u-standard"),
                "physicalOrientation": _datum(None, "unverified", (), "physical_mounting"),
                "stem": _datum("Choc V1" if family == "MBK" else "MX cross",
                               "documented", ("F01", "F03", "F12") if family == "MBK"
                               else ("F02", "F03", "F07", "F10"), "family_classification"),
                "mold": None, "revision": None, "mechanicalCompatibility": None,
                "layoutPitchMm": _layout_pitch(None),
                "topProjectedMm": None, "topRadiiMm": None,
                "drawingAreaMm": None, "safeRegionMm": None, "marginMm": None,
                "minStrokeMm": None, "minGapMm": None, "resolutionMm": None,
                "registrationToleranceMm": None, "repeatabilityMm": None,
                "calibrationStatus": "unverified", "regionScope": "absent",
                "containment": None,
                "evidence": {
                    "scope": "combination_catalogue",
                    "source": "ZKS-LP-01.1-AUDITORIA.md",
                    "stock": stock, "stockRefs": stock_refs,
                    "custom": custom, "customRefs": ("F09",),
                    "editor": "unverified", "physical": "unverified",
                },
                "variantEvidence": {
                    "scope": "family_catalogue_not_process",
                    "source": "ZKS-LP-01.1-AUDITORIA.md",
                    "variants": deepcopy(_FAMILY_VARIANTS[family]),
                },
                "productionAllowed": False,
            }
        return catalog

    def resolve_selection(self, profile_id, *, variant="1u-standard", surface="top", layout_pitch_mm=None, physical_orientation=None, optical=None, evidence_context=None,
                          evidence_history=()):
        """Resolve a low-profile combination; other requests remain ineligible."""
        if profile_id not in _LOW_PROFILE_COMBINATIONS:
            raise KeyError(profile_id)
        variant = _selection_identifier(variant, "variant")
        surface = _selection_identifier(surface, "surface")
        selection = self.catalog()[profile_id]
        selection.update(profileId=profile_id, variant=variant, surface=surface,
                         layoutPitchMm=_layout_pitch(layout_pitch_mm),
                         dimensions=_family_dimensions(selection["profile"], variant),
                         sizeU=_variant_size(selection["profile"], variant),
                         physicalOrientation=_datum(physical_orientation,
                             "unverified" if physical_orientation is None else "caller_provided",
                             () if physical_orientation is None else ("caller",), "physical_mounting"),
                         draftEligible=variant == "1u-standard" and surface == "top")
        if selection["draftEligible"]:
            selection["variantStatus"] = "priority_draft"
        elif variant in selection["variantEvidence"]["variants"]:
            selection["variantStatus"] = "informational"
        else:
            selection["variantStatus"] = "not_in_catalogue"
        if optical is not None:
            selection["optical"] = _resolve_optical(selection["process"], optical)
        if evidence_context is not None or evidence_history:
            selection["digitalEvidence"] = _digital_evidence(selection, evidence_context, evidence_history)
            selection["markingMethod"] = _selected_marking_method(
                selection["digitalEvidence"]["context"]["markingMethod"])
        return selection

    def evaluate_drawing(self, selection, drawing, *, safe_region=None, offsets=None, allow_reposition=False, obstacles=(),
                         manual_overrides_optical=False):
        """Evaluate an admitted Drawing only in a caller-supplied experimental region."""
        from zks_geometry import Drawing, GeometryError, assess_containment
        from zks_geometry.guard import validate_polygon

        if not isinstance(selection, dict) or selection.get("profileId") not in _LOW_PROFILE_COMBINATIONS:
            raise ValueError("Unknown low-profile selection")
        family, process, *_ = _LOW_PROFILE_COMBINATIONS[selection["profileId"]]
        if (selection.get("profile"), selection.get("process")) != (family, process):
            raise ValueError("Inconsistent low-profile combination identity")
        for field in ("variant", "surface"):
            if field not in selection:
                raise ValueError(f"Missing {field} identity")
        variant = _selection_identifier(selection["variant"], "variant")
        surface = _selection_identifier(selection["surface"], "surface")
        eligible = variant == "1u-standard" and surface == "top"
        if selection.get("draftEligible") is not eligible:
            raise ValueError("Inconsistent low-profile draft eligibility")
        if not isinstance(drawing, Drawing):
            raise GeometryError("An admitted Drawing is required")
        optical = selection.get("optical")
        if optical is not None:
            optical = _resolve_optical(process, {key: optical.get(key) for key in
                ("sourceSvg", "intent", "confirmMask", "led", "polarity")})
            if optical["sourceSvg"] != drawing.original_svg or optical["intent"] != "monochrome":
                raise ValueError("Drawing must correspond to the explicitly selected monochrome source")
        containment, evaluated_region = None, None
        if safe_region is None:
            reason = "region_absent"
        elif not eligible:
            validate_polygon(safe_region)
            reason = "selection_ineligible"
        else:
            containment = assess_containment(drawing, safe_region)
            evaluated_region = safe_region
            reason = None
        result = {"containment": containment,
                "regionScope": "absent" if safe_region is None else "experimental",
                "evaluatedRegion": evaluated_region, "evaluationReason": reason,
                "topologyStatus": drawing.topology_status,
                "totalBoundMm": drawing.analysis_error.total_bound_mm,
                "calibrationStatus": "unverified", "productionAllowed": False}
        if optical is not None or "digitalEvidence" in selection:
            # Recompute observation applicability, not from the mutable output status.
            result["evidence"] = deepcopy(self.catalog()[selection["profileId"]]["evidence"])
            if optical is not None:
                result["optical"] = optical
            if "digitalEvidence" in selection:
                digital = selection["digitalEvidence"]
                context = {key: digital["context"].get(key) for key in _CONTEXT_FIELDS}
                result["digitalEvidence"] = _digital_evidence(
                    dict(selection, optical=optical or {}), context, digital["history"])
                result["markingMethod"] = _selected_marking_method(
                    result["digitalEvidence"]["context"]["markingMethod"])
        if type(allow_reposition) is not bool:
            raise ValueError("Explicit boolean reposition authorization required")
        if type(manual_overrides_optical) is not bool or (manual_overrides_optical and offsets is None):
            raise ValueError("Manual override requires explicit offsets and boolean policy")
        obstacles = tuple(obstacles)
        if obstacles and not allow_reposition:
            raise ValueError("Obstacles require explicit reposition authorization")
        if offsets is not None or allow_reposition:
            result["placement"] = _evaluate_placement(drawing, evaluated_region, offsets,
                                                      allow_reposition, obstacles, manual_overrides_optical)
        return result
