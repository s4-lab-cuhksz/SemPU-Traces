"""Validate integrity and the links from parent events to each recorded child."""
import argparse
import csv
import hashlib
import io
import json
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from overlap import measure

ROOT = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def check_run(row):
    path = row["path"]
    try:
        raw = (ROOT / path).read_bytes()
        require(len(raw) == int(row["bytes"]), "archive size")
        require(digest(raw) == row["sha256"], "archive hash")
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            m = json.loads(z.read("manifest.json"))
            keys = ["manifest.json", *m["members"]]
            require(sorted(keys) == sorted(z.namelist()), "member names")
            require(m["schema"] == 1, "unknown schema")
            for key in ("task", "runtime", "cohort", "waves", "items", "model"):
                require(str(m[key]) == row[key], key)
            require(row["terminal"] == m["root"]["status"], "root status")
            require(max(len(w["items"]) for w in m["timeline"]) == int(row["max_width"]), "width")
            require(sum(x["events"] for x in m["members"].values()) == int(row["events"]), "event count")
            for key in ("strict", "api", "api_total"):
                grade = (m.get("grade") or {}).get(key)
                require(row[key] == ("" if grade is None else str(grade)), key)
            require(len(m["timeline"]) == m["waves"] > 0, "wave count")
            require(sum(len(w["items"]) for w in m["timeline"]) == m["items"] > 0, "item count")
            streams = {}
            for name, spec in m["members"].items():
                data = z.read(name)
                require(digest(data) == spec["sha256"], name)
                events = [json.loads(line) for line in data.splitlines()]
                require(len(events) == spec["events"] > 0, name)
                streams[name] = events
        main = streams["trace.jsonl"]
        root = m["root"]
        rt = m["runtime"]
        children = [item for wave in m["timeline"] for item in wave["items"]]
        if rt == "native":
            if "history" in row:
                metrics = measure(m, main)
                for key in ("matched_child_requests", "unmatched_events", "peak_active_items",
                            "overlap_ms", "input_sha256"):
                    require(str(metrics[key]) == row["history"][key], key)
            require(all(e["sequence"] == n for n, e in enumerate(main, 1)), "sequence")
            starts = [e["task_id"] for e in main if e["event"] == "task_started"]
            require(sorted(starts) == sorted(t["task_id"] for t in [root, *children]), "task IDs")
        else:
            expected = sorted(x["file"] for x in children)
            require(expected == sorted(k for k in streams if k.startswith("items/")), "child files")
        for t in [root, *children]:
            events = streams[t.get("file", "trace.jsonl")]
            require(1 <= t["start"] < t["end"] <= len(events), "event boundaries")
            start = events[t["start"] - 1]
            end = events[t["end"] - 1]
            if rt == "native":
                require(start["task_id"] == t["task_id"] == end["task_id"], "child ID")
                require(start["event"] == "task_started" and end["event"] == t["status"], "terminal")
                require(start["branch_id"] == t["branch_id"] and start["scope_id"] == t["scope"], "scope")
                count = sum(e["event"] == "model_response" and e.get("task_id") == t["task_id"]
                            for e in events[t["start"]:t["end"]])
            elif rt == "codex":
                meta = events[0]["payload"]
                require(meta["id"] == t["id"], "session ID")
                if t is not root:
                    require(meta["parent_thread_id"] == root["id"], "parent ID")
                require(start["payload"]["type"] == "task_started" and
                        end["payload"]["type"] == t["status"], "turn")
                count = sum(e["type"] == "token_usage_record" for e in events[t["start"]:t["end"]])
            elif rt == "deepseek-harness":
                require(events[0]["id"] == t["id"], "session ID")
                if t is not root:
                    require(events[0]["parentSession"] == root["id"], "parent ID")
                    require(main[t["catalog"] - 1]["data"]["childId"] == t["id"], "child registration")
                    if "receipt_record" in t:
                        receipt = streams["receipts.jsonl"][t["receipt_record"] - 1]["data"]
                        require(receipt["childId"] == t["id"], "delivery")
                        if "adoption_record" in t:
                            adoption = streams["receipts.jsonl"][t["adoption_record"] - 1]["data"]
                            require(receipt["receiptId"] == adoption["receiptId"], "adoption")
                require(start["type"] == "turn/start" and end["type"] == "turn/end", "turn")
                require(end["data"]["reason"]["kind"] == t["status"], "terminal")
                count = sum(e["type"] == "assistant/message" for e in events)
            else:
                raise ValueError("unsupported runtime")
            require(count == t["responses"] > 0, "model records")
        for w in m["timeline"]:
            if rt == "native":
                r = main[w["receipt"] - 1]
                require(r["event"] == "tool_result" and r["tool"] == w["tool"], "join tool")
                require(r["result"]["status"] == w["join_status"], "join status")
                require({a["id"] for a in r["result"]["subtasks"]} ==
                        {a["branch_id"] for a in w["items"]}, "join branches")
                require(all(x["end"] < w["receipt"] < root["end"] for x in w["items"]), "join order")
            elif rt == "codex":
                result = json.loads(main[w["receipt"] - 1]["payload"]["output"])
                require(result["join_receipt"] and result["runtime_forked"] == len(w["items"]), "join receipt")
                require(sorted(x["thread_id"] for x in result["branch_outcomes"]) ==
                        sorted(x["id"] for x in w["items"]), "join threads")
            else:
                decision = main[w["issue"] - 1]["data"]
                result = main[w["decision_result"] - 1]["data"]["message"]
                require(decision["name"] == "sp_decide_offer" and decision["callId"] ==
                        result["toolCallId"], "offer decision")
        return m["members"]["trace.jsonl"]["sha256"]
    except Exception as error:
        raise ValueError(f"{path} failed verification ({error})") from error


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", help="only check matching task names")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    with (ROOT / "index.csv").open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if not args.task or r["task"] == args.task]
    require(rows, "empty selection")
    with (ROOT / "historical-runs.csv").open(encoding="utf-8", newline="") as f:
        history = list(csv.DictReader(f))
    index = {r["path"]: r for r in rows}
    for record in history:
        if args.task and record["task"] != args.task:
            continue
        entry = index[record["path"]]
        require(entry["runtime"] == "native" and "history" not in entry, "historical entry")
        for key in ("task", "cohort", "model", "waves", "items", "terminal"):
            require(record[key] == entry[key], "historical " + key)
        entry["history"] = record
    if not args.task:
        paths = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "traces").glob("*/*/*.zip"))
        require(paths == sorted(r["path"] for r in rows), "unindexed or missing ZIP")
        with (ROOT / "sources.csv").open(encoding="utf-8", newline="") as f:
            source_paths = sorted(r["path"] for r in csv.DictReader(f))
        require(source_paths == sorted(r["path"] for r in rows if r["source"] == "github"),
                "source coverage")
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        hashes = set(pool.map(check_run, rows))
    require(len(hashes) == len(rows), "duplicate root trace")
    print(f"Verified {len(rows)} archives, {sum(int(r['items']) for r in rows)} child executions.")
