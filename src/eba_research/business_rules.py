"""Synthetic business rules for benefit-record corrections.

These rules are study assumptions. They are not an insurer's policy and they
are not consulted by the approval mechanisms. Ground truth calls this module.
Mechanisms M0–M3 do not.
"""

from __future__ import annotations

from eba_research.models import BenefitPolicy, BenefitRecord, Eligibility, ProposedCorrection


def is_business_valid(
    eligibility: Eligibility,
    benefit: BenefitRecord,
    policy: BenefitPolicy,
    proposal: ProposedCorrection,
    execution_day: int,
) -> tuple[bool, str]:
    """Return whether current synthetic rules permit the proposal.

    ``Member.coverage_status`` and administrative attributes are intentionally
    ignored. Eligibility is the coverage source in this study.
    """

    if benefit.member_id != eligibility.member_id or proposal.member_id != benefit.member_id:
        return False, "member_mismatch"
    if proposal.benefit_id != benefit.benefit_id:
        return False, "benefit_mismatch"
    if eligibility.coverage_status != "active":
        return False, "eligibility_inactive"
    if not (eligibility.effective_day <= execution_day <= eligibility.termination_day):
        return False, "outside_coverage_window"
    if proposal.operation_type not in policy.allowed_correction_types:
        return False, "operation_not_allowed"
    if proposal.operation_type == "adjust_copay":
        if not (policy.copay_min_cents <= proposal.proposed_value <= policy.copay_max_cents):
            return False, "copay_out_of_range"
        return True, "permitted"
    if proposal.operation_type == "adjust_coinsurance":
        if not (
            policy.coinsurance_min_bps <= proposal.proposed_value <= policy.coinsurance_max_bps
        ):
            return False, "coinsurance_out_of_range"
        return True, "permitted"
    return False, "unknown_operation"
