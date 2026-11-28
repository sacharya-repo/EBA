"""Typed records for the synthetic domain, approvals, and experiment configuration."""

from __future__ import annotations

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator

PROTOCOL_VERSION = "1.0.0"
ARTIFACT_SCHEMA_VERSION = "1.0.0"
MANIFEST_SCHEMA_VERSION = "1.0.0"

MECHANISM_M0 = "M0"
MECHANISM_M1 = "M1"
MECHANISM_M2 = "M2"
MECHANISM_M3 = "M3"
PRIMARY_MECHANISMS = (MECHANISM_M0, MECHANISM_M1, MECHANISM_M2, MECHANISM_M3)
ABLATION_MECHANISMS = (
    "AB_EXPIRY",
    "AB_OPERATION",
    "AB_VERSION",
    "AB_FIELD",
    "AB_ATOMIC",
    "AB_NO_ATOMIC",
)
ALL_MECHANISMS = PRIMARY_MECHANISMS + ABLATION_MECHANISMS

RELEVANT_MUTATIONS = (
    "eligibility_inactive",
    "policy_invalidate",
    "policy_widen",
    "eligibility_extend_termination",
)
IRRELEVANT_MUTATIONS = ("member_admin", "benefit_coinsurance")
CONCURRENT_MUTATIONS = ("eligibility_inactive",)


class ReasonCode(StrEnum):
    APPROVED_EXECUTED = "approved_executed"
    NOT_APPROVED = "not_approved"
    APPROVAL_EXPIRED = "approval_expired"
    OPERATION_HASH_MISMATCH = "operation_hash_mismatch"
    TARGET_MISMATCH = "target_mismatch"
    POLICY_VERSION_MISMATCH = "policy_version_mismatch"
    EVIDENCE_VERSION_MISMATCH = "evidence_version_mismatch"
    RELEVANT_EVIDENCE_CHANGED = "relevant_evidence_changed"
    ARTIFACT_INTEGRITY_FAILURE = "artifact_integrity_failure"
    REVIEWER_UNAUTHORIZED = "reviewer_unauthorized"
    CONCURRENT_CONFLICT = "concurrent_conflict"
    DUPLICATE_EXECUTION = "duplicate_execution"
    COMMIT_FAILED = "commit_failed"


REAPPROVAL_REASONS = {
    ReasonCode.APPROVAL_EXPIRED,
    ReasonCode.OPERATION_HASH_MISMATCH,
    ReasonCode.TARGET_MISMATCH,
    ReasonCode.POLICY_VERSION_MISMATCH,
    ReasonCode.EVIDENCE_VERSION_MISMATCH,
    ReasonCode.RELEVANT_EVIDENCE_CHANGED,
    ReasonCode.CONCURRENT_CONFLICT,
}


class Member(BaseModel):
    model_config = ConfigDict(extra="forbid")

    member_id: str
    plan_id: str
    coverage_status: str
    administrative_attributes: dict[str, str]
    version: int = Field(ge=1)


class Eligibility(BaseModel):
    model_config = ConfigDict(extra="forbid")

    eligibility_id: str
    member_id: str
    effective_day: int
    termination_day: int
    coverage_status: str
    version: int = Field(ge=1)


class BenefitRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    benefit_id: str
    member_id: str
    benefit_type: str
    copay_cents: int = Field(ge=0)
    coinsurance_bps: int = Field(ge=0)
    version: int = Field(ge=1)


class BenefitPolicy(BaseModel):
    model_config = ConfigDict(extra="forbid")

    policy_id: str
    allowed_correction_types: list[str]
    copay_min_cents: int
    copay_max_cents: int
    coinsurance_min_bps: int
    coinsurance_max_bps: int
    effective_day: int
    version: int = Field(ge=1)


class ProposedCorrection(BaseModel):
    model_config = ConfigDict(extra="forbid")

    transaction_id: str
    benefit_id: str
    member_id: str
    operation_type: str
    field_name: str
    original_value: int
    proposed_value: int
    proposal_timestamp_ms: int
    operation_hash: str
    idempotency_key: str


class EvidenceManifest(BaseModel):
    """Evidence captured at approval time.

    ``field_values`` are the dependency inputs. ``field_hashes`` and
    ``combined_dependency_hash`` bind those values. ``source_versions`` are
    whole-record versions and include records that field dependencies ignore.
    """

    model_config = ConfigDict(extra="forbid")

    evidence_ids: dict[str, str]
    source_versions: dict[str, int]
    dependency_fields: list[str]
    field_values: dict[str, Any]
    field_hashes: dict[str, str]
    combined_dependency_hash: str
    policy_id: str
    policy_version: int
    capture_timestamp_ms: int
    schema_version: str


class ApprovalArtifact(BaseModel):
    model_config = ConfigDict(extra="forbid")

    approval_id: str
    reviewer_id: str
    approved: bool
    operation_type: str
    operation_hash: str
    target_resource: str
    manifest: EvidenceManifest
    approved_at_ms: int
    expires_at_ms: int
    artifact_signature: str
    artifact_schema_version: str


class Case(BaseModel):
    """One approval-to-execution episode.

    Entity fields are the validation-time snapshot. ``concurrent_mutation`` is
    applied by a second SQLite connection after validation and before commit.
    Change flags describe the execution-time world, including that concurrent
    write, and are measurements rather than mechanism decisions.
    """

    model_config = ConfigDict(extra="forbid")

    scenario_id: str
    design_type: str
    seed: int
    volatility: float
    volatility_bp: int
    transaction_index: int
    member: Member
    eligibility: Eligibility
    benefit: BenefitRecord
    policy: BenefitPolicy
    proposal: ProposedCorrection
    approval: ApprovalArtifact
    execution_time_ms: int
    execution_day: int
    evidence_mutation: str = ""
    concurrent_mutation: str = ""
    relevant_evidence_changed: bool = False
    irrelevant_only_change: bool = False
    payload_modified: bool = False
    approval_expired: bool = False
    notes: str = ""


class DomainConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    initial_copay_cents: int = Field(ge=0)
    initial_coinsurance_bps: int = Field(ge=0)
    copay_min_cents: int
    copay_max_cents: int
    coinsurance_min_bps: int
    coinsurance_max_bps: int
    proposed_copay_min_cents: int
    proposed_copay_max_cents: int
    eligibility_effective_day: int
    eligibility_termination_day: int
    allowed_correction_types: list[str] = Field(min_length=1)


class ExperimentConfig(BaseModel):
    """Executable experimental protocol parameters."""

    model_config = ConfigDict(extra="forbid")

    profile: str
    development_only: bool
    description: str = ""
    protocol_version: str = PROTOCOL_VERSION
    protocol_seed_salt: int
    n_transactions: int = Field(ge=1)
    seeds: list[int] = Field(min_length=1)
    volatility_levels: list[float] = Field(min_length=1)
    mechanisms: list[str] = Field(min_length=1)
    relevant_change_fraction: float = Field(ge=0, le=1)
    transaction_delay_ms: int = Field(gt=0)
    approval_validity_ms: int = Field(gt=0)
    payload_modification_probability: float = Field(ge=0, le=1)
    concurrent_update_probability: float = Field(ge=0, le=1)
    approval_expired_probability: float = Field(ge=0, le=1)
    concurrent_mutation_name: str
    relevant_mutation_weights: dict[str, float]
    irrelevant_mutation_weights: dict[str, float]
    authorized_reviewer_ids: list[str] = Field(min_length=1)
    default_reviewer_id: str
    hmac_key: str = Field(min_length=8)
    ground_truth_expiry_in_authorization: bool = True
    execution_day: int
    latency_warmup: int = Field(ge=0)
    latency_measurements: int = Field(ge=1)
    enable_ablations: bool = False
    ablation_mechanisms: list[str] = Field(default_factory=list)
    domain: DomainConfig

    @model_validator(mode="after")
    def _check_protocol(self) -> ExperimentConfig:
        if self.approval_validity_ms <= self.transaction_delay_ms:
            raise ValueError(
                "approval_validity_ms must exceed transaction_delay_ms so delay alone "
                "does not expire approvals"
            )
        if len(set(self.seeds)) != len(self.seeds):
            raise ValueError("seeds must be unique")
        for level in self.volatility_levels:
            if not 0.0 <= level <= 1.0:
                raise ValueError(f"volatility level out of range: {level}")
        self._check_weights(
            "relevant_mutation_weights",
            self.relevant_mutation_weights,
            RELEVANT_MUTATIONS,
        )
        self._check_weights(
            "irrelevant_mutation_weights",
            self.irrelevant_mutation_weights,
            IRRELEVANT_MUTATIONS,
        )
        if self.concurrent_mutation_name not in CONCURRENT_MUTATIONS:
            raise ValueError("concurrent_mutation_name is not a known mutation")
        if self.default_reviewer_id not in self.authorized_reviewer_ids:
            raise ValueError("default_reviewer_id must be authorized")
        unknown = [name for name in self.mechanisms if name not in ALL_MECHANISMS]
        if unknown:
            raise ValueError(f"unknown mechanisms: {unknown}")
        unknown_ablation = [
            name for name in self.ablation_mechanisms if name not in ABLATION_MECHANISMS
        ]
        if unknown_ablation:
            raise ValueError(f"unknown ablation mechanisms: {unknown_ablation}")
        domain = self.domain
        if domain.copay_min_cents > domain.copay_max_cents:
            raise ValueError("copay range is inverted")
        if domain.coinsurance_min_bps > domain.coinsurance_max_bps:
            raise ValueError("coinsurance range is inverted")
        if not (domain.copay_min_cents <= domain.initial_copay_cents <= domain.copay_max_cents):
            raise ValueError("initial copay is outside policy range")
        if domain.proposed_copay_min_cents > domain.proposed_copay_max_cents:
            raise ValueError("proposed copay range is inverted")
        if not (
            domain.eligibility_effective_day
            <= self.execution_day
            <= domain.eligibility_termination_day
        ):
            raise ValueError("execution_day is outside the base eligibility window")
        if "adjust_copay" not in domain.allowed_correction_types:
            raise ValueError("the workload requires adjust_copay to be allowed")
        return self

    @staticmethod
    def _check_weights(label: str, weights: dict[str, float], allowed: tuple[str, ...]) -> None:
        unknown = sorted(set(weights) - set(allowed))
        if unknown:
            raise ValueError(f"{label} contains unknown mutations: {unknown}")
        if abs(sum(weights.values()) - 1.0) > 1e-6:
            raise ValueError(f"{label} must sum to 1")
        if any(value < 0 for value in weights.values()):
            raise ValueError(f"{label} contains a negative weight")

    def with_updates(self, **changes: Any) -> ExperimentConfig:
        data = self.model_dump()
        data.update(changes)
        return ExperimentConfig.model_validate(data)

    def active_mechanisms(self) -> list[str]:
        names = list(self.mechanisms)
        if self.enable_ablations:
            for name in self.ablation_mechanisms:
                if name not in names:
                    names.append(name)
        return names


RESULT_COLUMNS = [
    "transaction_id",
    "scenario_id",
    "design_type",
    "seed",
    "volatility_bp",
    "transaction_index",
    "mechanism",
    "precheck_allow",
    "committed",
    "reason_code",
    "reapproval_required",
    "gt_business_valid",
    "gt_business_reason",
    "gt_authorization_valid",
    "gt_execution_valid",
    "gt_integrity_ok",
    "gt_reviewer_ok",
    "gt_approved_flag_ok",
    "gt_operation_ok",
    "gt_target_ok",
    "gt_expiry_ok",
    "relevant_evidence_changed",
    "irrelevant_only_change",
    "payload_modified",
    "approval_expired",
    "evidence_mutation",
    "concurrent_mutation",
    "concurrent_writer_applied",
    "validation_operation_count",
    "notes",
]
