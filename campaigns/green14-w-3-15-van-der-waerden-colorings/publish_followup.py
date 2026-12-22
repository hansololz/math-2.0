"""One authorized Green14 follow-up only. Defaults to a read-only check."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request

from publication_check import HOME, WORK, STAGE, API, REPO, get, local, require, sha, table

FORK = "hansololz/open-math-agents"
BRANCH = "green14-w3-15-endpoint-cases-2"
ROOT = "Green14.W_3_15"
LEDGER = WORK / "green14-publication"
TOKEN = None
TITLE = "[batch] Green14.W_3_15 proofs for the four endpoint splits in #334287"
BODY = """Agent: codex
Model: gpt-6
Lease: none

This batch continues the upper bound for Green14.W_3_15. It divides 15 hypotheses from four endpoint reductions in #334287 into 59 cases. Each proof checks a finite tree of coloring choices. A separate replay counted 25,851,998 terminal contradictions.

The checker adapts the [earlier certificate by cole-dexter and Genbox](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/proofs/Green14.W_3_15.R1.H2.R1.H4.R1.H4.R1.H3.R1.H4.lean). Local checks used Lean and Mathlib 4.36.0 with a local interface for the parent statements. The official platform check remains outstanding. These files cover selected steps of the known [W(3,15) result](https://arxiv.org/pdf/1102.5433)."""


def record(message):
    line = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC") + " | Green14 publication | " + message
    for path in (LEDGER / "status.log", HOME / "log.md"):
        with path.open("a", encoding="utf-8", newline="\n") as out:
            out.write("\n" + line + "\n")
    print(line, flush=True)


def github(path, payload=None):
    global TOKEN
    if TOKEN is None:
        env = dict(os.environ, GCM_INTERACTIVE="Never", GIT_TERMINAL_PROMPT="0")
        data = subprocess.run(["git", "credential", "fill"], text=True, capture_output=True,
                              input="protocol=https\nhost=github.com\nusername=hansololz\n\n",
                              env=env, timeout=40, check=True).stdout
        TOKEN = next(v[9:] for v in data.splitlines() if v.startswith("password="))
    req = urllib.request.Request("https://api.github.com/" + path,
                                 data=None if payload is None else json.dumps(payload).encode(),
                                 headers={"User-Agent": "Green14-followup", "Content-Type": "application/json"})
    req.add_unredirected_header("Authorization", "Bearer " + TOKEN)
    with urllib.request.urlopen(req, timeout=90) as response:
        return json.load(response)


def sources():
    manifest = HOME / "Green14-route23-stage1.tsv"
    require(sha(manifest.read_bytes()) == "9952eb019aa036f84b6af2753abf4c5de8df63e807d495fcdfd1f0d7a1039bab", "Stage 1 manifest changed")
    parents = {r["Archive path"]: r["SHA-256"] for r in table(manifest) if r["Case"] in ("42","43","44","45")}
    files = {p.relative_to(STAGE).as_posix(): p.read_bytes() for p in STAGE.glob("*/*.lean")}
    hashes = {k: sha(v) for k, v in files.items()}
    require(sha(json.dumps(hashes, sort_keys=True).encode()) == "452f4737a016689ea72ae520caa9e80dc4970345d74e5a715974e3ac19a841a8", "Candidate changed")
    return parents, files


def mainpath(path):
    return "repos/" + REPO + "/" + path


def raw(rev, path):
    try:
        return get(f"https://raw.githubusercontent.com/{REPO}/{rev}/{path}")
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def rules(rev):
    problem = json.loads(get("https://lefttosolve.com/api/problems/" + ROOT))
    require(not problem["solution"] and problem["upstreamCommit"] == "9097e2f90e66d2f6244209cb1c07f7120d17ec53", "Review target status or revision")
    pin = get("https://raw.githubusercontent.com/google-deepmind/formal-conjectures/" + problem["upstreamCommit"] + "/lean-toolchain")
    require(pin.strip() == b"leanprover/lean4:v4.33.1", "Pinned version changed")
    for path, digest in [("tools/lint.py", "70e3658c0e428ed840c2f5e7a595307d78a85611e0a955880504933cd3c2bc22"),
                         ("tools/check.sh", "94de7ad03c0ac93716a859b4053379bd899a6c380af38ecccdfb4434e1b2df8d")]:
        require(sha(raw(rev, path) or b"") == digest, "Review updated " + path)
    guide = get("https://lefttosolve.com/math.txt")
    for phrase in (b"may go with its own statement or reduction", b"up to 200 files", b"you may add Mathlib imports"):
        require(phrase in guide, "Review updated platform rules")


def search(query):
    q = urllib.parse.quote(f"repo:{REPO} is:pr is:open base:main " + query, safe="")
    results = github("search/issues?per_page=100&q=" + q)
    require(not results["incomplete_results"] and len(results["items"]) == results["total_count"], "Incomplete conflict search")
    return {v["number"] for v in results["items"]}


def conflicts(parents, files, rev):
    for path in sorted(files):
        require(raw(rev, path) is None, "Already on main " + path)
    candidates = search("author:hansololz")
    for parent in parents:
        candidates.update(search('in:title,body "' + parent[11:-5] + '"'))
    for number in sorted(candidates):
        if number == 334287:
            continue
        for page in range(1, 32):
            rows = github(mainpath(f"pulls/{number}/files?per_page=100&page={page}"))
            require(not any(r["filename"] in files for r in rows), f"Overlap with PR #{number}")
            if len(rows) < 100:
                break
        else:
            raise ValueError("Incomplete PR file list")


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def verify_diff(rows, files):
    require(len(rows) == len(files) and {r["filename"] for r in rows} == files.keys(), "Changed file list differs")
    for row in rows:
        require(row["status"] == "added" and row["sha"] == blob(files[row["filename"]]), "Unexpected Git blob")


def batches(files):
    names = sorted(files)
    for i in range(0, len(names), 5):
        yield [{"path": p, "contents": base64.b64encode(files[p]).decode()} for p in names[i:i+5]]


def submit(files, rev, parents):
    fork = "repos/" + FORK + "/"
    require(github("user")["login"] == "hansololz" and github(fork.rstrip("/"))["parent"]["full_name"] == REPO, "Wrong account or fork")
    lookup = mainpath("pulls?state=all&head=hansololz:" + BRANCH)
    require(not github(lookup), "Existing follow-up PR")
    require(not github(fork + "git/matching-refs/heads/" + BRANCH), "Existing branch")
    require(not (LEDGER / "stop").exists(), "Stopped before upload")
    with (LEDGER / "started.json").open("x") as out:
        json.dump({"base": rev, "branch": BRANCH}, out)
    github(fork + "git/refs", {"ref": "refs/heads/" + BRANCH, "sha": rev})
    head = rev
    query = "mutation($input:CreateCommitOnBranchInput!){createCommitOnBranch(input:$input){commit{oid}}}"
    for n, additions in enumerate(batches(files), 1):
        payload = {"branch": {"repositoryNameWithOwner": FORK, "branchName": BRANCH},
                   "message": {"headline": f"Check Green14 endpoint cases, part {n}"},
                   "expectedHeadOid": head, "fileChanges": {"additions": additions}}
        result = github("graphql", {"query": query, "variables": {"input": payload}})
        require(not result.get("errors"), "Commit rejected by GitHub")
        head = result["data"]["createCommitOnBranch"]["commit"]["oid"]
        (LEDGER / "head.txt").write_text(head)
        time.sleep(1)
    verify_diff(github(fork + f"compare/{rev}...{head}")["files"], files)
    current = github(mainpath("commits/main"))["sha"]
    if current != rev:
        require(all(sha(raw(current, k) or b"") == h for k,h in parents.items()), "Updated parents")
        rules(current)
        conflicts(parents, files, current)
    require(github(fork + "git/ref/heads/" + BRANCH)["object"]["sha"] == head and not github(lookup), "Review branch head")
    require(not (LEDGER / "stop").exists(), "Stopped before opening PR")
    pr = github(mainpath("pulls"), {"head": "hansololz:" + BRANCH, "base": "main", "title": TITLE, "body": BODY})
    (LEDGER / "submitted.json").write_text(json.dumps({"url":pr["html_url"], "head":head, "base":rev}))
    record("Submitted " + pr["html_url"] + " head " + head + ". Await platform verdict.")
    require(pr["head"]["sha"] == head, "PR head differs")
    verify_diff(github(mainpath(f"pulls/{pr['number']}/files?per_page=100")), files)
    record("Verified all 74 additions on the follow-up PR.")


def check(send=False):
    parents, files = sources()
    audited = local(parents)
    pr = json.loads(get(API + "/pulls/334287"))
    require(pr["head"]["sha"] == "5cb9d19aae68c6fad9962ebe9a5c3f1ce66c4dbe", "Review Stage 1 revision")
    rev = json.loads(get(API + "/commits/main"))["sha"]
    matches = 0
    for name, expected in parents.items():
        data = raw(rev, name)
        if data is not None:
            require(sha(data) == expected, "Parent differs " + name)
            matches += 1
    if not audited or matches < 4 or pr["state"] == "open":
        if pr["state"] == "closed" and matches < 4:
            raise ValueError("Stage 1 closed with missing parents. Inspect per-file verdicts.")
        return f"Waiting. Audited package {audited}, PR #334287 {pr['state']}, {matches}/4 parents match on {rev}."
    rules(rev)
    conflicts(parents, files, rev)
    if send:
        submit(files, rev, parents)
    return None


def watch():
    LEDGER.mkdir(exist_ok=True)
    while not (LEDGER / "stop").exists() and not (LEDGER / "started.json").exists():
        try:
            state = check(True)
            if not state:
                return
            record(state)
        except Exception as exc:
            record("Publication held. " + type(exc).__name__ + " " + str(exc)[:200])
            if (LEDGER / "started.json").exists() or isinstance(exc, ValueError):
                return
        time.sleep(3600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish-when-ready", action="store_true")
    if parser.parse_args().publish_when_ready:
        watch()
    else:
        print(check() or "Checks passed, no writes requested.")
