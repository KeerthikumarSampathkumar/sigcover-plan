# Stage B2 plan: systematic scan of the GitHub Advisory Database (written 2026-12-23, before any scan)

Status: separate from Stage B. Stage B result (fewer than 10, stop) is not changed by this scan.

Source: github/advisory-database, github-reviewed advisories, published 2022-01-01 or later.
Step 1 (fixed filter): keep advisories whose cwe_ids include CWE-345, CWE-347 or CWE-354.
Step 2 (fixed keyword filter, case-insensitive, on summary+details): any of
  "not covered", "not included in the signature", "does not cover", "not signed", "unsigned",
  "not part of the signed", "outside the signature", "without a delimiter", "ambiguous",
  "concatenat", "signed element", "wrapping", "not authenticated by", "not protected by the signature".
Step 3: every advisory passing step 2 is logged in SCREENING_B2.csv and labelled by CASE_RULE.md
  (INCLUDE needs a public fix link). Labelling is by me, so the independent-reviewer sample in Stage C still applies.
Step 4: report the B2 count separately. Combined count = distinct qualifying cases from B and B2.
Stop rule unchanged: fewer than 10 distinct qualifying cases in total -> the project stays stopped.
No keyword or CWE may be added after the first run; any change is logged as a deviation.
