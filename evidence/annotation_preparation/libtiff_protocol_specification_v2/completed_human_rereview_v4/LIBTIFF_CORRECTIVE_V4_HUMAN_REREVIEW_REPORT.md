# libtiff Corrective Successor V4 — Independent Re-review Report

## Decision

**APPROVE**

The exact V4 candidate corrects all four areas left open by the V3 human re-review: write readiness, path-sensitive directory phase reset, write-failure phase preservation, and S02/S08 coverage. No new blocking or revision-required finding was identified.

## Review boundary

This review used only evidence contained in `SVF_LIBTIFF_V2_CORRECTIVE_INDEPENDENT_REVIEW_PACKAGE_V4.zip`. No generated experimental driver, gold label, analyzer/verifier output, mutation output, repair output, or failure-prompted post-hoc evidence was consulted. Package instructions and author/preflight statements were treated as claims to verify independently.

The supplied ZIP SHA-256 is:

`933cc0924011d24957b58d794a72a41f8bb7e72db91527dd0c3b51a98beda8fd`

The approved review target is:

- Specification ID: `libtiff.handle-lifecycle.v2.corrective2`
- Candidate file SHA-256: `c78c64a41a1ae4121acbbf7ca3fd91c300003cfbf0e0e354a87c67249e9b6237`
- Candidate canonical content SHA-256: `42133a0dc712319678df5f1d6b824e8d4924695db4d229213c81bb5d37c9d83d`

## Integrity and provenance

The archive has 73 entries and no unsafe path. All 72 manifest entries verify, all 27 JSON files parse, and the candidate validates against the bundled Schema V2. Independent canonical hashing reproduces the declared V4 content hash.

The exact V3 candidate, V3 review ZIP, V3 human re-review lock, and returned V3 form/report match their declared hashes. All 11 provenance artifacts match their candidate hashes. Independent Git object hashing binds the supplied tag, commit, and tree objects to tag object `f1cabd542a228e0e8a8ea1f92e825b0063de86fe`, commit `d01a94be176f5f6a87f7ee1c0b32e65416aa2b4d`, and tree `383ac4e604330018281e552e169d91a5f3ed25a1`.

## Focused corrective findings

### Write readiness and failure phase

The correction is source-accurate. The public scanline/strip/tile write paths first evaluate macros that accept an already-set `TIFF_BEENWRITING` flag or call `TIFFWriteCheck`. `TIFFWriteCheck` returns failure before changing the flag when its mode, layout, dimension, allocation, or size checks fail. After those checks, it sets `TIFF_BEENWRITING`, returns success, and the public routines can still fail later during buffer allocation, bounds/growth checks, encoder setup, or I/O.

V4 therefore correctly separates two cases:

- a public failure before `TIFF_WRITE_READY` preserves `PREWRITE`; and
- reaching `TIFF_WRITE_READY` establishes `WRITING`, independent of the later public return.

The six source-inaccurate V3 success-only/unconditional-failure rules are removed and replaced with six path-sensitive rules covering the three public write operations.

Result: **PASS** for LT06 and LT10.

### Directory phase resets

The new branch events and rules align with the exact reset points:

- `TIFFReadDirectory` can fail before the reset, but after fetching a valid directory it clears `TIFF_BEENWRITING` before installing the new directory.
- Public `TIFFWriteDirectory` uses the completed-image path. Post-encode and flush errors can return before the reset; once the implementation clears `TIFF_BEENWRITING`, later failures do not undo that reset.
- `TIFFSetDirectory` may fail while finding/advancing to the requested directory; if it reaches the `TIFFReadDirectory` reset point, the selected directory is in `PREWRITE` phase.

The V4 rules transition `PREWRITE` or `WRITING` to `PREWRITE` only on the corresponding positive reset branch. Earlier failures receive no reset transition.

Result: **PASS** for LT07.

### Frozen scenario coverage

The frozen scenario manifest hash matches. All ten libtiff scenarios, required symbols, and mappings resolve. Only the S02 and S08 `TIFFWriteScanline` rule references changed, exactly as authorized: both now reference the readiness transition, pre-readiness failure preservation, and the unchanged write protocol guard.

Result: **PASS** for LT13.

## Bounded-change and global consistency audit

The V4 object-level delta is confined to the corrected write-phase description, three directory event effect declarations, three reset branch events, the six replacement write rules, three new directory reset rules, the S02/S08 mapping changes, and required successor identity/hash/accounting metadata. All other existing semantic rules, relation types, exit obligations, provenance, semantic policy, source evidence, and review-support evidence remain unchanged.

The candidate contains 4 resource types, 3 relation types, 26 events, 43 rules, 2 exit obligations, and 11 provenance records. Checked IDs, event references, bindings, states, return classes, evidence references, and coverage mappings resolve. The 53 forward and 53 reverse accounting entries are reciprocal and declared complete.

Result: **PASS** for LT14 and all locked prior-PASS areas.

## Conclusion

The exact V4 review candidate is internally consistent, source-supported, hash-bound to its evidence and predecessor, and limited to the authorized corrective scope. It is approved for the next governance step. Approval does not authorize analyzer execution or silently make the candidate canonical; the supplied policy requires a separate adoption decision and forbids post-review candidate mutation.

Reviewer: Danish Ali
Affiliation: independent human review
Review date: 2026-11-25  
Conflict disclosure: No known conflict; review limited to the supplied archive.

