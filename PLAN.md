# Plan: do signed values cover everything they are used for? (signature-coverage witness test)

Status: FROZEN at the commit that adds PLAN.sha256, 23 December 2026. Nothing has been run or scored. Later changes go in AMENDMENTS.md only, dated, with a note whether they were written before or after seeing results. Author: Keerthikumar Sampathkumar. Assistant: Claude (Anthropic).

## 1. Question

When code signs or MACs some data and later trusts it, a bug appears if the code also uses a field that the signature does not cover. The witness method applies directly: change ONE field, keep the signature, and see whether verification still passes. A field whose change does not break the signature, but which the code relies on, is the witness.

This plan asks two questions, in order of difficulty:

1. Can a small one-field-at-a-time checker express real, already-fixed bugs of this kind and meet a bar written before scoring?
2. If yes, can it find anything in code the author did not write? (Only after question 1 and an independent human check.)

## 2. Prior art found (23 December 2026, 10 searches, not exhaustive; details in PRIOR_ART.md)

| Area | What exists | Link |
| --- | --- | --- |
| XML Signature wrapping (signed element moved, unsigned one used) | Studied since 2005; automated penetration-test tools exist; a 2012 study found about 80% of the SAML frameworks tested breakable | https://www.usenix.org/system/files/conference/usenixsecurity12/sec12-final91.pdf ; https://www.ibm.com/think/topics/xml-signature-wrapping |
| JWT signature checks | OWASP testing guide and many scanners already test that modifying any part of a token is rejected, plus alg:none and key-confusion cases | https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/06-Session_Management_Testing/10-Testing_JSON_Web_Tokens |
| Crypto API misuse (including nonce or IV reuse) | Many static and runtime detectors (CogniCrypt, CryptoGuard, CryLogger, RVSec) and benchmarks (CamBench) | https://www.cs.cornell.edu/~legunsen/pubs/TorresETAlCryptoRVTSE23.pdf ; https://arxiv.org/pdf/2204.06447 |
| Known weaknesses in crypto libraries | Project Wycheproof: unit tests for known attacks | https://security.googleblog.com/2016/12/project-wycheproof.html |
| GCM nonce reuse in the wild | Internet-wide scan and published attacks | https://www.usenix.org/node/198402 |

Conclusion of the prior-art check: nonce and IV reuse is crowded, so it is dropped from this plan. Signature checks on XML and JWT are well covered by tools. What I did NOT find in five searches is a generic, one-field-at-a-time coverage check for application-level signed data (for example an HMAC over a few request fields, signed webhook payloads, signed URLs, or concatenation of fields without a separator). That is a gap in my searching, not proof that none exists. A longer search (10 searches in total, 23 December 2026) found: (a) application-level HMAC schemes that sign concatenated fields without a delimiter are a known bug class (a 2001-era write-up on signing ambiguous messages, https://pdos.csail.mit.edu/archive/cookies/ambiguous.html, and a fixed 2026 advisory where an HMAC did not unambiguously bind challenge parameters to the nonce, so an expiry value could be spliced); (b) a May 2026 preprint measures how much of a response a signature covers, using 439 tamper pairs in LLM gateways (https://arxiv.org/pdf/2605.02187), which is close prior art for the idea of a coverage sweep; (c) most public CWE-347 advisories are not coverage bugs at all: they are verification missing, skipped when a secret is unset, or bypassed with a short signature, so the supply of qualifying cases may be small; (d) I still found no general tool for one-field-at-a-time coverage of application-level signed data.

## 3. Design (to be frozen and hashed before any scoring)

- Checker: `check_sigcover(sign, verify, use, fields)`. For each field, change only that field, keep the old signature, call verify, then call use. Report a witness if verify passes and use returns a different result.
- Cases: 15 already-fixed bugs, chosen by a written rule from public advisories with CWE-345, CWE-347 or CWE-354 (insufficient verification of data authenticity, improper verification of signature, improper validation of integrity check value) and a public fix commit. The rule, the dates and the search query are written down first.
- Each case is a model of under 70 lines, written from the fix, as before.
- Pass bar, written before scoring: at least 80% of buggy versions produce a witness, at most 10% false alarms on fixed versions.
- Built in from the start (lesson from the first study): an independent human reviews a random sample of 10 cases BEFORE the results are published, and the reviewer does not see the tool’s verdicts.
- Outside timestamp: this plan is committed to a public repository, and its hash is also deposited, BEFORE the first run. (The earlier study had no outside timestamp for its plan.)

## 4. Scope and safety

- Only models and open-source code run locally. No live websites, services or other people’s accounts are tested.
- If a model ever suggests a still-unfixed flaw in someone’s software, it is reported privately to the project’s security channel first, with a reproduction that does not use my tool, and nothing is published for 90 days.
- No claim is made about how common these bugs are.

## 5. What this plan will not claim

- It will not claim the method finds new vulnerabilities, unless a confirmed, independently reproduced one exists.
- It will not claim novelty beyond what the longer prior-art search supports.
- It will state that one researcher and one AI assistant did the selection and conversion, as in the first report.

## 6. Expectations written in advance

- Probability that all 15 old cases can be expressed in the checker: about 60%. Some signing schemes (certificate chains, XML canonicalisation) are not expressible.
- Probability that the bar is met: about 50%.
- Probability of a confirmed new bug in a later external test: low, under 15%.

## 7. Stages (see also AMENDMENTS.md)

Amendment of 23 December 2026, written before any run: the author asked to proceed without waiting for a reviewer, so the plan is staged. Stage A (allowed now, nothing is run or scored): finish the prior-art note, freeze this plan, commit it to a public repository and deposit its hash, so there is an outside timestamp. Stage B: a case-supply check using the written rule; if fewer than 10 qualifying fixed bugs exist, the study stops and that finding is reported. Stage C (building the checker and scoring): only after at least one independent reviewer has answered the witness-testing review request, or the author records here why not. The author must be able to explain the plan in their own words before Stage B.
