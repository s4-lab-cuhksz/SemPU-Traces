# SemPU execution traces

[SemPU](https://github.com/s4-lab-cuhksz/SemPU) discovers work that can run concurrently and issues semantic items in waves. This archive follows the parent and its children through real runs of the native runtime and two host integrations.

**[Browse experiments](COHORTS.md)** · **[Find multi-wave examples](MULTIWAVE.md)** · **[Run index](index.csv)** · **[Source matches](sources.csv)**

| Runtime | Runs | Waves | Child executions | Multi-wave runs |
| --- | ---: | ---: | ---: | ---: |
| [Native runtime family](traces/native/) | 2,105 | 2,465 | 7,095 | 360 |
| [Codex CLI + SP](traces/codex/) | 332 | 539 | 1,299 | 132 |
| [DeepSeek Harness + SP](traces/deepseek-harness/) | 396 | 396 | 792 | 0 |
| **Total** | **2,833** | **3,400** | **9,186** | **492** |

Each ZIP represents one recorded run. The same task can occur across models, versions, trials and retries. The archive covers 326 experiment directories and contains 3,675,589 JSONL records. These counts describe the archive. For benchmark scores use the designated evaluation cohorts and their original denominators.

### Earlier workloads and branch overlap

The [historical run guide](HISTORICAL.md) links 881 additional native runs from earlier task, training-data and controller experiments. The [detailed index](historical-runs.csv) separates study types and lists child request overlap, execution widths, Join outcomes and task-input hashes. Use the study and arm columns to distinguish mock or forced policy experiments from other workloads.

## Desktop comparisons

The [DeepSeek Harness Desktop v0.2.9 comparison](comparisons/dsh-desktop-v0.2.9/)
pairs plugin-off and plugin-on runs for C031 and C049. These two cases were
selected for strict-pass gains from a four-task experiment. The comparison
documents the provider routes, initial workspaces, grades and request costs.
Run `python -B comparisons/dsh-desktop-v0.2.9/verify.py` to check both pairs offline.
The four comparison ZIPs are separate from the indexed runs above.

## Three runs to explore

The [annotated U59 examples](examples/u59/) include the original event streams,
item request indexes, diagrams and a Python walkthrough. These exports show
three of the indexed runs in a second format. They do not add to the run count.

| Run | Items in successive waves | Trace | Annotated diagram |
| --- | --- | --- | --- |
| Native · Qwen3.8-Max · MP05 | 3 → 2 | [ZIP](traces/native/N-QW/MP05.zip) | [DAG](examples/u59/native-mp05-qwen38-max) |
| Native · DeepSeek V4 Pro · MP16 | 3 → 3 | [ZIP](traces/native/N-DS/MP16.zip) | [DAG](examples/u59/native-mp16-deepseek-v4-pro) |
| Codex CLI · DeepSeek V4 Pro · MP05 | 4 → 4 → 4 → 4 | [ZIP](traces/codex/C-DS/MP05.zip) | [DAG](examples/u59/codex-mp05-deepseek-v4-pro) |

## Selection and interpretation

A run qualifies when the retained logs identify a parent, at least one issued child, model activity in each child, and terminal events for all of them. Each event stream retains the original record order. We exclude proposed-only frontiers, sessions with missing children or unresolved lifecycles, and duplicate root logs. Completed, failed and cancelled runs remain available for diagnosis.

- **Branching.** 2,768 runs issued at least two children in a wave. In 65 runs every wave had a single child. Use `max_width >= 2` to select the first group. Establish request overlap separately from timestamps.
- **Join.** A native record includes the parent tool receipt and its per-item IDs. A Codex CLI record links child threads to the parent Join receipt. DeepSeek Harness links each child through its catalog and Offer decision. A close record confirms a settled Join for 285 runs. The remaining 111 have complete session logs and an unconfirmed final Join.
- **Outcome.** `terminal` is the parent runtime state. `join` records integration evidence. `strict` and the API case counts come from separate grading metadata when available. Blank cells mean unavailable. A runtime failure can coexist with a passing grade on the files the run produced.

## Read a run

Open the ZIP directly. Python 3.10 or later with the standard library suffices. Treat model-generated code and tool outputs as untrusted data.

```python
import json
from zipfile import ZipFile

with ZipFile("traces/native/N-DS/MP16.zip") as archive:
    manifest = json.loads(archive.read("manifest.json"))
    parent = [json.loads(line) for line in archive.open("trace.jsonl")]
    for wave in manifest["timeline"]:
        receipt = parent[wave["receipt"] - 1]
        print(wave["plan"], len(wave["items"]), receipt["tool"], wave["join_status"])
        for item in wave["items"]:
            print(item["scope"], item["start"], item["end"], item["status"])
```

Every ZIP has a `manifest.json` and `trace.jsonl`. All manifest line references are **one-based** within the referenced member. The manifest lists member event counts and SHA-256 hashes, the root interval and the ordered waves. It also records the digest of the original native trace, Codex parent session or DeepSeek Harness source. DeepSeek Harness uses the source archive for `D-QW` and `D-QW-lean`, and the compressed root session bytes for `D-SP-*`.

| Runtime | Where to find item events | How to follow an issued wave |
| --- | --- | --- |
| Native | Parent and item events interleave in `trace.jsonl`. | Filter by `task_id` or `scope_id` inside the interval. Follow `receipt` to the parent tool result and match branch IDs. |
| Codex CLI | Each child has an `items/NN.jsonl` session. | Use the manifest start and end to skip inherited history when counting child activity. Match the thread ID in `branch_outcomes`. `gateway.jsonl` provides filtered dispatch and settlement records where available. |
| DeepSeek Harness | Separate root and child session logs retain event times and sequence numbers. | Follow `issue`, `catalog` and `decision_result`. `receipts.jsonl` holds available delivery, adoption and close records. Receipt record numbers refer to that file. |

## Sources and handling

The archive combines experiment logs retained on the host with data from [xi474/benchmark](https://github.com/xi474/benchmark/tree/a3bf2797d14598a9f046789c2ed7f49d108cc519) and [horacezoe/CodexAndDSH-](https://github.com/horacezoe/CodexAndDSH-/tree/725a19117140d96864488fd35633f7932aeb785b). [sources.csv](sources.csv) links 329 runs to specific Git blobs. Matches cover the original native event stream, the complete set of Codex session digests, or the source DeepSeek Harness archive, as indicated by `match`. Other runs use local experiment records. Historical cohort names preserve the experiment ID. Filename suffixes distinguish attempts.

The short tags N-DS, N-QW, N-GLM, N-GLM-batch and N-GPT identify selected native U59 runs. C-DS, C-QW and C-GLM identify selected Codex CLI U59 runs. D-QW and D-QW-lean identify separate DeepSeek Harness experiments. The archive-v31 and archive-v51cfg directories contain distinct archived runs after deduplication. Filter by cohort when comparing configurations.

The release preserves the full sequence of retained runtime events with sensitive fields removed. Environment dumps, credential fields, private reasoning payloads and host-specific metadata have been filtered. Some events retain a placeholder. Source packet captures, separate grader files and hidden tests are excluded. Some upstream repositories require separate access. To download a filtered trace directly from this archive, open the [run index](index.csv) and follow the file path in the `path` column.

### Additional host integration runs

The [experiment directory](COHORTS.md) lists 139 Codex runs in `C-SP-001` through `C-SP-015` and 337 DeepSeek Harness runs in `D-SP-001` through `D-SP-060`. These 476 runs cover 56 distinct task IDs. The directory codes distinguish the original experiment groups, including retries and diagnostic configurations. Model names are the identifiers recorded by each harness. No grades are attached to these runs.

These ZIPs retain event order, parent and child links, model activity and structured receipt fields. They omit prompts, generated text and raw tool output. Each ZIP uses its own aliases for provider response IDs, message and call IDs, response entries and semantic item labels. Session IDs and source digests support duplicate detection. The [multi-wave table](MULTIWAVE.md#additional-codex-runs) lists the 66 additional Codex runs with multiple waves.

## Integrity checks

```sh
python verify.py --task MP05
python verify.py --jobs 4
python examples/u59/verify.py
python comparisons/dsh-desktop-v0.2.9/verify.py
```

The verifier checks archive and member hashes, JSONL event counts, parent and child boundaries, model activity and runtime-specific receipt links. A full check also verifies index coverage and unique root streams. It runs locally without model calls or task execution.

## Contributors

[xi474](https://github.com/xi474) maintains the archive. [Haotian Zhu (@horacezoe)](https://github.com/horacezoe) contributed the additional Codex and DeepSeek Harness runs and their indexes.

## License

Copyright 2026 SemPU Authors

| Material | Terms |
| --- | --- |
| [Verification](verify.py), [overlap analysis](overlap.py) and supplementary verification scripts | [Apache License 2.0](LICENSE) |
| Original trace data, annotations and indexes that the SemPU Authors can license | [CC BY 4.0](DATA_LICENSE.md) |
| Third-party content within a run | The original terms apply. Check [source matches](sources.csv) and the [data license](DATA_LICENSE.md) before reuse. |

To credit the data, cite **SemPU Authors, SemPU-Traces (2026)**, link to [this repository](https://github.com/s4-lab-cuhksz/SemPU-Traces) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and indicate any changes.
