# Decision register amendment v0.8

Date: 3 December 2026. Proposed additions only. This file does not replace `approval_decision_register_v0.5.md` or rewrite D013. Status `pending_joint_approval` is not an approval.

D001, the half-open interval, the seven arms, the matched ablation, the reapproval flag, timed ambiguity, and the separate pilots stay as already recorded. They are not reopened.

## J08-01 — Workflow visibility

- **Question:** Does a source successor hide its predecessor in the workflow view only after the successor is visible?
- **Recommended choice:** Yes. The commit boundary for episode B still shows BlueCross PPO.
- **Alternative:** Apply source supersession as soon as the source records it.
- **Impact:** The alternative makes both episodes business-invalid at commit and removes the hindsight contrast.
- **Status:** `pending_joint_approval`

## J08-02 — Permission instant

- **Question:** Is permission 10:06 on 11 October 2026, after approval at 10:02 and before either visibility time?
- **Recommended choice:** Yes. Approval time and permission time stay distinct, and both episodes share the permission label.
- **Alternative:** Set permission equal to approval at 10:02. The visible state on this pair would not change.
- **Impact:** Either instant preserves the pair. Collapsing them would erase a clock the specification distinguishes.
- **Status:** `pending_joint_approval`

## J08-03 — Horizon

- **Question:** Is the retrospective horizon 10:15, after episode B becomes visible at 10:11?
- **Recommended choice:** Yes.
- **Alternative:** Set the horizon at the commit boundary. Episode B’s revision would then fall outside retrospective business validity.
- **Impact:** The alternative leaves the hindsight metric without this central case.
- **Status:** `pending_joint_approval`

## J08-04 — Workflow calendar day

- **Question:** Do the clock times fall on 11 October 2026, with the service date remaining 10 October 2026?
- **Recommended choice:** Yes, so the revision is retroactive to the service date.
- **Alternative:** Place the same clock order on 10 October.
- **Impact:** Relative order is unchanged. The retroactive reading is clearer on the later day.
- **Status:** `pending_joint_approval`

## J08-05 — Volatility pilot

- **Question:** Does the D013 statistical pilot remain beside the central pair?
- **Recommended choice:** Yes. The pair is the functional test. The pilot stays 100 episodes per volatility level per seed, three seeds, and volatility 0.00, 0.10, and 0.30. The formal workload stays unfrozen.
- **Alternative:** Replace the volatility pilot with the two episodes only.
- **Impact:** D013 already set the pilot. Replacing it would drop the seed-level variance the sample-size step uses.
- **Status:** `pending_joint_approval`

## J08-06 — Gal and Atluri citation

- **Question:** May the manuscript cite Gal and Atluri, CCS 2000, before the proceedings text is read?
- **Recommended choice:** No. Record it as abstract-level prior art until then.
- **Alternative:** Cite it with an explicit abstract-level limit.
- **Impact:** The novelty withdrawal does not depend on the proceedings pages. A citation does.
- **Status:** `pending_joint_approval`

## J08-07 — Guarded Commits arm

- **Question:** Is a faithful Guarded Commits comparator added to the seven arms now?
- **Recommended choice:** No. Disclose the missing clauses. Defer path consistency. Block only a parity or superiority claim.
- **Alternative:** Add an eighth arm that reproduces the contract.
- **Impact:** The seven-arm study can be validated without that arm. A claim about Guarded Commits cannot.
- **Status:** `pending_joint_approval`
