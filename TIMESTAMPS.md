# Timestamps for the Stage A freeze

Added 2026-12-23, after the Stage A files were published. It changes none of the frozen files; their hashes in `PLAN.sha256` still verify.

| Evidence | Value |
| --- | --- |
| Public GitHub commit with the frozen files | `2e3a6dd`, 2026-12-23 18:11 +0530 (https://github.com/KeerthikumarSampathkumar/sigcover-plan) |
| Zenodo deposit of the same files as `sigcover-plan.zip` (version 0.1) | DOI 10.5281/zenodo.25566706 (https://doi.org/10.5281/zenodo.25566706); all-versions DOI 10.5281/zenodo.25566705 |
| `sigcover-plan.zip` sha256 | `97021e7622170138071b9fa9f030d1ccbda396bba0db2b5402d6ebaab1837ad4` |
| `sigcover-plan.zip` md5 (as shown by Zenodo) | `878ff08367bd57f98a60ec3652c29f81` |

At the time of both deposits no checker had been written, no case had been searched and nothing had been scored. The Zenodo record is a Dataset linked as "is supplement to" the earlier report, https://doi.org/10.5281/zenodo.25519571.

How to check: download the zip from Zenodo, run `sha256sum sigcover-plan.zip`, and compare. Unzip and run `sha256sum -c PLAN.sha256`.

---

## Addendum, 23 December 2026: Zenodo version 0.2

Stage B and Stage B2 results were deposited on Zenodo as version 0.2 of the plan record.

- Version 0.2 DOI: 10.5281/zenodo.25567602
- Version 0.1 DOI (Stage A only): 10.5281/zenodo.25566706
- All versions: 10.5281/zenodo.25566705
- Files in 0.2: sigcover-plan.zip (original, md5 878ff08367bd57f98a60ec3652c29f81), sigcover_stageB_files.zip (md5 7b2bd8d348183a10d1833b7b8d51dc19), sigcover_stageB2_files.zip (md5 cac7659f6a229e5be6b7004e3d33aaa5), TIMESTAMPS_STAGE_B.md (md5 011f22082220573d248ec895ccfabc7e).
- The Stage B and B2 files are also in this repository as new files. Stage A files were not changed.
- Stage C has not started.
