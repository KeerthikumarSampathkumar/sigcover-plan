# Stage B2 final result (23 December 2026), labelled by the author and Claude (not yet independently checked)

Plan: STAGE_B2_PLAN.md (sha256 2f0bfda8...cbf0854, written before the scan). Fixed filter and script: scan.py. No keyword was added after the first run.

## Counts
- 559 advisories with CWE-345/347/354 -> 68 keyword hits -> 46 with a public fix link -> all 46 labelled in SCREENING_B2_LABELLED.csv.
  (An earlier interim note said 52 had fix links; the correct number is 46.)
- INCLUDE: 21 (XSW 11, signed-part-vs-used 7, ambiguity 3).
- Non-XSW includes: 10.
- Excluded 25: verification missing or skipped, other bug classes, duplicates (3 incl. dependency bumps and one withdrawn duplicate), one borderline (x4h9, excluded conservatively).
- Add Stage B cases not in B2: python-jwt GHSA-5p8v-58qm-c7fp (2022) and slsa-verifier GMS-2023-4064 (2023). ALTCHA is already in B2.
- **Distinct qualifying cases overall: 23; excluding the XSW family: 12.**

## Against the stop rule
Fewer than 10 -> stop. Observed: 23 (12 outside the XSW family). The rule is not triggered. Stage B's earlier count of at most 4 came from the weaker method (web search) and is superseded, with this note as the record.

## Limits, stated plainly
- Labels are from advisory text, written by me; the independent check of 10 randomly drawn decisions (REVIEW_SAMPLE.txt) has not happened.
- CASE_RULE.md also requires that a model of under 70 lines can be written from the fix. That was NOT checked here; it belongs to Stage C when each fix is read. The usable count may be lower.
- Cases cluster by project: node-saml (2), ruby-saml (3), zeep, SimpleSAMLphp (2). The 12 non-XSW cases come from 11 projects (two are SimpleSAMLphp packages).
- Only the GitHub reviewed database 2022-2026 was scanned. Other sources (NVD, project advisories) were not.
- This does not start Stage C. AMENDMENTS.md still requires an independent reviewer of the first study (or a recorded reason) before the checker is built.
