# Multi-wave execution traces

For further examples, see the [multi-wave catalog](https://github.com/s4-lab-cuhksz/SemPU-Traces/blob/main/MULTIWAVE.md) in [SemPU-Traces](https://github.com/s4-lab-cuhksz/SemPU-Traces). Each ZIP links the parent run to its item events and includes a manifest for verifying the recorded execution.

These three U59 runs passed the public and strict checks. Each wave begins when its first item starts and ends when the main agent joins the items. The diagrams show scheduling order. The timelines show when requests from different items were in flight at the same time.

| Run | Items per wave | API checks | Verifier checks | Peak concurrent items | Overlap |
| --- | --- | --- | --- | --- | --- |
| [Native · MP05 · Qwen3.8-Max](native-mp05-qwen38-max/) | 3 → 2 | 21/21 | 32/32 | 3 | 109.4 s |
| [Native · MP16 · DeepSeek V4 Pro](native-mp16-deepseek-v4-pro/) | 3 → 3 | 21/21 | 32/32 | 3 | 87.6 s |
| [Codex CLI + SP · MP05 · DeepSeek V4 Pro](codex-mp05-deepseek-v4-pro/) | 4 → 4 → 4 → 4 | 21/21 | 32/32 | 2 | 178.9 s |

Overlap counts each interval with at least two distinct items making model requests once, regardless of how many requests overlap. It includes time in transit and waiting for a response. Measuring speedup would require a matched serial run.

## MP05 · Native runtime

The first wave extracts contacts from groups and mail and computes shared calendar time. After the first Join, the main agent issues two more items to implement ranking and the runner. The runner finishes first. Integrated validation follows the second Join.

[Wave index](native-mp05-qwen38-max/waves.json) · [Item requests](native-mp05-qwen38-max/requests.csv) · [Event log](native-mp05-qwen38-max/trace.jsonl.gz)

![Two waves of contact extraction, ranking, and runner implementation](native-mp05-qwen38-max/dag.svg)

## MP16 · Native runtime

The first wave parses signatures, parameter documentation, and inheritance. The second wave implements the document aggregator, runner, and report generator concurrently. Generating the report still depends on the completed manifest.

This archived run used `spawn_subtasks`. Its task timeline excludes 720.55 seconds of audited infrastructure waits. The event log retains the original timestamps.

[Wave index](native-mp16-deepseek-v4-pro/waves.json) · [Item requests](native-mp16-deepseek-v4-pro/requests.csv) · [Event log](native-mp16-deepseek-v4-pro/trace.jsonl.gz)

![Two waves of API documentation work](native-mp16-deepseek-v4-pro/dag.svg)

## MP05 · Codex CLI adapter

The first wave implements four components. Later waves revisit the same scopes to check contracts, repair the runner, and update loading and reporting. The four waves contain 16 item executions. The two MP05 traces illustrate different decompositions with different models and runtimes.

[Wave index](codex-mp05-deepseek-v4-pro/waves.json) · [Item requests](codex-mp05-deepseek-v4-pro/requests.csv) · [Main session](codex-mp05-deepseek-v4-pro/trace.jsonl.gz) · [Item sessions](codex-mp05-deepseek-v4-pro/items/) · [Gateway events](codex-mp05-deepseek-v4-pro/gateway.jsonl.gz)

![Four waves of contact ranking implementation, verification, and repair](codex-mp05-deepseek-v4-pro/dag.svg)

## Inspect a run

To verify the three exported runs, execute `python verify.py` from this directory.
These files preserve the original exports for the [SemPU examples](https://github.com/s4-lab-cuhksz/SemPU/tree/main/examples/traces/u59/).
The indexed ZIPs use a different export format. Use the event files alongside
their own wave indexes when following line numbers.

Open a run directory and load its first item with Python 3.

```python
import gzip
import json
from itertools import islice
from pathlib import Path

run = json.loads(Path("waves.json").read_text(encoding="utf-8"))
item = run["waves"][0]["items"][0]
with gzip.open(item["file"], "rt", encoding="utf-8") as events:
    for line in islice(events, item["start_line"] - 1, item["end_line"]):
        event = json.loads(line)
        print(event.get("event", event.get("type")))
```

- `waves.json` identifies each item, its assignment, its active range, and the Join receipt in the root log. Line numbers start at 1. Times are seconds since the root task started.
- `requests.csv` lists item requests. In native runs, the request and response lines refer to the shared `trace.jsonl.gz`. In the Codex run, they refer to the task-specific `gateway.jsonl.gz`. The usage line refers to the child's own file. The gateway log includes main-agent requests as well.
- Native events retain request IDs. In the Codex run, a unique match on input, output, and cached tokens within one second of settlement connects each usage event to a gateway request. The request ID connects dispatch to settlement. Start at each child's indexed line to skip its inherited history.
- The exports preserve event order. Native logs replace the installation directory with `/runtime/`. Codex logs omit host settings, environment and developer instructions, and provider response identifiers. Gateway records contain only this run's dispatch and settlement metadata. The diagrams use green for implementation, purple for verification, and orange for repairs.
