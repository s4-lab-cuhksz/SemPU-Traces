"""Check the archived U59 exports and their one-based event references."""
from collections import Counter
from pathlib import Path
import csv
import gzip
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def verify(folder):
    run = json.loads((folder / "waves.json").read_bytes())
    lengths = {}
    for path in folder.rglob("*.jsonl.gz"):
        with gzip.open(path, "rb") as stream:
            count = 0
            for count, row in enumerate(stream, 1):
                json.loads(row)
            lengths[path.relative_to(folder).as_posix()] = count

    def check(file, number):
        if not 1 <= int(number) <= lengths[file]:
            raise ValueError(f"{folder.name}/{file}: invalid line {number}")

    items = {}
    root = run["root_file"]
    check(root, run["root_complete_line"])
    for wave in run["waves"]:
        for key in ("root_plan_line", "root_join_line", "root_receipt_line"):
            if key in wave:
                check(root, wave[key])
        for item in wave["items"]:
            if item["item"] in items or item["end_line"] < item["start_line"]:
                raise ValueError(f"Invalid item in {folder.name}")
            items[item["item"]] = item
            check(item["file"], item["start_line"])
            check(item["file"], item["end_line"])
    counts = Counter()
    with (folder / "requests.csv").open(encoding="utf-8", newline="") as fp:
        for row in csv.DictReader(fp):
            entry = items[row["item"]]
            for key in ("request_line", "response_line"):
                check(run["request_event_file"], row[key])
            if row["item_usage_line"]:
                check(entry["file"], row["item_usage_line"])
            counts[row["item"]] += 1
    if counts != {key: value["requests"] for key, value in items.items()}:
        raise ValueError(f"{folder.name}: request totals differ")
    print(f"{folder.name}: {len(run['waves'])} waves, {len(items)} items, {sum(counts.values())} requests")


if __name__ == "__main__":
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Invalid export: {name}")
    examples = sorted(ROOT.glob("*/waves.json"))
    if len(examples) != 3:
        raise ValueError("Expected three example runs")
    for index in examples:
        verify(index.parent)
