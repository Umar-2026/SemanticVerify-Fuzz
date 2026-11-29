# cJSON Protocol Specification V2 Corrective Successor V4 — Independent Re-review Form

Reviewer name: Danish Ali
Affiliation: Independent human reviewer
Review date: 2026-11-25
Conflict disclosure: No known conflict. This review was confined to the supplied V4 archive.

## Independence declaration

Review only the supplied V4 package and pinned source/governance evidence. Do not inspect generated drivers, selected-driver membership, gold labels, analyzer/baseline/repair output, raw model responses, or post-hoc failure-derived evidence.

Declaration (YES/NO): **YES**

The review used only the files contained in `SVF_CJSON_V2_CORRECTIVE_INDEPENDENT_REVIEW_PACKAGE_V4.zip`. No excluded evidence category was consulted, and no post-hoc evidence search was performed.

## Exact review target

- V4 specification ID: `cjson.tree-ownership.lifecycle.v2.review-candidate.corrective3`
- V4 candidate file SHA-256: `def4689aa26783ff31880271e809f193c1f26ade31b0278e6fecc25b822f206a`
- V4 candidate content_sha256: `23be8687dac5bff3c229960a31ba70271c5ac231364f58c89de7239da77fbde0`
- V3 predecessor candidate SHA-256: `3ceb653e2bdf86d672964ddfeb43e40cade5304192a49a3d5196d32b2a47c6a1`
- V3 predecessor content_sha256: `8cceb57dfbbdac8b36608db17dd18bd7d358f2ae501dca3a32ca13a059c8daac`
- V3 review ZIP SHA-256: `e18df65e8e810b54498a49497d3358cfc4786f668158f87da4146bf65f7681e5`
- V3 human rereview lock SHA-256: `dab76823c79b14fc05402840908d0380d054ffe4616a30699b9ed9f795f17650`
- V4 scope freeze SHA-256: `0b5bd6d952b0680da427c965b232096dac935d1f715a146752b168714f151e71`
- Supplied V4 ZIP SHA-256: `a7f4c4579dbb7c72f235c9f35fefd89995ff7d6db85259c6781d1e14904d3ade`

## Focused checks

### CJV4-01 Integrity / schema / canonical hash / predecessor binding

Decision: **PASS**

Notes: The ZIP contains 69 entries and no unsafe absolute or parent-traversal path. All 68 entries declared by `06_package.SHA256SUMS` verify byte-for-byte. All 37 JSON files parse. The V4 candidate validates against the bundled Schema V2. Its file SHA-256 is the exact declared target, and independent canonicalization—omitting only the top-level `content_sha256`, sorting keys, using UTF-8, compact separators, and no trailing LF—reproduces `23be8687dac5bff3c229960a31ba70271c5ac231364f58c89de7239da77fbde0`.

The bundled V3 candidate, V3 review ZIP, V3 human-review form/report, and V3 lock match their declared hashes. The V3 canonical content hash independently recomputes to `8cceb57dfbbdac8b36608db17dd18bd7d358f2ae501dca3a32ca13a059c8daac`. The three provenance files match their declared SHA-256 values. Git object hashing independently binds the included commit object to `c859b25da02955fef659d658b8f324b5cde87be3`, the tree object to `9c7b88a72ea9f3658c7f08c26b5cb09470f51761`, and the included `cJSON.c`, `cJSON.h`, and `README.md` bytes to the tree's respective blob IDs.

### CJV4-02 Array-reference false path

Decision: **PASS**

Notes: The corrected `CJSON-V3-R13-ADD-REF-ARRAY-FAILURE` is source-supported. `cJSON_AddItemReferenceToArray` returns false immediately for a NULL array; otherwise it passes `create_reference(item)` to `add_item_to_array`. `create_reference` returns NULL for a NULL referent or allocation failure. After a successful allocation, the fresh non-NULL wrapper is distinct from the live parent, and `add_item_to_array` has no other failure path. Therefore a false public return leaves the wrapper definitively `UNACQUIRED`, both `wrapper_membership` and `wrapper_referent` `ABSENT`, and parent/referent ownership retained. The rule no longer invents `LIVE_INTERNAL_ORPHANED`, `PRESENT`, or an `UNKNOWN` verdict.

### CJV4-03 Parent deletion with already-RELEASED referent

Decision: **PASS**

Notes: New rule `CJSON-V4-R26B-PARENT-DELETE-REFERENCE-WRAPPER-CASCADE-RELEASED-REFERENT` correctly covers a parent-owned live reference wrapper whose non-owned referent is already `RELEASED`. In the pinned source, recursive parent deletion reaches the wrapper. Because the wrapper is marked `cJSON_IsReference`, `cJSON_Delete` skips recursive deletion of its copied child/value pointers but still deallocates the wrapper itself. The rule therefore correctly releases the wrapper, preserves the referent as `RELEASED`, and removes both parent-wrapper membership and wrapper-referent alias.

### CJV4-04 No unintended semantic expansion

Decision: **PASS**

Notes: Object-level comparison against the exact V3 candidate shows that the only changed existing semantic rule is `CJSON-V3-R13-ADD-REF-ARRAY-FAILURE`, and the only added rule is `CJSON-V4-R26B-PARENT-DELETE-REFERENCE-WRAPPER-CASCADE-RELEASED-REFERENT`. Other top-level changes are limited to the successor specification ID, reviewer placeholder, canonical content hash, and mechanical semantic-accounting updates. Resource types, relation types, events, exit obligations, provenance, semantic policy, and all other rules are byte-semantically unchanged. The frozen scenario matrix and D1–D8 taxonomy are hash-identical to V3. Counts are 4 resource types, 3 relation types, 34 events, 71 rules, 4 exit obligations, and 3 provenance records. All checked IDs and binding references resolve, and all 83 forward/reverse accounting entries are reciprocal.

## Overall decision

**APPROVE**

Overall notes: The exact V4 candidate resolves both findings remaining from the locked V3 re-review without unintended semantic expansion. Approval is limited to the exact hashes recorded above. It does not itself authorize analyzer execution, canonical materialization, or mutation of the immutable candidate; any canonical adoption remains a separate governance action under the included finalization policy.

Reviewer signature/name: Danish Ali
Date: 2026-11-25
Human countersignature: **Danish Ali**
