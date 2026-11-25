# Little CMS Protocol Specification V2 — Corrective Successor V4 Independent Re-review Form

## Review identity
Reviewer name:
Affiliation:
Review date:
Conflict disclosure:

## Independence declaration
Use only the supplied V4 review archive. Do not inspect generated experimental drivers, gold labels, analyzer/verifier outputs, mutation outputs, repair outputs, or failure-prompted post-hoc evidence.

Declaration: YES / NO

## Exact target identities
V4 specification ID: `lcms.profile-transform-lifecycle.v2.corrective3`
V4 candidate file SHA-256: `fa9ffc6d2c939b7b959c692df122a5d18bf0c684db58b4927b9a94589f330006`
V4 candidate content SHA-256: `7092cfd9c60ff66c345ab8be0f961ba395c616b0c00c561a34900f9a4a481ce2`
V4 scope freeze SHA-256: `f11a694b0a30661f22923b93b2145e54c16ef0b2dfa714c1bd44eb4e47765492`
V3 predecessor file SHA-256: `4528ccb4f3599a0c2609a03b50ecb516b5b39c58dcae6182f4b2cefa6e8285fb`
V3 predecessor content SHA-256: `a8ed69cfeb50698db265b8ca9b0d7d12551e7af659ec0b7c5b39dac9a8b634d7`
V3 human rereview lock SHA-256: `227d1acb75bc5a117fd5a97bfb8ea33f5c339f6351bbb429b18e3d51e2ad0eec`
V3 frozen coverage matrix SHA-256 retained byte-identically: `41c0bb22e529acd7ea7fccb1e9e7cb92c0314b42d18454966dc4f177aebafc56`

## Re-review items

### LC01 — Source identity and provenance
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC02 — Profile acquisition
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC03 — Profile failure semantics
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC04 — cmsCloseProfile NULL/non-NULL semantics
Verify:
1. `cmsCloseProfile(NULL)` is represented by an explicit NULL branch and `FALSE` return.
2. The NULL path has no ownership release/acquisition; its symbolic profile slot remains `UNACQUIRED`.
3. The existing release rule applies only to a non-NULL `LIVE` profile.
4. The non-NULL release rule has no return-value restriction, so the profile is still released when final `cmsBool` is `FALSE` after cleanup.
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC05 — cmsCreateTransform path-sensitive profile requirements
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC06 — cmsCreateProofingTransform flag-sensitive profile requirements
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC07 — Profile lifetime after transform creation
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC08 — Transform use
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC09 — cmsDeleteTransform
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC10 — Context lifecycle scope disposition
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC11 — Additional profile-constructor scope disposition
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC12 — Exit cleanup
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC13 — UNKNOWN preservation
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC14 — Frozen scenario coverage including cmsBuildGamma/cmsFreeToneCurve
Confirm the V3 frozen coverage matrix is retained byte-identically because it is symbol-level and contains `cmsCloseProfile` but no affected event/rule IDs or predecessor candidate identities.
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

### LC15 — Schema/hash/accounting integrity and bounded successor scope
Confirm Schema V2 validation, canonical content-hash recomputation, semantic-accounting consistency, and that no prior-PASS semantic carrier changed outside LC04.
Decision: PASS / REVISION_REQUIRED / REJECT
Notes:

## Overall decision
APPROVE / REVISION_REQUIRED / REJECT

Overall notes:

Reviewer signature/name:
Date:
