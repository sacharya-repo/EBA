"""Deterministic scenarios and seeded stochastic workloads.

Random draws are consumed in a fixed order for every stochastic transaction:

1. proposed copay
2. evidence-change uniform
3. relevant-class uniform
4. mutation-type uniform
5. payload-modification uniform
6. expiry uniform
7. concurrent-update uniform

Evidence volatility is the probability in draw 2. Conditional on a change,
``relevant_change_fraction`` is the probability that the mutation alters a
dependency field. Other draws are independent and are zero in the main
volatility sweep so the sweep is not confounded.
"""

from __future__ import annotations

import numpy as np

from eba_research.agent_simulator import draw_proposed_copay, propose_copay, propose_fixed_copay
from eba_research.approval_artifact import corrupt_signature, issue_approval
from eba_research.evidence_manifest import build_manifest, compare_parts
from eba_research.models import PRIMARY_MECHANISMS, Case, ExperimentConfig
from eba_research.reviewer_simulator import select_reviewer
from eba_research.synthetic_data import (
    apply_mutation,
    make_benefit,
    make_eligibility,
    make_member,
    make_policy,
    materialize_execution_state,
)

SCENARIO_IDS = (
    "S1",
    "S2",
    "S3",
    "S4",
    "S4b",
    "S5",
    "S6",
    "S7",
    "S8",
    "S9",
    "S9b",
    "S10",
    "S11",
)
REQUIRED_SCENARIO_IDS = ("S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8")
SCENARIO_NOTES = {
    "S1": "No evidence, payload, expiry, or concurrent change.",
    "S2": "Eligibility coverage changes from active to inactive.",
    "S3": "Policy maximum changes to exclude the proposed copay.",
    "S4": "Member administrative note changes and the member version increments.",
    "S4b": "Non-dependency coinsurance field changes and the benefit version increments.",
    "S5": "Execution time is after the approval expiration.",
    "S6": "Proposed copay changes after approval and remains inside the policy range.",
    "S7": "Eligibility becomes inactive after validation and before commit.",
    "S8": "Eligibility becomes inactive and the policy maximum excludes the copay.",
    "S9": "Policy maximum widens. The correction remains business-valid.",
    "S9b": "Eligibility termination day is extended. The correction remains business-valid.",
    "S10": "The signer is not in the authorized reviewer set.",
    "S11": "The artifact signature is corrupted after issuance.",
}


def volatility_bp(level: float) -> int:
    return int(round(level * 10000))


def _pick(weights: dict[str, float], uniform: float) -> str:
    items = [(name, weight) for name, weight in sorted(weights.items()) if weight > 0]
    if not items:
        raise ValueError("mutation weights have no positive entries")
    total = sum(weight for _, weight in items)
    threshold = uniform * total
    accumulated = 0.0
    for name, weight in items:
        accumulated += weight
        if accumulated > threshold:
            return name
    return items[-1][0]


def refresh_change_flags(case: Case) -> None:
    observed = materialize_execution_state(case)
    diff = compare_parts(
        case.approval.manifest,
        observed.member,
        observed.eligibility,
        observed.benefit,
        observed.policy,
        observed.proposal.operation_type,
    )
    case.relevant_evidence_changed = diff.relevant_changed
    case.irrelevant_only_change = diff.irrelevant_only
    case.payload_modified = case.proposal.operation_hash != case.approval.operation_hash
    case.approval_expired = case.execution_time_ms > case.approval.expires_at_ms


def _assemble(
    config: ExperimentConfig,
    *,
    scenario_id: str,
    design_type: str,
    seed: int,
    level: float,
    index: int,
    transaction_id: str,
    proposed_value: int | None,
    proposed_draw: int | None,
    unauthorized: bool,
) -> Case:
    bp = volatility_bp(level)
    member_id = f"synthetic-member-{transaction_id}"
    member = make_member(member_id)
    eligibility = make_eligibility(
        f"synthetic-eligibility-{transaction_id}",
        member_id,
        config.domain.eligibility_effective_day,
        config.domain.eligibility_termination_day,
    )
    benefit = make_benefit(
        f"synthetic-benefit-{transaction_id}",
        member_id,
        config.domain.initial_copay_cents,
        config.domain.initial_coinsurance_bps,
    )
    policy = make_policy(f"synthetic-policy-{transaction_id}", config)
    if proposed_value is None:
        if proposed_draw is None:
            raise ValueError("a proposal draw is required")
        proposal = propose_copay(config, benefit, transaction_id, 0, proposed_draw)
    else:
        proposal = propose_fixed_copay(benefit, transaction_id, 0, proposed_value)
    manifest = build_manifest(member, eligibility, benefit, policy, proposal.operation_type, 0)
    approval = issue_approval(
        approval_id=f"synthetic-approval-{transaction_id}",
        reviewer_id=select_reviewer(config, unauthorized=unauthorized),
        proposal=proposal,
        manifest=manifest,
        approved_at_ms=0,
        expires_at_ms=config.approval_validity_ms,
        hmac_key=config.hmac_key,
    )
    return Case(
        scenario_id=scenario_id,
        design_type=design_type,
        seed=seed,
        volatility=bp / 10000,
        volatility_bp=bp,
        transaction_index=index,
        member=member,
        eligibility=eligibility,
        benefit=benefit,
        policy=policy,
        proposal=proposal,
        approval=approval,
        execution_time_ms=config.transaction_delay_ms,
        execution_day=config.execution_day,
        notes=SCENARIO_NOTES.get(scenario_id, "Stochastic workload episode."),
    )


def build_scenario(scenario_id: str, config: ExperimentConfig) -> Case:
    if scenario_id not in SCENARIO_IDS:
        raise KeyError(f"unknown scenario: {scenario_id}")
    case = _assemble(
        config,
        scenario_id=scenario_id,
        design_type="scenario",
        seed=0,
        level=0.0,
        index=0,
        transaction_id=f"tx-scenario-{scenario_id}",
        proposed_value=2500,
        proposed_draw=None,
        unauthorized=scenario_id == "S10",
    )
    mutations = {
        "S2": ["eligibility_inactive"],
        "S3": ["policy_invalidate"],
        "S4": ["member_admin"],
        "S4b": ["benefit_coinsurance"],
        "S6": ["payload_modify"],
        "S8": ["eligibility_inactive", "policy_invalidate"],
        "S9": ["policy_widen"],
        "S9b": ["eligibility_extend_termination"],
    }
    applied: list[str] = []
    for name in mutations.get(scenario_id, []):
        apply_mutation(case, name)
        applied.append(name)
    if scenario_id == "S5":
        case.execution_time_ms = case.approval.expires_at_ms + 1
    if scenario_id == "S7":
        case.concurrent_mutation = "eligibility_inactive"
    if scenario_id == "S11":
        corrupt_signature(case.approval)
    case.evidence_mutation = "+".join(applied)
    refresh_change_flags(case)
    return case


def build_scenario_suite(config: ExperimentConfig) -> list[Case]:
    return [build_scenario(scenario_id, config) for scenario_id in SCENARIO_IDS]


def generate_workload(config: ExperimentConfig, seed: int, level: float) -> list[Case]:
    """Generate one seeded volatility slice. The result does not depend on mechanism."""

    bp = volatility_bp(level)
    sequence = np.random.SeedSequence([config.protocol_seed_salt, seed, bp])
    rng = np.random.Generator(np.random.PCG64(sequence))
    cases: list[Case] = []
    for index in range(config.n_transactions):
        proposed_draw = draw_proposed_copay(config, rng)
        u_evidence = float(rng.random())
        u_relevant = float(rng.random())
        u_type = float(rng.random())
        u_payload = float(rng.random())
        u_expiry = float(rng.random())
        u_concurrent = float(rng.random())
        transaction_id = f"tx-s{seed}-v{bp}-{index:05d}"
        case = _assemble(
            config,
            scenario_id="stochastic",
            design_type="stochastic",
            seed=seed,
            level=level,
            index=index,
            transaction_id=transaction_id,
            proposed_value=None,
            proposed_draw=proposed_draw,
            unauthorized=False,
        )
        applied: list[str] = []
        if u_evidence < level:
            if u_relevant < config.relevant_change_fraction:
                name = _pick(config.relevant_mutation_weights, u_type)
            else:
                name = _pick(config.irrelevant_mutation_weights, u_type)
            apply_mutation(case, name)
            applied.append(name)
        if u_payload < config.payload_modification_probability:
            apply_mutation(case, "payload_modify")
            applied.append("payload_modify")
        if u_expiry < config.approval_expired_probability:
            case.execution_time_ms = case.approval.expires_at_ms + 1
        if u_concurrent < config.concurrent_update_probability:
            case.concurrent_mutation = config.concurrent_mutation_name
        case.evidence_mutation = "+".join(applied)
        refresh_change_flags(case)
        cases.append(case)
    return cases


def workload_checksum(cases: list[Case]) -> str:
    from eba_research.evidence_manifest import content_hash

    payload = [case.model_dump(mode="json") for case in cases]
    return content_hash(payload)


def primary_mechanism_names() -> tuple[str, ...]:
    return PRIMARY_MECHANISMS
