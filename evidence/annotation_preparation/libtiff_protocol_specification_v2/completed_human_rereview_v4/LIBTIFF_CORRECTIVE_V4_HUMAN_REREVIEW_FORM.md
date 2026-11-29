# libtiff Protocol Specification V2 Corrective Successor V4 — Independent Re-review Form

Reviewer name: Danish Ali
Affiliation: Independent human review
Review date: 2026-11-25
Conflict disclosure: No known conflict. The review was confined to the supplied V4 archive. 
## Independence declaration

Review only the supplied V4 archive and its pinned source/governance evidence. Do not inspect generated experimental drivers, gold labels, analyzer/verifier output, mutation output, repair output, or failure-prompted post-hoc evidence.

Declaration: **YES**

Only files contained in `SVF_LIBTIFF_V2_CORRECTIVE_INDEPENDENT_REVIEW_PACKAGE_V4.zip` were used. Package instructions, ledgers, preflight statements, and prior-review conclusions were treated as claims and scope definitions to verify, not as predetermined conclusions. No excluded evidence category or post-hoc evidence search was used.

## Exact review target

- V4 specification ID: `libtiff.handle-lifecycle.v2.corrective2`
- V4 candidate file SHA-256: `c78c64a41a1ae4121acbbf7ca3fd91c300003cfbf0e0e354a87c67249e9b6237`
- V4 candidate content_sha256: `42133a0dc712319678df5f1d6b824e8d4924695db4d229213c81bb5d37c9d83d`
- V3 predecessor file SHA-256: `cee89e9e5a2451b13957286ac4921e987b97e3af7524e50ee4b38ed79f7a078b`
- V3 predecessor content_sha256: `6cfe4d13eb724f7b2cd5fc9bb7aadd77f090b50274dc9fb14b2b046885284b54`
- V3 review ZIP SHA-256: `e2296a96a8bf64a6cda63e04d61200f6b567349621324db8c3749f989ff55bb1`
- V3 human rereview lock SHA-256: `fbfa26e1d9a0ef84ba6b66b5cc9d6dceed41ff28de76e1829f978e77b5bb6a75`
- V4 scope freeze SHA-256: `1f86b6f112d32c1d3153fd257690819c174f557841787cf06af0c5211b3a5077`
- Supplied V4 ZIP SHA-256: `933cc0924011d24957b58d794a72a41f8bb7e72db91527dd0c3b51a98beda8fd`

## Re-review checks

### LT01 — Source identity and provenance

Decision: **PASS**

Notes: The archive contains 73 entries and no unsafe absolute or parent-traversal path. All 72 files declared by `06_package.SHA256SUMS` verify byte-for-byte, and all 27 JSON files parse. All 11 candidate provenance hashes match the supplied source files. Independent Git object hashing reproduces annotated tag object `f1cabd542a228e0e8a8ea1f92e825b0063de86fe`, peeled commit `d01a94be176f5f6a87f7ee1c0b32e65416aa2b4d`, and tree `383ac4e604330018281e552e169d91a5f3ed25a1`. The source and review-support evidence shared with V3 is byte-identical across all 22 corresponding files.

### LT02 — TIFFOpen lifecycle

Decision: **PASS**

Notes: The unchanged rules remain source-supported. `TIFFOpenExt` parses the mode, opens the file descriptor, delegates through `TIFFFdOpenExt`, and closes the descriptor if delegation fails. A non-NULL result alone establishes a live caller-owned TIFF handle; NULL acquisition leaves no live TIFF handle. The read-only/read-write binding is represented separately.

### LT03 — TIFFClientOpen clientdata/callback lifecycle

Decision: **PASS**

Notes: On successful `TIFFClientOpenExt`, the implementation stores `clientdata` and the supplied callbacks in the live TIFF object. Failed construction frees internal TIFF state but does not invoke the caller's `closeproc`, so client context responsibility remains with the caller. On normal close, the stored context must remain valid until the stored close callback is invoked. The candidate's context states, relation, and exit obligation remain unchanged from the locked V3 PASS target.

### LT04 — TIFFClose cleanup

Decision: **PASS**

Notes: `TIFFClose` saves the close callback and client handle, calls `TIFFCleanup`, then invokes the saved callback. The unchanged close rules release the TIFF handle and its modeled access/write-phase bindings and record callback invocation for a bound client context.

### LT05 — Read operations: mode/layout/failure preservation

Decision: **PASS**

Notes: The unchanged scanline and encoded strip/tile read rules retain the live handle and access binding on success and failure, enforce readable access and the source-supported strip/tile organization, and preserve the pinned negative failure partitions. No V4 semantic change touches these events or rules.

### LT06 — Write operations: TIFFWriteCheck readiness defines WRITING

Decision: **PASS**

Notes: The correction matches `tif_write.c`. `WRITECHECKSTRIPS` and `WRITECHECKTILES` succeed when `TIFF_BEENWRITING` is already set or when `TIFFWriteCheck` succeeds. `TIFFWriteCheck` performs its mode/layout/configuration checks and then sets `TIFF_BEENWRITING`; the public write routines contain numerous later failure returns. The three `*-WRITE-READY-ESTABLISHES-WRITING` rules therefore correctly transition `PREWRITE` to `WRITING` when `TIFF_WRITE_READY` is reached, with no public-return condition, and preserve `WRITING` on later success or failure.

### LT07 — Directory operations and path-sensitive phase reset

Decision: **PASS**

Notes: The three reset rules are tied to exact source branch events. `TIFFReadDirectory` has early returns before clearing `TIFF_BEENWRITING`, then clears it after a valid directory has been fetched. Public `TIFFWriteDirectory` calls the `imagedone` path; post-encode and flush failures occur before the clear, while reaching the clear resets the phase even if later directory serialization fails. `TIFFSetDirectory` reaches the `TIFFReadDirectory` reset point only after its earlier lookup/advance failures have been passed. Each rule transitions `PREWRITE`/`WRITING` to `PREWRITE` only when its reset event has positive polarity; earlier paths do not receive the reset transition.

### LT08 — Field operations and post-write restrictions

Decision: **PASS**

Notes: The unchanged field rules remain consistent with `OkToChangeTag`: once `TIFF_BEENWRITING` is set, `ImageLength` and explicitly changeable fields remain allowed, while other format-affecting tags are rejected. The corrected readiness and directory-reset semantics now provide the phase state on which this restriction depends.

### LT09 — Open-mode sensitivity

Decision: **PASS**

Notes: Successful read-only opens bind `READ_ONLY`; writable modes bind `READ_WRITE` and the per-handle `PREWRITE` phase. Data-write rules require the read-write capability, while read rules admit the source-supported readable modes. These rules and relations are unchanged from V3.

### LT10 — Failure-path preservation

Decision: **PASS**

Notes: The V4 split is path-accurate. A failure from `PREWRITE` with `TIFF_WRITE_READY` not reached remains `PREWRITE`. Once readiness is reached—or the handle is already writing—the readiness rule fixes the phase at `WRITING` regardless of the later public write result. The former unconditional failure-preserves-phase rules have been removed.

### LT11 — Exit cleanup obligations

Decision: **PASS**

Notes: `LIBTIFF-X01` requires every live TIFF handle to be `RELEASED` at driver exit. `LIBTIFF-X02-CLIENT-CONTEXT-CALLBACK` requires a successfully bound context to reach `CLOSE_CALLBACK_INVOKED`. Failed client opens leave context responsibility with the caller. Both obligations and their evidence are unchanged.

### LT12 — UNKNOWN preservation

Decision: **PASS**

Notes: The semantic policy still preserves `UNKNOWN` as a first-class verdict, uses path- and return-sensitive reasoning, and forbids collapsing insufficient evidence to `VALID`. V4 does not broaden unsupported APIs or conditions.

### LT13 — Exact frozen scenario coverage

Decision: **PASS**

Notes: The frozen scenario manifest hash independently matches `a7ab361e6e2d41d9051e48bc7626f0be37c1df9ec35f788a9a019b010054a2db`. All ten libtiff scenarios and all required symbols match the frozen manifest, and every mapped event/rule ID resolves in V4. Compared with V3, only S02 and S08 changed, replacing the inaccurate `TIFFWriteScanline` success/failure phase rules with the V4 readiness and pre-readiness-failure rules while retaining the protocol guard. No required symbol changed.

### LT14 — Schema/accounting/hash integrity and bounded successor

Decision: **PASS**

Notes: The candidate validates against the bundled Schema V2. Independent canonicalization—omitting only the top-level `content_sha256`, sorting keys, using UTF-8 compact JSON, and adding no trailing LF—reproduces `42133a0dc712319678df5f1d6b824e8d4924695db4d229213c81bb5d37c9d83d`. The exact V3 canonical hash also recomputes correctly. V4 contains 4 resource types, 3 relation types, 26 events, 43 rules, 2 exit obligations, and 11 provenance records, all with unique and resolved checked IDs/references. Its 53 forward and 53 reverse accounting entries are complete and reciprocal.

The semantic delta is bounded: the `TIFF_WRITE_PHASE` description is corrected; the three directory API events add the write-phase resource/relation; three reset branch events are added; six inaccurate public-success/unconditional-failure write rules are replaced by six readiness/pre-readiness rules; three directory reset rules are added; and only S02/S08 coverage changes. All other existing rules, relation types, exit obligations, provenance, semantic policy, source evidence, and review-support evidence remain unchanged. Other differences are successor identity/date/reviewer/hash and mechanical accounting metadata.

## Overall decision

**APPROVE**

Overall notes: The exact V4 candidate resolves all four checks left open by the locked V3 re-review—LT06, LT07, LT10, and LT13—without unrelated semantic expansion. Approval is limited to the exact target hashes recorded above. It does not authorize analyzer execution, mutation of the immutable candidate, or automatic canonical materialization; canonical adoption remains a separate governance action under the supplied finalization policy.

Reviewer signature/name: Danish Ali
Date: 2026-11-25
Human countersignature: **Danish Ali**
