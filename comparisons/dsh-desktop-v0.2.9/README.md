# SemPU v0.2.9 on DeepSeek Harness Desktop

On 23 December 2026, C031 and C049 went from a strict failure with SemPU disabled to a strict pass with SemPU enabled. These are the two gains selected from a four-task comparison. MP24 and MS14 failed strict grading in both arms. The table describes the selected pairs only.

| Task | A · disabled | B · v0.2.9 | API cases A → B | All checks A → B | Task E2E (s) A → B | Token cost (CNY) A → B |
|---|---|---|---:|---:|---:|---:|
| [C031 · Interactive Bash terminal](C031/comparison.csv) | [Trace A](C031/A-off.zip) | [Trace B](C031/B-on.zip) | 7/9 → 9/9 | 11/13 → 13/13 | 920.847 → 656.099 | 1.2668 → 1.4460 |
| [C049 · AFAB pipeline training](C049/comparison.csv) | [Trace A](C049/A-off.zip) | [Trace B](C049/B-on.zip) | 3/8 → 8/8 | 7/12 → 12/12 | 202.808 → 169.087 | 0.2936 → 0.4890 |

## Run conditions

Each pair used the Windows DeepSeek Harness desktop host 0.2.2-rc.1, DeepSeek V4 Pro with thinking disabled, the standard agent preset, default approval policy, the same task prompt and byte-identical initial files. Each arm ran once per task, with up to three tasks in flight. A used the DeepSeek account route. B used Ofox, which returned `deepseek/deepseek-v4-pro-0813`. Routing, service latency and cache state may contribute to the differences.

B enabled independent H3A frontier discovery and speculative execution. The host required planning after an eligible Offer. The value predictor was disabled. No item plan or DAG was supplied. Each enabled run contains a plugin manifest. Compare it with the [v0.2.9 build manifest](https://github.com/s4-lab-cuhksz/SemPU/blob/main/adapters/deepseek-harness/desktop-plugin/package-manifest.json).

Both tasks passed the public check in both arms during post-run grading. The same offline Linux grader evaluated each frozen submission after the desktop host exited. The Windows agent's public check on C031 B encountered a missing `termios` module. The archive keeps those tool results alongside the Linux grading receipt.

## Follow the waves

| Task | Wave | Items | Peak concurrent items | Overlap (s) | Join | Published versions equal to final files |
|---|---:|---|---:|---:|---|---:|
| C031 | 1 | key-sequences, pty-integration | 2 | 26.204 | success | 1/2 |
| C031 | 2 | key-sequences, pty-integration, session-config | 3 | 4.842 | success | 2/3 |
| C049 | 1 | batch-gradients, integration, pipeline-schedule | 3 | 6.724 | success | 3/3 |

Overlap counts the union of intervals when requests for at least two different items in a wave were in flight. On C031 the second wave repeated the earlier key-sequences file and the parent's session-config file. The parent edited integration.py again after the second Join. On C049 all three published files survived unchanged.

- C031 has [61 B requests alongside 85 A requests](C031/requests.csv) and [the tool timeline](C031/tools.csv).
- C049 has [38 B requests alongside 24 A requests](C049/requests.csv) and [the tool timeline](C049/tools.csv).

Task E2E runs from the first model request to the end of the last, including intervening tools and waits. It excludes process startup and subsequent grading. The table uses common reference rates of CNY 0.15 per million cache-hit input tokens, 4.50 per million uncached input tokens and 13.50 per million output tokens. All 208 measured requests returned usage. B's provider records also contain one auxiliary request per task outside the desktop comparison. The archive includes the Ofox rate snapshot for separate cost estimates.

## Inspect and verify

Each ZIP contains the ordered desktop session, model and tool timelines, host and grading records, public-check receipts, initial hashes and frozen submission. B also includes handshake and shadow events, per-wave controller records, Fork plans, item events, Join receipts, plugin configuration and provider usage. Control and shadow internals are limited to what the host recorded.

The export retains assembled model replies, tool calls and results. It omits credentials, desktop system instructions, local environment and skill listings, duplicated stream fragments, provider replay state, hidden tests and grader implementations. User-specific paths and local endpoints are redacted.

Run `python -B verify.py` from this directory with Python 3.10 or later. Verification uses only the standard library and makes no network calls. It checks the [C031 manifest](C031/SHA256SUMS), [C049 manifest](C049/SHA256SUMS), inner ZIP hashes, task pairing, tool receipts, request accounting, overlap, published files, frozen submissions and recorded scores. It does not invoke a model or rerun the hidden grader.

## Provenance

These pairs record runs with the [SemPU desktop plugin](https://github.com/s4-lab-cuhksz/SemPU/tree/main/adapters/deepseek-harness/desktop-plugin) at version 0.2.9.
The ZIPs, CSVs, checksums and offline verifier retain their original bytes.
See the [data terms](../../DATA_LICENSE.md) for third-party materials.
