"""Execute one episode through a named mechanism and attach ground truth.

Each call opens its own transaction database. The case object is not mutated.
"""

from __future__ import annotations

from eba_research.approval_mechanisms import decide, get_spec
from eba_research.ground_truth import evaluate
from eba_research.models import RESULT_COLUMNS, Case, ExperimentConfig
from eba_research.transaction_engine import TransactionEngine


def execute_case(mechanism_name: str, case: Case, config: ExperimentConfig) -> dict[str, object]:
    spec = get_spec(mechanism_name)
    decision = decide(spec, case, config)
    committed = False
    reason_code = decision.reason_code
    reapproval_required = decision.reapproval_required
    steps: tuple[str, ...] = ()
    concurrent_writer_applied = False
    if decision.allow:
        engine = TransactionEngine()
        try:
            engine.load_case(case)
            outcome = engine.commit(case, spec.commit_mode)
        finally:
            engine.close()
        committed = outcome.committed
        reason_code = outcome.reason_code
        reapproval_required = outcome.reapproval_required
        steps = outcome.steps
        concurrent_writer_applied = outcome.concurrent_writer_applied
    truth = evaluate(case, config)
    checks = list(decision.checks_performed) + list(steps)
    row: dict[str, object] = {
        "transaction_id": case.proposal.transaction_id,
        "scenario_id": case.scenario_id,
        "design_type": case.design_type,
        "seed": case.seed,
        "volatility_bp": case.volatility_bp,
        "transaction_index": case.transaction_index,
        "mechanism": mechanism_name,
        "precheck_allow": decision.allow,
        "committed": committed,
        "reason_code": reason_code,
        "reapproval_required": reapproval_required,
        "gt_business_valid": truth.business_valid,
        "gt_business_reason": truth.business_reason,
        "gt_authorization_valid": truth.authorization_valid,
        "gt_execution_valid": truth.execution_valid,
        "gt_integrity_ok": truth.integrity_ok,
        "gt_reviewer_ok": truth.reviewer_ok,
        "gt_approved_flag_ok": truth.approved_flag_ok,
        "gt_operation_ok": truth.operation_ok,
        "gt_target_ok": truth.target_ok,
        "gt_expiry_ok": truth.expiry_ok,
        "relevant_evidence_changed": case.relevant_evidence_changed,
        "irrelevant_only_change": case.irrelevant_only_change,
        "payload_modified": case.payload_modified,
        "approval_expired": case.approval_expired,
        "evidence_mutation": case.evidence_mutation,
        "concurrent_mutation": case.concurrent_mutation,
        "concurrent_writer_applied": concurrent_writer_applied,
        "validation_operation_count": len(checks),
        "notes": case.notes,
    }
    missing = [column for column in RESULT_COLUMNS if column not in row]
    if missing:
        raise RuntimeError(f"result row is missing columns: {missing}")
    return row
