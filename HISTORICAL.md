# Earlier experiments with semantic items

[Browse all cohorts](COHORTS.md) · [Download the historical index](historical-runs.csv) · [All runs](index.csv)

The 881 runs in this supplement come from 63 additional native experiment directories. They include early SemServe experiments that predate the current SemPU implementation. Each run has a recorded parent, real child model activity, a terminal event for every child and the parent, and matching item IDs in the return to the parent. The legacy tool names include `spawn_subtasks`, `choose_execution_mode` and `choose_execution_mode_v2`.

## Where to start

These examples have complete request pairs, a completed parent and successful Join receipts. Widths count distinct items. The peak counts distinct items with model requests outstanding at the same time. Overlap is the time with at least two such items, counted once regardless of the number of active items.

| Run | Study arm | Wave widths | Peak | Overlap per wave (s) |
| --- | --- | ---: | ---: | ---: |
| [artifact_trust_recovery](traces/native/20261023-longhorizon-multifrontier2-design/artifact_trust_recovery-fea533a130.zip) | inherited_context_offer | 3 / 3 | 3 | 451.58 / 59.55 |
| [access_plane_reconciliation](traces/native/20261023-longhorizon-multifrontier2-design/access_plane_reconciliation-21665d6a70.zip) | inherited_context_offer | 3 / 3 | 3 | 218.89 / 45.98 |
| [migration_control_plane](traces/native/20261022-deepseek-v4pro-complexlong8-structuredcontext-ab/migration_control_plane-e5659c492b.zip) | compact_offer | 3 / 3 | 3 | 58.30 / 45.31 |
| [supply_chain_assurance](traces/native/20261022-deepseek-v4pro-complexlong8-compactoffer-vs-nooffer/supply_chain_assurance-ea522d5b30.zip) | compact_offer | 3 / 3 | 3 | 40.59 / 35.74 |
| [tenant_rollout_reconciler](traces/native/20261025-vba-and-harbor/tenant_rollout_reconciler-e6b083ca5d.zip) | deepseek__deepseek-v4-pro-0813 | 3 / 2 | 3 | 35.03 / 27.67 |
| [pilot600-0111](traces/native/20261016-pilot600-v1-3/pilot600-0111-a46e0a3f1c.zip) | offer / attempt-001 | 20 | 20 | 24.09 |
| [pilot600-0569](traces/native/20261016-pilot600-v1-3/pilot600-0569-d5027b15e6.zip) | offer / attempt-001 | 12 | 12 | 24.91 |
| [pilot600-0023](traces/native/20261016-pilot600-v1-3/pilot600-0023-b18c0518b9.zip) | offer / attempt-001 | 6 / 1 | 6 | 36.29 / 0.00 |

## Coverage

| Study | Runs | With overlapping requests | Multi-wave |
| --- | ---: | ---: | ---: |
| Pilot workload | 365 | 255 | 102 |
| Runtime experiment | 208 | 208 | 8 |
| Teacher workload | 187 | 171 | 0 |
| Control-policy study | 66 | 64 | 9 |
| KV reclamation study | 26 | 26 | 11 |
| Runtime microbenchmark | 18 | 18 | 0 |
| Forced-policy study | 11 | 11 | 0 |
| **Total** | **881** | **753** | **130** |

- 824 runs had at least two distinct items in a wave. Of those, 753 show overlapping child model requests and 71 show no observed overlap. In another 57 runs, every wave had one child.
- 122 of the 130 multi-wave runs show overlap in at least one wave. In 63 of those 122 runs, the parent completed and all Join receipts succeeded. The full supplement contains 630 runs with overlap, a completed parent and successful Joins. These are lifecycle outcomes. No new grading was performed.
- The study labels group historical workload and policy experiments by source directory. Control-policy studies include mock, mixed or simulated Offer settings. Forced-policy studies include forced acceptance or forced Offer settings. Keep them separate in analyses of autonomous decisions. The `arm` field is a directory label. The on/off labels in KV studies concern KV management. Consult the recorded control events for the policy used in a specific run.

## Finding distinct inputs

The index has 499 distinct root instructions after whitespace normalization. Of those, 479 do not occur in the 1,224 previously indexed native runs. Inputs with different wording can describe the same task, and a generic instruction can be shared by different workspaces. The comparison excludes the Codex CLI and DeepSeek Harness sessions because their input schemas differ.

To find one example per new instruction, filter `prior_native_input = 0` and `representative = 1`. The representative favors more waves, then longer observed overlap, then lexical order. To find new inputs with simultaneous child requests, filter `prior_native_input = 0` and `peak_active_items >= 2` before deduplicating by `input_sha256`. This gives 383 distinct instructions. Keep all attempts for analyses of success rates.

## Timing and verification

`overlap.py` pairs `model_request` and `model_response` by inference request ID within each child. It sweeps monotonic nanosecond timestamps within each wave. Parent calls are excluded. Concurrent requests may include queueing, network waits and inference. This measure cannot establish simultaneous GPU execution or a speedup over serial execution.

Four runs have unmatched request events. Their reported overlap uses only complete pairs and is a lower bound. Filter `unmatched_events = 0` for complete request timing. `source_archive` distinguishes the 853 direct logs from the 28 additional logs recovered from TAR archives. All records use the [archive format and integrity checks](README.md#read-a-run).

```sh
python overlap.py traces/native/20261016-pilot600-v1-3/pilot600-0111-a46e0a3f1c.zip
python verify.py --task pilot600-0111
```
