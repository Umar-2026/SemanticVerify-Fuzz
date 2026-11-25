# libvpx Schema V2 Representation Successor — Independent Re-review Form

## Review identity

Reviewer name:
Affiliation:
Review date:
Conflict disclosure:

## Independence declaration

Review only the supplied ZIP. Do not inspect generated drivers, gold labels, analyzer/verifier outputs, mutation outputs, repair outputs, or post-hoc failure evidence.

Declaration: YES / NO

## Exact target

- Successor specification ID: `libvpx.decoder-context.lifecycle.v2.schema2-representation-successor1`
- Candidate file SHA-256: `5cac9af1fe1f9bb704443f72eef028fd106f50e540e4c5198f82862334347d46`
- Candidate content SHA-256: `edffc88233cc83845f2a52fd475c4535284fe14d754c293abd1d454e8d677b5e`
- Legacy canonical file SHA-256: `7f07120c167622e73cf0a983c7f140425ab3c9e68f6d2a39daa3569befc1f2f9`
- Legacy canonical content SHA-256: `6ca2359f04b2cdd237d5f8e78a8135fcb1e1e64ca37428cfe2af9abeb17fde7c`
- Migration preflight SHA-256: `f67926ee0f1d653bcdc568ec39f2d6ca5ffcb91b92d4d05f86726d983af28a2b`
- Mapping probe SHA-256: `ab6f853eb152490876cebbf09d8721ef697de02c65c6463a1a3d5f4130710baa`

## Review items

### LV01 — Source identity/provenance
Decision: PASS / REVISION_REQUIRED / REJECT

Verify revision `1024874c5919305883187e2953de8fcb4c3d7fa6`, six provenance hashes, and packaged source files.

### LV02 — Schema V2/hash integrity
Decision: PASS / REVISION_REQUIRED / REJECT

Verify Schema V2 validation and independently recompute canonical content SHA-256.

### LV03 — Legacy resource state model
Decision: PASS / REVISION_REQUIRED / REJECT

Verify exact preservation of UNINITIALIZED, INIT_FAILED, DECODER_LIVE, RELEASED; initial UNINITIALIZED; permitted exits UNINITIALIZED/INIT_FAILED/RELEASED.

### LV04 — Five legacy transitions
Decision: PASS / REVISION_REQUIRED / REJECT

Verify all five legacy transitions are represented without changing from/to states, return predicates, or ownership effects.

### LV05 — D1 bounded partition
Decision: PASS / REVISION_REQUIRED / REJECT

Verify D1 covers use before initialization (UNINITIALIZED) without converting INIT_FAILED into D2 enforcement.

### LV06 — D2 remains excluded
Decision: PASS / REVISION_REQUIRED / REJECT

Verify no D2 defect rule or MUST enforcement is introduced for decode after failed initialization.

### LV07 — D3 use-after-destroy
Decision: PASS / REVISION_REQUIRED / REJECT

Verify RELEASED decode is the D3 case and no broader D3 claim is added.

### LV08 — D4 double cleanup
Decision: PASS / REVISION_REQUIRED / REJECT

Verify second destroy after RELEASED is the D4 case; no broader destroy claim is added.

### LV09 — D5 exit cleanup
Decision: PASS / REVISION_REQUIRED / REJECT

Verify DECODER_LIVE at driver exit requires RELEASED, and decode errors do not release the context.

### LV10 — Excluded API/scope preservation
Decision: PASS / REVISION_REQUIRED / REJECT

Verify no get-frame enforcement, encoder lifecycle, image lifecycle, held-out effectiveness, or broader libvpx lifecycle semantics are added.

### LV11 — Frozen scenario/context integrity
Decision: PASS / REVISION_REQUIRED / REJECT

Verify the frozen 10-scenario manifest is unchanged and is treated as context, not as authorization to expand the historically adopted semantic scope.

### LV12 — Semantic accounting/losslessness
Decision: PASS / REVISION_REQUIRED / REJECT

Verify resource/policy/rule/exit carriers are complete and reciprocal and the migration ledger accounts for all 5 transitions + 4 legacy obligations.

### LV13 — Governance boundary
Decision: PASS / REVISION_REQUIRED / REJECT

Verify legacy canonical remained unchanged; successor is not canonical; analyzer/gold/generated drivers were not used; separate adoption is still required after approval.

## Overall decision

APPROVE / REVISION_REQUIRED / REJECT

Open checks, if any:

Overall notes:

Reviewer signature/name:
Date:
