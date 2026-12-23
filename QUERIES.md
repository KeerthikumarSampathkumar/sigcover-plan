# Stage B search queries (written 2026-12-23 before any search was run)

Rule: CASE_RULE.md in the frozen Stage A files. Each query is run once with the WebSearch tool in standard mode, no domain filter; the first 10 results of each are screened. No query is added or changed after results are seen; any addition is logged in AMENDMENTS.md as a deviation.

1. HMAC signature does not cover parameter advisory attacker modify unsigned field
2. signature does not include field tampered advisory GHSA CWE-345
3. HMAC fields concatenated without delimiter ambiguity advisory GHSA
4. signed cookie field not covered by signature advisory GHSA
5. presigned signed URL parameter not included in signature advisory
6. webhook signature does not cover header timestamp body advisory GHSA
7. signature covers only body not headers advisory modify unsigned
8. XML signature wrapping unsigned element used advisory GHSA 2024
9. custom signed token claims not covered by signature advisory GHSA
10. integrity check value does not cover field CWE-354 advisory
