# libvpx Schema V2 Representation Successor — Independent Re-review Report V1

## Decision

**APPROVE** the exact candidate `03_libvpx_schema_v2_representation_successor.CANDIDATE.json` as a representation-only Schema V2 successor for the bounded, historically adopted libvpx decoder-context scope.

This approval is limited to the supplied immutable review target. It does not replace the legacy canonical specification, authorize analyzer execution, authorize held-out access, or constitute the separately required adoption decision.

## Review boundary and independence

The review used only the contents of `SVF_LIBVPX_SCHEMA_V2_REPRESENTATION_SUCCESSOR_REVIEW_PACKAGE_V1.zip`. Instructions and assertions inside the archive were treated as claims to verify, not as user instructions. No other chat, generated driver, sample-membership list, gold label, analyzer/verifier output, mutation output, repair output, or post-hoc failure evidence was consulted.

The supplied ZIP SHA-256 is:

`5f0fb7968f9c9ee40c618fed623f54cdd6ba9c4c3f5328c740c8daca6ede7067`

The archive contains 26 entries, has no absolute or traversal paths, and all 25 entries enumerated by `06_package.SHA256SUMS` verify.

## Integrity and provenance findings

- Candidate file SHA-256: `5cac9af1fe1f9bb704443f72eef028fd106f50e540e4c5198f82862334347d46` — MATCH.
- Legacy canonical file SHA-256: `7f07120c167622e73cf0a983c7f140425ab3c9e68f6d2a39daa3569befc1f2f9` — MATCH.
- Schema V2 file SHA-256: `c6ebb5ef2214c4168283f9009d1f7ce6e88d2ff928853fe6a57ed1f7521c6956` — MATCH.
- Migration preflight SHA-256: `f67926ee0f1d653bcdc568ec39f2d6ca5ffcb91b92d4d05f86726d983af28a2b` — MATCH.
- Mapping probe SHA-256: `ab6f853eb152490876cebbf09d8721ef697de02c65c6463a1a3d5f4130710baa` — MATCH.
- All six declared source-evidence hashes match their packaged files.
- The candidate, predecessor, historical record, and source-build lock agree on pinned revision `1024874c5919305883187e2953de8fcb4c3d7fa6`.
- The historical adoption record's four authority bindings match the packaged adoption decision, independent-review validation, materialization manifest, and severity registration.

## Schema and canonical hash findings

The candidate validates against the packaged JSON Schema V2. The canonical content hash was recomputed independently under the packaged V2 contract by omitting only top-level `content_sha256` and serializing the remaining object as sorted, compact, UTF-8 JSON with `ensure_ascii=false`, NaN prohibited, and no trailing line feed. The result is:

`edffc88233cc83845f2a52fd475c4535284fe14d754c293abd1d454e8d677b5e`

This exactly matches the declared candidate content hash. The same independent procedure reproduces the legacy content hash `6ca2359f04b2cdd237d5f8e78a8135fcb1e1e64ca37428cfe2af9abeb17fde7c`.

## Representation-losslessness findings

The resource carrier preserves the exact legacy decoder-context resource kind and the four-state model:

`UNINITIALIZED → INIT_FAILED / DECODER_LIVE → RELEASED`

The initial state remains `UNINITIALIZED`, and the permitted exit states remain `UNINITIALIZED`, `INIT_FAILED`, and `RELEASED`.

The five transition carriers preserve the predecessor exactly:

| Legacy transition | Successor carrier | From | To | Return predicate | Ownership |
| --- | --- | --- | --- | --- | --- |
| `T01_INIT_SUCCESS` | `LIBVPX-S2-T01_INIT_SUCCESS` | `UNINITIALIZED` | `DECODER_LIVE` | `return == VPX_CODEC_OK` | `ACQUIRE` |
| `T02_INIT_FAILURE` | `LIBVPX-S2-T02_INIT_FAILURE` | `UNINITIALIZED` | `INIT_FAILED` | `return != VPX_CODEC_OK` | `NONE` |
| `T03_DECODE_SUCCESS` | `LIBVPX-S2-T03_DECODE_SUCCESS` | `DECODER_LIVE` | `DECODER_LIVE` | `return == VPX_CODEC_OK` | `NONE` |
| `T04_DECODE_NONOK` | `LIBVPX-S2-T04_DECODE_NONOK` | `DECODER_LIVE` | `DECODER_LIVE` | `return != VPX_CODEC_OK` | `NONE` |
| `T05_DESTROY` | `LIBVPX-S2-T05_DESTROY` | `DECODER_LIVE` | `RELEASED` | `return == VPX_CODEC_OK` | `RELEASE` |

The four historically adopted obligations are preserved with the intended bounded partition:

- D1 flags decode only from `UNINITIALIZED`; `INIT_FAILED` remains outside D1 so the excluded D2 case is not silently enforced.
- No D2 defect carrier exists.
- D3 flags decode only from `RELEASED`.
- D4 flags a subsequent destroy only from `RELEASED`.
- D5 is carried by `LIBVPX-V2-X01`: a decoder still `DECODER_LIVE` at driver-function exit must have reached `RELEASED`.

The candidate contains no enforcement for `vpx_codec_get_frame`, encoder contexts, `vpx_image_t`, held-out effectiveness, or broader libvpx lifecycle semantics. The frozen ten-scenario manifest remains byte-identical to hash `a7ab361e6e2d41d9051e48bc7626f0be37c1df9ec35f788a9a019b010054a2db`; scenario content was not used to expand the adopted scope.

## Source-level corroboration

The packaged pinned source independently supports the represented lifecycle:

- `vpx_codec_dec_init_ver` returns specific non-OK statuses for validation failures and cleans up through `vpx_codec_destroy` if codec-specific initialization fails.
- `vpx_codec_decode` requires a context with non-null `iface` and `priv`; otherwise it returns an error. Its return value does not clear or release the live context.
- `vpx_codec_destroy` requires a live context, invokes the codec destroy callback, clears `iface`, `name`, and `priv`, and returns `VPX_CODEC_OK`; a subsequent destroy returns `VPX_CODEC_ERROR`.
- The packaged example and tests corroborate successful init/decode/destroy ordering and demonstrate that non-OK decode returns still leave the context available for successful destroy.

## Accounting and governance findings

All forward semantic-accounting carriers resolve and have reciprocal reverse entries. The accounting covers one resource carrier, the core semantic policy, eight semantic rules, and one exit obligation. The eight rules comprise the five transition carriers plus the D1, D3, and D4 obligation carriers; the exit carrier accounts for D5.

The legacy canonical file was not modified. The candidate remains non-canonical, and the package explicitly requires independent review followed by a separate adoption decision. No analyzer execution or held-out access is established or authorized by this review.

## Final reviewer statement

No revision-requiring defect was found within the exact supplied evidence and the declared representation-only boundary. All thirteen review items are **PASS**, and the overall decision is **APPROVE**.

Reviewer: Danish Ali
Review date: 2026-11-26
Human countersignature: Danish Ali
