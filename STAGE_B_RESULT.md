# Stage B result (23 December 2026)

**Outcome: the stop rule applies. The study stops here.**

Rule (CASE_RULE.md, frozen): fewer than 10 qualifying cases after all listed queries means stop and report. No query was added.

## Count

- Queries run: 10, exactly as listed in `QUERIES.md` (sha256 `feb48302d174444ef12346b2231496a13fa252f6408d8d9c1b9b647108592a31`, computed in the working session at 2026-12-23T12:55:39Z, before the first search). The file was uploaded to the public repository only after the searches, so its public timestamp is later than the searches.
- Results screened: first 10 results of each query, as returned by the search tool, 34 logged candidates in `SCREENING.csv`.
- **Qualifying: 3 confirmed + 1 provisional = at most 4** (python-jwt GHSA-5p8v-58qm-c7fp, ALTCHA GHSA-6gvq-jcmp-8959, slsa-verifier GMS-2023-4064; provisional: moov-io/signedxml CVE-2023-34205).
- Needed: 10.

## Sensitivity note (not part of the count)

Items seen outside the first 10 results, or in earlier exploration, were not counted: goxmldsig GHSA-479m-364c-43vc (loop variable capture), a passport-saml advisory, and an AWS S3 report about unsigned `x-amz-` headers. None was verified. Counting all three would give about 7, still below 10, so the conclusion does not depend on the first-10 cut.

## What this does and does not show

- It shows that, in these ten searches, public fixed advisories that are really "a field was not covered by the signature" are rare. Most signature advisories are about verification being missing, skipped or bypassed.
- It does not prove that fewer than 10 exist. Search-engine snippets are a weak way to read an advisory database, and a systematic scan of the whole advisory database might find more. The plan forbids adding queries to rescue the count, so any such scan would be a new plan, not a continuation of this one.

## Decision

The study stops at Stage B. Stage C (building the checker and scoring) will not be done under this plan. The result is reported as it is.

## Note on the hash file

`AMENDMENTS.md` was included in `PLAN.sha256` by mistake, which would make later amendments break its hash. New amendments therefore go in separate dated files, as this one does.
