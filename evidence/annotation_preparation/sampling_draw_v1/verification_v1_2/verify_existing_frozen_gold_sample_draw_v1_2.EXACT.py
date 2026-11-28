#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, subprocess, re
from datetime import datetime, timezone
from collections import defaultdict

HOME=Path("/openbayes/home")
REPO=HOME/"semanticverify-fuzz-research"
OUT=HOME/"SVF_EXISTING_FROZEN_GOLD_SAMPLE_DRAW_VERIFICATION_V1_2.json"

EXPECTED_HEAD="e26f1ea651aab4b00c7a5c88b4713732b22918e8"

PATHS={
    "packet_contract": REPO/"config/annotation/blind_annotation_packet_contract.v1.json",
    "frame_mapping": REPO/"config/annotation/sampling_frame_identifier_mapping.v1.json",
    "sampling_protocol": REPO/"config/gold_sampling_annotation_protocol.json",
    "decision_0008": REPO/"documentation/decisions/0008-gate1b-sampling-blind-annotation-and-quarantine-freeze.md",
    "decision_0014": REPO/"documentation/decisions/0014-blind-annotation-packet-contract-and-role-guard.md",
    "decision_0015": REPO/"documentation/decisions/0015-sampling-frame-identifier-and-build-log-mapping.md",
    "compile_success_ids": REPO/"evaluation/compile_success_drivers.txt",
    "frame": REPO/"evidence/annotation_preparation/sampling_draw_v1/compilable_sampling_frame.487.v1.jsonl",
    "draw": REPO/"evidence/annotation_preparation/sampling_draw_v1/deterministic_gold_sample_draw.140.v1.json",
    "freeze_manifest": REPO/"evidence/annotation_preparation/sampling_draw_v1/freeze_manifest.v1.json",
    "freeze_sums": REPO/"evidence/annotation_preparation/sampling_draw_v1/freeze_package.v1.SHA256SUMS",
}

EXPECTED_HASHES={
    "packet_contract":"8a628c002a92fe7a99c609db67a815a020c8b1a05fc304ea51680c455ca91bdc",
    "frame_mapping":"322b3a8b7dbc848a37989b8fd764fd9de691585cd389dccc6b3af9c402e8b16b",
    "sampling_protocol":"38a1f721320733f86bc633172a9848085e659e1f41c35ee2ffbb8fc86a77ca63",
    "decision_0008":"1484263b35053d485a610b23cb851909a0925b5063b329e5aafd952beedc3afa",
    "decision_0014":"fd3ca81d79ae01d54fb2074c19374dc9d4a7f94d42c4e531730e31ffd3d6c3f5",
    "compile_success_ids":"4d840b5e1921e564988b63be69f766b500d8f4e639ce855c9395c8ec5d53ec74",
}

MASTER_SEED="2026080603"
EXPECTED_FRAME_COUNT=487
EXPECTED_SAMPLE_SIZE=140

FORBIDDEN_CONTENT_PATH_TOKENS=[
    "gold_labels",
    "analyzer_output",
    "verifier_output",
    "mutation_output",
    "repair_output",
]

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def run(cmd):
    r=subprocess.run(cmd,cwd=REPO,text=True,capture_output=True)
    if r.returncode!=0:
        raise RuntimeError((cmd,r.returncode,r.stdout,r.stderr))
    return r

def assert_safe_path(p):
    low=str(p).lower()
    assert not any(tok in low for tok in FORBIDDEN_CONTENT_PATH_TOKENS),("FORBIDDEN_PATH",str(p))

def verify_sha256sums(path):
    path=Path(path)
    rows=[]
    for raw in path.read_text(encoding="utf-8",errors="strict").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m=re.match(r"^([0-9a-fA-F]{64})\s+[* ]?(.+?)\s*$",raw)
        assert m,("MALFORMED_SHA256SUMS_LINE",raw)
        h,rel=m.group(1).lower(),m.group(2).strip()
        relp=Path(rel)

        # Historical checksum manifests may store either:
        #   (a) a filename relative to the manifest directory, or
        #   (b) a repository-relative path such as evidence/...
        # Resolve only exact existing candidates; never guess/fuzzy-search.
        candidates=[]
        if relp.is_absolute():
            candidates.append(relp)
        else:
            candidates.append(path.parent/relp)
            candidates.append(REPO/relp)
            # Some historical manifests may include the repository directory name.
            if relp.parts and relp.parts[0]==REPO.name:
                candidates.append(REPO.parent/relp)

        existing=[]
        seen=set()
        for cand in candidates:
            try:
                qc=cand.resolve()
            except Exception:
                qc=cand
            s=str(qc)
            if s in seen:
                continue
            seen.add(s)
            if qc.is_file():
                existing.append(qc)

        assert existing,(
            "SHA256SUMS_TARGET_MISSING",
            rel,
            [str(x) for x in candidates]
        )

        # If more than one path exists, all extant copies must be byte-identical
        # to the declared checksum; otherwise refuse ambiguity.
        matching=[q for q in existing if sha(q)==h]
        assert matching,(
            "SHA256SUMS_NO_EXISTING_TARGET_MATCHES_DECLARED_HASH",
            rel,h,[(str(q),sha(q)) for q in existing]
        )
        assert all(sha(q)==h for q in existing),(
            "SHA256SUMS_AMBIGUOUS_NONIDENTICAL_EXISTING_TARGETS",
            rel,[(str(q),sha(q)) for q in existing]
        )

        q=matching[0]
        try:
            display=str(q.relative_to(REPO.resolve()))
        except Exception:
            try:
                display=str(q.relative_to(REPO))
            except Exception:
                display=str(q)

        rows.append({"path":display,"sha256":h,"manifest_entry":rel})
    return rows

ID_KEYS=[
    "driver_id","canonical_driver_id","sampling_frame_id","frame_id",
    "logical_attempt_id","attempt_id","slot_id","candidate_id","id",
    "source_path","driver_path","path",
]
LIB_KEYS=["library","library_name","target_library"]
MODEL_KEYS=["model_label","model","generator_model_label"]
COUNT_KEYS=["n_h","sample_count","selected_count","allocation","n","sample_n","draw_count","target_count"]

def scalar(v):
    return isinstance(v,(str,int,float,bool)) or v is None

def pick_key(d,keys):
    for k in keys:
        if k in d and scalar(d[k]) and d[k] is not None:
            return k,d[k]
    return None,None

def normalize_id(x):
    return str(x)

def frame_identity(rec):
    k,v=pick_key(rec,ID_KEYS)
    return (k,normalize_id(v)) if k else (None,None)

def recursive_lists(obj,path="$"):
    out=[]
    if isinstance(obj,list):
        out.append((path,obj))
        for i,v in enumerate(obj[:5]):
            out.extend(recursive_lists(v,f"{path}[{i}]"))
    elif isinstance(obj,dict):
        for k,v in obj.items():
            out.extend(recursive_lists(v,f"{path}.{k}"))
    return out

def extract_draw_records(draw):
    cands=[]
    for path,lst in recursive_lists(draw):
        if len(lst)!=EXPECTED_SAMPLE_SIZE:
            continue
        score=0
        pl=path.lower()
        if "selected" in pl: score+=20
        if "sample" in pl: score+=15
        if "draw" in pl: score+=10
        ids=[]
        ok=True
        for x in lst:
            if scalar(x) and x is not None:
                ids.append(str(x))
            elif isinstance(x,dict):
                _,v=pick_key(x,ID_KEYS)
                if v is None:
                    ok=False; break
                ids.append(str(v))
            else:
                ok=False; break
        if ok and len(ids)==EXPECTED_SAMPLE_SIZE:
            cands.append((score,path,lst,ids))
    assert cands, "NO_140_RECORD_DRAW_LIST_FOUND"
    cands.sort(key=lambda x:(-x[0],x[1]))
    best=cands[0]
    # Refuse ambiguous equally ranked candidates with different identity sets.
    tied=[x for x in cands if x[0]==best[0]]
    sets={tuple(sorted(x[3])) for x in tied}
    assert len(sets)==1,("AMBIGUOUS_140_LISTS",[x[1] for x in tied])
    return best[1],best[2],best[3]

def parse_allocation(contract):
    sampling=contract.get("sampling",{})
    alloc=sampling.get("derived_allocation")
    if not isinstance(alloc,list):
        return None
    parsed=[]
    for x in alloc:
        if not isinstance(x,dict):
            return None
        lk,lv=pick_key(x,LIB_KEYS)
        mk,mv=pick_key(x,MODEL_KEYS)
        ck,cv=pick_key(x,COUNT_KEYS)
        if lv is None or mv is None or cv is None:
            return None
        try:
            n=int(cv)
        except Exception:
            return None
        parsed.append({"library":str(lv),"model_label":str(mv),"n":n,"raw":x})
    return parsed

print("=== VERIFY EXISTING FROZEN GOLD SAMPLE DRAW V1.2 ===")

# 0. Repo / remote identity.
head=run(["git","rev-parse","HEAD"]).stdout.strip()
remote=run(["git","ls-remote","origin","refs/heads/main"]).stdout.strip().split()[0]
assert head==EXPECTED_HEAD,("UNEXPECTED_HEAD",head,EXPECTED_HEAD)
assert remote==EXPECTED_HEAD,("REMOTE_HEAD_MISMATCH",remote,EXPECTED_HEAD)
print("HEAD_AND_REMOTE=PASS")

# 1. Safe file existence + known immutable hashes.
for name,p in PATHS.items():
    assert_safe_path(p)
    assert p.is_file(),("MISSING_REQUIRED_FILE",name,str(p))
for name,h in EXPECTED_HASHES.items():
    actual=sha(PATHS[name])
    assert actual==h,(name,"HASH_MISMATCH",actual,h)
print("KNOWN_FROZEN_CONTRACT_HASHES=PASS")

# 2. Verify sampling freeze package SHA256SUMS.
sum_rows=verify_sha256sums(PATHS["freeze_sums"])
assert len(sum_rows)>=2,("FREEZE_SUMS_TOO_SMALL",len(sum_rows))
print(f"FREEZE_PACKAGE_SHA256SUMS=PASS_{len(sum_rows)}_FILES")

# 3. Parse contracts/protocol.
packet=json.loads(PATHS["packet_contract"].read_text(encoding="utf-8"))
protocol=json.loads(PATHS["sampling_protocol"].read_text(encoding="utf-8"))
mapping=json.loads(PATHS["frame_mapping"].read_text(encoding="utf-8"))
manifest=json.loads(PATHS["freeze_manifest"].read_text(encoding="utf-8"))
draw=json.loads(PATHS["draw"].read_text(encoding="utf-8"))

sampling=packet.get("sampling",{})
assert sampling.get("eligible_driver_count")==EXPECTED_FRAME_COUNT
assert sampling.get("sample_size")==EXPECTED_SAMPLE_SIZE
assert sampling.get("master_seed")==int(MASTER_SEED) or str(sampling.get("master_seed"))==MASTER_SEED
assert sampling.get("replacement_allowed") is False
assert sampling.get("reroll_allowed") is False
assert sampling.get("primary_strata")==["library","model_label"]

psize=protocol.get("sample_size",{})
assert psize.get("maximum_compilable_drivers")==EXPECTED_SAMPLE_SIZE
assert psize.get("post_hoc_expansion_allowed") is False
assert psize.get("generation_continues_for_target_compilable_or_defect_yield") is False

pframe=protocol.get("sampling_frame",{})
assert pframe.get("source_attempt_count")==800
assert pframe.get("eligible_status")=="COMPILED"
assert pframe.get("frame_frozen_before_selection") is True
assert pframe.get("driver_content_or_outcome_used_for_selection") is False
assert pframe.get("analyzer_baseline_or_repair_output_used_for_selection") is False

pstrat=protocol.get("stratification",{})
assert pstrat.get("primary_strata")==["library","model_label"]
assert pstrat.get("absence_of_scenario_or_warning_class_coverage_is_reported_not_rerolled") is True
print("SAMPLING_PROTOCOL_CONSTRAINTS=PASS")

# 4. Compile-success identifier universe = 487 unique identifiers.
compile_ids=[x.strip() for x in PATHS["compile_success_ids"].read_text(encoding="utf-8").splitlines() if x.strip()]
assert len(compile_ids)==EXPECTED_FRAME_COUNT
assert len(set(compile_ids))==EXPECTED_FRAME_COUNT
compile_set=set(compile_ids)
print("COMPILE_SUCCESS_IDENTIFIER_UNIVERSE=PASS_487_UNIQUE")

# 5. Parse the 487-row frozen frame; never open any referenced driver source.
frame_records=[]
with PATHS["frame"].open("r",encoding="utf-8") as f:
    for ln,raw in enumerate(f,1):
        if not raw.strip():
            continue
        rec=json.loads(raw)
        assert isinstance(rec,dict),("FRAME_ROW_NOT_OBJECT",ln)
        frame_records.append(rec)
assert len(frame_records)==EXPECTED_FRAME_COUNT,("FRAME_COUNT",len(frame_records))

id_key_counts=defaultdict(int)
frame_ids=[]
frame_by_id={}
source_path_values=[]
for i,rec in enumerate(frame_records,1):
    k,v=frame_identity(rec)
    assert v is not None,("FRAME_ID_UNRESOLVED",i,sorted(rec.keys()))
    id_key_counts[k]+=1
    assert v not in frame_by_id,("DUPLICATE_FRAME_ID",v)
    frame_ids.append(v)
    frame_by_id[v]=rec
    # Collect path-like scalar only for universe comparison; do not open it.
    for pk in ["source_path","driver_path","path"]:
        if pk in rec and isinstance(rec[pk],str):
            source_path_values.append(rec[pk])
            break

assert len(set(frame_ids))==EXPECTED_FRAME_COUNT
print("FROZEN_FRAME=PASS_487_UNIQUE")
print("FRAME_ID_KEY_USAGE="+json.dumps(dict(sorted(id_key_counts.items())),sort_keys=True))

# Strong optional universe binding: if frame contains 487 source paths, require equality.
frame_compile_binding="NOT_APPLICABLE"
if len(source_path_values)==EXPECTED_FRAME_COUNT and len(set(source_path_values))==EXPECTED_FRAME_COUNT:
    if set(source_path_values)==compile_set:
        frame_compile_binding="PASS_EXACT_PATH_SET_IDENTITY"
    else:
        # Some frames may use repo-relative vs normalized paths. Refuse to silently normalize beyond "./".
        norm=lambda s:s[2:] if s.startswith("./") else s
        if {norm(x) for x in source_path_values}=={norm(x) for x in compile_set}:
            frame_compile_binding="PASS_DOTSLASH_NORMALIZED_PATH_SET_IDENTITY"
        else:
            frame_compile_binding="FAIL_PATH_SET_MISMATCH"
            raise AssertionError(frame_compile_binding)
print(f"FRAME_TO_COMPILE_SUCCESS_BINDING={frame_compile_binding}")

# 6. Resolve the existing deterministic 140 draw.
draw_path, draw_records, selected_ids=extract_draw_records(draw)
assert len(selected_ids)==EXPECTED_SAMPLE_SIZE
assert len(set(selected_ids))==EXPECTED_SAMPLE_SIZE, "DRAW_CONTAINS_DUPLICATES"
missing=[x for x in selected_ids if x not in frame_by_id]
if missing:
    # Attempt exact match against frame source_path fields, if frame primary ID differs.
    path_index={}
    for rec in frame_records:
        for pk in ["source_path","driver_path","path"]:
            if isinstance(rec.get(pk),str):
                path_index[rec[pk]]=rec
    if all(x in path_index for x in selected_ids):
        # Re-key selected against path identity. This is still exact, not fuzzy.
        selected_frame_records=[path_index[x] for x in selected_ids]
    else:
        raise AssertionError(("SELECTED_IDS_NOT_SUBSET_OF_FRAME",missing[:20],len(missing)))
else:
    selected_frame_records=[frame_by_id[x] for x in selected_ids]

print(f"DRAW_140_LIST_PATH={draw_path}")
print("DRAW_SAMPLE_SIZE=PASS_140")
print("DRAW_WITHOUT_REPLACEMENT=PASS")

# 7. Verify primary stratum counts and deterministic replay where allocation schema is resolvable.
def get_lib_model(rec):
    _,lib=pick_key(rec,LIB_KEYS)
    _,model=pick_key(rec,MODEL_KEYS)
    return (str(lib) if lib is not None else None, str(model) if model is not None else None)

frame_strata=defaultdict(list)
for rec in frame_records:
    lib,model=get_lib_model(rec)
    assert lib is not None and model is not None,("FRAME_STRATUM_FIELDS_MISSING",sorted(rec.keys()))
    k,v=frame_identity(rec)
    frame_strata[(lib,model)].append(v)

selected_strata=defaultdict(list)
for rec in selected_frame_records:
    lib,model=get_lib_model(rec)
    assert lib is not None and model is not None
    k,v=frame_identity(rec)
    if v not in selected_ids:
        # selected identity may be source path; use whichever exact scalar matched.
        for pk in ["source_path","driver_path","path"]:
            if isinstance(rec.get(pk),str) and rec[pk] in selected_ids:
                v=rec[pk]
                break
    selected_strata[(lib,model)].append(v)

assert len(frame_strata)==16,("PRIMARY_STRATA_COUNT",len(frame_strata))
assert all(len(v)>=1 for v in selected_strata.values()),("EMPTY_SELECTED_STRATUM",[k for k in frame_strata if not selected_strata.get(k)])
assert set(selected_strata)==set(frame_strata),("STRATUM_COVERAGE_MISMATCH",set(frame_strata)-set(selected_strata))
print("PRIMARY_STRATA_COVERAGE=PASS_16_OF_16")

allocation=parse_allocation(packet)
replay_status="NOT_RESOLVED"
replay_detail={}
if allocation is not None and len(allocation)==16:
    alloc_map={(x["library"],x["model_label"]):x["n"] for x in allocation}
    assert set(alloc_map)==set(frame_strata),("ALLOCATION_STRATA_MISMATCH",set(alloc_map)^set(frame_strata))
    assert sum(alloc_map.values())==EXPECTED_SAMPLE_SIZE,("ALLOCATION_TOTAL",sum(alloc_map.values()))

    # Exact protocol ranking: SHA256("2026080603|<driver_id>"), ascending, within stratum.
    expected_selected=set()
    ranking_id_mode="frame_primary_id"
    for stratum,ids in frame_strata.items():
        n=alloc_map[stratum]
        ranked=sorted(ids,key=lambda x:(hashlib.sha256(f"{MASTER_SEED}|{x}".encode("utf-8")).hexdigest(),x))
        expected_selected.update(ranked[:n])

    selected_set=set(selected_ids)
    if expected_selected==selected_set:
        replay_status="PASS_EXACT_PRIMARY_ID"
    else:
        # If draw uses source paths but frame primary id is another identifier, replay with exact source_path.
        path_strata=defaultdict(list)
        possible=True
        for rec in frame_records:
            lib,model=get_lib_model(rec)
            pv=None
            for pk in ["source_path","driver_path","path"]:
                if isinstance(rec.get(pk),str):
                    pv=rec[pk]; break
            if pv is None:
                possible=False; break
            path_strata[(lib,model)].append(pv)
        if possible and set(path_strata)==set(alloc_map):
            expected2=set()
            for stratum,ids in path_strata.items():
                n=alloc_map[stratum]
                ranked=sorted(ids,key=lambda x:(hashlib.sha256(f"{MASTER_SEED}|{x}".encode("utf-8")).hexdigest(),x))
                expected2.update(ranked[:n])
            if expected2==selected_set:
                replay_status="PASS_EXACT_SOURCE_PATH_ID"
            else:
                replay_status="FAIL_DETERMINISTIC_REPLAY_MISMATCH"
                replay_detail={
                    "expected_primary_overlap":len(expected_selected & selected_set),
                    "expected_source_path_overlap":len(expected2 & selected_set),
                }
        else:
            replay_status="FAIL_DETERMINISTIC_REPLAY_MISMATCH"
            replay_detail={"expected_primary_overlap":len(expected_selected & selected_set)}

    assert replay_status.startswith("PASS"),(replay_status,replay_detail)
else:
    replay_status="NOT_RESOLVED_ALLOCATION_SCHEMA"
    raise AssertionError(("DERIVED_ALLOCATION_SCHEMA_UNRESOLVED",sampling.get("derived_allocation")))

print(f"DETERMINISTIC_DRAW_REPLAY={replay_status}")

# 8. Freeze manifest must at minimum bind frame and draw hashes.
frame_sha=sha(PATHS["frame"])
draw_sha=sha(PATHS["draw"])
manifest_text=PATHS["freeze_manifest"].read_text(encoding="utf-8")
assert frame_sha in manifest_text,("FREEZE_MANIFEST_MISSING_FRAME_SHA",frame_sha)
assert draw_sha in manifest_text,("FREEZE_MANIFEST_MISSING_DRAW_SHA",draw_sha)
print("FREEZE_MANIFEST_BINDS_FRAME_AND_DRAW=PASS")

# 9. Report — no driver content / gold / analyzer output opened.
selected_id_set_digest=hashlib.sha256(
    ("\n".join(sorted(selected_ids))+"\n").encode("utf-8")
).hexdigest()

report={
    "stage":"existing_frozen_gold_sample_draw_verification_v1_2",
    "created_at_utc":datetime.now(timezone.utc).isoformat(),
    "status":"PASS_EXISTING_FROZEN_DRAW_VERIFIED",
    "repo_head":head,
    "frame":{
        "path":str(PATHS["frame"].relative_to(REPO)),
        "sha256":frame_sha,
        "record_count":len(frame_records),
        "unique_count":len(set(frame_ids)),
        "primary_strata_count":len(frame_strata),
        "compile_success_binding":frame_compile_binding
    },
    "draw":{
        "path":str(PATHS["draw"].relative_to(REPO)),
        "sha256":draw_sha,
        "resolved_list_path":draw_path,
        "sample_size":len(selected_ids),
        "unique_selected":len(set(selected_ids)),
        "selected_identifier_set_digest_sha256":selected_id_set_digest,
        "deterministic_replay":replay_status,
        "master_seed":MASTER_SEED,
        "replacement_allowed":False,
        "reroll_allowed":False
    },
    "freeze":{
        "manifest_path":str(PATHS["freeze_manifest"].relative_to(REPO)),
        "manifest_sha256":sha(PATHS["freeze_manifest"]),
        "sha256sums_path":str(PATHS["freeze_sums"].relative_to(REPO)),
        "sha256sums_sha256":sha(PATHS["freeze_sums"]),
        "sha256sums_verified_files":len(sum_rows)
    },
    "execution_boundary":{
        "repo_modified":False,
        "driver_source_files_opened":False,
        "generated_driver_content_read":False,
        "gold_labels_read":False,
        "analyzer_output_read":False,
        "verifier_output_read":False,
        "analyzer_execution":False,
        "annotation_started":False,
        "power_primary_action":"NONE_BACKGROUND_CONTINUES"
    },
    "next":"VERIFY_EXISTING_BLIND_ANNOTATION_PACKET_MATERIALIZATION_OR_CONSTRUCT_PACKET_FROM_THIS_EXACT_FROZEN_140_DRAW_WITHOUT_REDRAW"
}
OUT.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")

print(f"FRAME_SHA256={frame_sha}")
print(f"DRAW_SHA256={draw_sha}")
print(f"SELECTED_IDENTIFIER_SET_DIGEST_SHA256={selected_id_set_digest}")
print(f"VERIFICATION_REPORT={OUT}")
print(f"VERIFICATION_REPORT_SHA256={sha(OUT)}")
print("REPO_MODIFIED=NO")
print("DRIVER_SOURCE_FILES_OPENED=NO")
print("GENERATED_DRIVER_CONTENT_READ=NO")
print("GOLD_LABELS_READ=NO")
print("ANALYZER_OUTPUT_READ=NO")
print("VERIFIER_OUTPUT_READ=NO")
print("ANALYZER_EXECUTION=NO")
print("ANNOTATION_STARTED=NO")
print("POWER_PRIMARY_ACTION=NONE_BACKGROUND_CONTINUES")
print("NEXT=VERIFY_EXISTING_BLIND_PACKET_OR_MATERIALIZE_FROM_EXACT_FROZEN_DRAW")
