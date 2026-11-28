"""SQLite commit path shared by every approval mechanism.

Write-only mode commits the benefit correction inside a transaction without
re-reading evidence. Conditional mode re-reads dependency fields on a second
view of the same database after an optional concurrent writer has committed.
Both modes use a unique idempotency key.
"""

from __future__ import annotations

import json
import sqlite3
import uuid
from dataclasses import dataclass

from eba_research.evidence_manifest import compare_parts
from eba_research.models import (
    BenefitPolicy,
    BenefitRecord,
    Case,
    Eligibility,
    Member,
    ReasonCode,
)
from eba_research.synthetic_data import materialize_execution_state

SCHEMA = """
CREATE TABLE member (
    member_id TEXT PRIMARY KEY,
    plan_id TEXT NOT NULL,
    coverage_status TEXT NOT NULL,
    admin_json TEXT NOT NULL,
    version INTEGER NOT NULL
);
CREATE TABLE eligibility (
    eligibility_id TEXT PRIMARY KEY,
    member_id TEXT NOT NULL,
    effective_day INTEGER NOT NULL,
    termination_day INTEGER NOT NULL,
    coverage_status TEXT NOT NULL,
    version INTEGER NOT NULL
);
CREATE TABLE benefit (
    benefit_id TEXT PRIMARY KEY,
    member_id TEXT NOT NULL,
    benefit_type TEXT NOT NULL,
    copay_cents INTEGER NOT NULL,
    coinsurance_bps INTEGER NOT NULL,
    version INTEGER NOT NULL
);
CREATE TABLE policy (
    policy_id TEXT PRIMARY KEY,
    allowed_json TEXT NOT NULL,
    copay_min_cents INTEGER NOT NULL,
    copay_max_cents INTEGER NOT NULL,
    coinsurance_min_bps INTEGER NOT NULL,
    coinsurance_max_bps INTEGER NOT NULL,
    effective_day INTEGER NOT NULL,
    version INTEGER NOT NULL
);
CREATE TABLE applied (
    idempotency_key TEXT PRIMARY KEY,
    transaction_id TEXT NOT NULL,
    copay_cents INTEGER NOT NULL
);
"""


@dataclass(frozen=True)
class CommitOutcome:
    committed: bool
    reason_code: str
    reapproval_required: bool
    steps: tuple[str, ...]
    concurrent_writer_applied: bool


class TransactionEngine:
    """One ephemeral SQLite database for one or more commit attempts."""

    def __init__(self, uri: str | None = None) -> None:
        self.uri = uri or f"file:eba{uuid.uuid4().hex}?mode=memory&cache=shared"
        self.connection = sqlite3.connect(self.uri, uri=True, isolation_level=None, timeout=5.0)
        self.connection.row_factory = sqlite3.Row
        self.connection.executescript(SCHEMA)

    def close(self) -> None:
        self.connection.close()

    def load_case(self, case: Case) -> None:
        self.connection.execute("DELETE FROM applied")
        self.connection.execute("DELETE FROM member")
        self.connection.execute("DELETE FROM eligibility")
        self.connection.execute("DELETE FROM benefit")
        self.connection.execute("DELETE FROM policy")
        self._insert_case(self.connection, case)

    def commit(self, case: Case, commit_mode: str) -> CommitOutcome:
        concurrent_applied = False
        if case.concurrent_mutation:
            post = materialize_execution_state(case)
            other = sqlite3.connect(self.uri, uri=True, isolation_level=None, timeout=5.0)
            try:
                self._overwrite_case(other, post)
            finally:
                other.close()
            concurrent_applied = True
        steps: list[str] = ["begin"]
        self.connection.execute("BEGIN IMMEDIATE")
        try:
            existing = self.connection.execute(
                "SELECT copay_cents FROM applied WHERE idempotency_key = ?",
                (case.proposal.idempotency_key,),
            ).fetchone()
            if existing is not None:
                self.connection.execute("ROLLBACK")
                steps.append("duplicate")
                return CommitOutcome(
                    committed=False,
                    reason_code=ReasonCode.DUPLICATE_EXECUTION.value,
                    reapproval_required=False,
                    steps=tuple(steps),
                    concurrent_writer_applied=concurrent_applied,
                )
            if commit_mode == "conditional_evidence":
                steps.append("conditional_recheck")
                current = self._read_case(self.connection, case)
                diff = compare_parts(
                    case.approval.manifest,
                    current.member,
                    current.eligibility,
                    current.benefit,
                    current.policy,
                    case.proposal.operation_type,
                )
                if diff.relevant_changed:
                    self.connection.execute("ROLLBACK")
                    return CommitOutcome(
                        committed=False,
                        reason_code=ReasonCode.CONCURRENT_CONFLICT.value,
                        reapproval_required=True,
                        steps=tuple(steps),
                        concurrent_writer_applied=concurrent_applied,
                    )
                expected_copay = int(case.approval.manifest.field_values["benefit.copay_cents"])
                updated = self.connection.execute(
                    """
                    UPDATE benefit
                    SET copay_cents = ?, version = version + 1
                    WHERE benefit_id = ? AND copay_cents = ?
                    """,
                    (case.proposal.proposed_value, case.benefit.benefit_id, expected_copay),
                )
                if updated.rowcount != 1:
                    self.connection.execute("ROLLBACK")
                    return CommitOutcome(
                        committed=False,
                        reason_code=ReasonCode.CONCURRENT_CONFLICT.value,
                        reapproval_required=True,
                        steps=tuple(steps),
                        concurrent_writer_applied=concurrent_applied,
                    )
            elif commit_mode == "write_only":
                updated = self.connection.execute(
                    """
                    UPDATE benefit
                    SET copay_cents = ?, version = version + 1
                    WHERE benefit_id = ?
                    """,
                    (case.proposal.proposed_value, case.benefit.benefit_id),
                )
                if updated.rowcount != 1:
                    self.connection.execute("ROLLBACK")
                    steps.append("commit_failed")
                    return CommitOutcome(
                        committed=False,
                        reason_code=ReasonCode.COMMIT_FAILED.value,
                        reapproval_required=False,
                        steps=tuple(steps),
                        concurrent_writer_applied=concurrent_applied,
                    )
            else:
                raise ValueError(f"unknown commit mode: {commit_mode}")
            self.connection.execute(
                """
                INSERT INTO applied (idempotency_key, transaction_id, copay_cents)
                VALUES (?, ?, ?)
                """,
                (
                    case.proposal.idempotency_key,
                    case.proposal.transaction_id,
                    case.proposal.proposed_value,
                ),
            )
            self.connection.execute("COMMIT")
            steps.append("commit")
            return CommitOutcome(
                committed=True,
                reason_code=ReasonCode.APPROVED_EXECUTED.value,
                reapproval_required=False,
                steps=tuple(steps),
                concurrent_writer_applied=concurrent_applied,
            )
        except Exception:
            self.connection.execute("ROLLBACK")
            raise

    def benefit_copay(self) -> int:
        row = self.connection.execute("SELECT copay_cents FROM benefit").fetchone()
        if row is None:
            raise RuntimeError("benefit row is missing")
        return int(row["copay_cents"])

    def eligibility_status(self) -> str:
        row = self.connection.execute("SELECT coverage_status FROM eligibility").fetchone()
        if row is None:
            raise RuntimeError("eligibility row is missing")
        return str(row["coverage_status"])

    @staticmethod
    def _insert_case(connection: sqlite3.Connection, case: Case) -> None:
        connection.execute(
            "INSERT INTO member VALUES (?, ?, ?, ?, ?)",
            (
                case.member.member_id,
                case.member.plan_id,
                case.member.coverage_status,
                json.dumps(case.member.administrative_attributes, sort_keys=True),
                case.member.version,
            ),
        )
        connection.execute(
            "INSERT INTO eligibility VALUES (?, ?, ?, ?, ?, ?)",
            (
                case.eligibility.eligibility_id,
                case.eligibility.member_id,
                case.eligibility.effective_day,
                case.eligibility.termination_day,
                case.eligibility.coverage_status,
                case.eligibility.version,
            ),
        )
        connection.execute(
            "INSERT INTO benefit VALUES (?, ?, ?, ?, ?, ?)",
            (
                case.benefit.benefit_id,
                case.benefit.member_id,
                case.benefit.benefit_type,
                case.benefit.copay_cents,
                case.benefit.coinsurance_bps,
                case.benefit.version,
            ),
        )
        connection.execute(
            "INSERT INTO policy VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                case.policy.policy_id,
                json.dumps(case.policy.allowed_correction_types),
                case.policy.copay_min_cents,
                case.policy.copay_max_cents,
                case.policy.coinsurance_min_bps,
                case.policy.coinsurance_max_bps,
                case.policy.effective_day,
                case.policy.version,
            ),
        )

    @classmethod
    def _overwrite_case(cls, connection: sqlite3.Connection, case: Case) -> None:
        connection.execute("BEGIN IMMEDIATE")
        connection.execute("DELETE FROM member")
        connection.execute("DELETE FROM eligibility")
        connection.execute("DELETE FROM benefit")
        connection.execute("DELETE FROM policy")
        cls._insert_case(connection, case)
        connection.execute("COMMIT")

    @staticmethod
    def _read_case(connection: sqlite3.Connection, template: Case) -> Case:
        member_row = connection.execute("SELECT * FROM member").fetchone()
        eligibility_row = connection.execute("SELECT * FROM eligibility").fetchone()
        benefit_row = connection.execute("SELECT * FROM benefit").fetchone()
        policy_row = connection.execute("SELECT * FROM policy").fetchone()
        if not all([member_row, eligibility_row, benefit_row, policy_row]):
            raise RuntimeError("transaction database is missing a domain row")
        updated = template.model_copy(deep=True)
        updated.member = Member(
            member_id=str(member_row["member_id"]),
            plan_id=str(member_row["plan_id"]),
            coverage_status=str(member_row["coverage_status"]),
            administrative_attributes=json.loads(str(member_row["admin_json"])),
            version=int(member_row["version"]),
        )
        updated.eligibility = Eligibility(
            eligibility_id=str(eligibility_row["eligibility_id"]),
            member_id=str(eligibility_row["member_id"]),
            effective_day=int(eligibility_row["effective_day"]),
            termination_day=int(eligibility_row["termination_day"]),
            coverage_status=str(eligibility_row["coverage_status"]),
            version=int(eligibility_row["version"]),
        )
        updated.benefit = BenefitRecord(
            benefit_id=str(benefit_row["benefit_id"]),
            member_id=str(benefit_row["member_id"]),
            benefit_type=str(benefit_row["benefit_type"]),
            copay_cents=int(benefit_row["copay_cents"]),
            coinsurance_bps=int(benefit_row["coinsurance_bps"]),
            version=int(benefit_row["version"]),
        )
        updated.policy = BenefitPolicy(
            policy_id=str(policy_row["policy_id"]),
            allowed_correction_types=list(json.loads(str(policy_row["allowed_json"]))),
            copay_min_cents=int(policy_row["copay_min_cents"]),
            copay_max_cents=int(policy_row["copay_max_cents"]),
            coinsurance_min_bps=int(policy_row["coinsurance_min_bps"]),
            coinsurance_max_bps=int(policy_row["coinsurance_max_bps"]),
            effective_day=int(policy_row["effective_day"]),
            version=int(policy_row["version"]),
        )
        return updated
