"""Approval mechanisms behind one specification-driven decision procedure.

M0–M3 are presets. Ablations change individual controls. Baselines implement
the checks in their definitions and skip checks that are outside those
definitions. They are not given failing stubs.

Validation reads the case snapshot. It does not apply ``concurrent_mutation``
and it does not call the business-rule or ground-truth modules.
"""

from __future__ import annotations

from dataclasses import dataclass

from eba_research.approval_artifact import verify_artifact
from eba_research.evidence_manifest import compare_parts, source_versions
from eba_research.models import (
    MECHANISM_M0,
    MECHANISM_M1,
    MECHANISM_M2,
    MECHANISM_M3,
    REAPPROVAL_REASONS,
    Case,
    ExperimentConfig,
    ReasonCode,
)


@dataclass(frozen=True)
class MechanismSpec:
    name: str
    display_name: str
    check_expiry: bool = False
    check_operation: bool = False
    check_target: bool = False
    check_policy_version: bool = False
    check_record_versions: bool = False
    check_field_dependencies: bool = False
    check_integrity: bool = False
    check_reviewer: bool = False
    commit_mode: str = "write_only"

    def enabled_controls(self) -> dict[str, bool | str]:
        return {
            "check_expiry": self.check_expiry,
            "check_operation": self.check_operation,
            "check_target": self.check_target,
            "check_policy_version": self.check_policy_version,
            "check_record_versions": self.check_record_versions,
            "check_field_dependencies": self.check_field_dependencies,
            "check_integrity": self.check_integrity,
            "check_reviewer": self.check_reviewer,
            "commit_mode": self.commit_mode,
        }


@dataclass(frozen=True)
class Decision:
    allow: bool
    reason_code: str
    reapproval_required: bool
    checks_performed: tuple[str, ...]
    operation_count: int


def _reject(reason: ReasonCode, checks: list[str]) -> Decision:
    return Decision(
        allow=False,
        reason_code=reason.value,
        reapproval_required=reason in REAPPROVAL_REASONS,
        checks_performed=tuple(checks),
        operation_count=len(checks),
    )


def decide(spec: MechanismSpec, case: Case, config: ExperimentConfig) -> Decision:
    """Return the pre-commit decision.

    Check order is part of the protocol because it determines the primary
    reason code when more than one check would fail.
    """

    checks: list[str] = []
    approval = case.approval
    if spec.check_integrity:
        checks.append("artifact_integrity")
        if not verify_artifact(approval, config.hmac_key):
            return _reject(ReasonCode.ARTIFACT_INTEGRITY_FAILURE, checks)
    if spec.check_reviewer:
        checks.append("reviewer_authorization")
        if approval.reviewer_id not in config.authorized_reviewer_ids:
            return _reject(ReasonCode.REVIEWER_UNAUTHORIZED, checks)
    checks.append("approved_flag")
    if not approval.approved:
        return _reject(ReasonCode.NOT_APPROVED, checks)
    if spec.check_expiry:
        checks.append("expiry")
        if case.execution_time_ms > approval.expires_at_ms:
            return _reject(ReasonCode.APPROVAL_EXPIRED, checks)
    if spec.check_target:
        checks.append("target_resource")
        if case.proposal.benefit_id != approval.target_resource:
            return _reject(ReasonCode.TARGET_MISMATCH, checks)
    if spec.check_operation:
        checks.append("operation_hash")
        if case.proposal.operation_hash != approval.operation_hash:
            return _reject(ReasonCode.OPERATION_HASH_MISMATCH, checks)
    if spec.check_policy_version:
        checks.append("policy_version")
        if case.policy.version != approval.manifest.source_versions["policy"]:
            return _reject(ReasonCode.POLICY_VERSION_MISMATCH, checks)
    if spec.check_record_versions:
        checks.append("record_versions")
        current = source_versions(case.member, case.eligibility, case.benefit, case.policy)
        if current != approval.manifest.source_versions:
            return _reject(ReasonCode.EVIDENCE_VERSION_MISMATCH, checks)
    if spec.check_field_dependencies:
        checks.append("field_dependencies")
        diff = compare_parts(
            approval.manifest,
            case.member,
            case.eligibility,
            case.benefit,
            case.policy,
            case.proposal.operation_type,
        )
        if diff.relevant_changed:
            return _reject(ReasonCode.RELEVANT_EVIDENCE_CHANGED, checks)
    return Decision(
        allow=True,
        reason_code=ReasonCode.APPROVED_EXECUTED.value,
        reapproval_required=False,
        checks_performed=tuple(checks),
        operation_count=len(checks),
    )


def _named(name: str, display_name: str, **flags: bool | str) -> MechanismSpec:
    return MechanismSpec(name=name, display_name=display_name, **flags)  # type: ignore[arg-type]


SPECS: dict[str, MechanismSpec] = {
    MECHANISM_M0: _named(
        MECHANISM_M0,
        "Conventional approval",
    ),
    MECHANISM_M1: _named(
        MECHANISM_M1,
        "Time-bound approval",
        check_expiry=True,
    ),
    MECHANISM_M2: _named(
        MECHANISM_M2,
        "Version-bound approval",
        check_expiry=True,
        check_operation=True,
        check_target=True,
        check_policy_version=True,
        check_record_versions=True,
    ),
    MECHANISM_M3: _named(
        MECHANISM_M3,
        "Dependency-aware evidence-bound approval",
        check_expiry=True,
        check_operation=True,
        check_target=True,
        check_field_dependencies=True,
        check_integrity=True,
        check_reviewer=True,
        commit_mode="conditional_evidence",
    ),
    "AB_EXPIRY": _named("AB_EXPIRY", "Ablation: expiry only", check_expiry=True),
    "AB_OPERATION": _named(
        "AB_OPERATION",
        "Ablation: expiry and operation binding",
        check_expiry=True,
        check_operation=True,
        check_target=True,
    ),
    "AB_VERSION": _named(
        "AB_VERSION",
        "Ablation: whole-record versions",
        check_expiry=True,
        check_operation=True,
        check_target=True,
        check_policy_version=True,
        check_record_versions=True,
    ),
    "AB_FIELD": _named(
        "AB_FIELD",
        "Ablation: field dependencies without integrity or atomic commit",
        check_expiry=True,
        check_operation=True,
        check_target=True,
        check_field_dependencies=True,
    ),
    "AB_ATOMIC": _named(
        "AB_ATOMIC",
        "Ablation: full evidence-bound approval",
        check_expiry=True,
        check_operation=True,
        check_target=True,
        check_field_dependencies=True,
        check_integrity=True,
        check_reviewer=True,
        commit_mode="conditional_evidence",
    ),
    "AB_NO_ATOMIC": _named(
        "AB_NO_ATOMIC",
        "Ablation: evidence-bound checks without conditional commit",
        check_expiry=True,
        check_operation=True,
        check_target=True,
        check_field_dependencies=True,
        check_integrity=True,
        check_reviewer=True,
        commit_mode="write_only",
    ),
}


def get_spec(name: str) -> MechanismSpec:
    try:
        return SPECS[name]
    except KeyError as exc:
        raise KeyError(f"unknown approval mechanism: {name}") from exc
