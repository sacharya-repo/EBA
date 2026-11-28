"""Deterministic proposal construction for synthetic copay corrections."""

from __future__ import annotations

import numpy as np

from eba_research.models import BenefitRecord, ExperimentConfig, ProposedCorrection
from eba_research.synthetic_data import blank_proposal


def propose_copay(
    config: ExperimentConfig,
    benefit: BenefitRecord,
    transaction_id: str,
    timestamp_ms: int,
    proposed_draw: int,
) -> ProposedCorrection:
    domain = config.domain
    proposed = int(proposed_draw)
    if proposed == benefit.copay_cents:
        proposed = (
            domain.proposed_copay_min_cents
            if benefit.copay_cents != domain.proposed_copay_min_cents
            else domain.proposed_copay_max_cents
        )
    return blank_proposal(
        transaction_id=transaction_id,
        benefit_id=benefit.benefit_id,
        member_id=benefit.member_id,
        original_value=benefit.copay_cents,
        proposed_value=proposed,
        proposal_timestamp_ms=timestamp_ms,
    )


def propose_fixed_copay(
    benefit: BenefitRecord,
    transaction_id: str,
    timestamp_ms: int,
    proposed_value: int,
) -> ProposedCorrection:
    return blank_proposal(
        transaction_id=transaction_id,
        benefit_id=benefit.benefit_id,
        member_id=benefit.member_id,
        original_value=benefit.copay_cents,
        proposed_value=proposed_value,
        proposal_timestamp_ms=timestamp_ms,
    )


def draw_proposed_copay(config: ExperimentConfig, rng: np.random.Generator) -> int:
    domain = config.domain
    return int(
        rng.integers(
            domain.proposed_copay_min_cents,
            domain.proposed_copay_max_cents,
            endpoint=True,
        )
    )
