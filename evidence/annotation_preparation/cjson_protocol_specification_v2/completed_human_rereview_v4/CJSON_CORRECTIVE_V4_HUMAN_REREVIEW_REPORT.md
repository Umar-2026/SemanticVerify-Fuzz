# cJSON Corrective Successor V4 — Independent  Re-review Report

## Decision

**APPROVE**

The exact V4 candidate corrects both reference-wrapper findings left open by the V3 human re-review. No new blocking or revision-required finding was identified within the authorized V4 scope.

## Review boundary

This review used only evidence contained in `SVF_CJSON_V2_CORRECTIVE_INDEPENDENT_REVIEW_PACKAGE_V4.zip`. Generated drivers, selected-driver membership, gold labels, analyzer output, baseline output, repair output, raw model responses, and post-hoc failure-derived evidence were neither present in the review process nor consulted. Package text was treated as supplied evidence and review guidance, not as authority to predetermine the decision.

The supplied ZIP SHA-256 is:

`a7f4c4579dbb7c72f235c9f35fefd89995ff7d6db85259c6781d1e14904d3ade`

The approved review target is:

- Specification ID: `cjson.tree-ownership.lifecycle.v2.review-candidate.corrective3`
- Candidate file SHA-256: `def4689aa26783ff31880271e809f193c1f26ade31b0278e6fecc25b822f206a`
- Candidate canonical content SHA-256: `23be8687dac5bff3c229960a31ba70271c5ac231364f58c89de7239da77fbde0`

## Integrity and provenance

The archive contains no unsafe path. All 68 manifest entries verify. All 37 JSON files parse, and the candidate validates against the bundled Schema V2. Independent canonical hashing reproduces the declared V4 content hash.

The exact V3 predecessor candidate, V3 review ZIP, V3 human re-review lock, and returned V3 form/report bind to the declared hashes. The included pinned-source files match their declared SHA-256 values. Independent Git object hashing binds the included commit, tree, and three source artifacts to the recorded cJSON revision, tree, and blob IDs.

## Focused semantic findings

### 1. Array-reference false result — corrected

`CJSON-V3-R13-ADD-REF-ARRAY-FAILURE` now models the false result precisely. The pinned implementation permits false only before a wrapper exists: NULL parent, NULL referent, or wrapper allocation failure. Once a fresh wrapper exists, it is non-NULL and distinct from the live parent, so `add_item_to_array` succeeds. The corrected rule therefore leaves the wrapper `UNACQUIRED`, both new relations `ABSENT`, and uses a definite `VIOLATION-MUST` contract rather than an invented orphan/unknown branch.

Result: **PASS**.

### 2. Parent deletion after referent release — corrected

The added `CJSON-V4-R26B-PARENT-DELETE-REFERENCE-WRAPPER-CASCADE-RELEASED-REFERENT` rule models the dangling non-owning alias case. The pinned deletion code skips referenced child/value storage for an `IsReference` wrapper but still frees the wrapper. Accordingly, parent deletion releases the wrapper, leaves the already-released referent `RELEASED`, and removes both wrapper relations.

Result: **PASS**.

### 3. Bounded successor scope — preserved

Compared with the exact V3 candidate, V4 changes one existing rule and adds one rule—the two authorized corrections. All other semantic structures remain unchanged. The frozen scenario matrix and D1–D8 taxonomy are identical. Mechanical accounting increases from 82 to 83 source/carrier entries and remains forward/reverse complete and reciprocal.

Result: **PASS**.

## Conclusion

The exact V4 review candidate is internally consistent, source-supported, hash-bound to its predecessor and evidence, and confined to the authorized corrective scope. It is approved for the next governance step. This approval does not authorize execution or silently convert the review candidate into a canonical specification; the included finalization policy requires a separate adoption decision and forbids post-review mutation.

Reviewer: Danish Ali
Affiliation: Independent human reviewer  
Review date: 2026-11-25  
Conflict disclosure: No known conflict; review limited to the supplied archive.
