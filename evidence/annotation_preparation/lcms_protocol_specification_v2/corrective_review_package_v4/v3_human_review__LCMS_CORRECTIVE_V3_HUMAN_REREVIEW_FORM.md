# Little CMS Protocol Specification V2 — Corrective Independent Re-review Form

## Review identity

Reviewer name: **Danish Ali**  
Affiliation: **independent human reviewer**  
Review date: **2026-11-25**

## Independence declaration

I confirm that this re-review used only the supplied corrective review package
and did not inspect generated experimental drivers, gold labels,
analyzer/verifier outputs, mutation outputs, repair outputs, or
failure-prompted post-hoc evidence.

Declaration: **YES**

Package instructions, ledgers, prior-review statements, and author assertions
were treated as claims and scope definitions to verify, not as conclusions.

## Exact target identities

Predecessor file SHA-256:  
`cf26bcba49a675f6120394d937b62d2816cfbf199b2f7f2874cbbee341503143`

Predecessor content SHA-256:  
`f7144cc36e6b0c0f3df0e81d2af62c96e851fa4618f2cec628cab28d38c0d61a`

Corrective successor specification ID:  
`lcms.profile-transform-lifecycle.v2.corrective2`

Corrective successor file SHA-256:  
`4528ccb4f3599a0c2609a03b50ecb516b5b39c58dcae6182f4b2cefa6e8285fb`

Corrective successor content SHA-256:  
`a8ed69cfeb50698db265b8ca9b0d7d12551e7af659ec0b7c5b39dac9a8b634d7`

Schema V2 SHA-256:  
`c6ebb5ef2214c4168283f9009d1f7ce6e88d2ff928853fe6a57ed1f7521c6956`

Frozen scenario SHA-256:  
`a7ab361e6e2d41d9051e48bc7626f0be37c1df9ec35f788a9a019b010054a2db`

Frozen system prompt SHA-256:  
`d67e1f168fcbcb8fbe85ffc38cd1e646487be094de20afbff0a7d9b5cbe1bd61`

Pinned revision:  
`21c582a594fe5279f90c0b93437c398f93bf62b0`

Pinned tree:  
`11fed2281a421dba849b595357f92466363f1190`

Review ZIP SHA-256:  
`e0f49cd5fe5d87dd7adf7b8eeae1192b8dc75d5f71ec0161f69c8b426b7226fa`

Package integrity: **29/29 manifest entries matched**  
Candidate provenance binding: **9/9 supplied evidence files matched**

## Re-review items

### LC01 — Source identity and provenance

**PASS**

The supplied source/build lock identifies Little CMS tag `lcms2.19.1`, revision
`21c582a594fe5279f90c0b93437c398f93bf62b0`, and tree
`11fed2281a421dba849b595357f92466363f1190`. All nine provenance records bind
byte-exactly to the corresponding supplied source-evidence files. The previously
omitted `cmsio1.c`, `cmsnamed.c`, and `cmsplugin.c` evidence is present.

### LC02 — Profile acquisition

**PASS**

Successful file, memory, and sRGB profile operations acquire a caller-owned live
profile. The acquisition rules and evidence references are consistent with the
supplied implementations.

### LC03 — Profile failure semantics

**PASS**

NULL-returning profile acquisition paths leave the modeled result unacquired and
do not impose a cleanup obligation on a nonexistent result.

### LC04 — cmsCloseProfile

**REVISION_REQUIRED**

For a live non-NULL profile, the rule correctly releases ownership regardless of
the boolean return value; the source frees the profile even when save or I/O
cleanup reports failure. However, the only `LCMS_CLOSE_PROFILE` rule
unconditionally requires the profile resource to be `LIVE`. The supplied
`cmsio0.c` has a distinct source-supported branch: `cmsCloseProfile(NULL)`
returns `FALSE` immediately and performs no release. There is no NULL-argument
event, branch condition, or no-effect rule comparable to the candidate's explicit
NULL handling for transform input and tone-curve cleanup. As written, the model
either overclassifies this source-supported call as a live-state violation or
leaves a known in-scope branch undispositioned. Add an explicit NULL-profile
branch with `FALSE`/no ownership effect, and restrict the release rule to the
non-NULL live-profile branch.

### LC05 — cmsCreateTransform path-sensitive profile requirements

**PASS**

The successor correctly partitions successful creation into NULL-transform,
ordinary NULL-output, and ordinary non-NULL-output paths. A NULL input is allowed
only on the NULL-transform path; a non-NULL input must be live. The ordinary
NULL-output path requires only the live input profile, while a non-NULL output
must also be live. This matches `cmsGetProfileContextID(NULL)`, the early
NULL-transform return, and the one-profile `Output == NULL` implementation path.

### LC06 — cmsCreateProofingTransform flag-sensitive profile requirements

**PASS**

The successor correctly separates NULL-transform success, proofing-disabled
delegation, and active proofing/gamut paths. Proofing-disabled calls inherit the
ordinary transform's NULL-output behavior. Active proofing success requires live
input, output, and proof profiles. Failure leaves the result unacquired.

### LC07 — Profile lifetime after transform creation

**PASS**

Successful transform creation retains, rather than transfers, profile ownership.
No persistent transform-to-profile relation is asserted, so profiles may be
closed after successful transform creation while the independently owned
transform remains live. This matches the supplied implementation evidence.

### LC08 — Transform use

**PASS**

`cmsDoTransform` and the retained stride variant require a live transform and
retain it. Repeated use therefore remains representable.

### LC09 — cmsDeleteTransform

**PASS**

Deletion requires a live transform, frees its owned implementation resources,
and releases the transform.

### LC10 — Context lifecycle scope disposition

**PASS**

The hash-bound frozen scenario inventory does not require explicit context
creation/deletion, and the frozen system prompt prohibits adding unrelated API
requirements. Context lifecycle is therefore outside the required feature
surface; unsupported context semantics remain `UNKNOWN`, not silently `VALID`.

### LC11 — Additional profile-constructor scope disposition

**PASS**

The frozen required-feature inventory does not include the additional RGB, Lab,
or XYZ constructors. Their omission from MUST rules is supported by the supplied
scope artifacts, with unsupported semantics preserved as `UNKNOWN`.

### LC12 — Exit cleanup

**PASS**

Every successfully acquired live profile, transform, and tone curve has a
matching release event and exit obligation. Failed acquisitions do not create
cleanup obligations. The LC04 NULL-close correction does not change cleanup
requirements for genuinely live profiles.

### LC13 — UNKNOWN preservation

**PASS**

The semantic policy preserves `UNKNOWN` as a first-class verdict and does not
collapse unmodeled APIs to `VALID`. The LC04 finding concerns an explicitly
evidenced branch of an already modeled API and therefore requires a concrete
disposition rather than reliance on a fallback.

### LC14 — Frozen scenario coverage including cmsBuildGamma/cmsFreeToneCurve

**PASS**

All ten frozen scenarios map their required feature symbols to candidate events
and rules. `cmsBuildGamma` success acquires a live tone curve, failure leaves it
unacquired, `cmsFreeToneCurve` releases a non-NULL live curve, and the tone-curve
exit obligation requires release. The S06 profile-plus-tone-curve resource family
is therefore represented.

### LC15 — Schema/hash/accounting integrity

**PASS**

The candidate parses as UTF-8 JSON and validates against the bundled Schema V2.
Its canonical content hash recomputes exactly under the supplied hash contract.
The artifact contains 17 unique events, 24 unique semantic rules, three unique
resource types, and three exit obligations. All checked event, evidence, resource,
and relation references resolve. Forward and reverse accounting each contain 31
entries and agree with the declared model. The LC04 semantic correction will
require new accounting entries and a new immutable content hash.

## Overall decision

**REVISION_REQUIRED**

The successor closes the predecessor's six recorded revision areas and is
structurally reproducible. One bounded source-semantic correction remains:

1. Preserve corrective target content hash
   `a8ed69cfeb50698db265b8ca9b0d7d12551e7af659ec0b7c5b39dac9a8b634d7`
   as the immutable reviewed checkpoint.
2. Add an explicit `cmsCloseProfile(NULL)` branch that returns `FALSE` and has no
   resource acquisition or release effect.
3. Restrict the current release rule to a non-NULL live profile.
4. Update events, rules, frozen coverage disposition if necessary, semantic
   accounting, and canonical hash; then submit the successor as a new immutable
   target for independent re-review.

Reviewer signature/name: **Danish Ali**  
Date: **25/11/2026**

## Pre-review supersession note

The earlier corrective1 target was superseded before human re-review. This review
addresses only the packaged corrective2 target identified above. The superseded
target was not treated as the review target.