"""Recompute model-request overlap from one native execution archive."""
import argparse
import hashlib
import json
from collections import Counter, defaultdict, deque
from zipfile import ZipFile


def measure(manifest, events):
    """Count different items with requests in flight, summed over waves."""
    intervals = []
    unmatched = matched = peak = duration_ns = 0
    for wave in manifest["timeline"]:
        edges = []
        for child in wave["items"]:
            pending = defaultdict(deque)
            for event in events[child["start"]:child["end"] - 1]:
                if event.get("task_id") != child["task_id"]:
                    continue
                kind = event["event"]
                if kind not in ("model_request", "model_response"):
                    continue
                req = event.get("inference_request_id")
                time_ns = event.get("monotonic_ns")
                if not req or time_ns is None:
                    unmatched += 1
                elif kind == "model_request":
                    pending[req].append(time_ns)
                elif not pending[req]:
                    unmatched += 1
                else:
                    start = pending[req].popleft()
                    if time_ns <= start:
                        unmatched += 2
                        continue
                    matched += 1
                    branch = child["branch_id"]
                    edges.extend([(start, 1, branch), (time_ns, -1, branch)])
            unmatched += sum(map(len, pending.values()))
        active = Counter()
        last = None
        wave_ns = wave_peak = 0
        for when, delta, branch in sorted(edges):
            busy = sum(n > 0 for n in active.values())
            if last is not None and busy >= 2:
                wave_ns += when - last
            wave_peak = max(wave_peak, busy)
            active[branch] += delta
            last = when
        intervals.append(dict(peak=wave_peak, overlap_ms=round(wave_ns / 1e6, 3)))
        duration_ns += wave_ns
        peak = max(peak, wave_peak)
    task = events[manifest["root"]["start"] - 1].get("task", "")
    input_hash = hashlib.sha256(" ".join(task.split()).encode("utf8")).hexdigest()
    return dict(matched_child_requests=matched, unmatched_events=unmatched,
                peak_active_items=peak, overlap_ms=round(duration_ns / 1e6, 3),
                input_sha256=input_hash, per_wave=intervals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    args = parser.parse_args()
    with ZipFile(args.archive) as archive:
        manifest = json.loads(archive.read("manifest.json"))
        if manifest["runtime"] != "native":
            parser.error("Use a native runtime ZIP.")
        events = list(map(json.loads, archive.open("trace.jsonl")))
    print(json.dumps(measure(manifest, events), indent=2))
