# Proposed amendment to the bitemporal evidence model

Date: 3 December 2026. Status: proposed, pending joint approval. This file does not replace `bitemporal_evidence_model.md`. Half-open UTC intervals from D011 stay. Workflow visibility is an observation rule for this study. It is not a new temporal database model.

## Two views

Source-recorded evidence as of source time \(t_s\) is the rows with source recording time at or before \(t_s\), superseded when the source’s own supersession time is at or before \(t_s\).

Workflow-visible evidence as of observation time \(t\) is the rows whose workflow visibility time is at or before \(t\). A predecessor remains in that view until the superseding row is itself visible, even if the source has already superseded it.

`as_of` for a permission, a commit boundary, or the horizon uses the workflow-visible view. Business-effective coverage is still `vt_from <= service date < vt_to`. Among visible current rows, order by source recording time, then revision sequence. A tie is `ambiguous`. No visible current covering row is `missing`.

An absent supersession time means the source interval is open-ended. No sentinel date is stored.

## Events the rule covers

A retroactive revision is a visible row whose business-effective interval contains the service date and whose source recording time is later than the row it replaces. It can remove that earlier coverage from the workflow view only once it is visible.

Late evidence has a visibility time after its source recording time. Out-of-order evidence is admitted by visibility time and ordered by source recording time among rows already visible. Two rows with the same source recording time and no unique revision sequence are ambiguous. They are not ordered by row identity.

The fixture source is authoritative by construction once its row is visible. The model does not decide a contest between two authorities. BlueCross PPO and Aetna HDHP are illustrative labels.

## Clocks

Business-effective time, source recording time, workflow visibility time, human approval time, permission decision time, the scheduled commit boundary, and the retrospective horizon are different instants. Approval time does not move the service date. The commit boundary is defined whether or not a durable commit occurs.
