#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, re, subprocess
from datetime import datetime, timezone

HOME=Path("/openbayes/home")
REPO=HOME/"semanticverify-fuzz-research"
OUT=HOME/"SVF_SELECTED_140_SOURCE_MAPPING_VERIFICATION_V1_1.json"

EXPECTED_HEAD="0e54832c142124a236996d540f2109ae69570f0c"
EXPECTED_PREFLIGHT_SHA="77b0568a33b879c9330ee516261fbe22ea669c77c6ea319c2cf9aef54ebc810f"
EXPECTED_DRAW_SHA="1062d5cb06ef75a42ad299dbd1a92ca4aa3d753c7b6f315d1fc14e6f47951e2d"
EXPECTED_SELECTED_SET_DIGEST="96bea522a1d23bf24621d9b7129ffcc7eba58aaa12ccbf4b19c6753242ed66fb"
EXPECTED_MAPPING_SHA="322b3a8b7dbc848a37989b8fd764fd9de691585cd389dccc6b3af9c402e8b16b"
EXPECTED_CONTRACT_SHA="8a628c002a92fe7a99c609db67a815a020c8b1a05fc304ea51680c455ca91bdc"
EXPECTED_CORPUS_FREEZE_MANIFEST_SHA="ba34ed8b46c5d71d42803214f44ff4741f216dc77f56f6deff5c7e73ea782267"

PREFLIGHT=HOME/"SVF_BLIND_ANNOTATION_PACKET_MATERIALIZATION_PREFLIGHT_V1.json"
DRAW=REPO/"evidence/annotation_preparation/sampling_draw_v1/deterministic_gold_sample_draw.140.v1.json"
MAPPING=REPO/"config/annotation/sampling_frame_identifier_mapping.v1.json"
CONTRACT=REPO/"config/annotation/blind_annotation_packet_contract.v1.json"
DECISION_0015=REPO/"documentation/decisions/0015-sampling-frame-identifier-and-build-log-mapping.md"
CORPUS_FREEZE=REPO/"evidence/primary_generation/SVF-PRIMARY-800-V1/freeze/completed-800/completed_primary_800_freeze_manifest.v1.json"
SLOT_ROOT=REPO/"evidence/primary_generation/SVF-PRIMARY-800-V1/slots"

def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()

def run(cmd):
    r=subprocess.run(cmd,cwd=REPO,text=True,capture_output=True)
    if r.returncode!=0:
        raise RuntimeError((cmd,r.returncode,r.stdout,r.stderr))
    return r

def selected_records(draw):
    assert isinstance(draw,dict) and isinstance(draw.get("selected_records"),list)
    recs=draw["selected_records"]
    assert len(recs)==140
    assert all(isinstance(x,dict) for x in recs)
    return recs

print("=== SELECTED 140 SOURCE-MAPPING VERIFICATION V1.1 ===")

# 1. Repo identity / no mutation.
head=run(["git","rev-parse","HEAD"]).stdout.strip()
remote=run(["git","ls-remote","origin","refs/heads/main"]).stdout.strip().split()[0]
assert head==EXPECTED_HEAD,("UNEXPECTED_HEAD",head,EXPECTED_HEAD)
assert remote==EXPECTED_HEAD,("REMOTE_HEAD_MISMATCH",remote,EXPECTED_HEAD)
print("HEAD_AND_REMOTE=PASS")

# 2. Exact frozen inputs.
for p,h,label in [
    (PREFLIGHT,EXPECTED_PREFLIGHT_SHA,"PACKET_PREFLIGHT"),
    (DRAW,EXPECTED_DRAW_SHA,"FROZEN_DRAW"),
    (MAPPING,EXPECTED_MAPPING_SHA,"IDENTIFIER_MAPPING"),
    (CONTRACT,EXPECTED_CONTRACT_SHA,"PACKET_CONTRACT"),
    (CORPUS_FREEZE,EXPECTED_CORPUS_FREEZE_MANIFEST_SHA,"COMPLETED_CORPUS_FREEZE_MANIFEST"),
]:
    assert p.is_file(),(label,"MISSING",str(p))
    actual=sha(p)
    assert actual==h,(label,"HASH_MISMATCH",actual,h)

print("FROZEN_INPUT_IDENTITIES=PASS")

# 3. Authorization boundary.
contract=json.loads(CONTRACT.read_text(encoding="utf-8"))
auth=contract.get("current_authorization",{})
assert auth.get("annotation_packet_construction") is True
assert auth.get("anonymization_mapping_creation") is True
assert auth.get("human_driver_source_inspection") is False
print("AUTHORIZATION_PACKET_CONSTRUCTION=YES")
print("AUTHORIZATION_HUMAN_SOURCE_INSPECTION=NO")

# 4. Verify mapping decision states driver_id = logical_slot_id.
decision=DECISION_0015.read_text(encoding="utf-8",errors="strict")
assert "`driver_id = logical_slot_id`" in decision
assert 'SHA256("2026080603|" + driver_id)' in decision
print("IDENTIFIER_MAPPING_DRIVER_ID_EQUALS_LOGICAL_SLOT_ID=PASS")

# 5. Resolve 140 exact driver paths and verify bytes by hash only.
draw=json.loads(DRAW.read_text(encoding="utf-8"))
recs=selected_records(draw)

ids=[str(r["driver_id"]) for r in recs]
assert len(set(ids))==140
digest=hashlib.sha256(("\n".join(sorted(ids))+"\n").encode("utf-8")).hexdigest()
assert digest==EXPECTED_SELECTED_SET_DIGEST,("SELECTED_SET_DIGEST_MISMATCH",digest)

slot_id_re=re.compile(r"^SVF-PRIMARY-800-V1-SLOT-\d{4}$")
rows=[]
failures=[]

for rec in recs:
    driver_id=str(rec["driver_id"])
    expected_driver_sha=str(rec["driver_sha256"]).lower()

    if not slot_id_re.fullmatch(driver_id):
        failures.append({
            "driver_id":driver_id,
            "failure":"DRIVER_ID_FORMAT_MISMATCH"
        })
        continue

    source=(SLOT_ROOT/driver_id/"driver.c").resolve()
    try:
        source.relative_to(REPO.resolve())
    except Exception:
        failures.append({
            "driver_id":driver_id,
            "failure":"SOURCE_PATH_ESCAPES_REPO",
            "source_path":str(source)
        })
        continue

    if not source.is_file():
        failures.append({
            "driver_id":driver_id,
            "failure":"SOURCE_FILE_MISSING",
            "source_path":str(source)
        })
        continue

    if source.is_symlink():
        failures.append({
            "driver_id":driver_id,
            "failure":"SOURCE_FILE_IS_SYMLINK",
            "source_path":str(source)
        })
        continue

    actual_driver_sha=sha(source)
    if actual_driver_sha!=expected_driver_sha:
        failures.append({
            "driver_id":driver_id,
            "failure":"DRIVER_SHA256_MISMATCH",
            "source_path":str(source.relative_to(REPO.resolve())),
            "expected_driver_sha256":expected_driver_sha,
            "actual_driver_sha256":actual_driver_sha
        })
        continue

    rows.append({
        "driver_id":driver_id,
        "library":rec.get("library"),
        "source_path":str(source.relative_to(REPO.resolve())),
        "driver_sha256":actual_driver_sha,
        "source_size_bytes":source.stat().st_size,
        "attempt_id":rec.get("attempt_id"),
        "replicate_id":rec.get("replicate_id"),
        "scenario_id":rec.get("scenario_id"),
        "model_label":rec.get("model_label")
    })

assert not failures,("SOURCE_MAPPING_FAILURES",failures[:20],len(failures))
assert len(rows)==140
assert len({r["source_path"] for r in rows})==140
print("SELECTED_SOURCE_PATH_RESOLUTION=PASS_140_OF_140")
print("SELECTED_DRIVER_SHA256_BINDING=PASS_140_OF_140")

# 6. Verify resolved paths correspond exactly to IDs, no fuzzy search.
for r in rows:
    expected=f"evidence/primary_generation/SVF-PRIMARY-800-V1/slots/{r['driver_id']}/driver.c"
    assert r["source_path"]==expected,(r["driver_id"],r["source_path"],expected)
print("SOURCE_MAPPING_EXACT_PATH_RULE=PASS")

# 7. Do not expose source contents. Create separate mapping evidence only.
mapping_digest=hashlib.sha256(
    ("\n".join(
        f"{r['driver_id']}|{r['source_path']}|{r['driver_sha256']}"
        for r in sorted(rows,key=lambda x:x["driver_id"])
    )+"\n").encode("utf-8")
).hexdigest()

report={
    "stage":"selected_140_source_mapping_verification_v1_1",
    "created_at_utc":datetime.now(timezone.utc).isoformat(),
    "status":"PASS_140_OF_140_EXACT_SOURCE_MAPPING_AND_HASH_BINDING",
    "repo_head":head,
    "frozen_draw_sha256":EXPECTED_DRAW_SHA,
    "selected_identifier_set_digest_sha256":EXPECTED_SELECTED_SET_DIGEST,
    "identifier_mapping_sha256":EXPECTED_MAPPING_SHA,
    "packet_contract_sha256":EXPECTED_CONTRACT_SHA,
    "completed_corpus_freeze_manifest_sha256":EXPECTED_CORPUS_FREEZE_MANIFEST_SHA,
    "mapping_rule":"driver_id == logical_slot_id; source path is evidence/primary_generation/SVF-PRIMARY-800-V1/slots/<driver_id>/driver.c",
    "selected_count":140,
    "resolved_source_count":len(rows),
    "hash_verified_count":len(rows),
    "mapping_digest_sha256":mapping_digest,
    "records":rows,
    "execution_boundary":{
        "repo_modified":False,
        "driver_source_contents_rendered_or_printed":False,
        "driver_source_bytes_read_only_for_sha256":True,
        "human_driver_source_inspection":False,
        "gold_labels_read":False,
        "annotation_records_read":False,
        "analyzer_output_read":False,
        "verifier_output_read":False,
        "analyzer_execution":False,
        "annotation_started":False,
        "packet_released_to_humans":False,
        "power_primary_action":"NONE_BACKGROUND_CONTINUES"
    },
    "next":"MATERIALIZE_PRE_RELEASE_BLIND_ANNOTATION_PACKET_AND_SEPARATE_ANONYMIZATION_MAPPING_FROM_EXACT_FROZEN_140_SET"
}
OUT.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")

print(f"SOURCE_MAPPING_DIGEST_SHA256={mapping_digest}")
print(f"SOURCE_MAPPING_REPORT={OUT}")
print(f"SOURCE_MAPPING_REPORT_SHA256={sha(OUT)}")
print("REPO_MODIFIED=NO")
print("DRIVER_SOURCE_CONTENTS_RENDERED_OR_PRINTED=NO")
print("DRIVER_SOURCE_BYTES_READ_ONLY_FOR_SHA256=YES")
print("HUMAN_DRIVER_SOURCE_INSPECTION=NO")
print("GOLD_LABELS_READ=NO")
print("ANNOTATION_STARTED=NO")
print("PACKET_RELEASED_TO_HUMANS=NO")
print("POWER_PRIMARY_ACTION=NONE_BACKGROUND_CONTINUES")
print("NEXT=MATERIALIZE_PRE_RELEASE_BLIND_PACKET_AND_SEPARATE_ANONYMIZATION_MAPPING")
