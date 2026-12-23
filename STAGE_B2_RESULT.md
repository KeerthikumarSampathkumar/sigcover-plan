# Stage B2 result (23 December 2026) - triage only, not yet labelled

Plan: STAGE_B2_PLAN.md (sha256 2f0bfda8...cbf0854, written 2026-12-23T13:00:51Z, before the scan).
Method: sparse clone of github/advisory-database, github-reviewed advisories 2022-2026 (33,070 files), fixed filter in scan.py.
Counts: 559 advisories with CWE-345/347/354; 68 passed the keyword filter; 52 of those list a fix commit or PR.

## What the list suggests (title-level reading only; NOT yet a CASE_RULE label)
- XML signature wrapping / signed-element-replaced family, with fix link: about 11 (moov-io, omniauth-saml, ruby-saml x4, passport-wsfed-saml2, samlify, authentik, lightsaml, zeep). This family is heavily studied (see PRIOR_ART.md) and is one cluster.
- Other field-coverage or ambiguity candidates with fix link: Gitea signed-URL HMAC ambiguity, Django signed cookies salt collisions, Active Storage unsigned Content-Type, Thumbor URL-signature handling, MinIO unsigned-trailer, plus ALTCHA, python-jwt and slsa-verifier from Stage B. About 7 to 9.
- Many of the 68 are clearly excluded (verification missing, secret unset, algorithm confusion).

## Consequence
Stage B found at most 4 because web search was the wrong tool. A systematic scan suggests the supply is probably at least 10 distinct cases, but the XSW cluster would dominate, so the non-XSW count matters most. Nothing here is a confirmed label yet: each candidate must be read against CASE_RULE.md and logged. The Stage B stop decision is therefore NOT final; it is superseded only after the labelling step is done and published.
