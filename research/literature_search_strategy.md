# Literature search strategy

No references are pre-filled. Add a row to `literature_review_matrix.csv` only after you have a real source in hand. Leave `verification_status` as `unverified` until you have compared the citation to the original publication. Suggested values for `reading_status`: `unread`, `reading`, `read`. Suggested values for `verification_status`: `unverified`, `verified`.

## Zotero and BibTeX

1. Install Zotero and the Better BibTeX plugin.
2. Store a stable citation key in Better BibTeX. Copy that key into `zotero_reference_key`.
3. Export the collection to `manuscript/references.bib` with Better BibTeX, using the citation keys unchanged.
4. Cite with `\cite{key}` only after the matrix row is `verified`.
5. Keep DOI and URL in the matrix so a later reader can reopen the source. A URL is not verification.

## Databases

Search ACM Digital Library, IEEE Xplore, Scopus or an equivalent multidisciplinary index, PubMed or MEDLINE for healthcare governance, and DBLP for computer-science venues. Add the insurer or standards sources you actually use, such as NIST or ISO documents, as separate rows with peer-reviewed status set honestly.

Record the date, database, and exact query in the notes below when you run them.

## Queries to adapt

Use these as starting strings. Edit them to the database syntax you are using. Do not treat a hit as relevant until you have read it.

- Human oversight: `"human-in-the-loop" AND (approval OR oversight) AND (agent OR autonomous)`
- Agent governance: `"AI agent" AND (governance OR authorization OR "human approval")`
- Runtime authorization: `"runtime authorization" OR "continuous authorization" OR "usage control"`
- Evidence provenance: `provenance AND (evidence OR attestation) AND (integrity OR hash)`
- Context freshness: `("context integrity" OR "context freshness" OR "stale context") AND authorization`
- TOCTOU: `TOCTOU OR "time-of-check" AND ("time-of-use" OR authorization)`
- Optimistic concurrency: `"optimistic concurrency" AND (authorization OR approval OR transaction)`
- Transaction binding: `"transaction authorization" AND (binding OR MAC OR signature)`
- Healthcare AI governance: `"clinical decision support" OR "health insurance" AND "human oversight" AND AI`
- Design science: `"design science research" AND (evaluation OR artifact) AND (Hevner OR Peffers)`

## Search log

| Date | Database | Query | Hits retained | Notes |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
