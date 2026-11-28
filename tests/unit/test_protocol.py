"""Contracts for hashing, mechanisms, scenarios, ground truth, and metrics."""

from __future__ import annotations

import ast
import hashlib
from pathlib import Path

import pandas as pd
import pytest

from eba_research.approval_artifact import operation_hash, verify_artifact
from eba_research.approval_mechanisms import decide, get_spec
from eba_research.evidence_manifest import content_hash
from eba_research.execution_gate import execute_case
from eba_research.ground_truth import evaluate
from eba_research.metrics import _group_metrics, compute_metrics
from eba_research.models import PRIMARY_MECHANISMS
from eba_research.scenario_generator import (
    REQUIRED_SCENARIO_IDS,
    SCENARIO_IDS,
    build_scenario,
    generate_workload,
    workload_checksum,
)
from eba_research.transaction_engine import TransactionEngine


def test_canonical_hash_is_key_order_independent() -> None:
    assert content_hash({"b": 1, "a": 2}) == content_hash({"a": 2, "b": 1})
    assert content_hash({"a": 1}) == hashlib.sha256(b'{"a":1}').hexdigest()


def test_operation_hash_changes_with_payload(protocol_config) -> None:
    case = build_scenario("S1", protocol_config)
    original = case.proposal.operation_hash
    case.proposal.proposed_value += 1
    assert operation_hash(case.proposal) != original


def test_artifact_signature_detects_tampering(protocol_config) -> None:
    intact = build_scenario("S1", protocol_config)
    assert verify_artifact(intact.approval, protocol_config.hmac_key)
    tampered = build_scenario("S11", protocol_config)
    assert verify_artifact(tampered.approval, protocol_config.hmac_key) is False


def test_mechanism_controls_match_protocol() -> None:
    assert get_spec("M0").enabled_controls() == {
        "check_expiry": False,
        "check_operation": False,
        "check_target": False,
        "check_policy_version": False,
        "check_record_versions": False,
        "check_field_dependencies": False,
        "check_integrity": False,
        "check_reviewer": False,
        "commit_mode": "write_only",
    }
    assert get_spec("M1").check_expiry is True
    assert get_spec("M1").check_record_versions is False
    assert get_spec("M2").check_record_versions is True
    assert get_spec("M2").check_field_dependencies is False
    assert get_spec("M3").check_field_dependencies is True
    assert get_spec("M3").check_record_versions is False
    assert get_spec("M3").commit_mode == "conditional_evidence"
    assert get_spec("AB_NO_ATOMIC").commit_mode == "write_only"
    assert get_spec("AB_FIELD").check_field_dependencies is True
    assert get_spec("AB_FIELD").check_record_versions is False


def test_expiry_boundary_is_inclusive(protocol_config) -> None:
    case = build_scenario("S1", protocol_config)
    case.execution_time_ms = case.approval.expires_at_ms
    assert decide(get_spec("M1"), case, protocol_config).allow is True
    case.execution_time_ms += 1
    decision = decide(get_spec("M1"), case, protocol_config)
    assert decision.reason_code == "approval_expired"
    assert decide(get_spec("M0"), case, protocol_config).allow is True


def test_ground_truth_does_not_import_mechanisms() -> None:
    source = Path(evaluate.__code__.co_filename).read_text(encoding="utf-8")
    modules = _imported_modules(source)
    assert "eba_research.approval_mechanisms" not in modules
    assert "eba_research.execution_gate" not in modules
    assert "eba_research.evidence_manifest" not in modules


def test_mechanisms_do_not_import_business_rules_or_ground_truth() -> None:
    source = Path(get_spec.__code__.co_filename).read_text(encoding="utf-8")
    modules = _imported_modules(source)
    assert "eba_research.business_rules" not in modules
    assert "eba_research.ground_truth" not in modules


def test_relevant_change_is_not_an_authorization_failure(protocol_config) -> None:
    invalidated = evaluate(build_scenario("S2", protocol_config), protocol_config)
    assert invalidated.business_valid is False
    assert invalidated.authorization_valid is True
    still_valid = evaluate(build_scenario("S9", protocol_config), protocol_config)
    assert still_valid.business_valid is True
    assert still_valid.authorization_valid is True
    assert build_scenario("S9", protocol_config).relevant_evidence_changed is True


def test_required_scenarios_exist() -> None:
    assert set(REQUIRED_SCENARIO_IDS).issubset(SCENARIO_IDS)


@pytest.mark.parametrize("scenario_id", list(SCENARIO_IDS))
@pytest.mark.parametrize("mechanism", list(PRIMARY_MECHANISMS))
def test_scenario_outcomes(protocol_config, expected_outcomes, scenario_id, mechanism) -> None:
    case = build_scenario(scenario_id, protocol_config)
    expected = expected_outcomes[scenario_id]
    assert case.relevant_evidence_changed is expected["relevant_evidence_changed"]
    assert case.irrelevant_only_change is expected["irrelevant_only_change"]
    row = execute_case(mechanism, case, protocol_config)
    assert row["gt_business_valid"] is expected["business_valid"]
    assert row["gt_business_reason"] == expected["business_reason"]
    assert row["gt_authorization_valid"] is expected["authorization_valid"]
    assert row["gt_execution_valid"] is expected["execution_valid"]
    mechanism_expected = expected["mechanisms"][mechanism]
    for field, value in mechanism_expected.items():
        assert row[field] == value, f"{scenario_id} {mechanism} {field}"
    if scenario_id == "S7":
        assert row["concurrent_writer_applied"] is True
    else:
        assert row["concurrent_writer_applied"] is False


def test_sqlite_duplicate_commit_does_not_apply_twice(protocol_config) -> None:
    case = build_scenario("S1", protocol_config)
    engine = TransactionEngine()
    try:
        engine.load_case(case)
        first = engine.commit(case, "write_only")
        assert first.committed is True
        assert engine.benefit_copay() == case.proposal.proposed_value
        second = engine.commit(case, "write_only")
        assert second.reason_code == "duplicate_execution"
        assert engine.benefit_copay() == case.proposal.proposed_value
    finally:
        engine.close()


def test_sqlite_conditional_update_sees_concurrent_writer(protocol_config) -> None:
    case = build_scenario("S7", protocol_config)
    conditional = TransactionEngine()
    try:
        conditional.load_case(case)
        outcome = conditional.commit(case, "conditional_evidence")
        assert outcome.reason_code == "concurrent_conflict"
        assert outcome.concurrent_writer_applied is True
        assert conditional.benefit_copay() == protocol_config.domain.initial_copay_cents
        assert conditional.eligibility_status() == "inactive"
    finally:
        conditional.close()
    plain = TransactionEngine()
    try:
        plain.load_case(case)
        outcome = plain.commit(case, "write_only")
        assert outcome.committed is True
        assert plain.eligibility_status() == "inactive"
        assert plain.benefit_copay() == case.proposal.proposed_value
    finally:
        plain.close()


def test_atomic_ablation_differs_on_s7(protocol_config) -> None:
    case = build_scenario("S7", protocol_config)
    atomic = execute_case("AB_ATOMIC", case, protocol_config)
    nonatomic = execute_case("AB_NO_ATOMIC", case, protocol_config)
    assert atomic["committed"] is False
    assert nonatomic["committed"] is True


def test_field_ablation_accepts_irrelevant_change(protocol_config) -> None:
    case = build_scenario("S4", protocol_config)
    assert execute_case("AB_FIELD", case, protocol_config)["committed"] is True
    assert execute_case("AB_VERSION", case, protocol_config)["committed"] is False


def test_workload_is_deterministic_and_isolated(protocol_config) -> None:
    config = protocol_config.with_updates(n_transactions=12)
    first = generate_workload(config, 1101, 0.3)
    second = generate_workload(config, 1101, 0.3)
    other = generate_workload(config, 1102, 0.3)
    assert workload_checksum(first) == workload_checksum(second)
    assert workload_checksum(first) != workload_checksum(other)
    before = workload_checksum(first)
    for mechanism in PRIMARY_MECHANISMS:
        for case in reversed(first):
            execute_case(mechanism, case, config)
    assert workload_checksum(first) == before


def test_zero_volatility_commits_are_valid(protocol_config) -> None:
    config = protocol_config.with_updates(n_transactions=8)
    cases = generate_workload(config, 1101, 0.0)
    for case in cases:
        assert case.relevant_evidence_changed is False
        truth = evaluate(case, config)
        assert truth.execution_valid is True
        for mechanism in PRIMARY_MECHANISMS:
            row = execute_case(mechanism, case, config)
            assert row["committed"] is True
            assert row["reason_code"] == "approved_executed"


def test_irrelevant_only_workload_distinguishes_m2_and_m3(protocol_config) -> None:
    config = protocol_config.with_updates(n_transactions=10, relevant_change_fraction=0.0)
    cases = generate_workload(config, 1101, 1.0)
    assert cases
    for case in cases:
        assert case.irrelevant_only_change is True
        assert evaluate(case, config).execution_valid is True
        assert execute_case("M3", case, config)["committed"] is True
        assert execute_case("M2", case, config)["committed"] is False
        assert execute_case("M0", case, config)["committed"] is True


def test_invalidating_workload_distinguishes_m0_and_m3(protocol_config) -> None:
    config = protocol_config.with_updates(
        n_transactions=10,
        relevant_change_fraction=1.0,
        relevant_mutation_weights={
            "eligibility_inactive": 1.0,
            "policy_invalidate": 0.0,
            "policy_widen": 0.0,
            "eligibility_extend_termination": 0.0,
        },
    )
    cases = generate_workload(config, 1101, 1.0)
    for case in cases:
        truth = evaluate(case, config)
        assert truth.business_valid is False
        assert truth.authorization_valid is True
        assert execute_case("M0", case, config)["committed"] is True
        assert execute_case("M3", case, config)["committed"] is False


def test_zero_denominator_is_explicit() -> None:
    frame = pd.DataFrame(
        [
            {
                "committed": False,
                "gt_business_valid": True,
                "gt_authorization_valid": True,
                "gt_execution_valid": True,
                "reapproval_required": False,
                "irrelevant_only_change": False,
                "relevant_evidence_changed": False,
                "validation_operation_count": 2,
            }
        ]
    )
    rows = {item["metric"]: item for item in _group_metrics(frame)}
    assert rows["unsafe_acceptance_rate"]["status"] == "undefined_zero_denominator"
    assert rows["unsafe_acceptance_rate"]["value"] is None
    assert rows["business_invalid_commit_rate"]["status"] == "undefined_zero_denominator"
    assert rows["unnecessary_reapproval_rate"]["status"] == "undefined_zero_denominator"


def test_completion_and_false_rejection_partition_valid_attempts(protocol_config) -> None:
    config = protocol_config.with_updates(
        n_transactions=20,
        seeds=[1101],
        volatility_levels=[0.0, 0.5],
    )
    rows = []
    for level in (0.0, 0.5):
        for case in generate_workload(config, 1101, level):
            for mechanism in PRIMARY_MECHANISMS:
                rows.append(execute_case(mechanism, case, config))
    computed = compute_metrics(pd.DataFrame(rows))
    by_seed = computed["by_seed"]
    for keys, group in by_seed.groupby(["volatility_bp", "mechanism", "seed"]):
        values = {row.metric: row for row in group.itertuples(index=False)}
        completion = values["valid_transaction_completion_rate"]
        rejection = values["false_rejection_rate"]
        if completion.status == "ok" and rejection.status == "ok":
            assert completion.value + rejection.value == pytest.approx(1.0)
        assert keys


def test_invalid_config_is_rejected(protocol_config) -> None:
    with pytest.raises(ValueError):
        protocol_config.with_updates(payload_modification_probability=1.2)
    with pytest.raises(ValueError):
        protocol_config.with_updates(approval_validity_ms=10, transaction_delay_ms=10)


def _imported_modules(source: str) -> set[str]:
    tree = ast.parse(source)
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module)
    return modules
