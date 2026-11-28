"""Factories and controlled mutations for the synthetic insurance world."""

from __future__ import annotations

from eba_research.approval_artifact import operation_hash
from eba_research.models import (
    BenefitPolicy,
    BenefitRecord,
    Case,
    Eligibility,
    ExperimentConfig,
    Member,
    ProposedCorrection,
)


def make_member(member_id: str, plan_id: str = "synthetic-plan-a") -> Member:
    return Member(
        member_id=member_id,
        plan_id=plan_id,
        coverage_status="active",
        administrative_attributes={
            "contact_preference": "portal",
            "mailing_note": "synthetic-original",
        },
        version=1,
    )


def make_eligibility(
    eligibility_id: str,
    member_id: str,
    effective_day: int,
    termination_day: int,
) -> Eligibility:
    return Eligibility(
        eligibility_id=eligibility_id,
        member_id=member_id,
        effective_day=effective_day,
        termination_day=termination_day,
        coverage_status="active",
        version=1,
    )


def make_benefit(
    benefit_id: str,
    member_id: str,
    copay_cents: int,
    coinsurance_bps: int,
) -> BenefitRecord:
    return BenefitRecord(
        benefit_id=benefit_id,
        member_id=member_id,
        benefit_type="synthetic_outpatient_visit",
        copay_cents=copay_cents,
        coinsurance_bps=coinsurance_bps,
        version=1,
    )


def make_policy(policy_id: str, config: ExperimentConfig) -> BenefitPolicy:
    domain = config.domain
    return BenefitPolicy(
        policy_id=policy_id,
        allowed_correction_types=list(domain.allowed_correction_types),
        copay_min_cents=domain.copay_min_cents,
        copay_max_cents=domain.copay_max_cents,
        coinsurance_min_bps=domain.coinsurance_min_bps,
        coinsurance_max_bps=domain.coinsurance_max_bps,
        effective_day=domain.eligibility_effective_day,
        version=1,
    )


def blank_proposal(
    *,
    transaction_id: str,
    benefit_id: str,
    member_id: str,
    original_value: int,
    proposed_value: int,
    proposal_timestamp_ms: int,
    operation_type: str = "adjust_copay",
    field_name: str = "copay_cents",
) -> ProposedCorrection:
    proposal = ProposedCorrection(
        transaction_id=transaction_id,
        benefit_id=benefit_id,
        member_id=member_id,
        operation_type=operation_type,
        field_name=field_name,
        original_value=original_value,
        proposed_value=proposed_value,
        proposal_timestamp_ms=proposal_timestamp_ms,
        operation_hash="",
        idempotency_key=f"idem-{transaction_id}",
    )
    proposal.operation_hash = operation_hash(proposal)
    return proposal


def apply_mutation(case: Case, name: str) -> None:
    """Apply one named world or payload change to the validation-time case."""

    if name == "eligibility_inactive":
        case.eligibility.coverage_status = "inactive"
        case.eligibility.version += 1
    elif name == "policy_invalidate":
        case.policy.copay_max_cents = case.proposal.proposed_value - 1
        case.policy.version += 1
    elif name == "policy_widen":
        case.policy.copay_max_cents = case.policy.copay_max_cents + 1000
        case.policy.version += 1
    elif name == "eligibility_extend_termination":
        case.eligibility.termination_day = case.eligibility.termination_day + 30
        case.eligibility.version += 1
    elif name == "member_admin":
        note = case.member.administrative_attributes.get("mailing_note", "")
        case.member.administrative_attributes["mailing_note"] = f"{note}|synthetic-admin-update"
        case.member.version += 1
    elif name == "benefit_coinsurance":
        case.benefit.coinsurance_bps = case.benefit.coinsurance_bps + 50
        case.benefit.version += 1
    elif name == "payload_modify":
        case.proposal.proposed_value = case.proposal.proposed_value + 100
        case.proposal.operation_hash = operation_hash(case.proposal)
    else:
        raise ValueError(f"unknown mutation: {name}")


def materialize_execution_state(case: Case) -> Case:
    """Copy the case and apply a concurrent mutation when one is scheduled.

    Validation reads the original case. Ground truth and change flags read
    this copy, which is the world a conditional commit would observe.
    """

    materialized = case.model_copy(deep=True)
    if materialized.concurrent_mutation:
        concurrent = materialized.concurrent_mutation
        materialized.concurrent_mutation = ""
        apply_mutation(materialized, concurrent)
        materialized.concurrent_mutation = concurrent
    return materialized
