# Case-selection rule for Stage B (written 23 December 2026, before any case is searched)

**Purpose.** To check whether enough qualifying, already-fixed bugs exist. If fewer than 10 qualify, the study stops and that is reported.

**What counts as a coverage bug (include).** Code verifies a signature or MAC over some data, and then uses a value that the signature does not cover. This includes: a field left out of the signed bytes, a field that can be reinterpreted because fields are joined without an unambiguous separator or length, and a signed element that can be replaced or moved while the unsigned one is used.

**What does not count (exclude).** Verification missing or skipped entirely, fail-open when a secret is unset, algorithm confusion (`alg: none`, key confusion), timing or length-comparison bugs, weak keys or algorithms, replay without a coverage problem, and key-management bugs. These are other bug classes.

**Sources.** Public advisories (GitHub Advisory Database, project security advisories, OSV, NVD entries that link a fix) with CWE-345, CWE-347 or CWE-354, published between 1 January 2022 and the date Stage B starts, plus bug reports that name an unsigned field. A fix commit or pull request must be public and identifiable.

**Procedure.** (1) Write the list of search queries in a file before searching. (2) Run each query; screen the first 10 results of each. (3) Log every screened candidate in `SCREENING.csv` with a label (include / exclude-reason) and a one-line reason. (4) A candidate qualifies only if the rewrite as a model of under 70 lines is possible from the fix. (5) Qualifying cases are counted in the order found, up to 15.

**Stop rule.** Fewer than 10 qualifying cases after all listed queries: stop, publish `SCREENING.csv` and a short note. No additional queries are added to rescue the count; any added query would be logged in AMENDMENTS.md as a deviation.

**Review.** Ten screening decisions, drawn at random, are given to an independent reviewer (without the include or exclude label) in Stage C.
