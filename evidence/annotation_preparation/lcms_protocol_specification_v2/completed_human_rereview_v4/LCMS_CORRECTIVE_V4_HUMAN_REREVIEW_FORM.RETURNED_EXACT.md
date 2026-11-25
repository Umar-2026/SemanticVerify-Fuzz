# Little CMS Protocol Specification V2 — Corrective Successor V4 Independent Re-review Form

## Review identity

Reviewer name: Danish Ali
Affiliation: Independent Human Reviewer
Review date: 2026-11-26
Conflict disclosure: No known conflict. This review was confined to the supplied V4 archive.

## Independence declaration

Use only the supplied V4 review archive. Do not inspect generated experimental drivers, gold labels, analyzer/verifier outputs, mutation outputs, repair outputs, or failure-prompted post-hoc evidence.

Declaration: **YES**

Only files contained in `SVF_LCMS_V2_CORRECTIVE_INDEPENDENT_REVIEW_PACKAGE_V4.zip` were used. Package instructions, ledgers, preflight/probe statements, and prior-review conclusions were treated as claims and scope definitions to verify, not as predetermined conclusions. No excluded evidence category or post-hoc evidence search was used.

## Exact target identities

- V4 specification ID: `lcms.profile-transform-lifecycle.v2.corrective3`
- V4 candidate file SHA-256: `fa9ffc6d2c939b7b959c692df122a5d18bf0c684db58b4927b9a94589f330006`
- V4 candidate content SHA-256: `7092cfd9c60ff66c345ab8be0f961ba395c616b0c00c561a34900f9a4a481ce2`
- V4 scope freeze SHA-256: `f11a694b0a30661f22923b93b2145e54c16ef0b2dfa714c1bd44eb4e47765492`
- V3 predecessor file SHA-256: `4528ccb4f3599a0c2609a03b50ecb516b5b39c58dcae6182f4b2cefa6e8285fb`
- V3 predecessor content SHA-256: `a8ed69cfeb50698db265b8ca9b0d7d12551e7af659ec0b7c5b39dac9a8b634d7`
- V3 human rereview lock SHA-256: `227d1acb75bc5a117fd5a97bfb8ea33f5c339f6351bbb429b18e3d51e2ad0eec`
- V3 frozen coverage matrix SHA-256 retained byte-identically: `41c0bb22e529acd7ea7fccb1e9e7cb92c0314b42d18454966dc4f177aebafc56`
- Supplied V4 ZIP SHA-256: `f4b29cf87ae92df42066a34dfbb559de827cbfe25949101f9744ef8d6b7e5505`

## Re-review items

### LC01 — Source identity and provenance

Decision: **PASS**

Notes: The archive contains 30 entries and no unsafe absolute or parent-traversal path. All 29 entries declared by `06_package.SHA256SUMS` verify byte-for-byte, and all 15 JSON files parse. All nine candidate provenance hashes bind exactly to the nine supplied source files. The hash-bound build lock identifies Little CMS lightweight tag `lcms2.19.1`, revision `21c582a594fe5279f90c0b93437c398f93bf62b0`, and tree `11fed2281a421dba849b595357f92466363f1190`. The exact V3 candidate, V3 review lock, and returned V3 form/report match their declared hashes.

### LC02 — Profile acquisition

Decision: **PASS**

Notes: The unchanged file-open, memory-open, and sRGB-constructor success rules acquire a caller-owned `LIVE` profile only on a non-NULL result. The bundled implementations support these acquisition outcomes and their cleanup responsibility through `cmsCloseProfile`.

### LC03 — Profile failure semantics

Decision: **PASS**

Notes: The unchanged NULL-returning acquisition rules leave the symbolic profile slot `UNACQUIRED` with ownership effect `NONE`. They do not create cleanup obligations for a nonexistent result.

### LC04 — cmsCloseProfile NULL/non-NULL semantics

Decision: **PASS**

Notes: All four required points are satisfied. In `cmsio0.c`, `cmsCloseProfile` casts the handle and immediately returns `FALSE` when it is NULL. V4 adds branch event `LCMS_CLOSE_PROFILE_ARGUMENT_NON_NULL`, partitions the public result into `CLOSE_PROFILE_TRUE` and `CLOSE_PROFILE_FALSE`, and adds `LCMS-V4-R04-CLOSE-PROFILE-NULL-NO-EFFECT`. On the NULL branch, the rule requires the profile slot to be `UNACQUIRED`, requires the `FALSE` return, keeps it `UNACQUIRED`, and applies ownership effect `NONE`.

The existing `LCMS-R04-CLOSE-PROFILE` rule is now guarded by the positive non-NULL branch and requires a `LIVE` profile. It has no return condition. This is source-accurate: after optional save and I/O-close operations update `rc`, the implementation destroys the mutex and frees the profile object before returning `rc`. Therefore a non-NULL profile is released whether the final result is `TRUE` or `FALSE`.

### LC05 — cmsCreateTransform path-sensitive profile requirements

Decision: **PASS**

Notes: The unchanged rules separate NULL-transform, ordinary NULL-output, and ordinary non-NULL-output success paths. The source returns an empty transform before profile linking when `cmsFLAGS_NULLTRANSFORM` is active; ordinary construction requires a live input profile and requires a live output profile only when output is non-NULL. Successful creation retains profile ownership and acquires the transform.

### LC06 — cmsCreateProofingTransform flag-sensitive profile requirements

Decision: **PASS**

Notes: The unchanged model distinguishes NULL-transform, proofing-disabled delegation, and active proofing/gamut paths. The implementation delegates to ordinary transform creation when neither proofing flag is active; active proofing construction uses input, output, and proof profiles. Failure leaves the transform `UNACQUIRED`.

### LC07 — Profile lifetime after transform creation

Decision: **PASS**

Notes: Successful transform creation retains rather than transfers profile ownership, and no persistent transform-to-profile ownership relation is asserted. The implementation builds independently owned transform pipelines/state from the profiles; the caller may close profiles after creation while retaining the transform.

### LC08 — Transform use

Decision: **PASS**

Notes: `cmsDoTransform` and the retained stride variant require a live transform and do not release or transfer it. Repeated use remains representable. These rules are byte-semantically unchanged from the locked V3 PASS target.

### LC09 — cmsDeleteTransform

Decision: **PASS**

Notes: The source frees the transform's gamut pipeline, main pipeline, colorant lists, sequence, user data, and transform allocation. The unchanged cleanup rule requires a live transform and transitions it to `RELEASED`.

### LC10 — Context lifecycle scope disposition

Decision: **PASS**

Notes: Explicit context creation/deletion is absent from the frozen required-feature inventory, and the hash-bound system prompt forbids adding unrelated API requirements. Context lifecycle therefore remains outside the required surface; unsupported context behavior remains `UNKNOWN`, not silently `VALID`.

### LC11 — Additional profile-constructor scope disposition

Decision: **PASS**

Notes: The frozen scenario inventory does not require the additional RGB, Lab, or XYZ constructors. Their absence from MUST rules is unchanged and is supported by the frozen scope artifacts, with unmodeled semantics preserved as `UNKNOWN`.

### LC12 — Exit cleanup

Decision: **PASS**

Notes: Three unchanged exit obligations require every successfully acquired live profile, transform, and tone curve to reach its corresponding released state. Failed acquisitions and the explicit NULL close branch remain `UNACQUIRED` and create no cleanup obligation.

### LC13 — UNKNOWN preservation

Decision: **PASS**

Notes: The semantic policy remains path-sensitive and return-sensitive, preserves `UNKNOWN` as a first-class verdict, and forbids collapsing insufficient or unsupported behavior into `VALID`. The source-conclusive NULL close branch is now explicitly modeled rather than left to fallback handling.

### LC14 — Frozen scenario coverage including cmsBuildGamma/cmsFreeToneCurve

Decision: **PASS**

Notes: The V4 coverage matrix hashes to `41c0bb22e529acd7ea7fccb1e9e7cb92c0314b42d18454966dc4f177aebafc56`, exactly the V3 locked value. It contains `cmsCloseProfile` only as a symbol-level cleanup candidate; it contains no `LCMS_CLOSE_PROFILE` event ID, `LCMS-R04-CLOSE-PROFILE` rule ID, V3 specification ID, or V3 candidate/content hash, so no LC04 coverage rewrite is required. All ten frozen LCMS scenarios and required symbols match the frozen scenario manifest, and every existing mapped event/rule ID resolves in V4. S06 maps `cmsBuildGamma`; its cleanup candidates include `cmsFreeToneCurve` and `cmsCloseProfile`. The unchanged tone-curve success, failure, cleanup, and exit rules remain present.

### LC15 — Schema/hash/accounting integrity and bounded successor scope

Decision: **PASS**

Notes: The candidate validates against the bundled Schema V2. Independent canonicalization—omitting only the top-level `content_sha256`, sorting keys, using UTF-8 compact JSON, and adding no trailing LF—reproduces `7092cfd9c60ff66c345ab8be0f961ba395c616b0c00c561a34900f9a4a481ce2`. The exact V3 candidate's canonical content hash also recomputes to its declared `a8ed69cfeb50698db265b8ca9b0d7d12551e7af659ec0b7c5b39dac9a8b634d7`.

V4 contains 3 resource types, 0 relation types, 18 events, 25 rules, 3 exit obligations, and 9 provenance records. Checked IDs, bindings, state references, return classes, path-event references, and evidence references resolve. Its 32 forward and 32 reverse semantic-accounting entries are complete and reciprocal.

Object-level comparison against the exact V3 candidate confirms the bounded delta: one new non-NULL branch event; boolean return classes added to `LCMS_CLOSE_PROFILE`; the existing close rule receives only the positive branch guard and explanatory text; one NULL/no-effect rule is added; and specification identity, content hash, and accounting are updated. No resource type, relation type, prior-PASS rule, exit obligation, provenance record, semantic policy, or frozen coverage carrier changed outside LC04.

## Overall decision

**APPROVE**

Overall notes: The exact V4 candidate resolves the sole open V3 finding, LC04, without changing any locked prior-PASS semantic carrier outside the authorized branch/event/rule and mechanical successor updates. Approval is limited to the exact hashes recorded above. It does not authorize analyzer execution, mutation of the immutable candidate, or automatic canonical materialization; a separate adoption decision remains required.

Reviewer signature/name: Danish Ali
Date: 2026-11-26
Human countersignature: **Danish Ali**
