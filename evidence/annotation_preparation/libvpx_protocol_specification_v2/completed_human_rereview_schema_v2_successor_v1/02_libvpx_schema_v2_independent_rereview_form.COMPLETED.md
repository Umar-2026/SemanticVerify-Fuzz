# libvpx Schema V2 Representation Successor — Independent Re-review Form

## Review identity

Reviewer name: Danish Ali

Affiliation: Independent human reviewer

Review date: 2026-11-26

Conflict disclosure: No known conflict. The review was performed only against the supplied ZIP. No generated driver, gold label, analyzer/verifier output, mutation output, repair output, or post-hoc failure evidence was consulted.

## Independence declaration

Review only the supplied ZIP. Do not inspect generated drivers, gold labels, analyzer/verifier outputs, mutation outputs, repair outputs, or post-hoc failure evidence.

Declaration: YES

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

Decision: PASS

The candidate, legacy canonical, historical adoption record, and packaged source-build lock all identify revision `1024874c5919305883187e2953de8fcb4c3d7fa6`. All six declared provenance hashes match the six packaged source files byte-for-byte.

### LV02 — Schema V2/hash integrity

Decision: PASS

The candidate validates against the packaged Schema V2 file whose SHA-256 is `c6ebb5ef2214c4168283f9009d1f7ce6e88d2ff928853fe6a57ed1f7521c6956`. Applying the packaged V2 canonicalization contract—remove only the top-level `content_sha256`, serialize UTF-8 JSON with sorted keys, separators `,` and `:`, `ensure_ascii=false`, no NaN, and no trailing LF—independently yields `edffc88233cc83845f2a52fd475c4535284fe14d754c293abd1d454e8d677b5e`.

### LV03 — Legacy resource state model

Decision: PASS

The single resource carrier preserves the exact legacy resource kind; states `UNINITIALIZED`, `INIT_FAILED`, `DECODER_LIVE`, and `RELEASED`; initial state `UNINITIALIZED`; and permitted exits `UNINITIALIZED`, `INIT_FAILED`, and `RELEASED`.

### LV04 — Five legacy transitions

Decision: PASS

All five legacy transitions have one-to-one Schema V2 rule carriers. Their event, from-state, to-state, return predicate, and ownership effect are unchanged: init success acquires and becomes live; init failure becomes `INIT_FAILED` without acquisition; both decode return classes remain live without ownership change; successful destroy releases and becomes `RELEASED`.

### LV05 — D1 bounded partition

Decision: PASS

`LIBVPX-V2-R01` excludes only `UNINITIALIZED` from its allowed-state partition. Therefore the represented D1 violation is use before initialization only. `INIT_FAILED` is deliberately allowed by this rule and is not converted into D2 enforcement.

### LV06 — D2 remains excluded

Decision: PASS

No D2 rule exists. `INIT_FAILED` is allowed by the D1 rule, and no other candidate rule converts decode after failed initialization into a MUST violation.

### LV07 — D3 use-after-destroy

Decision: PASS

`LIBVPX-V2-R02` excludes only `RELEASED` for decode, so the represented D3 case is decode after successful destroy and no broader D3 claim is introduced.

### LV08 — D4 double cleanup

Decision: PASS

`LIBVPX-V2-R03` excludes only `RELEASED` for destroy, so the represented D4 case is a second destroy after successful release. No broader destroy prohibition is added.

### LV09 — D5 exit cleanup

Decision: PASS

`LIBVPX-V2-X01` applies at `DRIVER_FUNCTION_EXIT` when the decoder is `DECODER_LIVE` and requires `RELEASED`. Both decode-success and decode-non-OK transition carriers retain `DECODER_LIVE`; decode errors do not release the context.

### LV10 — Excluded API/scope preservation

Decision: PASS

The only API-call events are decoder initialization, decode, and destroy. There is no get-frame enforcement, encoder lifecycle, image lifecycle, held-out effectiveness claim, relation model, or broader libvpx lifecycle rule.

### LV11 — Frozen scenario/context integrity

Decision: PASS

The packaged scenario manifest hashes to `a7ab361e6e2d41d9051e48bc7626f0be37c1df9ec35f788a9a019b010054a2db` and contains the same ten libvpx scenarios `S01` through `S10`. Those scenarios were treated as frozen context only; their encoder, image, and get-frame mentions were not imported into the successor's enforceable semantic scope.

### LV12 — Semantic accounting/losslessness

Decision: PASS

The forward and reverse accounting are reciprocal and resolve to existing JSON-pointer carriers for one resource, the core policy, eight semantic rules, and one exit obligation. The eight rules account for all five legacy transitions and the three non-exit legacy obligations; `LIBVPX-V2-X01` accounts for the fourth legacy obligation. Inventory counts match the candidate.

### LV13 — Governance boundary

Decision: PASS

The packaged legacy canonical remains byte-identical to its declared hash. The successor is marked as a review candidate, not the canonical specification. The package records no analyzer execution or held-out access, and the frozen scope requires a separate adoption decision after approval. This review does not authorize canonical replacement or analyzer execution.

## Overall decision

APPROVE

Overall notes:
The package is internally intact: the ZIP has no unsafe paths and all 25 entries listed in `06_package.SHA256SUMS` verify. Independent schema, content-hash, provenance, authority-chain, transition, partition, cross-reference, accounting, scenario, and source-level checks passed. The successor is a lossless Schema V2 representation of the historically adopted bounded libvpx decoder-context scope and does not expand into the explicitly excluded areas.

Reviewer signature/name: Danish Ali
Date: 2026-11-26
