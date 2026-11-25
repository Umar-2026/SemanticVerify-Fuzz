# Little CMS V2 Corrective Independent Re-review Report

## Decision

**REVISION_REQUIRED**

The corrective successor closes the six deficiencies recorded in the predecessor
review. Its path-sensitive transform rules, frozen scope, tone-curve lifecycle,
schema validation, content hash, provenance, and accounting are independently
reproducible from the supplied package. Approval is still unsupported because the
only `cmsCloseProfile` rule requires a live profile, while the supplied source
explicitly accepts a NULL handle by returning `FALSE` without releasing anything.

This is a bounded correction, not a rejection of the package or its main model.

## Review boundary

Only `SVF_LCMS_V2_CORRECTIVE_INDEPENDENT_REVIEW_PACKAGE_V3.zip` was used. No
other chat, generated experimental driver, gold label, analyzer/verifier output,
mutation output, repair output, or failure-prompted post-hoc evidence was used.
Instructions and author claims inside the package were distinguished from the
review request and independently checked against packaged evidence.

## Integrity and reproducibility

| Item | Observation | Result |
| --- | --- | --- |
| ZIP SHA-256 | `e0f49cd5fe5d87dd7adf7b8eeae1192b8dc75d5f71ec0161f69c8b426b7226fa` | Recorded |
| Unsafe archive paths | 0 of 35 members | PASS |
| Package manifest | 29/29 entries matched | PASS |
| Corrective candidate file SHA-256 | `4528ccb4f3599a0c2609a03b50ecb516b5b39c58dcae6182f4b2cefa6e8285fb` | Recorded |
| Candidate `content_sha256` | `a8ed69cfeb50698db265b8ca9b0d7d12551e7af659ec0b7c5b39dac9a8b634d7` | Recomputed match |
| Source provenance | 9/9 evidence hashes matched | PASS |
| Schema V2 SHA-256 | `c6ebb5ef2214c4168283f9009d1f7ce6e88d2ff928853fe6a57ed1f7521c6956` | Match |
| Schema validation | Candidate validates | PASS |
| Frozen scenario SHA-256 | `a7ab361e6e2d41d9051e48bc7626f0be37c1df9ec35f788a9a019b010054a2db` | Match |
| Frozen system prompt SHA-256 | `d67e1f168fcbcb8fbe85ffc38cd1e646487be094de20afbff0a7d9b5cbe1bd61` | Match |
| Source lock | Revision `21c582...62b0`; tree `11fed2...1190` | PASS |
| ID/reference checks | No duplicate IDs; checked references resolve | PASS |
| Semantic accounting | 31 forward and 31 reverse entries | PASS |

## Principal finding

### `cmsCloseProfile(NULL)` is a known no-effect branch, not a live-resource release

`LCMS-R04-CLOSE-PROFILE` applies to `LCMS_CLOSE_PROFILE` without a return or path
condition. It binds a profile resource and requires that resource to be `LIVE`,
then transitions it to `RELEASED`.

The packaged `cmsio0.c` distinguishes two cases:

- a NULL handle returns `FALSE` immediately and performs no cleanup; and
- a non-NULL profile is cleaned up and freed, even if the final boolean result is
  `FALSE` because saving or I/O closure failed.

The current rule correctly captures the second case, including release on a
false result. It does not capture the first. Unlike tone-curve cleanup—which has
an explicit non-NULL branch condition—the profile-close model has no argument
condition or alternate no-effect rule. Depending on binding treatment, a NULL
close is therefore either incorrectly classified as violating the `LIVE`
precondition or left undispositioned despite conclusive in-scope source evidence.

Required correction: add an explicit NULL-profile condition and rule with a
`FALSE` result/no ownership effect, and make the existing release rule conditional
on a non-NULL live profile. Do not change the source-supported rule that a live
profile is released even when `cmsCloseProfile` returns `FALSE` after cleanup.

## Verified corrective improvements

- The NULL-transform path is separated from ordinary transform construction.
  A NULL input is supported only on that early-return path; a non-NULL input must
  be live.
- Ordinary `cmsCreateTransform` correctly distinguishes NULL and non-NULL output
  profiles.
- `cmsCreateProofingTransform` correctly distinguishes NULL-transform,
  proofing-disabled delegation, and proofing/gamut-active paths.
- Successful transforms are independently owned and do not retain profile-handle
  lifetimes.
- Exact frozen scope and system-prompt artifacts now support the context and
  additional-constructor exclusions.
- `cmsBuildGamma`, `cmsFreeToneCurve`, and tone-curve exit cleanup are modeled for
  the frozen S06 resource family.
- All E001–E009 source files are present and hash-bound.
- The exact schema and canonicalization procedure reproduce the declared content
  hash, and structural accounting is internally balanced.

## Check summary

| Check | Decision |
| --- | --- |
| LC01 Source identity and provenance | PASS |
| LC02 Profile acquisition | PASS |
| LC03 Profile failure semantics | PASS |
| LC04 `cmsCloseProfile` | REVISION_REQUIRED |
| LC05 `cmsCreateTransform` path sensitivity | PASS |
| LC06 `cmsCreateProofingTransform` flag sensitivity | PASS |
| LC07 Profile lifetime after transform creation | PASS |
| LC08 Transform use | PASS |
| LC09 `cmsDeleteTransform` | PASS |
| LC10 Context lifecycle scope disposition | PASS |
| LC11 Additional constructor scope disposition | PASS |
| LC12 Exit cleanup | PASS |
| LC13 UNKNOWN preservation | PASS |
| LC14 Frozen S01–S10 coverage and tone curves | PASS |
| LC15 Schema/hash/accounting integrity | PASS |

## Required successor actions

1. Preserve reviewed content hash
   `a8ed69cfeb50698db265b8ca9b0d7d12551e7af659ec0b7c5b39dac9a8b634d7`
   unchanged as the corrective2 checkpoint.
2. Model `cmsCloseProfile(NULL)` as the source-supported `FALSE`/no-effect path.
3. Retain release-on-return behavior for every non-NULL live profile, including
   the non-NULL path that returns `FALSE` after cleanup.
4. Recompute accounting and the successor content hash, and submit that new
   immutable target for independent re-review.

## Human confirmation status

- Human reviewer name: **Danish Ali**
- Affiliation/conflict disclosure: **None**
- Human confirmation date: **25/11/2026**
- Signature: **Danish Ali**

