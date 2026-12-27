#!/usr/bin/env python3
"""Private local fallback for the TOEIC logical database (Python standard library)."""
from pathlib import Path
from collections import Counter
from contextlib import contextmanager
import argparse, copy, hashlib, json, os, tempfile, uuid, sys

ASSETS=Path(__file__).resolve().parent.parent/"assets"
SCHEMA=json.loads((ASSETS/"schema.json").read_text(encoding="utf-8"))

def dump(obj):
    return (json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode("utf-8")

def emit(obj):
    print(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False))
def parse(raw):
    return json.loads(raw)
def load(p):
    b=p.read_bytes()
    return parse(b),hashlib.sha256(b).hexdigest()
def table(db,name):
    if name not in db["sheets"]: raise ValueError("unknown table: "+name)
    return db["sheets"][name]
def kv(db,name):
    return dict(table(db,name)["rows"])
def gate(db):
    st=kv(db,"State")
    return type(st.get("system_enabled")) is bool and st["system_enabled"] is True and type(st.get("activation_authorized")) is bool and st["activation_authorized"] is True and st.get("deployment_status")=="active"
def gate_off(db):
    v={"system_enabled":False,"activation_authorized":False,"deployment_status":"building","manual_setup_status":"pending","automation_test_status":"pending","activation_pending_skills_authorized":False}
    for row in table(db,"State")["rows"]:
        if row[0] in v: row[1]=v[row[0]]
def check(db):
    errors=[]
    if db.get("schema_version")!=SCHEMA["schema_version"]: errors.append("schema version mismatch")
    sheets=db.get("sheets",{})
    if set(sheets)!=set(SCHEMA["sheets"]): errors.append("required table mismatch")
    for name, spec in SCHEMA["sheets"].items():
        s=sheets.get(name)
        if not s: continue
        if s.get("headers",[])[:len(spec["headers"])]!=spec["headers"]: errors.append(name+": headers mismatch")
        rows=s.get("rows",[])
        if any(not isinstance(r,list) or len(r)!=len(s["headers"]) for r in rows):
            errors.append(name+": irregular row width");continue
        if spec["primary_key"]:
            keys=[r[0] for r in rows]
            if any(not isinstance(x,str) or not x for x in keys): errors.append(name+": empty or nontext key")
            if any(v>1 for v in Counter(keys).values()): errors.append(name+": duplicate key")
    st=kv(db,"State"); pr=kv(db,"Profile")
    for k in ("system_enabled","activation_authorized","activation_pending_skills_authorized"):
        if type(st.get(k)) is not bool: errors.append("State."+k+": expected Boolean")
    for name in ("Profile","State"):
        if not set(r[0] for r in SCHEMA["sheets"][name]["rows"]).issubset(kv(db,name)):
            errors.append(name+": required key missing")
    if st.get("deployment_status") not in {"building","active","paused"}: errors.append("invalid deployment_status")
    if (st.get("system_enabled") is True or st.get("activation_authorized") is True or st.get("deployment_status")=="active") and not gate(db):
        errors.append("inconsistent activation gates")
    if pr.get("system_instance_id")!=db.get("instance_id"): errors.append("instance ID mismatch")
    skills=table(db,"SkillTree")["rows"]
    if set(r[0] for r in skills)!={f"SK{i}" for i in range(1,9)}:errors.append("skill IDs mismatch")
    for r in skills:
        if r[2]!="pending" and (type(r[2]) is not int or not 0<=r[2]<=10): errors.append("invalid skill level "+str(r[0]))
        if r[4] is not None and (isinstance(r[4],bool) or not isinstance(r[4],(int,float)) or not 0<=r[4]<=1): errors.append("invalid skill correctness "+str(r[0]))
    c=table(db,"VocabularyCatalog")["rows"]
    counts=Counter(r[2] for r in c)
    if dict(counts)!=SCHEMA["catalog"]["counts"] or len({r[1] for r in c})!=len(c) or len({(r[2],r[4]) for r in c})!=len(c): errors.append("catalog counts, lemma or source rank mismatch")
    return errors
def require_valid(db):
    errors=check(db)
    if errors: raise ValueError("; ".join(errors))
def create_exclusive(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    # Exclusive create refuses replacement of existing instance/backup.
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"wb") as f: f.write(data);f.flush();os.fsync(f.fileno())
def set_value(db,name,key,value):
    for row in table(db,name)["rows"]:
        if row[0]==key: row[1]=value;return
    table(db,name)["rows"].append([key,value])
def init(root):
    p=root/"TOEIC_Database.json"
    db={"schema_version":SCHEMA["schema_version"],"instance_id":str(uuid.uuid4()),"sheets":copy.deepcopy(SCHEMA["sheets"])}
    db["sheets"]["VocabularyCatalog"]["rows"]=parse((ASSETS/"vocabulary_catalog.json").read_bytes())
    set_value(db,"Profile","system_instance_id",db["instance_id"])
    set_value(db,"Profile","storage_backend","local")
    require_valid(db)
    create_exclusive(p,dump(db))
    for folder in SCHEMA["folder_layout"]: (root/folder).mkdir(parents=True,exist_ok=True)
    reread,sha=load(p);require_valid(reread)
    emit({"file":str(p.resolve()),"instance_id":db["instance_id"],"sha256":sha,"active":gate(reread),"tables":len(reread["sheets"]),"catalog":len(reread["sheets"]["VocabularyCatalog"]["rows"])})
@contextmanager
def lock(p):
    path=p.with_suffix(p.suffix+".lock")
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    try:
        os.close(fd);yield
    finally: path.unlink(missing_ok=True)
def apply(db,op):
    name=op["table"]
    if name in {"Dashboard","VocabularyCatalog"}: raise ValueError("read-only table")
    s=table(db,name); cols=s["headers"]; row=op["row"]
    if not isinstance(row,dict) or any(k not in cols for k in row) or cols[0] not in row: raise ValueError("row must map exact headers and contain key")
    key=row[cols[0]]
    matches=[i for i,r in enumerate(s["rows"]) if r[0]==key]
    if len(matches)>1: raise ValueError("duplicate existing key")
    i=matches[0] if matches else len(s["rows"])
    new=list(s["rows"][i]) if matches else [None]*len(cols)
    for k,v in row.items(): new[cols.index(k)]=v
    if matches:s["rows"][i]=new
    else:s["rows"].append(new)
    return [name,key]
def commit(p,expected,ops,authorized):
    if not isinstance(ops,list) or not ops: raise ValueError("nonempty operations array required")
    with lock(p):
        db,sha=load(p)
        if sha!=expected: raise ValueError("source changed: re-read and reconcile")
        require_valid(db);before=gate(db)
        keys=[apply(db,op) for op in ops]
        require_valid(db)
        if not before and gate(db):
            if not authorized: raise ValueError("activation requires explicit confirmed authorization")
            st=kv(db,"State")
            if st.get("manual_setup_status")!="verified" or st.get("automation_test_status") not in {"verified","manual","disabled","unsupported"}:
                raise ValueError("activation prerequisites unverified")
            if any(r[2]=="pending" for r in table(db,"SkillTree")["rows"]) and st.get("activation_pending_skills_authorized") is not True:
                raise ValueError("pending skills require explicit consent")
        data=dump(db)
        fd,tmp=tempfile.mkstemp(prefix=".toeic-",dir=p.parent)
        try:
            with os.fdopen(fd,"wb") as f:f.write(data);f.flush();os.fsync(f.fileno())
            if load(p)[1]!=expected: raise ValueError("source changed during write")
            os.replace(tmp,p)
        finally:
            if os.path.exists(tmp):os.unlink(tmp)
        saved,sha=load(p);require_valid(saved)
        if dump(saved)!=data:raise ValueError("readback mismatch")
        emit({"sha256":sha,"verified_keys":keys,"active":gate(saved)})
def backup(p,out):
    if p.resolve()==out.resolve(): raise ValueError("destination must differ from source")
    db,sha=load(p);require_valid(db);raw=p.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=sha:raise ValueError("source changed; retry after reconciliation")
    create_exclusive(out,raw);c,csha=load(out);require_valid(c)
    if csha!=sha: raise ValueError("backup mismatch")
    emit({"backup":str(out.resolve()),"sha256":sha,"verified":True})
def restore_test(p,out):
    if p.resolve()==out.resolve():raise ValueError("isolated path required")
    db,sha=load(p);require_valid(db);gate_off(db)
    # An isolated restore fixture has its own identity and cannot be mistaken for production.
    db["instance_id"]=str(uuid.uuid4());set_value(db,"Profile","system_instance_id",db["instance_id"])
    create_exclusive(out,dump(db));c,csha=load(out);require_valid(c)
    if gate(c) or load(p)[1]!=sha:raise ValueError("restore test failed")
    emit({"isolated_copy":str(out.resolve()),"sha256":csha,"active":False,"original_unchanged":True})
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="cmd",required=True)
    q=s.add_parser("init");q.add_argument("root",type=Path)
    for name in ["validate","gate","inspect","commit","upsert","backup","restore-test"]:
        q=s.add_parser(name);q.add_argument("file",type=Path)
        if name=="inspect":
            q.add_argument("--table",required=True);q.add_argument("--key");q.add_argument("--offset",type=int,default=0);q.add_argument("--limit",type=int,default=20)
        if name in {"commit","upsert"}:
            q.add_argument("--expected-sha256",required=True)
            q.add_argument("--activate-confirmed",action="store_true",help="Agent may use only after explicit learner approval and verified prerequisites")
            if name=="commit":q.add_argument("--operations-file",type=Path,required=True)
            else:q.add_argument("--table",required=True);q.add_argument("--row-json",required=True)
        if name in {"backup","restore-test"}:q.add_argument("destination",type=Path)
    a=p.parse_args()
    if a.cmd=="init":init(a.root);return
    if a.cmd=="commit":commit(a.file,a.expected_sha256,parse(a.operations_file.read_bytes()),a.activate_confirmed);return
    if a.cmd=="upsert":commit(a.file,a.expected_sha256,[{"table":a.table,"row":json.loads(a.row_json)}],a.activate_confirmed);return
    if a.cmd=="backup":backup(a.file,a.destination);return
    if a.cmd=="restore-test":restore_test(a.file,a.destination);return
    db,sha=load(a.file);err=check(db)
    if a.cmd=="validate":emit({"valid":not err,"errors":err,"sha256":sha,"active":gate(db),"counts":{n:len(t["rows"]) for n,t in db["sheets"].items()}});sys.exit(bool(err))
    if a.cmd=="gate":emit({"active":not err and gate(db),"errors":err,"sha256":sha});sys.exit(0 if not err and gate(db) else 1)
    require_valid(db)
    t=table(db,a.table);rows=t["rows"]
    if a.key is not None: rows=[r for r in rows if r[0]==a.key]
    if a.offset<0 or not 1<=a.limit<=500:raise ValueError("bounded inspect limit 1..500 required")
    emit({"table":a.table,"headers":t["headers"],"rows":rows[a.offset:a.offset+a.limit],"matching_rows":len(rows),"sha256":sha})
if __name__=="__main__":
    try:main()
    except (ValueError,OSError,KeyError,TypeError,IndexError) as e:
        print("ERROR: "+str(e),file=sys.stderr);sys.exit(1)
