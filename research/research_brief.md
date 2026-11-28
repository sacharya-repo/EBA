# Research brief

Working title: Evidence-Bound Human Approval for AI Agents in Health Insurance: An Experimental Evaluation of Benefit Record Corrections.

Planning venue: ICEPCI-2027. Track: Intelligent Computing, Artificial Intelligence, and Data-Driven Informatics. Submission deadline used for planning: 15 December 2026. Internal target: 13 December 2026. Confirm the official call for papers, page limit, anonymity rule, and submission site. This brief does not assume acceptance or indexing.

## Problem

A human may approve an AI-proposed benefit-record correction, after which eligibility or policy evidence changes before execution. A Boolean approval flag does not, by itself, show that the approved action is still supported. The study compares approval mechanisms on synthetic episodes. The proposed mechanism binds approval to the operation, target, evidence dependencies, policy, reviewer, time window, and artifact integrity.

## Use case

The domain is a simplified synthetic insurer. A simulator proposes a copay correction. A simulated reviewer approves it. The runner then injects controlled changes and attempts execution. No real member, patient, employer, or client data is used. Business rules in `src/eba_research/business_rules.py` are study assumptions.

## What has to be established empirically

Whether evidence binding, as implemented, changes invalid executions and reapproval burden relative to the other implemented mechanisms. Novelty of versioning, cryptographic binding, concurrency control, or authorization is not assumed. A literature gap has to be argued from sources you verify.

## Researcher effort

About 15 hours is the planning budget, not a guarantee. See `planning/timeline.md`.
