# Prior art found on 23 December 2026 (10 searches; not exhaustive)

Search is a first pass. A failure to find a tool is not proof that none exists.

| Topic | What exists | Link |
| --- | --- | --- |
| XML Signature wrapping | Studied since 2005; automated tools; a 2012 study found about 80% of tested SAML frameworks breakable | https://www.usenix.org/system/files/conference/usenixsecurity12/sec12-final91.pdf ; https://www.ibm.com/think/topics/xml-signature-wrapping |
| JWT signature testing | OWASP guide and scanners test that changing any part of a token is rejected, plus alg and key-confusion cases | https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/06-Session_Management_Testing/10-Testing_JSON_Web_Tokens |
| Crypto API misuse, nonce and IV reuse | Static and runtime detectors (CogniCrypt, CryptoGuard, CryLogger, RVSec); benchmark CamBench. Dropped from this plan as crowded | https://www.cs.cornell.edu/~legunsen/pubs/TorresETAlCryptoRVTSE23.pdf ; https://arxiv.org/pdf/2204.06447 |
| Library weakness tests | Project Wycheproof | https://security.googleblog.com/2016/12/project-wycheproof.html |
| Ambiguous concatenation in signed data | Known class: signing fields joined without a delimiter; an old write-up on signed cookies and a 2026 advisory where an HMAC did not unambiguously bind parameters to a nonce | https://pdos.csail.mit.edu/archive/cookies/ambiguous.html ; https://db.gcve.eu/cwe/CWE-347?page=83 |
| Signed-surface coverage | A May 2026 preprint measures how much of a response a signature covers (439 tamper pairs, LLM gateways); close prior art for the coverage idea and must be cited and compared | https://arxiv.org/pdf/2605.02187 |
| HTTP message signatures | RFC 9421 discusses choosing which components to sign | https://www.rfc-editor.org/rfc/rfc9421.txt |
| Webhook signature advisories | Most are "verification missing or bypassed", not "field not covered", so qualifying cases may be few | https://advisories.gitlab.com/pypi/praisonai/GHSA-x92v-rpx6-p6cw/ |

**Not found:** a general, one-field-at-a-time coverage checker for application-level signed data (HMACs over a few request fields, signed webhooks, signed URLs).
