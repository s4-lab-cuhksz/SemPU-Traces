# Experiment directory

[Archive guide](README.md) · [Run index](index.csv) · [Multi-wave runs](MULTIWAVE.md)

Each link opens a directory of per-run ZIP files. The same task can appear under different models, configurations or independent attempts. Counts include recorded failure paths. The [run index](index.csv) preserves the original model labels and distinguishes terminal and Join status.

## Native SemPU

| Cohort | Model | Runs | Multi-wave | Waves | Items |
| --- | --- | ---: | ---: | ---: | ---: |
| [N-DS](traces/native/N-DS/) | DeepSeek V4 Pro | 54 | 11 | 65 | 166 |
| [N-GLM](traces/native/N-GLM/) | GLM-5.3 | 13 | 1 | 14 | 33 |
| [N-GLM-batch](traces/native/N-GLM-batch/) | GLM-5.3 | 22 | 2 | 24 | 58 |
| [N-GPT](traces/native/N-GPT/) | GPT-5.4-mini | 35 | 1 | 36 | 83 |
| [N-QW](traces/native/N-QW/) | Qwen3.8-Max | 38 | 7 | 45 | 103 |
| [20261003-semserve-react-e2e](traces/native/20261003-semserve-react-e2e/) | Qwen3-32B | 2 | 0 | 2 | 4 |
| [20261003-teacher-execution](traces/native/20261003-teacher-execution/) | DeepSeek V4 Pro, Qwen3-32B | 126 | 0 | 126 | 253 |
| [20261004-deepseek-offer-control](traces/native/20261004-deepseek-offer-control/) | DeepSeek V4 Pro | 10 | 0 | 10 | 60 |
| [20261004-dependency-100](traces/native/20261004-dependency-100/) | DeepSeek V4 Pro | 20 | 0 | 20 | 50 |
| [20261004-dependency-pilot](traces/native/20261004-dependency-pilot/) | DeepSeek V4 Pro | 9 | 0 | 9 | 20 |
| [20261004-offer-retest](traces/native/20261004-offer-retest/) | DeepSeek V4 Pro | 12 | 0 | 12 | 72 |
| [20261004-qwen32b-complex](traces/native/20261004-qwen32b-complex/) | Qwen3-32B | 1 | 0 | 1 | 5 |
| [20261004-runtime-delivery](traces/native/20261004-runtime-delivery/) | DeepSeek V4 Pro | 3 | 0 | 3 | 23 |
| [20261005-dependency-100-audit](traces/native/20261005-dependency-100-audit/) | DeepSeek V4 Pro | 5 | 0 | 5 | 14 |
| [20261005-dependency-100-continued](traces/native/20261005-dependency-100-continued/) | DeepSeek V4 Pro | 27 | 0 | 27 | 70 |
| [20261008-parallel-control-v2](traces/native/20261008-parallel-control-v2/) | Qwen3-32B | 1 | 0 | 1 | 2 |
| [20261009-workload-deepseek](traces/native/20261009-workload-deepseek/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [20261009-workload-qwen](traces/native/20261009-workload-qwen/) | Qwen3-32B:sft | 3 | 0 | 3 | 6 |
| [20261009-workload-rerun](traces/native/20261009-workload-rerun/) | Qwen3-32B:epoch2 | 2 | 0 | 2 | 4 |
| [20261010-mlp-binary-pilot600](traces/native/20261010-mlp-binary-pilot600/) | DeepSeek V4 Pro | 7 | 0 | 7 | 26 |
| [20261013-mlp-qwen32b](traces/native/20261013-mlp-qwen32b/) | Qwen3-32B | 4 | 0 | 4 | 12 |
| [20261013-mlp1024-delivery](traces/native/20261013-mlp1024-delivery/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261013-mlp1024-workload](traces/native/20261013-mlp1024-workload/) | DeepSeek V4 Pro | 2 | 0 | 2 | 6 |
| [20261014-mockmlp-deepseek](traces/native/20261014-mockmlp-deepseek/) | DeepSeek V4 Pro | 3 | 0 | 3 | 9 |
| [20261014-mockmlp-qwen8b32b](traces/native/20261014-mockmlp-qwen8b32b/) | Qwen3-32B, Qwen3-8B | 6 | 0 | 6 | 18 |
| [20261014-no-offer-qwen](traces/native/20261014-no-offer-qwen/) | Qwen3-32B, Qwen3-8B | 7 | 0 | 7 | 21 |
| [20261014-qwen32b-concurrency](traces/native/20261014-qwen32b-concurrency/) | Qwen3-32B | 9 | 0 | 9 | 27 |
| [20261014-qwen32b-telemetry](traces/native/20261014-qwen32b-telemetry/) | Qwen3-32B | 9 | 0 | 9 | 27 |
| [20261016-memory-qwen32b-earlyoffer-controlled](traces/native/20261016-memory-qwen32b-earlyoffer-controlled/) | DeepSeek V4 Pro | 2 | 0 | 2 | 7 |
| [20261016-memory-qwen32b-offer](traces/native/20261016-memory-qwen32b-offer/) | DeepSeek V4 Pro | 2 | 0 | 2 | 6 |
| [20261016-pilot600-v1](traces/native/20261016-pilot600-v1/) | DeepSeek V4 Pro | 14 | 5 | 19 | 57 |
| [20261016-pilot600-v1-2](traces/native/20261016-pilot600-v1-2/) | DeepSeek V4 Pro | 7 | 3 | 10 | 26 |
| [20261016-pilot600-v1-3](traces/native/20261016-pilot600-v1-3/) | DeepSeek V4 Pro | 323 | 88 | 411 | 1717 |
| [20261017-extended-pilot-v2](traces/native/20261017-extended-pilot-v2/) | DeepSeek V4 Pro | 14 | 6 | 20 | 72 |
| [20261017-qwen32b-runtime](traces/native/20261017-qwen32b-runtime/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261017-qwen8b-qwen32b](traces/native/20261017-qwen8b-qwen32b/) | Qwen3-32B | 3 | 0 | 3 | 9 |
| [20261018-offer-response](traces/native/20261018-offer-response/) | DeepSeek V4 Pro | 9 | 0 | 9 | 25 |
| [20261018-optional-offer](traces/native/20261018-optional-offer/) | DeepSeek V4 Pro | 6 | 0 | 6 | 18 |
| [20261018-optional-offer-expanded](traces/native/20261018-optional-offer-expanded/) | DeepSeek V4 Pro | 7 | 0 | 7 | 21 |
| [20261018-qwen32b-hybridknowledge-12](traces/native/20261018-qwen32b-hybridknowledge-12/) | DeepSeek V4 Pro | 5 | 0 | 5 | 15 |
| [20261018-qwen32b-hybridknowledge-31](traces/native/20261018-qwen32b-hybridknowledge-31/) | DeepSeek V4 Pro | 12 | 0 | 12 | 36 |
| [20261018-qwen32b-knowledgev2-31](traces/native/20261018-qwen32b-knowledgev2-31/) | DeepSeek V4 Pro | 8 | 0 | 8 | 24 |
| [20261018-qwen4b-sft-vs-base](traces/native/20261018-qwen4b-sft-vs-base/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261018-qwen8b-hybrid](traces/native/20261018-qwen8b-hybrid/) | DeepSeek V4 Pro | 5 | 0 | 5 | 14 |
| [20261018-v4-offer-qwen8b-offer](traces/native/20261018-v4-offer-qwen8b-offer/) | DeepSeek V4 Pro | 5 | 0 | 5 | 14 |
| [20261019-boundary-v4-v5](traces/native/20261019-boundary-v4-v5/) | DeepSeek V4 Pro | 12 | 0 | 12 | 36 |
| [20261019-parallel-v3-v4](traces/native/20261019-parallel-v3-v4/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [20261019-parallel-v4](traces/native/20261019-parallel-v4/) | DeepSeek V4 Pro | 8 | 0 | 8 | 22 |
| [20261020-deepseek-ppt24-frontier](traces/native/20261020-deepseek-ppt24-frontier/) | DeepSeek V4 Pro | 14 | 0 | 14 | 38 |
| [20261020-deepseek-ppt24-state](traces/native/20261020-deepseek-ppt24-state/) | DeepSeek V4 Pro | 14 | 0 | 14 | 38 |
| [20261020-deepseek-v41flash-ppt24](traces/native/20261020-deepseek-v41flash-ppt24/) | deepseek-flash | 2 | 0 | 2 | 6 |
| [20261021-deepseek-v4pro-12-knowledgeab](traces/native/20261021-deepseek-v4pro-12-knowledgeab/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261021-deepseek-v4pro-complexagent4-mockofferab](traces/native/20261021-deepseek-v4pro-complexagent4-mockofferab/) | DeepSeek V4 Pro | 4 | 0 | 4 | 12 |
| [20261021-deepseek-v4pro-complexagent4-mockofferab-v2](traces/native/20261021-deepseek-v4pro-complexagent4-mockofferab-v2/) | DeepSeek V4 Pro | 5 | 0 | 5 | 15 |
| [20261021-deepseek-v4pro-complexagent4-mockofferab-v3-16k](traces/native/20261021-deepseek-v4pro-complexagent4-mockofferab-v3-16k/) | DeepSeek V4 Pro | 5 | 0 | 5 | 15 |
| [20261021-deepseek-v4pro-multistage4-mockvsreal](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/) | DeepSeek V4 Pro | 8 | 8 | 16 | 48 |
| [20261021-deepseek-v4pro-reasoning4-mockoffer-ablation](traces/native/20261021-deepseek-v4pro-reasoning4-mockoffer-ablation/) | DeepSeek V4 Pro | 4 | 0 | 4 | 12 |
| [20261022-deepseek-v4pro-complexlong8-compactoffer-vs-nooffer](traces/native/20261022-deepseek-v4pro-complexlong8-compactoffer-vs-nooffer/) | DeepSeek V4 Pro | 8 | 1 | 9 | 27 |
| [20261022-deepseek-v4pro-complexlong8-structuredcontext-ab](traces/native/20261022-deepseek-v4pro-complexlong8-structuredcontext-ab/) | DeepSeek V4 Pro | 23 | 1 | 24 | 72 |
| [20261022-deepseek-v4pro-subtaskpromptcompact-ab](traces/native/20261022-deepseek-v4pro-subtaskpromptcompact-ab/) | DeepSeek V4 Pro | 8 | 0 | 8 | 24 |
| [20261023-deepparallel-linux-longtool](traces/native/20261023-deepparallel-linux-longtool/) | DeepSeek V4 Pro | 3 | 0 | 3 | 9 |
| [20261023-longhorizon-multifrontier2-design](traces/native/20261023-longhorizon-multifrontier2-design/) | DeepSeek V4 Pro | 5 | 2 | 7 | 21 |
| [20261023-qwen32b-unplannedlong4-smoke](traces/native/20261023-qwen32b-unplannedlong4-smoke/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261024-ofox-multibackend5-mockoffer](traces/native/20261024-ofox-multibackend5-mockoffer/) | DeepSeek V4 Pro 0813, deepseek/deepseek-v4.1-flash, google/gemini-2.5-pro | 13 | 1 | 14 | 37 |
| [20261024-swebench-sympy14248-taskformatab](traces/native/20261024-swebench-sympy14248-taskformatab/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261025-vba-and-harbor](traces/native/20261025-vba-and-harbor/) | DeepSeek V4 Pro 0813, deepseek/deepseek-v4.1-flash | 8 | 4 | 12 | 32 |
| [20261027-c1-c4-async-memory-2x2](traces/native/20261027-c1-c4-async-memory-2x2/) | DeepSeek V4 Pro 0813 | 5 | 0 | 5 | 15 |
| [20261027-c1-c4-full18](traces/native/20261027-c1-c4-full18/) | DeepSeek V4 Pro 0813 | 20 | 3 | 23 | 68 |
| [20261027-hs-abcd-top2-contract-ownership-fix1](traces/native/20261027-hs-abcd-top2-contract-ownership-fix1/) | DeepSeek V4 Pro 0813 | 10 | 1 | 11 | 33 |
| [20261027-hs-abcd-top2-full](traces/native/20261027-hs-abcd-top2-full/) | DeepSeek V4 Pro 0813 | 8 | 1 | 9 | 27 |
| [20261027-v8-full18-offer-only](traces/native/20261027-v8-full18-offer-only/) | DeepSeek V4 Pro 0813 | 15 | 2 | 17 | 50 |
| [20261027-v8-remote-qwen32-handshake](traces/native/20261027-v8-remote-qwen32-handshake/) | DeepSeek V4 Pro 0813 | 1 | 0 | 1 | 3 |
| [20261028-c4-flash-vs-pro-original14](traces/native/20261028-c4-flash-vs-pro-original14/) | DeepSeek V4 Pro 0813 | 18 | 3 | 21 | 60 |
| [20261028-fork-only-prefix-expand4](traces/native/20261028-fork-only-prefix-expand4/) | DeepSeek V4 Pro 0813 | 1 | 0 | 1 | 3 |
| [20261028-fork-only-prefix-two-tasks](traces/native/20261028-fork-only-prefix-two-tasks/) | DeepSeek V4 Pro 0813 | 2 | 0 | 2 | 6 |
| [20261028-original-prefix-rollback4](traces/native/20261028-original-prefix-rollback4/) | DeepSeek V4 Pro 0813 | 4 | 0 | 4 | 11 |
| [20261028-prefix-vs-original14-paired-r2](traces/native/20261028-prefix-vs-original14-paired-r2/) | DeepSeek V4 Pro 0813 | 43 | 6 | 49 | 142 |
| [20261028-speculative-v1-vs-pro-c4-original14](traces/native/20261028-speculative-v1-vs-pro-c4-original14/) | DeepSeek V4 Pro | 25 | 4 | 29 | 84 |
| [20261028-stable-prefix-A-two-tasks](traces/native/20261028-stable-prefix-A-two-tasks/) | DeepSeek V4 Pro 0813 | 1 | 0 | 1 | 3 |
| [20261029-api-five-turn-guard-live-v1](traces/native/20261029-api-five-turn-guard-live-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261029-first-task-cross-loop-child-guard-v2](traces/native/20261029-first-task-cross-loop-child-guard-v2/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261029-first-task-narration-compression-v3](traces/native/20261029-first-task-narration-compression-v3/) | DeepSeek V4 Pro | 1 | 1 | 2 | 2 |
| [20261029-mixed15-spec-v4-narration-compression](traces/native/20261029-mixed15-spec-v4-narration-compression/) | DeepSeek V4 Pro | 7 | 0 | 7 | 21 |
| [20261029-mixed16-extension-v3-speculative-v1](traces/native/20261029-mixed16-extension-v3-speculative-v1/) | DeepSeek V4 Pro | 3 | 0 | 3 | 8 |
| [20261029-mixed16-full-recovery-benchmark-v1](traces/native/20261029-mixed16-full-recovery-benchmark-v1/) | DeepSeek V4 Pro | 9 | 1 | 10 | 23 |
| [20261029-mixed16-remaining11-five-turn-v1](traces/native/20261029-mixed16-remaining11-five-turn-v1/) | DeepSeek V4 Pro | 7 | 1 | 8 | 18 |
| [20261029-mixed16-seven-output-guard-v1](traces/native/20261029-mixed16-seven-output-guard-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 4 |
| [20261029-report-gate-v1-two-task-retest](traces/native/20261029-report-gate-v1-two-task-retest/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261029-storage-tiering-spec-v4-compression-v3-1](traces/native/20261029-storage-tiering-spec-v4-compression-v3-1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 2 |
| [20261029-validation-progress-four-retest-v1](traces/native/20261029-validation-progress-four-retest-v1/) | DeepSeek V4 Pro | 2 | 1 | 3 | 6 |
| [20261030-a2-problem14-retest-v1](traces/native/20261030-a2-problem14-retest-v1/) | DeepSeek V4 Pro | 11 | 2 | 13 | 32 |
| [20261030-a2-validation-feedback-three-v1](traces/native/20261030-a2-validation-feedback-three-v1/) | DeepSeek V4 Pro | 3 | 0 | 3 | 7 |
| [20261030-mixed16-pass2-completion-v1](traces/native/20261030-mixed16-pass2-completion-v1/) | DeepSeek V4 Pro | 7 | 1 | 8 | 21 |
| [20261030-native-edit-linux-three-v1](traces/native/20261030-native-edit-linux-three-v1/) | DeepSeek V4 Pro | 4 | 0 | 4 | 11 |
| [20261030-original-runtime-linux16-baseline-v1](traces/native/20261030-original-runtime-linux16-baseline-v1/) | DeepSeek V4 Pro | 9 | 0 | 9 | 25 |
| [20261030-p0-codex-closure-v2](traces/native/20261030-p0-codex-closure-v2/) | DeepSeek V4 Pro | 7 | 1 | 8 | 21 |
| [20261030-p0-codex-closure-v3](traces/native/20261030-p0-codex-closure-v3/) | DeepSeek V4 Pro | 12 | 3 | 15 | 34 |
| [20261030-p0-minimal-ab-pass2-v1](traces/native/20261030-p0-minimal-ab-pass2-v1/) | DeepSeek V4 Pro | 26 | 3 | 29 | 64 |
| [20261030-public-failed5-unchanged-retest-v1](traces/native/20261030-public-failed5-unchanged-retest-v1/) | DeepSeek V4 Pro | 4 | 0 | 4 | 12 |
| [20261031-baseline-v2-paired-three-repeat-v1](traces/native/20261031-baseline-v2-paired-three-repeat-v1/) | DeepSeek V4 Pro | 3 | 0 | 3 | 9 |
| [20261031-common-strict4-baseline-v2-ab-v1](traces/native/20261031-common-strict4-baseline-v2-ab-v1/) | DeepSeek V4 Pro | 6 | 2 | 8 | 18 |
| [20261031-frontier-control-fixedknowledge-ab-r2-v1](traces/native/20261031-frontier-control-fixedknowledge-ab-r2-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 5 |
| [20261031-frontier-control-repair-three-v1](traces/native/20261031-frontier-control-repair-three-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 4 |
| [20261031-selfcheck-v3-three-v1](traces/native/20261031-selfcheck-v3-three-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 4 |
| [20261031-v2-reference-fix-three-v1](traces/native/20261031-v2-reference-fix-three-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261031-v2-serial-selfcheck-streaming-v1](traces/native/20261031-v2-serial-selfcheck-streaming-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261031-visible-contract-completion-three-v1](traces/native/20261031-visible-contract-completion-three-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261031-visible-contract-replay-three-v2](traces/native/20261031-visible-contract-replay-three-v2/) | DeepSeek V4 Pro | 2 | 2 | 4 | 9 |
| [20261101-current-config-payment-tenant-edge-v1](traces/native/20261101-current-config-payment-tenant-edge-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261101-d1-selfcheck-parallel-ab-v1](traces/native/20261101-d1-selfcheck-parallel-ab-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 6 |
| [20261101-d2-medium20-first3-full-v1](traces/native/20261101-d2-medium20-first3-full-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261101-longbranch-frontier-pilot-v1](traces/native/20261101-longbranch-frontier-pilot-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [20261101-medium20-first5-selfcheck-ab-v1](traces/native/20261101-medium20-first5-selfcheck-ab-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 4 |
| [20261101-medium20-first5-selfcheck-ab-v3](traces/native/20261101-medium20-first5-selfcheck-ab-v3/) | DeepSeek V4 Pro | 3 | 2 | 5 | 13 |
| [20261101-opencode-aligned-longbranch-e2e-v1](traces/native/20261101-opencode-aligned-longbranch-e2e-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261101-selfcheck-sdk-deadline-fix-longbranch-v1](traces/native/20261101-selfcheck-sdk-deadline-fix-longbranch-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [20261101-selfcheck-three-new-longbranch-v1](traces/native/20261101-selfcheck-three-new-longbranch-v1/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [20261101-serial-unittest-failed4-retest-v1](traces/native/20261101-serial-unittest-failed4-retest-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261101-serial-unittest-mixed16-v1](traces/native/20261101-serial-unittest-mixed16-v1/) | DeepSeek V4 Pro | 6 | 1 | 7 | 17 |
| [20261102-complex-longbranch3-current-v1](traces/native/20261102-complex-longbranch3-current-v1/) | DeepSeek V4 Pro | 3 | 1 | 4 | 8 |
| [20261103-complex-longbranch7-ab-v1](traces/native/20261103-complex-longbranch7-ab-v1/) | DeepSeek V4 Pro | 7 | 0 | 7 | 19 |
| [20261105-branch-entry-selfcheck-v1](traces/native/20261105-branch-entry-selfcheck-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261105-ofox-qwen38-27b-longbranch3-v1](traces/native/20261105-ofox-qwen38-27b-longbranch3-v1/) | DeepSeek V4 Pro | 3 | 0 | 3 | 9 |
| [20261105-ofox-qwen38-27b-longbranch7-concurrent-v1](traces/native/20261105-ofox-qwen38-27b-longbranch7-concurrent-v1/) | DeepSeek V4 Pro | 7 | 2 | 9 | 19 |
| [20261105-p02-e1-full-two-v1](traces/native/20261105-p02-e1-full-two-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 5 |
| [20261105-p02-serial-online-ab-v1](traces/native/20261105-p02-serial-online-ab-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [20261106-branch-entry-selfcheck-never-strict7-v1](traces/native/20261106-branch-entry-selfcheck-never-strict7-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261106-c4-field-order-full-ab-v1](traces/native/20261106-c4-field-order-full-ab-v1/) | DeepSeek V4 Pro | 6 | 2 | 8 | 21 |
| [20261106-c4-memo-retention-full-ab-v1](traces/native/20261106-c4-memo-retention-full-ab-v1/) | DeepSeek V4 Pro | 6 | 1 | 7 | 17 |
| [20261106-frontier-discovery-first4-v1](traces/native/20261106-frontier-discovery-first4-v1/) | DeepSeek V4 Pro | 3 | 0 | 3 | 8 |
| [20261106-frontier-discovery-repair-ab-v1](traces/native/20261106-frontier-discovery-repair-ab-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 5 |
| [20261106-frontier-iter-f1-online-v1](traces/native/20261106-frontier-iter-f1-online-v1/) | DeepSeek V4 Pro | 4 | 1 | 5 | 10 |
| [20261106-frontier-iter-f2-online-v1](traces/native/20261106-frontier-iter-f2-online-v1/) | DeepSeek V4 Pro | 4 | 1 | 5 | 12 |
| [20261106-frontier-iter-f3-online-v1](traces/native/20261106-frontier-iter-f3-online-v1/) | DeepSeek V4 Pro | 4 | 0 | 4 | 9 |
| [20261106-medium26-current-memo-v1](traces/native/20261106-medium26-current-memo-v1/) | DeepSeek V4 Pro | 22 | 8 | 30 | 72 |
| [20261107-g1-contract-rename-off-ab-v1](traces/native/20261107-g1-contract-rename-off-ab-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261107-g1-contract-rename-one-v1](traces/native/20261107-g1-contract-rename-one-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 4 |
| [20261107-g1-medium26-four-ab-v1](traces/native/20261107-g1-medium26-four-ab-v1/) | DeepSeek V4 Pro | 8 | 2 | 10 | 29 |
| [20261107-g1-missing-frontier-five-v1](traces/native/20261107-g1-missing-frontier-five-v1/) | DeepSeek V4 Pro | 5 | 0 | 5 | 14 |
| [20261107-g1-semantic-review-rename-v1](traces/native/20261107-g1-semantic-review-rename-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 6 |
| [20261108-h1-report-feedback-three-ab-v1](traces/native/20261108-h1-report-feedback-three-ab-v1/) | DeepSeek V4 Pro | 6 | 3 | 9 | 22 |
| [20261108-medium26-current-v5-coverage-v1](traces/native/20261108-medium26-current-v5-coverage-v1/) | DeepSeek V4 Pro | 25 | 8 | 33 | 88 |
| [20261108-medium26-legacy-predictor3-online-ab-v1](traces/native/20261108-medium26-legacy-predictor3-online-ab-v1/) | DeepSeek V4 Pro | 6 | 2 | 8 | 23 |
| [20261109-h2-glm53-medium26-full-v1](traces/native/20261109-h2-glm53-medium26-full-v1/) | GLM-5.3 | 4 | 1 | 5 | 14 |
| [20261109-h2-glm53-medium26-three-parallel-v1](traces/native/20261109-h2-glm53-medium26-three-parallel-v1/) | GLM-5.3 | 3 | 1 | 4 | 11 |
| [20261109-h2-h1-medium26-three-full-ab-v1](traces/native/20261109-h2-h1-medium26-three-full-ab-v1/) | DeepSeek V4 Pro | 7 | 4 | 11 | 28 |
| [20261109-h2-semantic-parallel-one-ab-v1](traces/native/20261109-h2-semantic-parallel-one-ab-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261111-medium30-deepseek-fork-traces-v1](traces/native/20261111-medium30-deepseek-fork-traces-v1/) | DeepSeek V4 Pro | 29 | 0 | 29 | 85 |
| [20261111-mixed16-qwen32b-value-v2-ab-v1](traces/native/20261111-mixed16-qwen32b-value-v2-ab-v1/) | DeepSeek V4 Pro | 16 | 6 | 22 | 54 |
| [20261112-h2-h3-effective-batches-medium26-v1](traces/native/20261112-h2-h3-effective-batches-medium26-v1/) | DeepSeek V4 Pro | 6 | 3 | 9 | 25 |
| [20261112-h3-effective-batches-repeat-medium26-v1](traces/native/20261112-h3-effective-batches-repeat-medium26-v1/) | DeepSeek V4 Pro | 3 | 2 | 5 | 12 |
| [20261112-join-reclamation](traces/native/20261112-join-reclamation/) | Qwen3-Next-80B-A3B-Instruct | 26 | 11 | 37 | 92 |
| [20261112-native-h3-three-e2e-v1](traces/native/20261112-native-h3-three-e2e-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 5 |
| [20261113-h3-budget-interval-ablation-v1](traces/native/20261113-h3-budget-interval-ablation-v1/) | DeepSeek V4 Pro | 11 | 6 | 17 | 46 |
| [20261113-h3a-h2-medium26-holdout-v2](traces/native/20261113-h3a-h2-medium26-holdout-v2/) | DeepSeek V4 Pro | 6 | 1 | 7 | 19 |
| [20261113-h3a-h2-medium26-holdout-v3](traces/native/20261113-h3a-h2-medium26-holdout-v3/) | DeepSeek V4 Pro | 3 | 2 | 5 | 13 |
| [20261113-native-h3-four-batches-e2e-v1](traces/native/20261113-native-h3-four-batches-e2e-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261113-native-h3-half-budget-e2e-v1](traces/native/20261113-native-h3-half-budget-e2e-v1/) | DeepSeek V4 Pro | 1 | 1 | 2 | 5 |
| [20261116-parallel20-module-boundaries-v1](traces/native/20261116-parallel20-module-boundaries-v1/) | DeepSeek V4 Pro | 12 | 0 | 12 | 26 |
| [20261116-parallel20-profiles-current-first10-v1](traces/native/20261116-parallel20-profiles-current-first10-v1/) | DeepSeek V4 Pro | 10 | 0 | 10 | 20 |
| [20261117-qwen-medium26-on-three-v3](traces/native/20261117-qwen-medium26-on-three-v3/) | qwen3.8-flash, qwen4-max | 5 | 5 | 10 | 24 |
| [20261117-qwen38-flash-medium26-value-v2-on-three-v1](traces/native/20261117-qwen38-flash-medium26-value-v2-on-three-v1/) | qwen3.8-flash | 3 | 1 | 4 | 8 |
| [20261118-mixed16-medium26-on-low-off-five-v1](traces/native/20261118-mixed16-medium26-on-low-off-five-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 6 |
| [20261118-mixed16-medium26-on-low-off-five-v2](traces/native/20261118-mixed16-medium26-on-low-off-five-v2/) | DeepSeek V4 Pro | 3 | 1 | 4 | 12 |
| [20261120-medium26-three-current-v1](traces/native/20261120-medium26-three-current-v1/) | DeepSeek V4 Pro | 2 | 1 | 3 | 8 |
| [20261120-upstream59-mp10-current-v1](traces/native/20261120-upstream59-mp10-current-v1/) | DeepSeek V4 Pro | 9 | 7 | 16 | 45 |
| [20261120-upstream59-rest49-current-v1](traces/native/20261120-upstream59-rest49-current-v1/) | DeepSeek V4 Pro | 22 | 9 | 31 | 82 |
| [20261121-v21-cms30-v1](traces/native/20261121-v21-cms30-v1/) | DeepSeek V4 Pro | 28 | 0 | 28 | 56 |
| [20261122-mp5-arm-a](traces/native/20261122-mp5-arm-a/) | DeepSeek V4 Pro | 5 | 1 | 6 | 16 |
| [20261122-mp5-arm-a-r2](traces/native/20261122-mp5-arm-a-r2/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261122-mp5-arm-e-sp-thinklow](traces/native/20261122-mp5-arm-e-sp-thinklow/) | DeepSeek V4 Pro | 4 | 2 | 6 | 14 |
| [20261123-actiii-nearmiss15-v17](traces/native/20261123-actiii-nearmiss15-v17/) | DeepSeek V4 Pro | 4 | 0 | 4 | 8 |
| [20261123-actiii-nearmiss15-v18](traces/native/20261123-actiii-nearmiss15-v18/) | DeepSeek V4 Pro | 3 | 1 | 4 | 12 |
| [20261123-actiii-nearmiss15-v19](traces/native/20261123-actiii-nearmiss15-v19/) | DeepSeek V4 Pro | 3 | 0 | 3 | 9 |
| [20261123-actiii-nearmiss15-v20](traces/native/20261123-actiii-nearmiss15-v20/) | DeepSeek V4 Pro | 2 | 0 | 2 | 6 |
| [20261123-actiii-nearmiss15-v21](traces/native/20261123-actiii-nearmiss15-v21/) | DeepSeek V4 Pro | 4 | 2 | 6 | 17 |
| [20261123-actiii-nearmiss15-v22](traces/native/20261123-actiii-nearmiss15-v22/) | DeepSeek V4 Pro | 1 | 0 | 1 | 3 |
| [20261123-actiii-nearmiss15-v23](traces/native/20261123-actiii-nearmiss15-v23/) | DeepSeek V4 Pro | 10 | 0 | 10 | 20 |
| [20261123-actiii-nearmiss15-v27](traces/native/20261123-actiii-nearmiss15-v27/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [20261123-actiii-nearmiss15-v28](traces/native/20261123-actiii-nearmiss15-v28/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [20261123-actiii-nearmiss15-v29](traces/native/20261123-actiii-nearmiss15-v29/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [20261123-actiii-nearmiss15-v30](traces/native/20261123-actiii-nearmiss15-v30/) | DeepSeek V4 Pro | 4 | 1 | 5 | 13 |
| [20261123-actiii-nearmiss15-v31](traces/native/20261123-actiii-nearmiss15-v31/) | DeepSeek V4 Pro | 11 | 1 | 12 | 26 |
| [20261123-actiii-nearmiss15-v37](traces/native/20261123-actiii-nearmiss15-v37/) | DeepSeek V4 Pro | 6 | 1 | 7 | 18 |
| [20261123-actiii-nearmiss15-v38](traces/native/20261123-actiii-nearmiss15-v38/) | DeepSeek V4 Pro | 17 | 3 | 20 | 50 |
| [20261123-actiii-nearmiss15-v39](traces/native/20261123-actiii-nearmiss15-v39/) | DeepSeek V4 Pro | 9 | 3 | 12 | 30 |
| [20261123-actiii-nearmiss15-v40](traces/native/20261123-actiii-nearmiss15-v40/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [20261123-actiii-nearmiss15-v41](traces/native/20261123-actiii-nearmiss15-v41/) | DeepSeek V4 Pro | 8 | 3 | 11 | 29 |
| [20261123-actiii-nearmiss15-v42](traces/native/20261123-actiii-nearmiss15-v42/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [20261123-actiii-nearmiss15-v45](traces/native/20261123-actiii-nearmiss15-v45/) | DeepSeek V4 Pro | 10 | 1 | 11 | 27 |
| [20261123-actiii-nearmiss15-v46](traces/native/20261123-actiii-nearmiss15-v46/) | DeepSeek V4 Pro | 12 | 2 | 14 | 34 |
| [20261123-actiii-nearmiss15-v47](traces/native/20261123-actiii-nearmiss15-v47/) | DeepSeek V4 Pro | 43 | 5 | 48 | 115 |
| [20261123-actiii-nearmiss15-v48](traces/native/20261123-actiii-nearmiss15-v48/) | DeepSeek V4 Pro | 14 | 1 | 15 | 36 |
| [20261123-actiii-nearmiss15-v51](traces/native/20261123-actiii-nearmiss15-v51/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261123-actiii-nearmiss15-v52](traces/native/20261123-actiii-nearmiss15-v52/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261123-actiii-nearmiss15-v54](traces/native/20261123-actiii-nearmiss15-v54/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261123-actiii-nearmiss15-v55](traces/native/20261123-actiii-nearmiss15-v55/) | Qwen3.8-Max | 8 | 0 | 8 | 16 |
| [20261123-mp5-arm-f-isolated](traces/native/20261123-mp5-arm-f-isolated/) | DeepSeek V4 Pro | 5 | 2 | 7 | 19 |
| [20261126-v55-predictor-repair-v1](traces/native/20261126-v55-predictor-repair-v1/) | Qwen3.8-Max | 3 | 0 | 3 | 7 |
| [20261126-v55-rebuilt-u12-c6-v1](traces/native/20261126-v55-rebuilt-u12-c6-v1/) | Qwen3.8-Max | 11 | 2 | 13 | 31 |
| [20261126-verification-binding-eight-ab-v1](traces/native/20261126-verification-binding-eight-ab-v1/) | Qwen3.8-Max | 6 | 1 | 7 | 15 |
| [20261128-h2-h3a-six-rerun-v1](traces/native/20261128-h2-h3a-six-rerun-v1/) | DeepSeek V4 Pro | 11 | 2 | 13 | 37 |
| [20261129-native-sp-glm53-low-u59-v1](traces/native/20261129-native-sp-glm53-low-u59-v1/) | GLM-5.3 | 20 | 4 | 24 | 59 |
| [20261129-sp-cost-anchor-mp5-online-v1](traces/native/20261129-sp-cost-anchor-mp5-online-v1/) | DeepSeek V4 Pro | 4 | 1 | 5 | 14 |
| [20261129-sp-v2-cost-minimal-six-ab-v1](traces/native/20261129-sp-v2-cost-minimal-six-ab-v1/) | GLM-5.3 | 14 | 3 | 17 | 41 |
| [20261129-sp-v2-report-contract-prefix-eight-online-v1](traces/native/20261129-sp-v2-report-contract-prefix-eight-online-v1/) | GLM-5.3 | 5 | 0 | 5 | 10 |
| [20261129-sp-v2-report-contract-prefix-three-online-v1](traces/native/20261129-sp-v2-report-contract-prefix-three-online-v1/) | GLM-5.3 | 2 | 0 | 2 | 5 |
| [20261129-sp-v2-report-prefix-eleven-full-online-v1](traces/native/20261129-sp-v2-report-prefix-eleven-full-online-v1/) | GLM-5.3 | 7 | 2 | 9 | 26 |
| [20261129-sp-v2-shadow-low-six-ab-v1](traces/native/20261129-sp-v2-shadow-low-six-ab-v1/) | GLM-5.3 | 4 | 1 | 5 | 12 |
| [20261201-native-sp-gpt56luna-medium-u59-v1](traces/native/20261201-native-sp-gpt56luna-medium-u59-v1/) | gpt-5.6-luna | 2 | 0 | 2 | 4 |
| [20261201-native-sp-gpt56luna-medium-u59-v2](traces/native/20261201-native-sp-gpt56luna-medium-u59-v2/) | gpt-5.6-luna | 12 | 0 | 12 | 31 |
| [20261203-native-sp-gpt56luna-medium-u59-v6](traces/native/20261203-native-sp-gpt56luna-medium-u59-v6/) | gpt-5.6-luna | 1 | 0 | 1 | 2 |
| [20261203-native-sp-qwen38max-ofox-off-repair-replay-v1](traces/native/20261203-native-sp-qwen38max-ofox-off-repair-replay-v1/) | qwen/qwen3.8-max | 2 | 0 | 2 | 4 |
| [20261203-native-sp-qwen38max-ofox-off-u59-v2](traces/native/20261203-native-sp-qwen38max-ofox-off-u59-v2/) | qwen/qwen3.8-max | 1 | 0 | 1 | 2 |
| [20261203-native-sp-qwen38max-ofox-off-u59-v3](traces/native/20261203-native-sp-qwen38max-ofox-off-u59-v3/) | qwen/qwen3.8-max | 2 | 1 | 3 | 6 |
| [20261204-native-sp-gpt54mini-medium-u59-recovery39-c4-v1](traces/native/20261204-native-sp-gpt54mini-medium-u59-recovery39-c4-v1/) | GPT-5.4-mini | 3 | 0 | 3 | 7 |
| [20261204-native-sp-gpt54mini-medium-u59-rest51-c4-v1](traces/native/20261204-native-sp-gpt54mini-medium-u59-rest51-c4-v1/) | GPT-5.4-mini | 2 | 0 | 2 | 4 |
| [20261204-native-sp-gpt54mini-medium-u8-c4-v1](traces/native/20261204-native-sp-gpt54mini-medium-u8-c4-v1/) | gpt-5.4-mini-2026-03-17 | 7 | 0 | 7 | 16 |
| [20261207-gaia2-cu-factorial-v1](traces/native/20261207-gaia2-cu-factorial-v1/) | DeepSeek V4 Pro | 13 | 4 | 17 | 48 |
| [20261207-gaia2-cu-no-short-matrix-v1](traces/native/20261207-gaia2-cu-no-short-matrix-v1/) | DeepSeek V4 Pro | 3 | 1 | 4 | 12 |
| [20261207-gaia2-df-no-short-v1](traces/native/20261207-gaia2-df-no-short-v1/) | DeepSeek V4 Pro | 7 | 6 | 13 | 36 |
| [20261208-gaia2-shadow-paired-v1](traces/native/20261208-gaia2-shadow-paired-v1/) | DeepSeek V4 Pro | 15 | 11 | 26 | 71 |
| [archive-20261121-pubfail9-rerun-v1](traces/native/archive-20261121-pubfail9-rerun-v1/) | DeepSeek V4 Pro | 9 | 3 | 12 | 29 |
| [archive-20261121-v21-pilot-v1](traces/native/archive-20261121-v21-pilot-v1/) | DeepSeek V4 Pro | 4 | 0 | 4 | 9 |
| [archive-v31](traces/native/archive-v31/) | DeepSeek V4 Pro | 59 | 6 | 65 | 161 |
| [archive-v51cfg](traces/native/archive-v51cfg/) | DeepSeek V4 Pro | 5 | 0 | 5 | 11 |
| [early-benchmark](traces/native/early-benchmark/) | Qwen3-32B | 10 | 0 | 10 | 50 |

## Codex CLI + SP

| Cohort | Model | Runs | Multi-wave | Waves | Items |
| --- | --- | ---: | ---: | ---: | ---: |
| [C-DS](traces/codex/C-DS/) | DeepSeek V4 Pro | 44 | 17 | 67 | 191 |
| [C-GLM](traces/codex/C-GLM/) | GLM-5.3 | 33 | 9 | 46 | 110 |
| [C-QW](traces/codex/C-QW/) | Qwen3.8-Max | 45 | 27 | 86 | 229 |
| [20261126-longbranch10-codex-sp-ab-v1](traces/codex/20261126-longbranch10-codex-sp-ab-v1/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [20261126-longbranch2-offer-decision-live-v1](traces/codex/20261126-longbranch2-offer-decision-live-v1/) | DeepSeek V4 Pro | 2 | 0 | 2 | 6 |
| [20261127-u59-codex-sp-glm53-low-quota-retry44-v1](traces/codex/20261127-u59-codex-sp-glm53-low-quota-retry44-v1/) | GLM-5.3 | 3 | 2 | 5 | 11 |
| [20261127-u59-codex-sp-glm53-low-v2](traces/codex/20261127-u59-codex-sp-glm53-low-v2/) | GLM-5.3 | 2 | 0 | 2 | 4 |
| [20261128-u2-codex-sp-gpt6luna-infra-pair-retry-v1](traces/codex/20261128-u2-codex-sp-gpt6luna-infra-pair-retry-v1/) | openai/gpt-6-luna | 1 | 0 | 1 | 4 |
| [20261128-u2-codex-sp-gpt6luna-low-ab-v2](traces/codex/20261128-u2-codex-sp-gpt6luna-low-ab-v2/) | openai/gpt-6-luna | 1 | 0 | 1 | 3 |
| [20261128-u2-codex-sp-gpt6luna-stable-retry-v2](traces/codex/20261128-u2-codex-sp-gpt6luna-stable-retry-v2/) | openai/gpt-6-luna | 1 | 1 | 2 | 8 |
| [20261128-u59-codex-sp-gpt61terra-none-paced-v2](traces/codex/20261128-u59-codex-sp-gpt61terra-none-paced-v2/) | openai/gpt-6.1-terra | 28 | 2 | 30 | 102 |
| [20261128-u59-codex-sp-gpt61terra-none-v1](traces/codex/20261128-u59-codex-sp-gpt61terra-none-v1/) | openai/gpt-6.1-terra | 3 | 0 | 3 | 9 |
| [20261128-u6-codex-sp-gpt6luna-none-ab-v1](traces/codex/20261128-u6-codex-sp-gpt6luna-none-ab-v1/) | openai/gpt-6-luna | 1 | 1 | 4 | 12 |
| [20261130-u12-codex-sp-gemini38-flash-high-fault-c3-http3-v1](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-fault-c3-http3-v1/) | google/gemini-3.8-flash | 3 | 0 | 3 | 7 |
| [20261130-u12-codex-sp-gemini38-flash-high-fault-c3-tls-v1](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-fault-c3-tls-v1/) | google/gemini-3.8-flash | 2 | 0 | 2 | 5 |
| [20261130-u12-codex-sp-gemini38-flash-high-fault9-c3-v1](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-fault9-c3-v1/) | google/gemini-3.8-flash | 5 | 1 | 6 | 14 |
| [20261130-u12-codex-sp-gemini38-flash-high-fault9-v1](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-fault9-v1/) | google/gemini-3.8-flash | 2 | 0 | 2 | 5 |
| [20261130-u12-codex-sp-gemini38-flash-high-v1](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-v1/) | google/gemini-3.8-flash | 8 | 4 | 13 | 28 |
| [20261201-u59-codex-sp-gpt56luna-medium-apiyi-v1](traces/codex/20261201-u59-codex-sp-gpt56luna-medium-apiyi-v1/) | gpt-5.6-luna | 5 | 1 | 6 | 14 |
| [20261203-u59-codex-sp-gpt56luna-medium-apiyi-v1](traces/codex/20261203-u59-codex-sp-gpt56luna-medium-apiyi-v1/) | gpt-5.6-luna | 1 | 0 | 1 | 2 |
| [20261203-u59-codex-sp-gpt56luna-medium-apiyi-v3](traces/codex/20261203-u59-codex-sp-gpt56luna-medium-apiyi-v3/) | gpt-5.6-luna | 1 | 1 | 3 | 6 |
| [20261203-u59-codex-sp-gpt56luna-medium-apiyi-v5](traces/codex/20261203-u59-codex-sp-gpt56luna-medium-apiyi-v5/) | gpt-5.6-luna | 1 | 0 | 1 | 2 |
| [C-SP-001](traces/codex/C-SP-001/) | gpt-5.4-mini | 18 | 4 | 23 | 46 |
| [C-SP-002](traces/codex/C-SP-002/) | gpt-5.4-mini | 3 | 0 | 3 | 6 |
| [C-SP-003](traces/codex/C-SP-003/) | gpt-5.4-mini | 1 | 0 | 1 | 2 |
| [C-SP-004](traces/codex/C-SP-004/) | gpt-5.4-mini | 4 | 0 | 4 | 8 |
| [C-SP-005](traces/codex/C-SP-005/) | gpt-5.6-luna | 35 | 19 | 65 | 149 |
| [C-SP-006](traces/codex/C-SP-006/) | gpt-5.6-luna | 12 | 10 | 27 | 56 |
| [C-SP-007](traces/codex/C-SP-007/) | gpt-5.6-luna | 1 | 0 | 1 | 2 |
| [C-SP-008](traces/codex/C-SP-008/) | gpt-5.6-luna | 34 | 17 | 64 | 128 |
| [C-SP-009](traces/codex/C-SP-009/) | gpt-5.6-luna | 11 | 6 | 21 | 42 |
| [C-SP-010](traces/codex/C-SP-010/) | gpt-5.6-luna | 1 | 0 | 1 | 2 |
| [C-SP-011](traces/codex/C-SP-011/) | gpt-5.6-luna | 1 | 0 | 1 | 2 |
| [C-SP-012](traces/codex/C-SP-012/) | gpt-5.6-luna | 1 | 0 | 1 | 2 |
| [C-SP-013](traces/codex/C-SP-013/) | gpt-5.6-luna | 11 | 7 | 29 | 58 |
| [C-SP-014](traces/codex/C-SP-014/) | gpt-5.6-luna | 3 | 2 | 7 | 14 |
| [C-SP-015](traces/codex/C-SP-015/) | gpt-5.6-luna | 3 | 1 | 4 | 8 |

## DeepSeek Harness + SP

| Cohort | Model | Runs | Multi-wave | Waves | Items |
| --- | --- | ---: | ---: | ---: | ---: |
| [D-QW](traces/deepseek-harness/D-QW/) | Qwen3.8-Max | 48 | 0 | 48 | 96 |
| [D-QW-lean](traces/deepseek-harness/D-QW-lean/) | Qwen3.8-Max | 11 | 0 | 11 | 22 |
| [D-SP-001](traces/deepseek-harness/D-SP-001/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-002](traces/deepseek-harness/D-SP-002/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-003](traces/deepseek-harness/D-SP-003/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [D-SP-004](traces/deepseek-harness/D-SP-004/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [D-SP-005](traces/deepseek-harness/D-SP-005/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-006](traces/deepseek-harness/D-SP-006/) | DeepSeek V4 Pro | 5 | 0 | 5 | 10 |
| [D-SP-007](traces/deepseek-harness/D-SP-007/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-008](traces/deepseek-harness/D-SP-008/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-009](traces/deepseek-harness/D-SP-009/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-010](traces/deepseek-harness/D-SP-010/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [D-SP-011](traces/deepseek-harness/D-SP-011/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-012](traces/deepseek-harness/D-SP-012/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-013](traces/deepseek-harness/D-SP-013/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [D-SP-014](traces/deepseek-harness/D-SP-014/) | DeepSeek V4 Pro | 10 | 0 | 10 | 20 |
| [D-SP-015](traces/deepseek-harness/D-SP-015/) | DeepSeek V4 Pro | 5 | 0 | 5 | 10 |
| [D-SP-016](traces/deepseek-harness/D-SP-016/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-017](traces/deepseek-harness/D-SP-017/) | DeepSeek V4 Pro | 6 | 0 | 6 | 12 |
| [D-SP-018](traces/deepseek-harness/D-SP-018/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [D-SP-019](traces/deepseek-harness/D-SP-019/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-020](traces/deepseek-harness/D-SP-020/) | DeepSeek V4 Pro | 15 | 0 | 15 | 30 |
| [D-SP-021](traces/deepseek-harness/D-SP-021/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [D-SP-022](traces/deepseek-harness/D-SP-022/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [D-SP-023](traces/deepseek-harness/D-SP-023/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-024](traces/deepseek-harness/D-SP-024/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [D-SP-025](traces/deepseek-harness/D-SP-025/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-026](traces/deepseek-harness/D-SP-026/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-027](traces/deepseek-harness/D-SP-027/) | DeepSeek V4 Pro | 3 | 0 | 3 | 6 |
| [D-SP-028](traces/deepseek-harness/D-SP-028/) | DeepSeek V4 Pro | 2 | 0 | 2 | 4 |
| [D-SP-029](traces/deepseek-harness/D-SP-029/) | DeepSeek V4 Pro | 5 | 0 | 5 | 10 |
| [D-SP-030](traces/deepseek-harness/D-SP-030/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-031](traces/deepseek-harness/D-SP-031/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-032](traces/deepseek-harness/D-SP-032/) | DeepSeek V4 Pro | 43 | 0 | 43 | 86 |
| [D-SP-033](traces/deepseek-harness/D-SP-033/) | DeepSeek V4 Pro | 1 | 0 | 1 | 2 |
| [D-SP-034](traces/deepseek-harness/D-SP-034/) | Qwen3.8-Max | 2 | 0 | 2 | 4 |
| [D-SP-035](traces/deepseek-harness/D-SP-035/) | Qwen3.8-Max | 3 | 0 | 3 | 6 |
| [D-SP-036](traces/deepseek-harness/D-SP-036/) | Qwen3.8-Max | 5 | 0 | 5 | 10 |
| [D-SP-037](traces/deepseek-harness/D-SP-037/) | Qwen3.8-Max | 3 | 0 | 3 | 6 |
| [D-SP-038](traces/deepseek-harness/D-SP-038/) | Qwen3.8-Max | 3 | 0 | 3 | 6 |
| [D-SP-039](traces/deepseek-harness/D-SP-039/) | Qwen3.8-Max | 6 | 0 | 6 | 12 |
| [D-SP-040](traces/deepseek-harness/D-SP-040/) | Qwen3.8-Max | 23 | 0 | 23 | 46 |
| [D-SP-041](traces/deepseek-harness/D-SP-041/) | Qwen3.8-Max | 19 | 0 | 19 | 38 |
| [D-SP-042](traces/deepseek-harness/D-SP-042/) | Qwen3.8-Max | 8 | 0 | 8 | 16 |
| [D-SP-043](traces/deepseek-harness/D-SP-043/) | Qwen3.8-Max | 10 | 0 | 10 | 20 |
| [D-SP-044](traces/deepseek-harness/D-SP-044/) | Qwen3.8-Max | 9 | 0 | 9 | 18 |
| [D-SP-045](traces/deepseek-harness/D-SP-045/) | Qwen3.8-Max | 10 | 0 | 10 | 20 |
| [D-SP-046](traces/deepseek-harness/D-SP-046/) | Qwen3.8-Max | 1 | 0 | 1 | 2 |
| [D-SP-047](traces/deepseek-harness/D-SP-047/) | Qwen3.8-Max | 1 | 0 | 1 | 2 |
| [D-SP-048](traces/deepseek-harness/D-SP-048/) | Qwen3.8-Max | 19 | 0 | 19 | 38 |
| [D-SP-049](traces/deepseek-harness/D-SP-049/) | Qwen3.8-Max | 11 | 0 | 11 | 22 |
| [D-SP-050](traces/deepseek-harness/D-SP-050/) | Qwen3.8-Max | 10 | 0 | 10 | 20 |
| [D-SP-051](traces/deepseek-harness/D-SP-051/) | Qwen3.8-Max | 13 | 0 | 13 | 26 |
| [D-SP-052](traces/deepseek-harness/D-SP-052/) | Qwen3.8-Max | 1 | 0 | 1 | 2 |
| [D-SP-053](traces/deepseek-harness/D-SP-053/) | Qwen3.8-Max | 10 | 0 | 10 | 20 |
| [D-SP-054](traces/deepseek-harness/D-SP-054/) | Qwen3.8-Max | 5 | 0 | 5 | 10 |
| [D-SP-055](traces/deepseek-harness/D-SP-055/) | Qwen3.8-Max | 3 | 0 | 3 | 6 |
| [D-SP-056](traces/deepseek-harness/D-SP-056/) | Qwen3.8-Max | 3 | 0 | 3 | 6 |
| [D-SP-057](traces/deepseek-harness/D-SP-057/) | Qwen3.8-Max | 15 | 0 | 15 | 30 |
| [D-SP-058](traces/deepseek-harness/D-SP-058/) | Qwen3.8-Max | 2 | 0 | 2 | 4 |
| [D-SP-059](traces/deepseek-harness/D-SP-059/) | Qwen3.8-Max | 10 | 0 | 10 | 20 |
| [D-SP-060](traces/deepseek-harness/D-SP-060/) | Qwen3.8-Max | 2 | 0 | 2 | 4 |
