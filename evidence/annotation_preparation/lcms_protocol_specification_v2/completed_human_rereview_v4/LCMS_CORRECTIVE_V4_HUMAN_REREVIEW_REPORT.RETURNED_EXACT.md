# Little CMS Corrective Successor V4 — Independent Re-review Report

## Decision

**APPROVE**

The exact V4 candidate resolves the only finding left open by the V3 human re-review: explicit and source-accurate handling of `cmsCloseProfile(NULL)`. No new blocking or revision-required finding was identified.

## Review boundary

This review used only evidence contained in `SVF_LCMS_V2_CORRECTIVE_INDEPENDENT_REVIEW_PACKAGE_V4.zip`. Generated experimental drivers, gold labels, analyzer/verifier output, mutation output, repair output, and failure-prompted post-hoc evidence were not consulted. Package instructions, ledgers, and preflight/probe statements were treated as claims to verify.

The supplied ZIP SHA-256 is:

`f4b29cf87ae92df42066a34dfbb559de827cbfe25949101f9744ef8d6b7e5505`

The approved review target is:

- Specification ID: `lcms.profile-transform-lifecycle.v2.corrective3`
- Candidate file SHA-256: `fa9ffc6d2c939b7b959c692df122a5d18bf0c684db58b4927b9a94589f330006`
- Candidate canonical content SHA-256: `7092cfd9c60ff66c345ab8be0f961ba395c616b0c00c561a34900f9a4a481ce2`

## Integrity and provenance

The archive has 30 entries and no unsafe path. All 29 manifest entries verify, all 15 JSON files parse, and the candidate validates against the bundled Schema V2. Independent canonical hashing reproduces the declared V4 content hash. The exact V3 candidate and returned human-review artifacts bind to the declared predecessor and lock hashes.

All nine candidate provenance files match their declared SHA-256 values. The hash-bound source/build lock identifies Little CMS tag `lcms2.19.1`, revision `21c582a594fe5279f90c0b93437c398f93bf62b0`, and tree `11fed2281a421dba849b595357f92466363f1190`.

## Focused LC04 finding

The bundled `cmsio0.c` conclusively distinguishes two cases:

- If `hProfile` is NULL, `cmsCloseProfile` returns `FALSE` immediately and performs no cleanup.
- For a non-NULL profile, optional save and I/O-close failures may make the accumulated result `FALSE`, but the function still destroys the profile mutex, frees the profile allocation, and only then returns that result.

V4 models both cases precisely. `LCMS_CLOSE_PROFILE` now has boolean true/false return classes, and `LCMS_CLOSE_PROFILE_ARGUMENT_NON_NULL` provides the path discriminator. The added NULL rule requires the symbolic profile slot to be `UNACQUIRED`, requires the `FALSE` result, keeps the slot `UNACQUIRED`, and has ownership effect `NONE`. The existing release rule is guarded by the non-NULL branch, requires a `LIVE` profile, and deliberately has no return condition, so release applies to both final boolean outcomes.

Result: **PASS**.

## Locked prior-PASS areas

Profile acquisition/failure, transform and proofing-transform path requirements, retained profile lifetimes, transform use/deletion, frozen context/constructor scope, exit cleanup, UNKNOWN preservation, and tone-curve coverage remain unchanged from the exact V3 target. Their nine source files are hash-identical to the candidate provenance records, and the V3 PASS rules and obligations are unchanged in V4.

The frozen scenario coverage matrix is byte-identical to V3 at SHA-256 `41c0bb22e529acd7ea7fccb1e9e7cb92c0314b42d18454966dc4f177aebafc56`. This is correct because its `cmsCloseProfile` references are symbol-level cleanup candidates; it contains no affected close event/rule IDs or predecessor target hashes. All ten LCMS scenario mappings resolve, including the `cmsBuildGamma`/`cmsFreeToneCurve` lifecycle coverage.

## Bounded-change and accounting audit

Compared with the exact V3 candidate, V4 changes only:

- one new close-argument branch event;
- boolean return classes on the existing close event;
- a positive non-NULL guard on the existing live-profile release rule;
- one explicit NULL/`FALSE`/no-effect rule; and
- successor specification identity, canonical hash, and mechanical accounting.

No other resource, prior-PASS rule, exit obligation, provenance record, semantic policy, or coverage carrier changes. The candidate contains 3 resource types, 18 events, 25 rules, 3 exit obligations, and 9 provenance records. Its 32 forward and 32 reverse accounting entries are complete and reciprocal, and all checked references resolve.

Result: **PASS** for LC01–LC15.

## Conclusion

The exact V4 candidate is internally consistent, source-supported, hash-bound, and limited to the authorized corrective scope. It is approved for the next governance step. Approval does not authorize analyzer execution or make the candidate canonical; the included finalization policy requires a separate adoption decision and forbids post-review mutation.

Reviewer: Danish Ali  
Affiliation: Indepeendent Reviewer
Review date: 2026-11-26  
Conflict disclosure: No known conflict; review limited to the supplied archive.
