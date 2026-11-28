#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, copy, os
from datetime import datetime, timezone

HOME=Path("/openbayes/home")
REPO=HOME/"semanticverify-fuzz-research"
SPEC_DIR=REPO/"config/protocol_specifications"
SCHEMA=REPO/"config/schemas/protocol_specification.v2.schema.json"
HASH_CONTRACT=REPO/"config/protocol_content_hash_canonicalization.v2.json"
SCENARIO=REPO/"config/generation/scenario_bindings.80.v10.json"
PROMPT=REPO/"config/generation/system_prompt.v1.txt"
OUT=HOME/"SVF_PRE_ANNOTATION_PROTOCOL_CLOSURE_GATE_V2_1.json"

EXPECTED_SCHEMA="c6ebb5ef2214c4168283f9009d1f7ce6e88d2ff928853fe6a57ed1f7521c6956"
EXPECTED_HASH_CONTRACT="37f035bb617f5598a0e368ba3b60b4bf1e69e4e69ce2f1053d71c0fcc96619e9"
EXPECTED_SCENARIO="a7ab361e6e2d41d9051e48bc7626f0be37c1df9ec35f788a9a019b010054a2db"
EXPECTED_PROMPT="d67e1f168fcbcb8fbe85ffc38cd1e646487be094de20afbff0a7d9b5cbe1bd61"

LIBS={
    "curl":{
        "canonical_file_sha256":"f01081381688dd242af1eb08becea66eeb8922d7450ab2761f5f00483fb41ca8",
        "canonical_content_sha256":"d0bcf7d2683228842fe5f0d954e65b5e163e3f24b01344114d221136e3f6b98e",
        "expected_schema_version":"2.0.0",
        "evidence_roots":[REPO/"evidence/gates/gate5/curl_specification_adoption_v1"],
        "required_evidence_hashes":[
            "c9d928a2a6bce677e1c4b4daa05a91d809e4968f7bd781084874a39cd8cecc8c"
        ],
        "evidence_policy":"exact historical adoption record binds canonical file/content identity"
    },
    "cJSON":{
        "canonical_file_sha256":"def4689aa26783ff31880271e809f193c1f26ade31b0278e6fecc25b822f206a",
        "canonical_content_sha256":"23be8687dac5bff3c229960a31ba70271c5ac231364f58c89de7239da77fbde0",
        "expected_schema_version":"2.0.0",
        "evidence_roots":[
            REPO/"evidence/annotation_preparation/cjson_protocol_specification_v2",
            REPO/"evidence/annotation_preparation/canonical_protocol_specifications_v1"
        ],
        "required_evidence_hashes":[
            "6813152d9e0e8865c48e745a5d811a855a811435f86d423be1426f6261629a88",
            "8df6680c5e9cf03051128f165c15ab081ee48add0d240317849df34aaec2fb5c",
            "17e3df3c3f279a6cd6f5b46f6c134e8e591bac8b973d3f8731c51a42325da050",
            "8198d0f444b5d07fe0cf4e2d1676c552a986e35ccf001dac19824041d59fae62"
        ],
        "evidence_policy":"approved/adopted/finalized/frozen chain exact-hash presence"
    },
    "libtiff":{
        "canonical_file_sha256":"c78c64a41a1ae4121acbbf7ca3fd91c300003cfbf0e0e354a87c67249e9b6237",
        "canonical_content_sha256":"42133a0dc712319678df5f1d6b824e8d4924695db4d229213c81bb5d37c9d83d",
        "expected_schema_version":"2.0.0",
        "evidence_roots":[
            REPO/"evidence/annotation_preparation/libtiff_protocol_specification_v2",
            REPO/"evidence/annotation_preparation/canonical_protocol_specifications_v1"
        ],
        "required_evidence_hashes":[
            "d672929719b9dc3bb1259f6378f7c96e4d9282855c5a6585bb85b4d3a7ae78d2",
            "1fd2141c87101cfc22b881ca9f3e87e36f6797edfe7141d17578e13eaa387f71",
            "16abca692e9e8c803dd3398a884546185bbde472150de14e0d5b260016a0dc51",
            "41a3e48efd95977cd6701e1e51ded4667f544d2f1bd9ad2166b0b72649c117b2"
        ],
        "evidence_policy":"approved/adopted/finalized/frozen chain exact-hash presence"
    },
    "libvpx":{
        "canonical_file_sha256":"5cac9af1fe1f9bb704443f72eef028fd106f50e540e4c5198f82862334347d46",
        "canonical_content_sha256":"edffc88233cc83845f2a52fd475c4535284fe14d754c293abd1d454e8d677b5e",
        "expected_schema_version":"2.0.0",
        "evidence_roots":[
            REPO/"evidence/annotation_preparation/libvpx_protocol_specification_v2/canonical_freeze_schema_v2_successor_v1",
            REPO/"evidence/annotation_preparation/libvpx_protocol_specification_v2/completed_human_rereview_schema_v2_successor_v1",
            REPO/"evidence/annotation_preparation/libvpx_protocol_specification_v2/adoption_decision_schema_v2_successor_v1"
        ],
        "required_evidence_hashes":[
            "7981508100bd3cffd77b41aed1ba3ef54525c3918a8b5ad365a0582de2bbec82",
            "432623964d40f98afd10489b3941eb952ea67b4644ba7efcdcd617d4140fa119",
            "54bf7ca3aec3941d61c61552c1061a01e4f990fc9bcd74914b9125af850ba8d1",
            "8c28498781ab418996a3cf544a11648a1fcbe2b61e2e44089d844d0a0afade41",
            "449d44f700d67f30302c61ef5f3c0cb0d577d7ce86965875cb8d6ab6471d14bb"
        ],
        "evidence_policy":"human approval + separate adoption + byte-identical canonical freeze chain"
    },
    "c-ares":{
        "canonical_file_sha256":"60f35919559d434065eaefc6fa28dd218eb3ead934c2efa0e89647809ccd25d9",
        "canonical_content_sha256":"535e87750d82ba81736e78e19e953f06524355bffc85e6757c9f881ca103ac1c",
        "expected_schema_version":"2.0.0",
        "evidence_roots":[
            REPO/"evidence/annotation_preparation/cares_protocol_specification_v2",
            REPO/"evidence/annotation_preparation/canonical_protocol_specifications_v1/c-ares"
        ],
        "required_evidence_hashes":[
            "58fe4ea1020501b6ab4e69605ea6378722b7c6695c36402e02fcb182852ecc0f",
            "5a472f137027fdf872013e4e5cd0ca82001b4f2a20b79307451e2429094456b0",
            "d72302a33323a8a07e7649f7d7da3b0a80dbe73a2abd2e4086c9b4c3fb8b2cb0",
            "e2c137a9438f3fb0d714bdfccc4d4e0c183ee9a0a3629344c0dc94b5214f511d",
            "db72acf65b94bfc98f610a78939682ebe71f52cdbc9bbbe68ef403ae754542e4"
        ],
        "evidence_policy":"exact human/adoption/finalization/freeze evidence; fixes prior discovery false negative"
    },
    "lcms":{
        "canonical_file_sha256":"fa9ffc6d2c939b7b959c692df122a5d18bf0c684db58b4927b9a94589f330006",
        "canonical_content_sha256":"7092cfd9c60ff66c345ab8be0f961ba395c616b0c00c561a34900f9a4a481ce2",
        "expected_schema_version":"2.0.0",
        "evidence_roots":[
            REPO/"evidence/annotation_preparation/lcms_protocol_specification_v2"
        ],
        "required_evidence_hashes":[
            "65a1ce8ad3255df113bfa323603306fd3e74dfb487066d481537d2c249f7fc79",
            "e3c8afa53de0419b8d8809ef600644a13701ba13856df2cdde413ff58339b33e",
            "6984f78f5eb8d08735c070bb483ea7dcea1f206977d6c39993ea0eee60b53a6e",
            "f7ea7bf3e4323f166428aa00c13845d2a088120dbf2a657e133eadb33032305d",
            "644c48613a38e584f9d04f9a68faec3b19c28be921a17b1c58fd5c11e68b02ce"
        ],
        "evidence_policy":"human approval + adoption + canonical freeze chain"
    }
}

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def canonical_content_hash(obj):
    x=copy.deepcopy(obj)
    x.pop("content_sha256",None)
    return hashlib.sha256(json.dumps(
        x,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False
    ).encode("utf-8")).hexdigest()

def safe_files(root):
    root=Path(root)
    if not root.exists():
        return []
    return [p for p in root.rglob("*") if p.is_file()]

def find_exact_hash(expected, roots):
    hits=[]
    for root in roots:
        for p in safe_files(root):
            try:
                if p.stat().st_size <= 30_000_000 and sha(p)==expected:
                    hits.append(str(p))
            except Exception:
                pass
    return sorted(set(hits))

def find_canonical_by_hash(expected):
    hits=[]
    for p in SPEC_DIR.glob("*.json"):
        try:
            if sha(p)==expected:
                hits.append(p)
        except Exception:
            pass
    assert len(hits)==1,("CANONICAL_HASH_RESOLUTION_FAILED",expected,[str(x) for x in hits])
    return hits[0]

def json_contains_value(obj, target):
    if obj==target:
        return True
    if isinstance(obj,dict):
        return any(json_contains_value(v,target) for v in obj.values())
    if isinstance(obj,list):
        return any(json_contains_value(v,target) for v in obj)
    return False

print("=== SVF PRE-ANNOTATION PROTOCOL CLOSURE GATE V2.1 ===")

# Global immutable inputs
for p,h,label in [
    (SCHEMA,EXPECTED_SCHEMA,"SCHEMA_V2"),
    (HASH_CONTRACT,EXPECTED_HASH_CONTRACT,"HASH_CONTRACT"),
    (SCENARIO,EXPECTED_SCENARIO,"SCENARIO_MANIFEST"),
    (PROMPT,EXPECTED_PROMPT,"SYSTEM_PROMPT")
]:
    assert p.is_file(),(label,"MISSING",str(p))
    assert sha(p)==h,(label,"HASH_MISMATCH",sha(p),h)

from jsonschema import Draft202012Validator
schema_obj=json.loads(SCHEMA.read_text(encoding="utf-8"))
validator=Draft202012Validator(schema_obj)

results={}
pass_count=0

for lib,cfg in LIBS.items():
    rec={"library":lib,"status":"FAIL"}
    try:
        canon=find_canonical_by_hash(cfg["canonical_file_sha256"])
        obj=json.loads(canon.read_text(encoding="utf-8"))

        assert obj.get("schema_version")==cfg["expected_schema_version"],(
            "SCHEMA_VERSION",obj.get("schema_version"),cfg["expected_schema_version"]
        )
        assert obj.get("content_sha256")==cfg["canonical_content_sha256"],(
            "DECLARED_CONTENT_HASH",obj.get("content_sha256"),cfg["canonical_content_sha256"]
        )
        recomputed=canonical_content_hash(obj)
        assert recomputed==cfg["canonical_content_sha256"],(
            "RECOMPUTED_CONTENT_HASH",recomputed,cfg["canonical_content_sha256"]
        )

        schema_errors=list(validator.iter_errors(obj))
        assert not schema_errors,[
            (list(e.absolute_path),e.message) for e in schema_errors[:20]
        ]

        evidence_matches={}
        for eh in cfg["required_evidence_hashes"]:
            hits=find_exact_hash(eh,cfg["evidence_roots"])
            assert hits,("REQUIRED_EVIDENCE_HASH_NOT_FOUND",eh,[str(x) for x in cfg["evidence_roots"]])
            evidence_matches[eh]=hits

        # At least one JSON evidence object should bind both canonical file and content SHA.
        binding_hits=[]
        for root in cfg["evidence_roots"]:
            for p in safe_files(root):
                if p.suffix.lower()!=".json" or p.stat().st_size>5_000_000:
                    continue
                try:
                    x=json.loads(p.read_text(encoding="utf-8"))
                except Exception:
                    continue
                if (json_contains_value(x,cfg["canonical_file_sha256"]) and
                    json_contains_value(x,cfg["canonical_content_sha256"])):
                    binding_hits.append(str(p))
        assert binding_hits,("NO_JSON_EVIDENCE_BINDS_CANONICAL_FILE_AND_CONTENT",lib)

        rec.update({
            "status":"PASS",
            "canonical_path":str(canon),
            "canonical_file_sha256":cfg["canonical_file_sha256"],
            "canonical_content_sha256":cfg["canonical_content_sha256"],
            "schema_version":obj.get("schema_version"),
            "specification_id":obj.get("specification_id"),
            "schema_v2_valid":True,
            "content_hash_recomputed":recomputed,
            "required_evidence_matches":evidence_matches,
            "canonical_binding_json_evidence":sorted(set(binding_hits)),
            "evidence_policy":cfg["evidence_policy"]
        })
        pass_count+=1
        print(f"{lib}=PASS")
    except Exception as e:
        rec["failure_type"]=type(e).__name__
        rec["failure_detail"]=repr(e)
        print(f"{lib}=FAIL :: {type(e).__name__}: {e}")
    results[lib]=rec

overall=(pass_count==len(LIBS))

receipt={
    "stage":"pre_annotation_protocol_closure_gate_v2_1",
    "created_at_utc":datetime.now(timezone.utc).isoformat(),
    "status":"PASS" if overall else "FAIL_HOLD_BEFORE_ANNOTATION",
    "held_out_protocol_count_pass":f"{pass_count}_OF_{len(LIBS)}",
    "libraries":results,
    "global_frozen_inputs":{
        "schema_v2_sha256":EXPECTED_SCHEMA,
        "content_hash_contract_sha256":EXPECTED_HASH_CONTRACT,
        "scenario_manifest_sha256":EXPECTED_SCENARIO,
        "system_prompt_sha256":EXPECTED_PROMPT
    },
    "execution_boundary":{
        "canonical_specs_modified":False,
        "evidence_modified":False,
        "generated_driver_content_read":False,
        "gold_labels_read":False,
        "analyzer_output_read":False,
        "analyzer_execution":False,
        "power_primary_action":"NONE_BACKGROUND_CONTINUES",
        "annotation_started":False
    },
    "cjson_v2_1_patch":{
        "reason":"V2 used a malformed 56-hex truncated cJSON adoption hash; V2.1 replaces only the cJSON required evidence list with resolver-verified full SHA-256 bindings.",
        "resolver_report":"/openbayes/home/SVF_CJSON_EVIDENCE_BINDING_RESOLVER.json",
        "resolver_report_sha256":"46aa466e211d8b9a85ad33eb64a1a8789c3c05a9e2598651c687c444e9059364",
        "verified_adoption_sha256":"6813152d9e0e8865c48e745a5d811a855a811435f86d423be1426f6261629a88",
        "verified_human_lock_sha256":"8df6680c5e9cf03051128f165c15ab081ee48add0d240317849df34aaec2fb5c",
        "verified_finalization_sha256":"17e3df3c3f279a6cd6f5b46f6c134e8e591bac8b973d3f8731c51a42325da050",
        "verified_freeze_manifest_sha256":"8198d0f444b5d07fe0cf4e2d1676c552a986e35ccf001dac19824041d59fae62",
        "other_library_logic_changed":False
    },
    "previous_gate_failure_resolution":{
        "curl":"prior FREEZE_EVIDENCE_NOT_FOUND classified as evidence-discovery false negative; exact adoption record now bound by SHA",
        "c-ares":"prior FREEZE_EVIDENCE_NOT_FOUND classified as evidence-discovery false negative; exact human/adoption/finalization/freeze evidence now bound by SHA",
        "libvpx":"prior legacy Schema 1.0.0 mismatch resolved through independent human-reviewed representation-only Schema V2 successor, separate adoption, byte-identical canonical materialization, and freeze"
    },
    "next":(
        "CONSTRUCT_AND_VERIFY_BLIND_DUAL_ANNOTATION_SAMPLE_PACKAGE_MAX140_NO_REROLL"
        if overall else
        "HOLD_AND_FIX_ONLY_THE_EXACT_FAILED_LIBRARY_OR_EVIDENCE_BINDING"
    )
}

OUT.write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
out_sha=sha(OUT)

print()
print(f"HELD_OUT_PROTOCOL_COUNT_PASS={pass_count}_OF_{len(LIBS)}")
print("PRE_ANNOTATION_PROTOCOL_CLOSURE_GATE_V2_1="+("PASS" if overall else "FAIL_HOLD_BEFORE_ANNOTATION"))
print(f"GATE_RECEIPT={OUT}")
print(f"GATE_RECEIPT_SHA256={out_sha}")
print("CANONICAL_SPECS_MODIFIED=NO")
print("GENERATED_DRIVER_CONTENT_READ=NO")
print("GOLD_LABELS_READ=NO")
print("ANALYZER_OUTPUT_READ=NO")
print("ANALYZER_EXECUTION=NO")
print("POWER_PRIMARY_ACTION=NONE_BACKGROUND_CONTINUES")
print("ANNOTATION_STARTED=NO")
print("NEXT="+receipt["next"])

raise SystemExit(0 if overall else 2)
