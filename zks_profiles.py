"""Profile Manager — S-P, independent of the geometry engine."""
from copy import deepcopy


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


class ProfileManager:
    def __init__(self, historical_profiles):
        self._historical = deepcopy(historical_profiles)

    def catalog(self):
        """Return historical profiles and V1 combination descriptors, not geometry profiles."""
        catalog = deepcopy(self._historical)
        for profile_id, (family, process, stock, custom, stock_refs) in _LOW_PROFILE_COMBINATIONS.items():
            catalog[profile_id] = {
                "profile": family, "process": process,
                "surface": "top", "variant": "1u-standard",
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

    def resolve_selection(self, profile_id, *, variant="1u-standard", surface="top"):
        """Resolve a low-profile combination; other requests remain ineligible."""
        if profile_id not in _LOW_PROFILE_COMBINATIONS:
            raise KeyError(profile_id)
        selection = self.catalog()[profile_id]
        selection.update(profileId=profile_id, variant=variant, surface=surface,
                         draftEligible=variant == "1u-standard" and surface == "top")
        if selection["draftEligible"]:
            selection["variantStatus"] = "priority_draft"
        elif variant in selection["variantEvidence"]["variants"]:
            selection["variantStatus"] = "informational"
        else:
            selection["variantStatus"] = "not_in_catalogue"
        return selection
