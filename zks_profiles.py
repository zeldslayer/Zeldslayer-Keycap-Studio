"""Profile Manager — S-P, independent of the geometry engine."""
from copy import deepcopy
import math


_LOW_PROFILE_COMBINATIONS = {
    "LP-01": ("MBK", "dye-sub", "documented", "not_confirmed", ("F01", "F05", "F12")),
    "LP-02": ("MBK", "shine-through", "documented", "listed", ("F01", "F06")),
    "LP-03": ("LPF", "dye-sub", "not_confirmed", "not_confirmed", ("F02", "F08")),
    "LP-04": ("LPF", "laser-opaque", "not_confirmed", "not_confirmed", ("F07", "F08")),
    "LP-05": ("LPF", "shine-through", "documented", "listed", ("F07", "F08")),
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


class ProfileManager:
    def __init__(self, historical_profiles):
        self._historical = deepcopy(historical_profiles)

    def catalog(self):
        """Return historical profiles and LP combination descriptors, not geometry profiles."""
        catalog = deepcopy(self._historical)
        for profile_id, (family, process, stock, custom, stock_refs) in _LOW_PROFILE_COMBINATIONS.items():
            catalog[profile_id] = {
                "profile": family, "process": process,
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

    def resolve_selection(self, profile_id, *, variant="1u-standard", surface="top", layout_pitch_mm=None, physical_orientation=None):
        """Resolve a low-profile combination; other requests remain ineligible."""
        if profile_id not in _LOW_PROFILE_COMBINATIONS:
            raise KeyError(profile_id)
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
        variant, surface = selection.get("variant"), selection.get("surface")
        if not isinstance(variant, str) or not isinstance(surface, str):
            raise ValueError("Incomplete variant or surface identity")
        eligible = variant == "1u-standard" and surface == "top"
        if selection.get("draftEligible") is not eligible:
            raise ValueError("Inconsistent low-profile draft eligibility")
        if not isinstance(drawing, Drawing):
            raise GeometryError("An admitted Drawing is required")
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
