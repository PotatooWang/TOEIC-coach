#!/usr/bin/env python3
"""Build, validate and query optional vocabulary candidate packs (stdlib only).

The 13-table core database and personal Vocabulary/ReviewLog are never modified.
Select only learner-approved packs. Outputs are immutable candidate data, not learning evidence.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import os
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PACKS = ASSETS / "optional_catalogs"
MAX_BYTES = 16 * 1024 * 1024
MAX_ROWS = 100_000
OFFICIAL = {
    "BSL": {
        "name": "Business Service List", "version": "1.2", "authors": "Charles Browne and Brent Culligan",
        "source_url": "https://www.newgeneralservicelist.com/business-service-list",
        "download_url": "https://www.newgeneralservicelist.com/s/BSL_120_stats.csv",
        "raw_sha256": "45055265eb4e74c65f5d26edabbc1a0da38c45bbb924cd9bd01fd391b74ff157",
        "source_rows": 1744, "rank_header": "BSL Rank",
        "rows_sha256": "0f7d5932c443d4d9bb0b8340c2607e51bc5caec025605e43e0210d4e9f30da2f",
    },
    "NAWL": {
        "name": "New Academic Word List", "version": "1.2", "authors": "Charles Browne, Brent Culligan and Joseph Phillips",
        "source_url": "https://www.newgeneralservicelist.com/new-academic-word-list",
        "download_url": "https://www.newgeneralservicelist.com/s/NAWL_12_stats.csv",
        "raw_sha256": "4c99a9512730496fb19b7fbdd69831a1333ac3dd5f10cafb71487dd03c8f41f0",
        "source_rows": 957, "rank_header": "Rank",
        "rows_sha256": "1e9621e53ce091576996ef430e2029b1a3c2b7cafbc6c405b4a194b4b5d34b5c",
    },
}
LICENSE = "CC BY-SA 4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
HEADERS = ["candidate_id", "lemma", "frequency_rank", "source_band", "SFI", "source_U"]
FORMAT = 1
CANON = dict.fromkeys(map(ord, "’‘`"), "'") | dict.fromkeys(map(ord, "‐‑‒–—−"), "-")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()

def read_bytes(path):
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("file too large")
    raw = path.read_bytes()
    if not raw:
        raise ValueError("empty file")
    return raw

def norm(word):
    if not isinstance(word, str):
        raise ValueError("lemma must be text")
    s = " ".join(unicodedata.normalize("NFKC", word).translate(CANON).casefold().split())
    if (not s or len(s) > 120 or not any(c.isalpha() for c in s)
            or not re.fullmatch(r"[^\W_]+(?:[ '\-.\/][^\W_]+)*\.?", s)):
        raise ValueError("invalid or unsafe lemma")
    return s

def candidate_id(word):
    return "OPT-" + digest(word.encode())[:24]

def optional_number(value, integer=False):
    value = (value or "").strip()
    if value == "":
        return None
    x = int(value) if integer else float(value)
    if x < 0 or not math.isfinite(x) or (integer and x < 1):
        raise ValueError("invalid source statistic")
    return x

def mkrow(word, rank=None, band=None, sfi=None, u=None):
    w = norm(word)
    return [candidate_id(w), w, rank, band, sfi, u]

def output(path, data, *, allow_bundled=False):
    path = path.resolve()
    if path.is_relative_to(ROOT) and not allow_bundled:
        raise ValueError("do not store learner/temporary data in the Skill")
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() == data:
            return "unchanged"
        raise ValueError("destination exists with different content")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    if path.read_bytes() != data:
        raise ValueError("output readback mismatch")
    return "created"

def make_pack(source, version, raw, rows, count, metadata):
    if not rows or count > MAX_ROWS:
        raise ValueError("empty or oversized source")
    # Sort by actual rank when known, otherwise lemma. Never fabricate frequency ranking.
    rows.sort(key=lambda r: (r[2] is None, r[2] or 0, r[1]))
    rowsha = digest(encoded(rows))
    rawsha = digest(raw)
    return {
        "format_version": FORMAT, "source": source, "source_version": version,
        "pack_id": f"{source}-{version}-{rawsha[:16]}-{rowsha[:12]}",
        "source_sha256": rawsha, "rows_sha256": rowsha,
        "source_rows": count, "unique_lemmas": len(rows), "duplicate_rows": count-len(rows),
        "headers": HEADERS, "metadata": metadata, "rows": rows,
    }

def official_pack(source, raw):
    meta = OFFICIAL[source]
    if digest(raw) != meta["raw_sha256"]:
        raise ValueError("official source differs from pinned verified version; inspect a new version separately")
    csvrows = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    required = {"Word", meta["rank_header"], "Band", "SFI", "U"}
    if not required.issubset(csvrows.fieldnames or []):
        raise ValueError("unexpected official CSV headers")
    rows = [mkrow(r["Word"], optional_number(r[meta["rank_header"]], True),
                  optional_number(r["Band"], True), optional_number(r["SFI"]), optional_number(r["U"]))
            for r in csvrows]
    if len(rows) != meta["source_rows"] or len({r[1] for r in rows}) != len(rows):
        raise ValueError("official row count or uniqueness mismatch")
    if sorted(r[2] for r in rows) != list(range(1, len(rows)+1)):
        raise ValueError("official rank sequence mismatch")
    return make_pack(source, meta["version"], raw, rows, len(rows),
                     {k:meta[k] for k in ("name","authors","source_url","download_url")} |
                     {"license": LICENSE, "license_url": LICENSE_URL,
                      "adaptation": "Normalized lemmas; stable candidate IDs; retained original rank, band, SFI and U; omitted unused CSV columns.",
                      "private": False})

def custom_pack(raw, fmt, column, skip):
    if skip < 0:
        raise ValueError("skip-lines must be nonnegative")
    text = raw.decode("utf-8-sig")
    lines = text.splitlines()[skip:]
    if fmt == "txt":
        words = [line for line in lines if line.strip()]
    else:
        reader = csv.reader(io.StringIO("\n".join(lines)), delimiter="\t" if fmt == "tsv" else ",", strict=True)
        headers = next(reader, [])
        canonical_headers = [unicodedata.normalize("NFKC", x).strip().casefold() for x in headers]
        if not headers or any(not x for x in canonical_headers) or len(set(canonical_headers)) != len(headers):
            raise ValueError("CSV/TSV header must contain unique nonblank column names")
        if not column or column not in headers:
            raise ValueError("choose an actual word/lemma column from the input header")
        index = headers.index(column)
        words = []
        for number, row in enumerate(reader, start=2+skip):
            if len(row) != len(headers):
                raise ValueError(f"irregular field count at source row {number}; inspect and fix source")
            words.append(row[index])
    unique = {}
    for i, word in enumerate(words, start=1):
        try:
            row = mkrow(word)
        except (TypeError, ValueError) as e:
            raise ValueError(f"invalid candidate at input row {i}; inspect and fix source") from e
        unique.setdefault(row[1], row)
    return make_pack("CUSTOM", "1", raw, list(unique.values()), len(words), {
        "name": "Learner-provided private vocabulary", "license": "private learner-authorized use only",
        "private": True, "adaptation": "Candidate lemmas/phrases only; deduplicated normalized forms; no fabricated statistics.",
    })

def validate(pack):
    if pack.get("format_version") != FORMAT or pack.get("headers") != HEADERS:
        raise ValueError("optional pack format/header mismatch")
    rows = pack["rows"]
    if not rows or len(rows) > MAX_ROWS or type(pack["unique_lemmas"]) is not int or pack["unique_lemmas"] != len(rows):
        raise ValueError("optional pack count mismatch")
    if type(pack["source_rows"]) is not int or type(pack["duplicate_rows"]) is not int or pack["source_rows"] > MAX_ROWS or pack["source_rows"] != len(rows) + pack["duplicate_rows"] or pack["duplicate_rows"] < 0:
        raise ValueError("optional pack source count mismatch")
    if digest(encoded(rows)) != pack["rows_sha256"]:
        raise ValueError("optional pack row hash mismatch")
    seen = set()
    for row in rows:
        if not isinstance(row, list) or len(row) != len(HEADERS):
            raise ValueError("invalid candidate row width")
        w = norm(row[1])
        if w != row[1] or row[0] != candidate_id(w) or w in seen:
            raise ValueError("invalid candidate ID, normalization or duplicate")
        seen.add(w)
        for i in (2,3,4,5):
            x = row[i]
            if x is not None and (type(x) not in (int,float) or not math.isfinite(x) or x < 0 or (i in (2,3) and (type(x) is not int or x < 1))):
                raise ValueError("invalid optional statistic")
    if not re.fullmatch(r"[0-9a-f]{64}", pack["source_sha256"]):
        raise ValueError("invalid source hash")
    expid = f"{pack['source']}-{pack['source_version']}-{pack['source_sha256'][:16]}-{pack['rows_sha256'][:12]}"
    if pack["pack_id"] != expid:
        raise ValueError("optional pack ID mismatch")
    if pack["source"] in OFFICIAL:
        m = OFFICIAL[pack["source"]]
        if (pack["source_version"] != m["version"] or pack["source_sha256"] != m["raw_sha256"]
                or pack["source_rows"] != m["source_rows"] or pack["rows_sha256"] != m["rows_sha256"] or pack["duplicate_rows"] != 0
                or pack["metadata"].get("license") != LICENSE or pack["metadata"].get("license_url") != LICENSE_URL
                or any(pack["metadata"].get(k) != m[k] for k in ("name","authors","source_url","download_url"))
                or pack["metadata"].get("private") is not False
                or sorted(r[2] for r in rows) != list(range(1,len(rows)+1))):
            raise ValueError("official pack attribution or version/count mismatch")
    elif pack["source"] != "CUSTOM" or pack["source_version"] != "1" or pack["metadata"].get("private") is not True or pack["metadata"].get("license") != "private learner-authorized use only" or any(r[i] is not None for r in rows for i in (2,3,4,5)):
        raise ValueError("unsupported or non-private custom pack")
    return pack

def getpack(path):
    return validate(json.loads(read_bytes(path)))

def selected(bundled, paths):
    packs = []
    seen = {}
    for p in [PACKS/f"{x}_1.2.json" for x in bundled] + list(paths):
        v = getpack(p)
        if v["pack_id"] in seen:
            if encoded(seen[v["pack_id"]]) != encoded(v):
                raise ValueError("same pack ID with conflicting content")
            continue
        seen[v["pack_id"]] = v
        packs.append(v)
    return packs

def core_set():
    core = json.loads(read_bytes(ASSETS / "vocabulary_catalog.json"))
    result = {norm(r[1]): r[0] for r in core}
    if len(core) != 4059 or len(result) != 4059:
        raise ValueError("core catalog count or uniqueness mismatch")
    return result

def merged(packs):
    core = core_set()
    pool = {}
    report = []
    for p in packs:
        overlap_core = overlap_selected = novel = 0
        for row in p["rows"]:
            w = row[1]
            if w in core:
                overlap_core += 1
                continue
            source = {"pack_id": p["pack_id"], "source": p["source"], "source_version": p["source_version"],
                      "frequency_rank":row[2], "source_band":row[3], "SFI":row[4], "source_U":row[5]}
            if w in pool:
                overlap_selected += 1
                pool[w]["sources"].append(source)
            else:
                novel += 1
                pool[w] = {"candidate_id":row[0],"lemma":w,"sources":[source]}
        report.append({"pack_id":p["pack_id"],"source":p["source"],"source_rows":p["source_rows"],
                       "unique_lemmas":p["unique_lemmas"],"within_source_duplicates":p["duplicate_rows"],
                       "core_overlap":overlap_core,"earlier_optional_overlap":overlap_selected,"net_new":novel})
    return {"core":len(core),"optional_unique_new":len(pool),"total_distinct_candidates":len(core)+len(pool),
            "packs":report}, pool

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    q=sub.add_parser("build-official",help="reproduce a pinned licensed bundle from its exact source CSV")
    q.add_argument("source",choices=OFFICIAL);q.add_argument("input",type=Path);q.add_argument("out",type=Path)
    q=sub.add_parser("build-custom",help="prepare private candidates from learner-authorized UTF-8 text/CSV/TSV")
    q.add_argument("input",type=Path);q.add_argument("out",type=Path);q.add_argument("--format",choices=["txt","csv","tsv"],required=True)
    q.add_argument("--lemma-column");q.add_argument("--skip-lines",type=int,default=0);q.add_argument("--authorized-private",action="store_true")
    q=sub.add_parser("validate");q.add_argument("file",type=Path)
    for name in ("summary","candidates"):
        q=sub.add_parser(name);q.add_argument("--bundled",action="append",choices=OFFICIAL,default=[]);q.add_argument("--pack",action="append",type=Path,default=[])
        if name=="candidates":
            q.add_argument("--offset",type=int,default=0);q.add_argument("--limit",type=int,default=20)
    a=p.parse_args()
    if a.cmd=="build-official":
        v=validate(official_pack(a.source,read_bytes(a.input)))
        allowed = a.out.resolve()==(PACKS/f"{a.source}_1.2.json").resolve()
        result={"status":output(a.out,encoded(v),allow_bundled=allowed),"pack_id":v["pack_id"],"rows":v["unique_lemmas"]}
    elif a.cmd=="build-custom":
        if not a.authorized_private:
            raise ValueError("learner authorization for private use required")
        v=validate(custom_pack(read_bytes(a.input),a.format,a.lemma_column,a.skip_lines))
        result={"status":output(a.out,encoded(v)),"pack_id":v["pack_id"],"source_rows":v["source_rows"],"rows":v["unique_lemmas"]}
    elif a.cmd=="validate":
        v=getpack(a.file);result={"valid":True,"pack_id":v["pack_id"],"rows":v["unique_lemmas"],"private":v["metadata"]["private"],"file_sha256":digest(read_bytes(a.file))}
    else:
        result,pool=merged(selected(a.bundled,a.pack))
        if a.cmd=="candidates":
            if a.offset<0 or not 1<=a.limit<=100:
                raise ValueError("offset must be nonnegative; limit must be 1..100")
            result={"total_optional_candidates":len(pool),"offset":a.offset,"candidates":list(pool.values())[a.offset:a.offset+a.limit]}
    print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))

if __name__=="__main__":
    try: main()
    except (OSError,ValueError,KeyError,TypeError,csv.Error) as e:
        print(f"Error: {e}",file=sys.stderr);sys.exit(1)
