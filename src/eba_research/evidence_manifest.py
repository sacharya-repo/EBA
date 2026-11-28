"""Canonical hashing and evidence-dependency manifests.

Field hashes describe the inputs a copay or coinsurance correction depends on.
Whole-record versions are stored separately so indiscriminate version checks
can be compared with dependency checks.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any

from pydantic import BaseModel, ConfigDict

from eba_research.models import (
    MANIFEST_SCHEMA_VERSION,
    BenefitPolicy,
    BenefitRecord,
    Eligibility,
    EvidenceManifest,
    Member,
)


def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def content_hash(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def dependency_values(
    eligibility: Eligibility,
    benefit: BenefitRecord,
    policy: BenefitPolicy,
    operation_type: str,
) -> dict[str, Any]:
    """Return the field values that are material to ``operation_type``.

    Member administrative attributes and non-target benefit fields are omitted
    on purpose. Version-bound approval still sees those records through
    ``source_versions``.
    """

    values: dict[str, Any] = {
        "benefit.benefit_id": benefit.benefit_id,
        "benefit.member_id": benefit.member_id,
        "eligibility.coverage_status": eligibility.coverage_status,
        "eligibility.effective_day": eligibility.effective_day,
        "eligibility.eligibility_id": eligibility.eligibility_id,
        "eligibility.member_id": eligibility.member_id,
        "eligibility.termination_day": eligibility.termination_day,
        "policy.allowed_correction_types": sorted(policy.allowed_correction_types),
        "policy.policy_id": policy.policy_id,
    }
    if operation_type == "adjust_copay":
        values["benefit.copay_cents"] = benefit.copay_cents
        values["policy.copay_max_cents"] = policy.copay_max_cents
        values["policy.copay_min_cents"] = policy.copay_min_cents
    elif operation_type == "adjust_coinsurance":
        values["benefit.coinsurance_bps"] = benefit.coinsurance_bps
        values["policy.coinsurance_max_bps"] = policy.coinsurance_max_bps
        values["policy.coinsurance_min_bps"] = policy.coinsurance_min_bps
    else:
        raise ValueError(f"unsupported operation_type: {operation_type}")
    return values


def hash_dependency_values(values: dict[str, Any]) -> tuple[dict[str, str], str]:
    field_hashes = {key: content_hash(value) for key, value in values.items()}
    return field_hashes, content_hash(field_hashes)


def source_versions(
    member: Member,
    eligibility: Eligibility,
    benefit: BenefitRecord,
    policy: BenefitPolicy,
) -> dict[str, int]:
    return {
        "benefit": benefit.version,
        "eligibility": eligibility.version,
        "member": member.version,
        "policy": policy.version,
    }


def build_manifest(
    member: Member,
    eligibility: Eligibility,
    benefit: BenefitRecord,
    policy: BenefitPolicy,
    operation_type: str,
    capture_timestamp_ms: int,
) -> EvidenceManifest:
    values = dependency_values(eligibility, benefit, policy, operation_type)
    field_hashes, combined = hash_dependency_values(values)
    versions = source_versions(member, eligibility, benefit, policy)
    return EvidenceManifest(
        evidence_ids={
            "benefit": benefit.benefit_id,
            "eligibility": eligibility.eligibility_id,
            "member": member.member_id,
            "policy": policy.policy_id,
        },
        source_versions=versions,
        dependency_fields=sorted(values),
        field_values=values,
        field_hashes=field_hashes,
        combined_dependency_hash=combined,
        policy_id=policy.policy_id,
        policy_version=policy.version,
        capture_timestamp_ms=capture_timestamp_ms,
        schema_version=MANIFEST_SCHEMA_VERSION,
    )


class EvidenceDiff(BaseModel):
    model_config = ConfigDict(extra="forbid")

    relevant_changed: bool
    version_changed: bool
    irrelevant_only: bool
    policy_version_changed: bool
    changed_fields: list[str]


def compare_parts(
    manifest: EvidenceManifest,
    member: Member,
    eligibility: Eligibility,
    benefit: BenefitRecord,
    policy: BenefitPolicy,
    operation_type: str,
) -> EvidenceDiff:
    values = dependency_values(eligibility, benefit, policy, operation_type)
    field_hashes, combined = hash_dependency_values(values)
    changed_fields = sorted(
        key for key, digest in field_hashes.items() if manifest.field_hashes.get(key) != digest
    )
    versions = source_versions(member, eligibility, benefit, policy)
    relevant = combined != manifest.combined_dependency_hash or bool(changed_fields)
    version_changed = versions != manifest.source_versions
    return EvidenceDiff(
        relevant_changed=relevant,
        version_changed=version_changed,
        irrelevant_only=version_changed and not relevant,
        policy_version_changed=versions["policy"] != manifest.source_versions["policy"],
        changed_fields=changed_fields,
    )
