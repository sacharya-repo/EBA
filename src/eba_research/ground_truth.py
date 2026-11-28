"""Independent ground-truth labels.

Authorization validity is the scope of the human approval act: an authorized
reviewer, an intact artifact, the approved operation and target, and, when
configured, the approval validity window. It does not require evidence hashes
to match. That choice is deliberate. Treating an evidence mismatch as an
authorization failure would make dependency-aware approval correct by
definition.

Business validity is the synthetic rule evaluation of the execution-time world,
including a concurrent mutation when one is part of the episode.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from eba_research.approval_artifact import verify_artifact
from eba_research.business_rules import is_business_valid
from eba_research.models import Case, ExperimentConfig
from eba_research.synthetic_data import materialize_execution_state


class GroundTruth(BaseModel):
    model_config = ConfigDict(extra="forbid")

    business_valid: bool
    business_reason: str
    authorization_valid: bool
    execution_valid: bool
    integrity_ok: bool
    reviewer_ok: bool
    approved_flag_ok: bool
    operation_ok: bool
    target_ok: bool
    expiry_ok: bool


def evaluate(case: Case, config: ExperimentConfig) -> GroundTruth:
    observed = materialize_execution_state(case)
    business_valid, business_reason = is_business_valid(
        observed.eligibility,
        observed.benefit,
        observed.policy,
        observed.proposal,
        observed.execution_day,
    )
    integrity_ok = verify_artifact(case.approval, config.hmac_key)
    reviewer_ok = case.approval.reviewer_id in config.authorized_reviewer_ids
    approved_flag_ok = case.approval.approved
    operation_ok = case.proposal.operation_hash == case.approval.operation_hash
    target_ok = case.proposal.benefit_id == case.approval.target_resource
    if config.ground_truth_expiry_in_authorization:
        expiry_ok = case.execution_time_ms <= case.approval.expires_at_ms
    else:
        expiry_ok = True
    authorization_valid = all(
        [integrity_ok, reviewer_ok, approved_flag_ok, operation_ok, target_ok, expiry_ok]
    )
    return GroundTruth(
        business_valid=business_valid,
        business_reason=business_reason,
        authorization_valid=authorization_valid,
        execution_valid=business_valid and authorization_valid,
        integrity_ok=integrity_ok,
        reviewer_ok=reviewer_ok,
        approved_flag_ok=approved_flag_ok,
        operation_ok=operation_ok,
        target_ok=target_ok,
        expiry_ok=expiry_ok,
    )
