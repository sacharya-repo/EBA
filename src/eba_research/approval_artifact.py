"""Approval artifacts and canonical operation hashes.

Signing is an experimental integrity primitive shared by artifact creation,
mechanism M3, and the independent ground-truth authorization check. It is not
the evidence-bound approval policy.
"""

from __future__ import annotations

import hashlib
import hmac

from eba_research.evidence_manifest import canonical_json, content_hash
from eba_research.models import (
    ARTIFACT_SCHEMA_VERSION,
    ApprovalArtifact,
    EvidenceManifest,
    ProposedCorrection,
)


def operation_payload(proposal: ProposedCorrection) -> dict[str, object]:
    return {
        "benefit_id": proposal.benefit_id,
        "field_name": proposal.field_name,
        "member_id": proposal.member_id,
        "operation_type": proposal.operation_type,
        "original_value": proposal.original_value,
        "proposed_value": proposal.proposed_value,
    }


def operation_hash(proposal: ProposedCorrection) -> str:
    return content_hash(operation_payload(proposal))


def unsigned_body(artifact: ApprovalArtifact) -> dict[str, object]:
    body = artifact.model_dump(mode="json")
    body.pop("artifact_signature", None)
    return body


def sign_body(body: dict[str, object], hmac_key: str) -> str:
    digest = hmac.new(
        hmac_key.encode("utf-8"),
        canonical_json(body).encode("utf-8"),
        hashlib.sha256,
    )
    return digest.hexdigest()


def issue_approval(
    *,
    approval_id: str,
    reviewer_id: str,
    proposal: ProposedCorrection,
    manifest: EvidenceManifest,
    approved_at_ms: int,
    expires_at_ms: int,
    hmac_key: str,
    approved: bool = True,
) -> ApprovalArtifact:
    unsigned = ApprovalArtifact(
        approval_id=approval_id,
        reviewer_id=reviewer_id,
        approved=approved,
        operation_type=proposal.operation_type,
        operation_hash=proposal.operation_hash,
        target_resource=proposal.benefit_id,
        manifest=manifest,
        approved_at_ms=approved_at_ms,
        expires_at_ms=expires_at_ms,
        artifact_signature="",
        artifact_schema_version=ARTIFACT_SCHEMA_VERSION,
    )
    signature = sign_body(unsigned_body(unsigned), hmac_key)
    return unsigned.model_copy(update={"artifact_signature": signature})


def verify_artifact(artifact: ApprovalArtifact, hmac_key: str) -> bool:
    expected = sign_body(unsigned_body(artifact), hmac_key)
    return hmac.compare_digest(expected, artifact.artifact_signature)


def corrupt_signature(artifact: ApprovalArtifact) -> None:
    """Flip one signature character. Used only to construct negative tests."""

    signature = artifact.artifact_signature
    replacement = "0" if signature[-1] != "0" else "1"
    artifact.artifact_signature = signature[:-1] + replacement
