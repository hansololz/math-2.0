"""Read-only checks for the 74-file Green14 batch. No credential or write access."""
import argparse
import csv
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

HOME = Path(__file__).resolve().parent
WORK = HOME.parents[1] / ".local" / "lts21"
STAGE = WORK / "full24" / "stage2"
REPO = "lefttosolve2/open-math-agents"
API = "https://api.github.com/repos/" + REPO


def require(ok, message):
    if not ok:
        raise ValueError(message)


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Green14-publication-check"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read()


def upstream(parents):
    pr = json.loads(get(API + "/pulls/334287"))
    rev = json.loads(get(API + "/commits/main"))["sha"]
    require(re.fullmatch("[0-9a-f]{40}", rev), "bad upstream revision")
    print("Stage 1", pr["state"], "merged", pr["merged"], "comments", pr["comments"],
          "head", pr["head"]["sha"], "main", rev)
    ready = True
    for name, expected in parents.items():
        try:
            data = get(f"https://raw.githubusercontent.com/{REPO}/{rev}/{name}")
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            print("Missing", name)
            ready = False
            continue
        if sha(data) != expected:
            print("Review changed parent", name, sha(data))
            ready = False
        else:
            print("Matched", name)
    return ready


def local(parents):
    files = {p.relative_to(STAGE).as_posix(): p for p in STAGE.glob("*/*.lean")}
    proofs = {n for n in files if n.startswith("proofs/")}
    reductions = set(files) - proofs
    require(len(proofs) == 59 and len(reductions) == 15, "unexpected package counts")
    targets = set()
    for name in reductions:
        require(re.fullmatch(r"reductions/Green14\.W_3_15(\.R\d+\.H\d+)+\.R1\.lean", name), name)
        parent = name.rsplit(".H", 1)[0] + ".lean"
        require(parent in parents, name)
        targets.add(parent)
    require(targets == set(parents), "parent coverage")
    required = set()
    done = 0
    checker = sha((HOME / "complete/replay_second.py").read_bytes())
    for record in sorted((STAGE / "replay2").glob("*.json")):
        replay = json.loads(record.read_bytes())
        name = "proofs/" + replay["id"] + ".lean"
        require(name in proofs and name not in required, record)
        required.add(name)
        require("reductions/" + name[7:].rsplit(".H", 1)[0] + ".lean" in reductions, name)
        require(replay["key"] == record.stem and replay["checker"] == checker, record)
        require(replay["sha"] == sha(files[name].read_bytes()), name)
        report = STAGE / "reports" / ("Proof" + record.stem + ".json")
        if report.exists():
            data = json.loads(report.read_bytes())
            require(data["status"] == 0 and data["tag"] == report.stem, report)
            done += 1
    require(required == proofs, "replay coverage")
    print(f"Lean proof reports {done}/59, matching replays {len(required)}/59")
    manifest = HOME / "complete/followup74.tsv"
    archive = WORK / "bundles/Green14-followup74.zip"
    if done != 59 or not (archive.exists() and manifest.exists()):
        print("Pending final audit and archive")
        return False
    rows = table(manifest)
    require(len(rows) == 74 and {r["Archive path"] for r in rows} == files.keys(), "manifest")
    with zipfile.ZipFile(archive) as z:
        require(sorted(z.namelist()) == sorted(files), "archive membership")
        for row in rows:
            name = row["Archive path"]
            data = files[name].read_bytes()
            require(0 < len(data) == int(row["Bytes"]) <= 524288, name)
            require(b"\r" not in data and sha(data) == row["SHA-256"] and z.read(name) == data, name)
    print("Verified against audited manifest", archive.name, sha(archive.read_bytes()))
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="also check PR and main using public GETs")
    args = parser.parse_args()
    parents = {r["Archive path"]: r["SHA-256"] for r in table(HOME / "Green14-route23-stage1.tsv")
               if r["Case"] in ("42", "43", "44", "45")}
    require(len(parents) == 4, "expected four Stage 1 reductions")
    audited = local(parents)
    landed = upstream(parents) if args.online else False
    if not (audited and landed):
        print("Hold publication")
        return 2
    print("Ready for live checker, conflict and final submission review")
    return 0


if __name__ == "__main__":
    sys.exit(main())
