# Multi-wave runs

[Archive guide](README.md) · [Experiment directory](COHORTS.md) · [Run index](index.csv)

Open a task to download its ZIP. Widths give the number of child executions in each successive wave. Overlap requires timestamp analysis. A dash in the strict column indicates missing grade metadata.

## Native SemPU

| Task | Cohort | Model | Widths | Root terminal | Join | Strict |
| --- | --- | --- | --- | --- | --- | --- |
| [MP01](traces/native/N-DS/MP01.zip) | N-DS | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | Fail |
| [MP01](traces/native/N-QW/MP01.zip) | N-QW | Qwen3.8-Max | 2 → 3 | task_failed | succeeded | Fail |
| [MP02](traces/native/N-DS/MP02.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | Pass |
| [MP04](traces/native/N-GLM/MP04.zip) | N-GLM | GLM-5.3 | 2 → 2 | task_failed | partial/failed | Fail |
| [MP05](traces/native/N-DS/MP05.zip) | N-DS | DeepSeek V4 Pro | 3 → 1 | task_completed | succeeded | Pass |
| [MP05](traces/native/N-QW/MP05.zip) | N-QW | Qwen3.8-Max | 3 → 2 | task_completed | succeeded | Pass |
| [MP06](traces/native/N-QW/MP06.zip) | N-QW | Qwen3.8-Max | 2 → 2 | task_failed | succeeded | Fail |
| [MP08](traces/native/N-GLM-batch/MP08.zip) | N-GLM-batch | GLM-5.3 | 3 → 2 | task_completed | partial/failed | Pass |
| [MP09](traces/native/N-DS/MP09.zip) | N-DS | DeepSeek V4 Pro | 3 → 1 | task_failed | succeeded | Fail |
| [MP09](traces/native/N-QW/MP09.zip) | N-QW | Qwen3.8-Max | 3 → 2 | task_failed | succeeded | Pass |
| [MP12](traces/native/N-DS/MP12.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | Pass |
| [MP13](traces/native/N-DS/MP13.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | Pass |
| [MP13](traces/native/N-GPT/MP13.zip) | N-GPT | GPT-5.4-mini | 3 → 2 | task_failed | partial/failed | Fail |
| [MP13](traces/native/N-QW/MP13.zip) | N-QW | Qwen3.8-Max | 3 → 2 | task_completed | succeeded | Fail |
| [MP15](traces/native/N-DS/MP15.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | Pass |
| [MP16](traces/native/N-DS/MP16.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | Pass |
| [MP20](traces/native/N-DS/MP20.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | Pass |
| [MP22](traces/native/N-DS/MP22.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | Pass |
| [MP26](traces/native/N-DS/MP26.zip) | N-DS | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | Fail |
| [MS14](traces/native/N-QW/MS14.zip) | N-QW | Qwen3.8-Max | 2 → 2 | task_completed | succeeded | Fail |
| [MS23](traces/native/N-GLM-batch/MS23.zip) | N-GLM-batch | GLM-5.3 | 1 → 2 | task_completed | succeeded | Pass |
| [N24](traces/native/N-QW/N24.zip) | N-QW | Qwen3.8-Max | 2 → 2 | task_completed | succeeded | Fail |
| [C008](traces/native/20261203-native-sp-qwen38max-ofox-off-u59-v3/C008-b32bd081e1.zip) | 20261203-native-sp-qwen38max-ofox-off-u59-v3 | qwen/qwen3.8-max | 2 → 2 | task_completed | partial/failed | – |
| [MP01](traces/native/20261123-actiii-nearmiss15-v48/MP01-52ffedeeda.zip) | 20261123-actiii-nearmiss15-v48 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [MP01](traces/native/20261123-mp5-arm-f-isolated/MP01-94101ad74b.zip) | 20261123-mp5-arm-f-isolated | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP01](traces/native/archive-20261121-pubfail9-rerun-v1/MP01-f90a8ad3e4.zip) | archive-20261121-pubfail9-rerun-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [MP03](traces/native/20261123-actiii-nearmiss15-v38/MP03-082c184499.zip) | 20261123-actiii-nearmiss15-v38 | DeepSeek V4 Pro | 3 → 2 | task_failed | partial/failed | – |
| [MP03](traces/native/20261123-actiii-nearmiss15-v39/MP03-27f33ad475.zip) | 20261123-actiii-nearmiss15-v39 | DeepSeek V4 Pro | 3 → 3 | task_failed | partial/failed | – |
| [MP03](traces/native/20261123-actiii-nearmiss15-v45/MP03-9ae4136386.zip) | 20261123-actiii-nearmiss15-v45 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [MP05](traces/native/20261129-sp-v2-cost-minimal-six-ab-v1/MP05-5c092fd4eb.zip) | 20261129-sp-v2-cost-minimal-six-ab-v1 | GLM-5.3 | 3 → 2 | task_completed | partial/failed | – |
| [MP05](traces/native/20261207-gaia2-df-no-short-v1/MP05-ccbe599a9b.zip) | 20261207-gaia2-df-no-short-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP05](traces/native/20261208-gaia2-shadow-paired-v1/MP05-295cafbf1f.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP05](traces/native/20261208-gaia2-shadow-paired-v1/MP05-a2b57dfd5a.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP05](traces/native/archive-v31/MP05-cf6b0598a4.zip) | archive-v31 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP12](traces/native/20261123-actiii-nearmiss15-v47/MP12-98a76a60ae.zip) | 20261123-actiii-nearmiss15-v47 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [MP12](traces/native/20261207-gaia2-df-no-short-v1/MP12-9143d69c71.zip) | 20261207-gaia2-df-no-short-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [MP12](traces/native/20261208-gaia2-shadow-paired-v1/MP12-d3e5c02930.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [MP12](traces/native/20261208-gaia2-shadow-paired-v1/MP12-f287e05755.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [MP12](traces/native/archive-v31/MP12-b205766eb2.zip) | archive-v31 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [MP15](traces/native/archive-v31/MP15-537ba8f152.zip) | archive-v31 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [MP16](traces/native/20261123-actiii-nearmiss15-v47/MP16-75e765b651.zip) | 20261123-actiii-nearmiss15-v47 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [MP16](traces/native/archive-v31/MP16-b28a85fd62.zip) | archive-v31 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP17](traces/native/20261123-actiii-nearmiss15-v47/MP17-9bfcb88364.zip) | 20261123-actiii-nearmiss15-v47 | DeepSeek V4 Pro | 1 → 1 | task_failed | succeeded | – |
| [MP17](traces/native/archive-v31/MP17-be5ea75c05.zip) | archive-v31 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [MP19](traces/native/20261123-actiii-nearmiss15-v41/MP19-80b3906395.zip) | 20261123-actiii-nearmiss15-v41 | DeepSeek V4 Pro | 2 → 3 | task_failed | succeeded | – |
| [MP20](traces/native/20261123-actiii-nearmiss15-v38/MP20-1c8c836d5b.zip) | 20261123-actiii-nearmiss15-v38 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [MP20](traces/native/20261123-actiii-nearmiss15-v41/MP20-bea5c510c4.zip) | 20261123-actiii-nearmiss15-v41 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [MP20](traces/native/20261123-actiii-nearmiss15-v46/MP20-282a212139.zip) | 20261123-actiii-nearmiss15-v46 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [MP20](traces/native/archive-20261121-pubfail9-rerun-v1/MP20-407692be37.zip) | archive-20261121-pubfail9-rerun-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP26](traces/native/20261123-actiii-nearmiss15-v18/MP26-61dd146ae2.zip) | 20261123-actiii-nearmiss15-v18 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [MP26](traces/native/20261123-actiii-nearmiss15-v47/MP26-5096b61210.zip) | 20261123-actiii-nearmiss15-v47 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [MP26](traces/native/20261129-native-sp-glm53-low-u59-v1/MP26-6e71130a49.zip) | 20261129-native-sp-glm53-low-u59-v1 | GLM-5.3 | 2 → 3 | task_completed | succeeded | – |
| [MP26](traces/native/20261207-gaia2-cu-factorial-v1/MP26-adbaa94830.zip) | 20261207-gaia2-cu-factorial-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [MP26](traces/native/20261207-gaia2-df-no-short-v1/MP26-a5b486c629.zip) | 20261207-gaia2-df-no-short-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [MP26](traces/native/20261208-gaia2-shadow-paired-v1/MP26-38d367440b.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [MP26](traces/native/20261208-gaia2-shadow-paired-v1/MP26-c2b2a71c80.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [MP26](traces/native/archive-v31/MP26-342ff8a643.zip) | archive-v31 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [N24](traces/native/20261126-verification-binding-eight-ab-v1/N24-318ab4c704.zip) | 20261126-verification-binding-eight-ab-v1 | Qwen3.8-Max | 2 → 2 | task_failed | succeeded | – |
| [access_plane_reconciliation](traces/native/20261023-longhorizon-multifrontier2-design/access_plane_reconciliation-21665d6a70.zip) | 20261023-longhorizon-multifrontier2-design | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [api_deprecation_campaign_spec_v4](traces/native/20261030-p0-codex-closure-v3/api_deprecation_campaign_spec_v4-23b9e8f5ae.zip) | 20261030-p0-codex-closure-v3 | DeepSeek V4 Pro | 2 → 1 | task_failed | partial/failed | – |
| [api_documentation_merge](traces/native/20261106-medium26-current-memo-v1/api_documentation_merge-3bfabbb3e8.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [api_documentation_merge](traces/native/20261107-g1-medium26-four-ab-v1/api_documentation_merge-922a41551d.zip) | 20261107-g1-medium26-four-ab-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [api_documentation_merge](traces/native/20261108-medium26-current-v5-coverage-v1/api_documentation_merge-53fb9b2c1f.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [api_documentation_merge](traces/native/20261120-upstream59-mp10-current-v1/api_documentation_merge-e21c7f4f8e.zip) | 20261120-upstream59-mp10-current-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [artifact_provenance_release_spec_v4](traces/native/20261030-p0-minimal-ab-pass2-v1/artifact_provenance_release_spec_v4-c28779be00.zip) | 20261030-p0-minimal-ab-pass2-v1 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [artifact_provenance_release_spec_v4](traces/native/20261111-mixed16-qwen32b-value-v2-ab-v1/artifact_provenance_release_spec_v4-f4dace0879.zip) | 20261111-mixed16-qwen32b-value-v2-ab-v1 | DeepSeek V4 Pro | 1 → 3 | task_failed | succeeded | – |
| [artifact_trust_recovery](traces/native/20261023-longhorizon-multifrontier2-design/artifact_trust_recovery-fea533a130.zip) | 20261023-longhorizon-multifrontier2-design | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [backup_restore_certification_spec_v4](traces/native/20261029-mixed16-remaining11-five-turn-v1/backup_restore_certification_spec_v4-407390ca5c.zip) | 20261029-mixed16-remaining11-five-turn-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [backup_restore_certification_spec_v4](traces/native/20261030-p0-minimal-ab-pass2-v1/backup_restore_certification_spec_v4-837b8a0d1b.zip) | 20261030-p0-minimal-ab-pass2-v1 | DeepSeek V4 Pro | 2 → 1 | task_failed | succeeded | – |
| [backup_restore_certification_spec_v4](traces/native/20261031-common-strict4-baseline-v2-ab-v1/backup_restore_certification_spec_v4-1083efd741.zip) | 20261031-common-strict4-baseline-v2-ab-v1 | DeepSeek V4 Pro | 2 → 2 | task_failed | succeeded | – |
| [backup_restore_certification_spec_v4](traces/native/20261031-common-strict4-baseline-v2-ab-v1/backup_restore_certification_spec_v4-d612966c84.zip) | 20261031-common-strict4-baseline-v2-ab-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [backup_restore_certification_spec_v4](traces/native/20261031-selfcheck-v3-three-v1/backup_restore_certification_spec_v4-b730f38359.zip) | 20261031-selfcheck-v3-three-v1 | DeepSeek V4 Pro | 2 → 2 | task_failed | succeeded | – |
| [backup_restore_certification_spec_v4](traces/native/20261111-mixed16-qwen32b-value-v2-ab-v1/backup_restore_certification_spec_v4-579fa5d3a5.zip) | 20261111-mixed16-qwen32b-value-v2-ab-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [batch_scheduler_transition_spec_v4](traces/native/20261030-mixed16-pass2-completion-v1/batch_scheduler_transition_spec_v4-616266fd80.zip) | 20261030-mixed16-pass2-completion-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [batch_scheduler_transition_spec_v4](traces/native/20261031-visible-contract-replay-three-v2/batch_scheduler_transition_spec_v4-a8280b7c5b.zip) | 20261031-visible-contract-replay-three-v2 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [cafeteria_summary](traces/native/20261112-join-reclamation/cafeteria_summary-e2a8c5d0b9.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 2 → 2 | task_failed | partial/failed | – |
| [calendar_cancel_notify](traces/native/20261108-h1-report-feedback-three-ab-v1/calendar_cancel_notify-2cd9a079c6.zip) | 20261108-h1-report-feedback-three-ab-v1 | DeepSeek V4 Pro | 2 → 2 | task_failed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261108-h1-report-feedback-three-ab-v1/calendar_cancel_notify-6f605d4177.zip) | 20261108-h1-report-feedback-three-ab-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261108-medium26-current-v5-coverage-v1/calendar_cancel_notify-dd08c036e2.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261109-h2-h1-medium26-three-full-ab-v1/calendar_cancel_notify-7970d85aa1.zip) | 20261109-h2-h1-medium26-three-full-ab-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261109-h2-h1-medium26-three-full-ab-v1/calendar_cancel_notify-81f74ea862.zip) | 20261109-h2-h1-medium26-three-full-ab-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261120-upstream59-rest49-current-v1/calendar_cancel_notify-73b73bcead.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261123-actiii-nearmiss15-v21/calendar_cancel_notify-a876fc7c05.zip) | 20261123-actiii-nearmiss15-v21 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261129-sp-v2-report-prefix-eleven-full-online-v1/calendar_cancel_notify-8b9091bf0c.zip) | 20261129-sp-v2-report-prefix-eleven-full-online-v1 | GLM-5.3 | 2 → 2 | task_completed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261207-gaia2-cu-factorial-v1/calendar_cancel_notify-65c4323992.zip) | 20261207-gaia2-cu-factorial-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [calendar_cancel_notify](traces/native/20261208-gaia2-shadow-paired-v1/calendar_cancel_notify-7b2a2c7378.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [campus_meal_digest](traces/native/20261112-join-reclamation/campus_meal_digest-7db16685e1.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 2 → 2 | task_completed | partial/failed | – |
| [certificate_rotation_readiness_spec_v4](traces/native/20261030-p0-codex-closure-v3/certificate_rotation_readiness_spec_v4-10bcb94239.zip) | 20261030-p0-codex-closure-v3 | DeepSeek V4 Pro | 2 → 1 | task_failed | succeeded | – |
| [collection_manifest](traces/native/20261106-medium26-current-memo-v1/collection_manifest-70b1248d56.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [cross_app_contact_ranking](traces/native/20261108-medium26-current-v5-coverage-v1/cross_app_contact_ranking-34a257faf7.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | partial/failed | – |
| [cross_app_contact_ranking](traces/native/20261120-upstream59-mp10-current-v1/cross_app_contact_ranking-bf7a688b7d.zip) | 20261120-upstream59-mp10-current-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [data_delivery_assurance](traces/native/20261101-medium20-first5-selfcheck-ab-v1/data_delivery_assurance-13278d7bfd.zip) | 20261101-medium20-first5-selfcheck-ab-v1 | DeepSeek V4 Pro | 2 → 2 | task_failed | succeeded | – |
| [dinner_contact_checkout](traces/native/20261120-upstream59-rest49-current-v1/dinner_contact_checkout-88848b989b.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [dinner_contact_checkout](traces/native/20261129-native-sp-glm53-low-u59-v1/dinner_contact_checkout-5c5613f5b8.zip) | 20261129-native-sp-glm53-low-u59-v1 | GLM-5.3 | 2 → 3 | task_failed | partial/failed | – |
| [dinner_contact_checkout](traces/native/20261207-gaia2-cu-factorial-v1/dinner_contact_checkout-46f4a6ea4e.zip) | 20261207-gaia2-cu-factorial-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [dinner_contact_checkout](traces/native/20261207-gaia2-cu-no-short-matrix-v1/dinner_contact_checkout-451bad42c5.zip) | 20261207-gaia2-cu-no-short-matrix-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [dinner_contact_checkout](traces/native/20261207-gaia2-df-no-short-v1/dinner_contact_checkout-16378a07a9.zip) | 20261207-gaia2-df-no-short-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [dinner_contact_checkout](traces/native/20261208-gaia2-shadow-paired-v1/dinner_contact_checkout-ea4108026a.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [edge_fleet_rollout_spec_v4](traces/native/20261030-p0-codex-closure-v2/edge_fleet_rollout_spec_v4-705c4aa78d.zip) | 20261030-p0-codex-closure-v2 | DeepSeek V4 Pro | 3 → 3 | task_completed | partial/failed | – |
| [edge_fleet_rollout_spec_v4](traces/native/20261106-c4-field-order-full-ab-v1/edge_fleet_rollout_spec_v4-b760b38ea1.zip) | 20261106-c4-field-order-full-ab-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [edge_fleet_rollout_spec_v4](traces/native/20261106-c4-memo-retention-full-ab-v1/edge_fleet_rollout_spec_v4-7ec3f86209.zip) | 20261106-c4-memo-retention-full-ab-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [feature_config_snapshot](traces/native/20261107-g1-contract-rename-one-v1/feature_config_snapshot-5e351ab8f9.zip) | 20261107-g1-contract-rename-one-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [feature_config_snapshot](traces/native/20261107-g1-semantic-review-rename-v1/feature_config_snapshot-ef5b92a2d4.zip) | 20261107-g1-semantic-review-rename-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [feature_config_snapshot](traces/native/20261108-medium26-legacy-predictor3-online-ab-v1/feature_config_snapshot-075f814519.zip) | 20261108-medium26-legacy-predictor3-online-ab-v1 | DeepSeek V4 Pro | 4 → 2 | task_failed | succeeded | – |
| [feature_config_snapshot](traces/native/20261108-medium26-legacy-predictor3-online-ab-v1/feature_config_snapshot-74d140c205.zip) | 20261108-medium26-legacy-predictor3-online-ab-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [files_mail_workspace](traces/native/20261107-g1-medium26-four-ab-v1/files_mail_workspace-631edc48f2.zip) | 20261107-g1-medium26-four-ab-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [files_mail_workspace](traces/native/20261108-medium26-current-v5-coverage-v1/files_mail_workspace-9505cb6bb5.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 3 → 1 | task_completed | succeeded | – |
| [files_mail_workspace](traces/native/20261112-join-reclamation/files_mail_workspace-9f129ff738.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 2 → 2 | task_failed | partial/failed | – |
| [files_mail_workspace](traces/native/20261120-upstream59-mp10-current-v1/files_mail_workspace-dc6cb11db7.zip) | 20261120-upstream59-mp10-current-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [fulfillment_release_lab](traces/native/20261102-complex-longbranch3-current-v1/fulfillment_release_lab-9dfb1dc904.zip) | 20261102-complex-longbranch3-current-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [grid_blackstart](traces/native/20261105-ofox-qwen38-27b-longbranch7-concurrent-v1/grid_blackstart-5e2b1c44e7.zip) | 20261105-ofox-qwen38-27b-longbranch7-concurrent-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [grouped_feature_union](traces/native/20261106-medium26-current-memo-v1/grouped_feature_union-2bb89ff38b.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | partial/failed | – |
| [grouped_feature_union](traces/native/20261112-h3-effective-batches-repeat-medium26-v1/grouped_feature_union-6e449dfce6.zip) | 20261112-h3-effective-batches-repeat-medium26-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [grouped_feature_union](traces/native/20261112-native-h3-three-e2e-v1/grouped_feature_union-87540545b3.zip) | 20261112-native-h3-three-e2e-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [grouped_feature_union](traces/native/20261113-h3-budget-interval-ablation-v1/grouped_feature_union-189e0e054c.zip) | 20261113-h3-budget-interval-ablation-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | partial/failed | – |
| [grouped_feature_union](traces/native/20261113-native-h3-half-budget-e2e-v1/grouped_feature_union-f5a7b5712d.zip) | 20261113-native-h3-half-budget-e2e-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [grouped_feature_union](traces/native/20261120-upstream59-rest49-current-v1/grouped_feature_union-9aac139e39.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [holiday_photo_migration](traces/native/20261112-join-reclamation/holiday_photo_migration-288a5db5fc.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 2 → 2 | task_failed | partial/failed | – |
| [holiday_photo_migration](traces/native/20261117-qwen-medium26-on-three-v3/holiday_photo_migration-869040f5e8.zip) | 20261117-qwen-medium26-on-three-v3 | qwen3.8-flash | 2 → 3 | task_failed | partial/failed | – |
| [holiday_photo_migration](traces/native/20261129-sp-v2-shadow-low-six-ab-v1/holiday_photo_migration-a65f52c847.zip) | 20261129-sp-v2-shadow-low-six-ab-v1 | GLM-5.3 | 2 → 2 | task_completed | succeeded | – |
| [holiday_photo_migration](traces/native/20261207-gaia2-df-no-short-v1/holiday_photo_migration-2ec44cbe5f.zip) | 20261207-gaia2-df-no-short-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [identity_federation_transition_spec_v4](traces/native/20261030-a2-problem14-retest-v1/identity_federation_transition_spec_v4-99cce2d4ef.zip) | 20261030-a2-problem14-retest-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/incident_federation_rebuild-50a02321d8.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/incident_federation_rebuild-ba3d1c096f.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261027-c1-c4-full18/incident_federation_rebuild-0d448adf72.zip) | 20261027-c1-c4-full18 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261027-c1-c4-full18/incident_federation_rebuild-ed81cb9cc4.zip) | 20261027-c1-c4-full18 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261028-c4-flash-vs-pro-original14/incident_federation_rebuild-312335bc35.zip) | 20261028-c4-flash-vs-pro-original14 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261028-c4-flash-vs-pro-original14/incident_federation_rebuild-b64aa75fdd.zip) | 20261028-c4-flash-vs-pro-original14 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261028-speculative-v1-vs-pro-c4-original14/incident_federation_rebuild-34eb83d1a4.zip) | 20261028-speculative-v1-vs-pro-c4-original14 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [incident_federation_rebuild](traces/native/20261028-speculative-v1-vs-pro-c4-original14/incident_federation_rebuild-891a8dbdc1.zip) | 20261028-speculative-v1-vs-pro-c4-original14 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [linux_supply_chain_recovery](traces/native/20261028-prefix-vs-original14-paired-r2/linux_supply_chain_recovery-27a83d0634.zip) | 20261028-prefix-vs-original14-paired-r2 | DeepSeek V4 Pro 0813 | 3 → 2 | task_completed | succeeded | – |
| [marc_catalog_import](traces/native/20261106-medium26-current-memo-v1/marc_catalog_import-685ba644a5.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [marc_catalog_import](traces/native/20261123-actiii-nearmiss15-v37/marc_catalog_import-057f4121da.zip) | 20261123-actiii-nearmiss15-v37 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [marc_catalog_import](traces/native/20261123-actiii-nearmiss15-v38/marc_catalog_import-4191360f88.zip) | 20261123-actiii-nearmiss15-v38 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [marc_catalog_import](traces/native/20261123-actiii-nearmiss15-v39/marc_catalog_import-5170950b7b.zip) | 20261123-actiii-nearmiss15-v39 | DeepSeek V4 Pro | 3 → 2 | task_failed | partial/failed | – |
| [marc_catalog_import](traces/native/20261123-actiii-nearmiss15-v39/marc_catalog_import-d58f7efda3.zip) | 20261123-actiii-nearmiss15-v39 | DeepSeek V4 Pro | 3 → 3 | task_failed | partial/failed | – |
| [marc_catalog_import](traces/native/20261123-actiii-nearmiss15-v41/marc_catalog_import-a1a13ae331.zip) | 20261123-actiii-nearmiss15-v41 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [marc_catalog_import](traces/native/20261126-v55-rebuilt-u12-c6-v1/marc_catalog_import-9b373a77fa.zip) | 20261126-v55-rebuilt-u12-c6-v1 | Qwen3.8-Max | 3 → 2 | task_completed | succeeded | – |
| [marc_catalog_import](traces/native/20261129-sp-v2-cost-minimal-six-ab-v1/marc_catalog_import-3c436fdf4b.zip) | 20261129-sp-v2-cost-minimal-six-ab-v1 | GLM-5.3 | 2 → 2 | task_completed | succeeded | – |
| [meeting_ride_book_plan](traces/native/20261112-join-reclamation/meeting_ride_book_plan-bc22e34d36.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 2 → 2 | task_failed | partial/failed | – |
| [meeting_ride_book_plan](traces/native/20261113-h3a-h2-medium26-holdout-v3/meeting_ride_book_plan-98ec9fb3b9.zip) | 20261113-h3a-h2-medium26-holdout-v3 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [meeting_ride_book_plan](traces/native/20261117-qwen-medium26-on-three-v3/meeting_ride_book_plan-0fdd7bf662.zip) | 20261117-qwen-medium26-on-three-v3 | qwen3.8-flash | 3 → 2 | task_failed | partial/failed | – |
| [meeting_ride_book_plan](traces/native/20261117-qwen-medium26-on-three-v3/meeting_ride_book_plan-30da71f84d.zip) | 20261117-qwen-medium26-on-three-v3 | qwen4-max | 3 → 2 | task_completed | succeeded | – |
| [meeting_ride_book_plan](traces/native/20261120-medium26-three-current-v1/meeting_ride_book_plan-cd138a8345.zip) | 20261120-medium26-three-current-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [meeting_ride_book_plan](traces/native/20261128-h2-h3a-six-rerun-v1/meeting_ride_book_plan-5a24c00867.zip) | 20261128-h2-h3a-six-rerun-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [migration_control_plane](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/migration_control_plane-bd8533d604.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [migration_control_plane](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/migration_control_plane-c70313d3ff.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [migration_control_plane](traces/native/20261022-deepseek-v4pro-complexlong8-structuredcontext-ab/migration_control_plane-e5659c492b.zip) | 20261022-deepseek-v4pro-complexlong8-structuredcontext-ab | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [migration_control_plane](traces/native/20261028-prefix-vs-original14-paired-r2/migration_control_plane-b234ada242.zip) | 20261028-prefix-vs-original14-paired-r2 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [migration_control_plane](traces/native/20261028-prefix-vs-original14-paired-r2/migration_control_plane-bb5f5efc5b.zip) | 20261028-prefix-vs-original14-paired-r2 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [migration_control_plane](traces/native/20261028-prefix-vs-original14-paired-r2/migration_control_plane-fff41d8964.zip) | 20261028-prefix-vs-original14-paired-r2 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [module_dependency_zip](traces/native/20261120-upstream59-mp10-current-v1/module_dependency_zip-0dbc2b4d4a.zip) | 20261120-upstream59-mp10-current-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [multiformat_user_merge](traces/native/20261108-medium26-current-v5-coverage-v1/multiformat_user_merge-e5b4d53c9f.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [multiformat_user_merge](traces/native/20261109-h2-glm53-medium26-full-v1/multiformat_user_merge-ab12f8ebb7.zip) | 20261109-h2-glm53-medium26-full-v1 | GLM-5.3 | 2 → 2 | task_completed | succeeded | – |
| [multiformat_user_merge](traces/native/20261120-upstream59-rest49-current-v1/multiformat_user_merge-5a9112b188.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [multiformat_user_merge](traces/native/20261120-upstream59-rest49-current-v1/multiformat_user_merge-fb820145d9.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [multipart_encoding](traces/native/20261109-h2-h1-medium26-three-full-ab-v1/multipart_encoding-a8220dd766.zip) | 20261109-h2-h1-medium26-three-full-ab-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [multipart_encoding](traces/native/20261112-h2-h3-effective-batches-medium26-v1/multipart_encoding-aeb5a6c464.zip) | 20261112-h2-h3-effective-batches-medium26-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [multipart_encoding](traces/native/20261112-h3-effective-batches-repeat-medium26-v1/multipart_encoding-fddbab80d0.zip) | 20261112-h3-effective-batches-repeat-medium26-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [multipart_encoding](traces/native/20261113-h3-budget-interval-ablation-v1/multipart_encoding-003c8e9624.zip) | 20261113-h3-budget-interval-ablation-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [network_policy_convergence_spec_v4](traces/native/20261029-mixed16-full-recovery-benchmark-v1/network_policy_convergence_spec_v4-ced5431679.zip) | 20261029-mixed16-full-recovery-benchmark-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [network_policy_convergence_spec_v4](traces/native/20261031-visible-contract-replay-three-v2/network_policy_convergence_spec_v4-8ad4f5f662.zip) | 20261031-visible-contract-replay-three-v2 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [network_policy_convergence_spec_v4](traces/native/20261101-serial-unittest-mixed16-v1/network_policy_convergence_spec_v4-46ebafbb91.zip) | 20261101-serial-unittest-mixed16-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [observability_retention_upgrade_spec_v4](traces/native/20261029-validation-progress-four-retest-v1/observability_retention_upgrade_spec_v4-9e7ad2959d.zip) | 20261029-validation-progress-four-retest-v1 | DeepSeek V4 Pro | 2 → 1 | task_failed | succeeded | – |
| [observability_retention_upgrade_spec_v4](traces/native/20261030-p0-minimal-ab-pass2-v1/observability_retention_upgrade_spec_v4-b9e31dd10f.zip) | 20261030-p0-minimal-ab-pass2-v1 | DeepSeek V4 Pro | 2 → 1 | task_failed | succeeded | – |
| [observability_retention_upgrade_spec_v4](traces/native/20261111-mixed16-qwen32b-value-v2-ab-v1/observability_retention_upgrade_spec_v4-e3790f10c3.zip) | 20261111-mixed16-qwen32b-value-v2-ab-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [offline_mount_facts](traces/native/20261106-medium26-current-memo-v1/offline_mount_facts-72ff12aa0b.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [offline_mount_facts](traces/native/20261120-upstream59-mp10-current-v1/offline_mount_facts-95ca64852c.zip) | 20261120-upstream59-mp10-current-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [panel_events_procurement](traces/native/20261123-actiii-nearmiss15-v31/panel_events_procurement-dc3b7fb966.zip) | 20261123-actiii-nearmiss15-v31 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [panel_events_procurement](traces/native/20261207-gaia2-cu-factorial-v1/panel_events_procurement-f6678cc256.zip) | 20261207-gaia2-cu-factorial-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [panel_events_procurement](traces/native/20261207-gaia2-df-no-short-v1/panel_events_procurement-5abb8e61b8.zip) | 20261207-gaia2-df-no-short-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [panel_events_procurement](traces/native/20261208-gaia2-shadow-paired-v1/panel_events_procurement-0c31fa6ea5.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [panel_events_procurement](traces/native/20261208-gaia2-shadow-paired-v1/panel_events_procurement-2e5bff6ff9.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [payment_settlement_reconciliation_spec_v4](traces/native/20261031-frontier-control-repair-three-v1/payment_settlement_reconciliation_spec_v4-1910a62ab4.zip) | 20261031-frontier-control-repair-three-v1 | DeepSeek V4 Pro | 2 → 2 | task_failed | succeeded | – |
| [pilot600-0001](traces/native/20261016-pilot600-v1-3/pilot600-0001-dc1b6b03ce.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 9 → 1 | task_completed | succeeded | – |
| [pilot600-0002](traces/native/20261016-pilot600-v1-3/pilot600-0002-94b9bdc5e6.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 3 | task_completed | partial/failed | – |
| [pilot600-0002](traces/native/20261016-pilot600-v1-3/pilot600-0002-bb1020def9.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 3 | task_completed | partial/failed | – |
| [pilot600-0003](traces/native/20261016-pilot600-v1-3/pilot600-0003-498f7f3b99.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 2 | task_completed | partial/failed | – |
| [pilot600-0006](traces/native/20261016-pilot600-v1/pilot600-0006-8e293cdc02.zip) | 20261016-pilot600-v1 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0011](traces/native/20261016-pilot600-v1/pilot600-0011-57c76b9f25.zip) | 20261016-pilot600-v1 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0012](traces/native/20261016-pilot600-v1-3/pilot600-0012-40fc76ca90.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 2 | task_completed | partial/failed | – |
| [pilot600-0015](traces/native/20261016-pilot600-v1-3/pilot600-0015-750d133957.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 9 → 6 | task_completed | partial/failed | – |
| [pilot600-0019](traces/native/20261016-pilot600-v1-3/pilot600-0019-e8081493b9.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 2 | task_completed | partial/failed | – |
| [pilot600-0020](traces/native/20261016-pilot600-v1/pilot600-0020-6ac6e9b239.zip) | 20261016-pilot600-v1 | DeepSeek V4 Pro | 1 → 6 | task_completed | succeeded | – |
| [pilot600-0020](traces/native/20261016-pilot600-v1-3/pilot600-0020-92ad92b0c8.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 7 → 3 | task_completed | partial/failed | – |
| [pilot600-0021](traces/native/20261016-pilot600-v1-3/pilot600-0021-0470f99c5b.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | succeeded | – |
| [pilot600-0022](traces/native/20261016-pilot600-v1-3/pilot600-0022-8c6c7d9a20.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 1 | task_completed | succeeded | – |
| [pilot600-0023](traces/native/20261016-pilot600-v1-3/pilot600-0023-b18c0518b9.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 6 → 1 | task_completed | succeeded | – |
| [pilot600-0041](traces/native/20261016-pilot600-v1/pilot600-0041-6436875f7b.zip) | 20261016-pilot600-v1 | DeepSeek V4 Pro | 3 → 1 | task_completed | succeeded | – |
| [pilot600-0041](traces/native/20261016-pilot600-v1-2/pilot600-0041-9e3c99fb16.zip) | 20261016-pilot600-v1-2 | DeepSeek V4 Pro | 3 → 1 | task_completed | succeeded | – |
| [pilot600-0041](traces/native/20261016-pilot600-v1-2/pilot600-0041-b2bf2d1cef.zip) | 20261016-pilot600-v1-2 | DeepSeek V4 Pro | 4 → 1 | task_completed | partial/failed | – |
| [pilot600-0042](traces/native/20261016-pilot600-v1-3/pilot600-0042-4f296354d8.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 6 → 1 | task_completed | succeeded | – |
| [pilot600-0051](traces/native/20261016-pilot600-v1-3/pilot600-0051-7f9fb54f0b.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 13 → 3 | task_completed | partial/failed | – |
| [pilot600-0054](traces/native/20261016-pilot600-v1-3/pilot600-0054-fe40d7786f.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0061](traces/native/20261016-pilot600-v1/pilot600-0061-c34bcfbf2d.zip) | 20261016-pilot600-v1 | DeepSeek V4 Pro | 4 → 1 | task_completed | succeeded | – |
| [pilot600-0061](traces/native/20261016-pilot600-v1-2/pilot600-0061-d587a753db.zip) | 20261016-pilot600-v1-2 | DeepSeek V4 Pro | 4 → 1 | task_completed | succeeded | – |
| [pilot600-0062](traces/native/20261016-pilot600-v1-3/pilot600-0062-1376efb4a1.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | succeeded | – |
| [pilot600-0079](traces/native/20261016-pilot600-v1-3/pilot600-0079-ac81794927.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0094](traces/native/20261016-pilot600-v1-3/pilot600-0094-41f861e7ea.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 12 → 8 | task_completed | succeeded | – |
| [pilot600-0108](traces/native/20261016-pilot600-v1-3/pilot600-0108-f292f8646c.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 20 → 1 | task_completed | succeeded | – |
| [pilot600-0117](traces/native/20261016-pilot600-v1-3/pilot600-0117-05bdb82f18.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | succeeded | – |
| [pilot600-0144](traces/native/20261016-pilot600-v1-3/pilot600-0144-76d6a8d1d7.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [pilot600-0151](traces/native/20261016-pilot600-v1-3/pilot600-0151-a4652946a3.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 2 → 1 | task_completed | partial/failed | – |
| [pilot600-0152](traces/native/20261016-pilot600-v1-3/pilot600-0152-6843471245.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0162](traces/native/20261016-pilot600-v1-3/pilot600-0162-bad6301520.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [pilot600-0184](traces/native/20261016-pilot600-v1-3/pilot600-0184-f01e4667d9.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 2 | task_completed | succeeded | – |
| [pilot600-0190](traces/native/20261016-pilot600-v1-3/pilot600-0190-9e3e687333.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 5 | task_completed | succeeded | – |
| [pilot600-0194](traces/native/20261016-pilot600-v1-3/pilot600-0194-c155d2e471.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 2 | task_completed | partial/failed | – |
| [pilot600-0199](traces/native/20261016-pilot600-v1-3/pilot600-0199-1a941aa5a7.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0202](traces/native/20261016-pilot600-v1-3/pilot600-0202-b59668530c.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0204](traces/native/20261016-pilot600-v1-3/pilot600-0204-a13ef4eb2a.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 5 | task_completed | succeeded | – |
| [pilot600-0206](traces/native/20261016-pilot600-v1-3/pilot600-0206-535cb6d530.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 10 → 6 | task_completed | partial/failed | – |
| [pilot600-0210](traces/native/20261016-pilot600-v1-3/pilot600-0210-8b351a5eed.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0222](traces/native/20261016-pilot600-v1-3/pilot600-0222-16d3b36b2e.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 1 | task_completed | succeeded | – |
| [pilot600-0228](traces/native/20261016-pilot600-v1-3/pilot600-0228-80e93ea2d4.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 5 → 1 | task_completed | succeeded | – |
| [pilot600-0229](traces/native/20261016-pilot600-v1-3/pilot600-0229-d006f4e6ab.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 10 → 1 | task_completed | partial/failed | – |
| [pilot600-0234](traces/native/20261016-pilot600-v1-3/pilot600-0234-48e25870fb.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0235](traces/native/20261016-pilot600-v1-3/pilot600-0235-9732ea7642.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0245](traces/native/20261016-pilot600-v1-3/pilot600-0245-7da5f56f10.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 7 → 5 | task_completed | partial/failed | – |
| [pilot600-0259](traces/native/20261016-pilot600-v1-3/pilot600-0259-bf7f67a817.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 8 | task_completed | succeeded | – |
| [pilot600-0263](traces/native/20261016-pilot600-v1-3/pilot600-0263-b828de63ad.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 2 | task_completed | partial/failed | – |
| [pilot600-0264](traces/native/20261016-pilot600-v1-3/pilot600-0264-ad90a55e28.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0268](traces/native/20261016-pilot600-v1-3/pilot600-0268-6ce9e5cad1.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 5 | task_completed | succeeded | – |
| [pilot600-0273](traces/native/20261016-pilot600-v1-3/pilot600-0273-39c5df25b6.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 10 → 4 | task_completed | partial/failed | – |
| [pilot600-0285](traces/native/20261016-pilot600-v1-3/pilot600-0285-598cbe752d.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0286](traces/native/20261016-pilot600-v1-3/pilot600-0286-1bcf8aea7f.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 3 | task_completed | succeeded | – |
| [pilot600-0291](traces/native/20261016-pilot600-v1-3/pilot600-0291-d8e22079e1.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0303](traces/native/20261016-pilot600-v1-3/pilot600-0303-3d71c6e268.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [pilot600-0309](traces/native/20261016-pilot600-v1-3/pilot600-0309-3a4926b865.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 5 → 1 | task_completed | partial/failed | – |
| [pilot600-0330](traces/native/20261016-pilot600-v1-3/pilot600-0330-66e527ba51.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 20 → 1 | task_completed | succeeded | – |
| [pilot600-0332](traces/native/20261016-pilot600-v1-3/pilot600-0332-1d5bdaa59a.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 5 → 1 | task_completed | partial/failed | – |
| [pilot600-0352](traces/native/20261016-pilot600-v1-3/pilot600-0352-4dc7478239.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 1 | task_completed | partial/failed | – |
| [pilot600-0366](traces/native/20261016-pilot600-v1-3/pilot600-0366-94354bd5bc.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 1 | task_completed | succeeded | – |
| [pilot600-0372](traces/native/20261016-pilot600-v1-3/pilot600-0372-3a260cfdf3.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 1 | task_completed | succeeded | – |
| [pilot600-0372](traces/native/20261016-pilot600-v1-3/pilot600-0372-3f86735e1c.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 1 | task_completed | succeeded | – |
| [pilot600-0381](traces/native/20261016-pilot600-v1-3/pilot600-0381-805f0f27f8.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0390](traces/native/20261016-pilot600-v1-3/pilot600-0390-1dead9244b.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 8 → 1 | task_completed | succeeded | – |
| [pilot600-0403](traces/native/20261016-pilot600-v1-3/pilot600-0403-0004d3261d.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0405](traces/native/20261016-pilot600-v1-3/pilot600-0405-e069e727f8.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [pilot600-0411](traces/native/20261016-pilot600-v1-3/pilot600-0411-4734d2f0b2.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 3 | task_completed | succeeded | – |
| [pilot600-0421](traces/native/20261016-pilot600-v1-3/pilot600-0421-479ca48d3d.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 8 → 1 | task_completed | succeeded | – |
| [pilot600-0431](traces/native/20261016-pilot600-v1-3/pilot600-0431-0d60216fe2.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 4 | task_completed | succeeded | – |
| [pilot600-0449](traces/native/20261016-pilot600-v1-3/pilot600-0449-901396216a.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 9 → 4 | task_completed | partial/failed | – |
| [pilot600-0451](traces/native/20261016-pilot600-v1-3/pilot600-0451-fbca3b393a.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [pilot600-0473](traces/native/20261016-pilot600-v1-3/pilot600-0473-d61ef92d98.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0484](traces/native/20261016-pilot600-v1-3/pilot600-0484-03ad74b2fc.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 2 | task_completed | partial/failed | – |
| [pilot600-0485](traces/native/20261016-pilot600-v1-3/pilot600-0485-022cbe5364.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 5 → 1 | task_completed | succeeded | – |
| [pilot600-0494](traces/native/20261016-pilot600-v1-3/pilot600-0494-7c1941ec9d.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 7 → 4 | task_completed | partial/failed | – |
| [pilot600-0497](traces/native/20261016-pilot600-v1-3/pilot600-0497-447ee16b28.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 20 → 13 | task_completed | partial/failed | – |
| [pilot600-0499](traces/native/20261016-pilot600-v1-3/pilot600-0499-38c47f635e.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 12 | task_completed | succeeded | – |
| [pilot600-0501](traces/native/20261016-pilot600-v1-3/pilot600-0501-4e228bfee0.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 20 → 1 | task_completed | succeeded | – |
| [pilot600-0502](traces/native/20261016-pilot600-v1-3/pilot600-0502-945f91d642.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0511](traces/native/20261016-pilot600-v1-3/pilot600-0511-10e9862538.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0514](traces/native/20261016-pilot600-v1-3/pilot600-0514-07b9bc9bf6.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 8 → 1 | task_completed | succeeded | – |
| [pilot600-0524](traces/native/20261016-pilot600-v1-3/pilot600-0524-51a3a0604e.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0531](traces/native/20261016-pilot600-v1-3/pilot600-0531-004ff5334a.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 2 | task_completed | partial/failed | – |
| [pilot600-0533](traces/native/20261016-pilot600-v1-3/pilot600-0533-7ec7cffa98.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 13 → 2 | task_completed | partial/failed | – |
| [pilot600-0537](traces/native/20261016-pilot600-v1-3/pilot600-0537-ee0f050248.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 20 → 1 | task_completed | succeeded | – |
| [pilot600-0538](traces/native/20261016-pilot600-v1-3/pilot600-0538-56793e5f83.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 20 | task_completed | succeeded | – |
| [pilot600-0541](traces/native/20261016-pilot600-v1-3/pilot600-0541-6fa5efcf89.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0543](traces/native/20261016-pilot600-v1-3/pilot600-0543-d7ca0918f1.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [pilot600-0548](traces/native/20261016-pilot600-v1-3/pilot600-0548-0b8f4b20ae.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 8 → 2 | task_completed | partial/failed | – |
| [pilot600-0551](traces/native/20261016-pilot600-v1-3/pilot600-0551-2f60292310.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0553](traces/native/20261016-pilot600-v1-3/pilot600-0553-4aa1c9eaa6.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 8 → 1 | task_completed | succeeded | – |
| [pilot600-0554](traces/native/20261016-pilot600-v1-3/pilot600-0554-6beb0cb598.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 1 → 8 | task_completed | succeeded | – |
| [pilot600-0564](traces/native/20261016-pilot600-v1-3/pilot600-0564-ff8e92f5f3.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 2 | task_completed | partial/failed | – |
| [pilot600-0573](traces/native/20261016-pilot600-v1-3/pilot600-0573-aaa56ebf15.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0579](traces/native/20261016-pilot600-v1-3/pilot600-0579-4dc8c8c249.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 4 → 1 | task_completed | partial/failed | – |
| [pilot600-0582](traces/native/20261016-pilot600-v1-3/pilot600-0582-4f25d186fd.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [pilot600-0585](traces/native/20261016-pilot600-v1-3/pilot600-0585-c6efd108f9.zip) | 20261016-pilot600-v1-3 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [playlist_query_export](traces/native/20261120-upstream59-rest49-current-v1/playlist_query_export-76e15c74c1.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [playlist_query_export](traces/native/20261122-mp5-arm-a/playlist_query_export-2207869613.zip) | 20261122-mp5-arm-a | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [portable_exception_report](traces/native/20261106-medium26-current-memo-v1/portable_exception_report-850378490f.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 2 → 2 | task_failed | succeeded | – |
| [portable_exception_report](traces/native/20261112-join-reclamation/portable_exception_report-370c4f320f.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 3 → 3 | task_failed | partial/failed | – |
| [portable_exception_report](traces/native/20261112-join-reclamation/portable_exception_report-44d6e2440f.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 3 → 3 | task_failed | partial/failed | – |
| [portable_exception_report](traces/native/20261112-join-reclamation/portable_exception_report-791b342950.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 3 → 2 | task_failed | partial/failed | – |
| [portable_exception_report](traces/native/20261113-h3a-h2-medium26-holdout-v2/portable_exception_report-9a746cffac.zip) | 20261113-h3a-h2-medium26-holdout-v2 | DeepSeek V4 Pro | 2 → 2 | task_failed | succeeded | – |
| [portable_exception_report](traces/native/20261113-h3a-h2-medium26-holdout-v3/portable_exception_report-af063931a8.zip) | 20261113-h3a-h2-medium26-holdout-v3 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [portable_exception_report](traces/native/20261117-qwen-medium26-on-three-v3/portable_exception_report-53711134ad.zip) | 20261117-qwen-medium26-on-three-v3 | qwen4-max | 3 → 2 | task_completed | partial/failed | – |
| [portable_exception_report](traces/native/20261117-qwen-medium26-on-three-v3/portable_exception_report-f34a2ede02.zip) | 20261117-qwen-medium26-on-three-v3 | qwen3.8-flash | 2 → 2 | task_failed | partial/failed | – |
| [portable_exception_report](traces/native/20261117-qwen38-flash-medium26-value-v2-on-three-v1/portable_exception_report-04b20e1d4a.zip) | 20261117-qwen38-flash-medium26-value-v2-on-three-v1 | qwen3.8-flash | 2 → 1 | task_failed | partial/failed | – |
| [portable_exception_report](traces/native/20261122-mp5-arm-e-sp-thinklow/portable_exception_report-0cc82f68ae.zip) | 20261122-mp5-arm-e-sp-thinklow | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [portable_exception_report](traces/native/20261129-sp-v2-report-prefix-eleven-full-online-v1/portable_exception_report-ef1be39d83.zip) | 20261129-sp-v2-report-prefix-eleven-full-online-v1 | GLM-5.3 | 3 → 2 | task_completed | partial/failed | – |
| [python_import_usage](traces/native/20261108-medium26-current-v5-coverage-v1/python_import_usage-fb6e4029cd.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [python_import_usage](traces/native/20261118-mixed16-medium26-on-low-off-five-v2/python_import_usage-e5572e9e8e.zip) | 20261118-mixed16-medium26-on-low-off-five-v2 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [python_import_usage](traces/native/20261120-upstream59-rest49-current-v1/python_import_usage-3d302829df.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [python_import_usage](traces/native/20261123-actiii-nearmiss15-v30/python_import_usage-6d77d7d1bc.zip) | 20261123-actiii-nearmiss15-v30 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [python_import_usage](traces/native/20261123-mp5-arm-f-isolated/python_import_usage-f211ae613d.zip) | 20261123-mp5-arm-f-isolated | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [python_import_usage](traces/native/20261126-v55-rebuilt-u12-c6-v1/python_import_usage-4088de5ab0.zip) | 20261126-v55-rebuilt-u12-c6-v1 | Qwen3.8-Max | 3 → 2 | task_failed | succeeded | – |
| [python_import_usage](traces/native/20261129-sp-cost-anchor-mp5-online-v1/python_import_usage-1b84152bc2.zip) | 20261129-sp-cost-anchor-mp5-online-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [rail_renewal](traces/native/20261105-ofox-qwen38-27b-longbranch7-concurrent-v1/rail_renewal-bb461e77d3.zip) | 20261105-ofox-qwen38-27b-longbranch7-concurrent-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [recurring_dinner_calendar](traces/native/20261120-upstream59-mp10-current-v1/recurring_dinner_calendar-9536b5d91a.zip) | 20261120-upstream59-mp10-current-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [regional_capacity_watch](traces/native/20261101-medium20-first5-selfcheck-ab-v3/regional_capacity_watch-3543b9b9b4.zip) | 20261101-medium20-first5-selfcheck-ab-v3 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [regional_failover_readiness_spec_v4](traces/native/20261106-frontier-iter-f2-online-v1/regional_failover_readiness_spec_v4-3c076c62b9.zip) | 20261106-frontier-iter-f2-online-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [regional_failover_readiness_spec_v4](traces/native/20261111-mixed16-qwen32b-value-v2-ab-v1/regional_failover_readiness_spec_v4-dd4bca4a2c.zip) | 20261111-mixed16-qwen32b-value-v2-ab-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [release_compatibility_program](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/release_compatibility_program-ad09fccccd.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [release_compatibility_program](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/release_compatibility_program-fe76714f2c.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [release_compatibility_program](traces/native/20261027-c1-c4-full18/release_compatibility_program-afbde1ca3c.zip) | 20261027-c1-c4-full18 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [release_compatibility_program](traces/native/20261027-v8-full18-offer-only/release_compatibility_program-5423d8ef2c.zip) | 20261027-v8-full18-offer-only | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [release_compatibility_program](traces/native/20261028-prefix-vs-original14-paired-r2/release_compatibility_program-5b495cc751.zip) | 20261028-prefix-vs-original14-paired-r2 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [release_compatibility_program](traces/native/20261028-speculative-v1-vs-pro-c4-original14/release_compatibility_program-ef83bb01b0.zip) | 20261028-speculative-v1-vs-pro-c4-original14 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [release_train_coordinator](traces/native/20261024-ofox-multibackend5-mockoffer/release_train_coordinator-0721cc91d7.zip) | 20261024-ofox-multibackend5-mockoffer | deepseek/deepseek-v4.1-flash | 3 → 2 | task_completed | succeeded | – |
| [reversible_file_resharding](traces/native/20261106-medium26-current-memo-v1/reversible_file_resharding-cfbd247f94.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [reversible_file_resharding](traces/native/20261120-upstream59-rest49-current-v1/reversible_file_resharding-dbd3b9966d.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [reversible_file_resharding](traces/native/20261122-mp5-arm-e-sp-thinklow/reversible_file_resharding-3188cc9ff9.zip) | 20261122-mp5-arm-e-sp-thinklow | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [sdk_compatibility_upgrade](traces/native/20261027-hs-abcd-top2-contract-ownership-fix1/sdk_compatibility_upgrade-9bc3688abb.zip) | 20261027-hs-abcd-top2-contract-ownership-fix1 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [sdk_compatibility_upgrade](traces/native/20261027-hs-abcd-top2-full/sdk_compatibility_upgrade-c4a958ec0f.zip) | 20261027-hs-abcd-top2-full | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [search_index_rebuild_spec_v4](traces/native/20261030-a2-problem14-retest-v1/search_index_rebuild_spec_v4-ed17d18656.zip) | 20261030-a2-problem14-retest-v1 | DeepSeek V4 Pro | 2 → 3 | task_completed | partial/failed | – |
| [search_index_rebuild_spec_v4](traces/native/20261030-p0-codex-closure-v3/search_index_rebuild_spec_v4-f408d9a79e.zip) | 20261030-p0-codex-closure-v3 | DeepSeek V4 Pro | 2 → 3 | task_completed | succeeded | – |
| [security_boundary_hardening](traces/native/20261028-c4-flash-vs-pro-original14/security_boundary_hardening-7ce0cb32f9.zip) | 20261028-c4-flash-vs-pro-original14 | DeepSeek V4 Pro 0813 | 3 → 2 | task_completed | succeeded | – |
| [send_archive_cleanup](traces/native/20261120-upstream59-rest49-current-v1/send_archive_cleanup-695c1a7400.zip) | 20261120-upstream59-rest49-current-v1 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [send_archive_cleanup](traces/native/20261123-actiii-nearmiss15-v21/send_archive_cleanup-6c99888aa3.zip) | 20261123-actiii-nearmiss15-v21 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [send_archive_cleanup](traces/native/20261123-actiii-nearmiss15-v46/send_archive_cleanup-32f71e3134.zip) | 20261123-actiii-nearmiss15-v46 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [send_archive_cleanup](traces/native/20261129-native-sp-glm53-low-u59-v1/send_archive_cleanup-db56596db0.zip) | 20261129-native-sp-glm53-low-u59-v1 | GLM-5.3 | 2 → 2 | task_completed | partial/failed | – |
| [send_archive_cleanup](traces/native/20261208-gaia2-shadow-paired-v1/send_archive_cleanup-40465c7641.zip) | 20261208-gaia2-shadow-paired-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [service_health_digest](traces/native/20261101-medium20-first5-selfcheck-ab-v3/service_health_digest-60f3ec11f1.zip) | 20261101-medium20-first5-selfcheck-ab-v3 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [single_axis_concat](traces/native/20261108-medium26-current-v5-coverage-v1/single_axis_concat-7fdd86f054.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [storage_tiering_migration](traces/native/20261029-first-task-narration-compression-v3/storage_tiering_migration-8d6bd85bee.zip) | 20261029-first-task-narration-compression-v3 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [storage_tiering_migration](traces/native/20261029-mixed16-seven-output-guard-v1/storage_tiering_migration-a3d2be90a6.zip) | 20261029-mixed16-seven-output-guard-v1 | DeepSeek V4 Pro | 1 → 3 | task_failed | succeeded | – |
| [storage_tiering_migration_spec_v4](traces/native/20261029-storage-tiering-spec-v4-compression-v3-1/storage_tiering_migration_spec_v4-f15342fa53.zip) | 20261029-storage-tiering-spec-v4-compression-v3-1 | DeepSeek V4 Pro | 1 → 1 | task_completed | succeeded | – |
| [storage_tiering_migration_spec_v4](traces/native/20261111-mixed16-qwen32b-value-v2-ab-v1/storage_tiering_migration_spec_v4-25e9c8f9f9.zip) | 20261111-mixed16-qwen32b-value-v2-ab-v1 | DeepSeek V4 Pro | 1 → 1 | task_failed | succeeded | – |
| [studio_session_digest](traces/native/20261112-join-reclamation/studio_session_digest-110940f7e6.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 3 → 2 | task_failed | partial/failed | – |
| [studio_session_digest](traces/native/20261112-join-reclamation/studio_session_digest-7b5ecbb717.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 3 → 3 | task_failed | partial/failed | – |
| [supply_chain_assurance](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/supply_chain_assurance-42a8352a8c.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [supply_chain_assurance](traces/native/20261021-deepseek-v4pro-multistage4-mockvsreal/supply_chain_assurance-cf29580a26.zip) | 20261021-deepseek-v4pro-multistage4-mockvsreal | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [supply_chain_assurance](traces/native/20261022-deepseek-v4pro-complexlong8-compactoffer-vs-nooffer/supply_chain_assurance-ea522d5b30.zip) | 20261022-deepseek-v4pro-complexlong8-compactoffer-vs-nooffer | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [supply_chain_assurance](traces/native/20261027-v8-full18-offer-only/supply_chain_assurance-b6eed33ac5.zip) | 20261027-v8-full18-offer-only | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [supply_chain_assurance](traces/native/20261028-prefix-vs-original14-paired-r2/supply_chain_assurance-b07bba65e7.zip) | 20261028-prefix-vs-original14-paired-r2 | DeepSeek V4 Pro 0813 | 3 → 3 | task_completed | succeeded | – |
| [supply_chain_assurance](traces/native/20261028-speculative-v1-vs-pro-c4-original14/supply_chain_assurance-365663baf7.zip) | 20261028-speculative-v1-vs-pro-c4-original14 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [tenant_quota_rebalance_spec_v4](traces/native/20261106-c4-field-order-full-ab-v1/tenant_quota_rebalance_spec_v4-9a46fed42b.zip) | 20261106-c4-field-order-full-ab-v1 | DeepSeek V4 Pro | 2 → 3 | task_completed | succeeded | – |
| [tenant_quota_rebalance_spec_v4](traces/native/20261106-frontier-iter-f1-online-v1/tenant_quota_rebalance_spec_v4-a95e537818.zip) | 20261106-frontier-iter-f1-online-v1 | DeepSeek V4 Pro | 2 → 1 | task_failed | succeeded | – |
| [tenant_rollout_reconciler](traces/native/20261025-vba-and-harbor/tenant_rollout_reconciler-02c356d79e.zip) | 20261025-vba-and-harbor | DeepSeek V4 Pro 0813 | 3 → 2 | task_completed | succeeded | – |
| [tenant_rollout_reconciler](traces/native/20261025-vba-and-harbor/tenant_rollout_reconciler-84f3f8d8b5.zip) | 20261025-vba-and-harbor | DeepSeek V4 Pro 0813 | 3 → 2 | task_completed | succeeded | – |
| [tenant_rollout_reconciler](traces/native/20261025-vba-and-harbor/tenant_rollout_reconciler-e6b083ca5d.zip) | 20261025-vba-and-harbor | DeepSeek V4 Pro 0813 | 3 → 2 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261106-medium26-current-memo-v1/text_invoice_archive-36d63c7acf.zip) | 20261106-medium26-current-memo-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261108-h1-report-feedback-three-ab-v1/text_invoice_archive-fc4645f071.zip) | 20261108-h1-report-feedback-three-ab-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261109-h2-glm53-medium26-three-parallel-v1/text_invoice_archive-193b11171c.zip) | 20261109-h2-glm53-medium26-three-parallel-v1 | GLM-5.3 | 3 → 2 | task_completed | partial/failed | – |
| [text_invoice_archive](traces/native/20261109-h2-h1-medium26-three-full-ab-v1/text_invoice_archive-d1afe41e70.zip) | 20261109-h2-h1-medium26-three-full-ab-v1 | DeepSeek V4 Pro | 2 → 2 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261112-h2-h3-effective-batches-medium26-v1/text_invoice_archive-338a2a7300.zip) | 20261112-h2-h3-effective-batches-medium26-v1 | DeepSeek V4 Pro | 2 → 3 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261112-h2-h3-effective-batches-medium26-v1/text_invoice_archive-7b71f33f2f.zip) | 20261112-h2-h3-effective-batches-medium26-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261113-h3-budget-interval-ablation-v1/text_invoice_archive-26bb4daf72.zip) | 20261113-h3-budget-interval-ablation-v1 | DeepSeek V4 Pro | 3 → 2 | task_failed | succeeded | – |
| [text_invoice_archive](traces/native/20261113-h3-budget-interval-ablation-v1/text_invoice_archive-29cb63d3ee.zip) | 20261113-h3-budget-interval-ablation-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261113-h3-budget-interval-ablation-v1/text_invoice_archive-3a45092c49.zip) | 20261113-h3-budget-interval-ablation-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [text_invoice_archive](traces/native/20261113-h3-budget-interval-ablation-v1/text_invoice_archive-be02d5bfbc.zip) | 20261113-h3-budget-interval-ablation-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/20261128-h2-h3a-six-rerun-v1/text_invoice_archive-2c325b239b.zip) | 20261128-h2-h3a-six-rerun-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [text_invoice_archive](traces/native/archive-20261121-pubfail9-rerun-v1/text_invoice_archive-eae3ddb3b2.zip) | archive-20261121-pubfail9-rerun-v1 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [university_relation_query](traces/native/20261108-medium26-current-v5-coverage-v1/university_relation_query-b9b662de91.zip) | 20261108-medium26-current-v5-coverage-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [university_relation_query](traces/native/20261112-join-reclamation/university_relation_query-adeb408f65.zip) | 20261112-join-reclamation | Qwen3-Next-80B-A3B-Instruct | 2 → 2 | task_failed | partial/failed | – |
| [university_relation_query](traces/native/20261123-actiii-nearmiss15-v47/university_relation_query-dcf4057aaf.zip) | 20261123-actiii-nearmiss15-v47 | DeepSeek V4 Pro | 3 → 2 | task_completed | succeeded | – |
| [university_relation_query](traces/native/20261129-native-sp-glm53-low-u59-v1/university_relation_query-f85ecd0254.zip) | 20261129-native-sp-glm53-low-u59-v1 | GLM-5.3 | 3 → 2 | task_completed | succeeded | – |
| [university_relation_query](traces/native/20261129-sp-v2-cost-minimal-six-ab-v1/university_relation_query-12285796ef.zip) | 20261129-sp-v2-cost-minimal-six-ab-v1 | GLM-5.3 | 3 → 3 | task_failed | partial/failed | – |
| [vba-userform-port](traces/native/20261025-vba-and-harbor/vba-userform-port-80d8da559d.zip) | 20261025-vba-and-harbor | deepseek/deepseek-v4.1-flash | 3 → 2 | task_failed | succeeded | – |
| [warehouse_cutover_assurance_spec_v4](traces/native/20261111-mixed16-qwen32b-value-v2-ab-v1/warehouse_cutover_assurance_spec_v4-b7892c86f3.zip) | 20261111-mixed16-qwen32b-value-v2-ab-v1 | DeepSeek V4 Pro | 3 → 3 | task_completed | succeeded | – |
| [weighted_voting](traces/native/20261120-upstream59-mp10-current-v1/weighted_voting-874e68dd0c.zip) | 20261120-upstream59-mp10-current-v1 | DeepSeek V4 Pro | 3 → 3 | task_failed | succeeded | – |
| [xtrace-0052](traces/native/20261017-extended-pilot-v2/xtrace-0052-1cb038cca3.zip) | 20261017-extended-pilot-v2 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [xtrace-0162](traces/native/20261017-extended-pilot-v2/xtrace-0162-a389942f25.zip) | 20261017-extended-pilot-v2 | DeepSeek V4 Pro | 2 → 1 | task_completed | succeeded | – |
| [xtrace-0213](traces/native/20261017-extended-pilot-v2/xtrace-0213-ce3ca08659.zip) | 20261017-extended-pilot-v2 | DeepSeek V4 Pro | 1 → 7 | task_completed | succeeded | – |
| [xtrace-0264](traces/native/20261017-extended-pilot-v2/xtrace-0264-610ddd969d.zip) | 20261017-extended-pilot-v2 | DeepSeek V4 Pro | 1 → 5 | task_completed | succeeded | – |
| [xtrace-0352](traces/native/20261017-extended-pilot-v2/xtrace-0352-8fea1700a4.zip) | 20261017-extended-pilot-v2 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |
| [xtrace-0352](traces/native/20261017-extended-pilot-v2/xtrace-0352-b28d6c3baa.zip) | 20261017-extended-pilot-v2 | DeepSeek V4 Pro | 3 → 1 | task_completed | partial/failed | – |

## Codex CLI + SP

| Task | Cohort | Model | Widths | Root terminal | Join | Strict |
| --- | --- | --- | --- | --- | --- | --- |
| [MP26](traces/codex/C-QW/MP26.zip) | C-QW | Qwen3.8-Max | 2 → 3 → 4 → 4 → 4 → 4 | task_complete | all completed | Fail |
| [C031](traces/codex/C-GLM/C031.zip) | C-GLM | GLM-5.3 | 2 → 2 → 2 → 2 → 2 | task_complete | all completed | Fail |
| [MP15](traces/codex/C-QW/MP15.zip) | C-QW | Qwen3.8-Max | 2 → 3 → 3 → 4 → 4 | task_complete | all completed | Fail |
| [MP05](traces/codex/C-DS/MP05.zip) | C-DS | DeepSeek V4 Pro | 4 → 4 → 4 → 4 | task_complete | all completed | Pass |
| [MP05](traces/codex/C-QW/MP05.zip) | C-QW | Qwen3.8-Max | 4 → 2 → 2 → 4 | task_complete | all completed | Pass |
| [MS30](traces/codex/C-QW/MS30.zip) | C-QW | Qwen3.8-Max | 2 → 2 → 2 → 2 | task_complete | all completed | Fail |
| [C007](traces/codex/C-QW/C007.zip) | C-QW | Qwen3.8-Max | 2 → 2 → 3 | task_complete | all completed | Pass |
| [C039](traces/codex/C-DS/C039.zip) | C-DS | DeepSeek V4 Pro | 2 → 2 → 3 | task_complete | all completed | Fail |
| [C049](traces/codex/C-DS/C049.zip) | C-DS | DeepSeek V4 Pro | 2 → 2 → 3 | task_complete | all completed | Fail |
| [C056](traces/codex/C-DS/C056.zip) | C-DS | DeepSeek V4 Pro | 2 → 3 → 3 | task_complete | all completed | Pass |
| [MP13](traces/codex/C-QW/MP13.zip) | C-QW | Qwen3.8-Max | 3 → 4 → 4 | task_complete | all completed | Pass |
| [MP20](traces/codex/C-QW/MP20.zip) | C-QW | Qwen3.8-Max | 2 → 4 → 4 | task_complete | all completed | Pass |
| [MS23](traces/codex/C-GLM/MS23.zip) | C-GLM | GLM-5.3 | 2 → 2 → 2 | task_complete | all completed | Pass |
| [MS42](traces/codex/C-DS/MS42.zip) | C-DS | DeepSeek V4 Pro | 3 → 3 → 2 | task_complete | all completed | Pass |
| [C007](traces/codex/C-DS/C007.zip) | C-DS | DeepSeek V4 Pro | 2 → 3 | task_complete | all completed | Pass |
| [C009](traces/codex/C-GLM/C009.zip) | C-GLM | GLM-5.3 | 2 → 3 | task_complete | all completed | Pass |
| [C011](traces/codex/C-DS/C011.zip) | C-DS | DeepSeek V4 Pro | 2 → 2 | task_complete | all completed | Pass |
| [C031](traces/codex/C-DS/C031.zip) | C-DS | DeepSeek V4 Pro | 2 → 2 | task_complete | all completed | Fail |
| [C033](traces/codex/C-QW/C033.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Fail |
| [C039](traces/codex/C-QW/C039.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Pass |
| [C067](traces/codex/C-DS/C067.zip) | C-DS | DeepSeek V4 Pro | 2 → 2 | task_complete | all completed | Pass |
| [C068](traces/codex/C-QW/C068.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Fail |
| [C077](traces/codex/C-DS/C077.zip) | C-DS | DeepSeek V4 Pro | 2 → 3 | task_complete | all completed | Pass |
| [C077](traces/codex/C-GLM/C077.zip) | C-GLM | GLM-5.3 | 2 → 2 | task_complete | all completed | Pass |
| [MP01](traces/codex/C-QW/MP01.zip) | C-QW | Qwen3.8-Max | 3 → 4 | task_complete | all completed | Fail |
| [MP03](traces/codex/C-QW/MP03.zip) | C-QW | Qwen3.8-Max | 2 → 4 | task_complete | all completed | Fail |
| [MP04](traces/codex/C-QW/MP04.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Pass |
| [MP06](traces/codex/C-DS/MP06.zip) | C-DS | DeepSeek V4 Pro | 3 → 3 | task_complete | all completed | Pass |
| [MP06](traces/codex/C-QW/MP06.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Fail |
| [MP09](traces/codex/C-QW/MP09.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Fail |
| [MP10](traces/codex/C-DS/MP10.zip) | C-DS | DeepSeek V4 Pro | 4 → 4 | task_complete | all completed | Pass |
| [MP10](traces/codex/C-GLM/MP10.zip) | C-GLM | GLM-5.3 | 2 → 2 | task_complete | all completed | Pass |
| [MP10](traces/codex/C-QW/MP10.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Fail |
| [MP14](traces/codex/C-QW/MP14.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Pass |
| [MP16](traces/codex/C-DS/MP16.zip) | C-DS | DeepSeek V4 Pro | 4 → 4 | task_complete | all completed | Pass |
| [MP16](traces/codex/C-QW/MP16.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Pass |
| [MP18](traces/codex/C-DS/MP18.zip) | C-DS | DeepSeek V4 Pro | 3 → 4 | task_complete | all completed | Pass |
| [MP18](traces/codex/C-QW/MP18.zip) | C-QW | Qwen3.8-Max | 2 → 4 | task_complete | all completed | Pass |
| [MP19](traces/codex/C-QW/MP19.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Fail |
| [MP22](traces/codex/C-QW/MP22.zip) | C-QW | Qwen3.8-Max | 2 → 4 | task_complete | all completed | Pass |
| [MP23](traces/codex/C-QW/MP23.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Pass |
| [MP26](traces/codex/C-GLM/MP26.zip) | C-GLM | GLM-5.3 | 3 → 2 | task_complete | all completed | Pass |
| [MS11](traces/codex/C-DS/MS11.zip) | C-DS | DeepSeek V4 Pro | 2 → 3 | task_complete | all completed | Pass |
| [MS12](traces/codex/C-GLM/MS12.zip) | C-GLM | GLM-5.3 | 2 → 2 | task_complete | all completed | Pass |
| [MS12](traces/codex/C-QW/MS12.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Pass |
| [MS14](traces/codex/C-GLM/MS14.zip) | C-GLM | GLM-5.3 | 3 → 2 | task_complete | all completed | Fail |
| [MS23](traces/codex/C-QW/MS23.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Pass |
| [MS28](traces/codex/C-QW/MS28.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Fail |
| [MS29](traces/codex/C-DS/MS29.zip) | C-DS | DeepSeek V4 Pro | 2 → 2 | task_complete | all completed | Pass |
| [MS41](traces/codex/C-DS/MS41.zip) | C-DS | DeepSeek V4 Pro | 2 → 2 | task_complete | all completed | Fail |
| [MS41](traces/codex/C-QW/MS41.zip) | C-QW | Qwen3.8-Max | 2 → 2 | task_complete | all completed | Fail |
| [MS42](traces/codex/C-GLM/MS42.zip) | C-GLM | GLM-5.3 | 2 → 2 | task_complete | all completed | Pass |
| [MS42](traces/codex/C-QW/MS42.zip) | C-QW | Qwen3.8-Max | 2 → 3 | task_complete | all completed | Fail |
| [MP15](traces/codex/20261128-u6-codex-sp-gpt6luna-none-ab-v1/MP15.zip) | 20261128-u6-codex-sp-gpt6luna-none-ab-v1 | openai/gpt-6-luna | 3 → 3 → 3 → 3 | task_complete | mixed outcomes | – |
| [C007](traces/codex/20261203-u59-codex-sp-gpt56luna-medium-apiyi-v3/C007.zip) | 20261203-u59-codex-sp-gpt56luna-medium-apiyi-v3 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | mixed outcomes | – |
| [C068](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-v1/C068.zip) | 20261130-u12-codex-sp-gemini38-flash-high-v1 | google/gemini-3.8-flash | 2 → 2 → 2 | task_complete | all completed | – |
| [C009](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-v1/C009.zip) | 20261130-u12-codex-sp-gemini38-flash-high-v1 | google/gemini-3.8-flash | 2 → 2 | task_complete | all completed | – |
| [C079](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-v1/C079.zip) | 20261130-u12-codex-sp-gemini38-flash-high-v1 | google/gemini-3.8-flash | 2 → 2 | task_complete | all completed | – |
| [MP10](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-v1/MP10.zip) | 20261130-u12-codex-sp-gemini38-flash-high-v1 | google/gemini-3.8-flash | 2 → 2 | task_complete | all completed | – |
| [MP14](traces/codex/20261128-u59-codex-sp-gpt61terra-none-paced-v2/MP14.zip) | 20261128-u59-codex-sp-gpt61terra-none-paced-v2 | openai/gpt-6.1-terra | 4 → 2 | task_complete | all completed | – |
| [MP15](traces/codex/20261128-u2-codex-sp-gpt6luna-stable-retry-v2/MP15.zip) | 20261128-u2-codex-sp-gpt6luna-stable-retry-v2 | openai/gpt-6-luna | 4 → 4 | task_complete | all completed | – |
| [MP22](traces/codex/20261128-u59-codex-sp-gpt61terra-none-paced-v2/MP22.zip) | 20261128-u59-codex-sp-gpt61terra-none-paced-v2 | openai/gpt-6.1-terra | 4 → 2 | task_complete | all completed | – |
| [MP23](traces/codex/20261127-u59-codex-sp-glm53-low-quota-retry44-v1/MP23.zip) | 20261127-u59-codex-sp-glm53-low-quota-retry44-v1 | GLM-5.3 | 2 → 2 | task_complete | all completed | – |
| [MS12](traces/codex/20261201-u59-codex-sp-gpt56luna-medium-apiyi-v1/MS12.zip) | 20261201-u59-codex-sp-gpt56luna-medium-apiyi-v1 | gpt-5.6-luna | 2 → 2 | task_complete | mixed outcomes | – |
| [MS30](traces/codex/20261127-u59-codex-sp-glm53-low-quota-retry44-v1/MS30.zip) | 20261127-u59-codex-sp-glm53-low-quota-retry44-v1 | GLM-5.3 | 2 → 2 | task_complete | all completed | – |
| [MS41](traces/codex/20261130-u12-codex-sp-gemini38-flash-high-fault9-c3-v1/MS41.zip) | 20261130-u12-codex-sp-gemini38-flash-high-fault9-c3-v1 | google/gemini-3.8-flash | 2 → 2 | task_complete | mixed outcomes | – |

### Additional Codex runs

| Task | Cohort | Model | Widths | Root terminal | Join | Strict |
| --- | --- | --- | --- | --- | --- | --- |
| [C011](traces/codex/C-SP-013/C011-56d17fc7da08.zip) | C-SP-013 | gpt-5.6-luna | 2 → 2 → 2 → 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [MP13](traces/codex/C-SP-008/MP13-b40b40bb45fc.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [MS29](traces/codex/C-SP-005/MS29-3c849ee3243b.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 → 3 → 2 → 3 | task_complete | all completed | – |
| [C031](traces/codex/C-SP-014/C031-331e40c7289c.zip) | C-SP-014 | gpt-5.6-luna | 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [C039](traces/codex/C-SP-008/C039-7ab4afa9b5e0.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [C077](traces/codex/C-SP-009/C077-87a00f5ee0c2.zip) | C-SP-009 | gpt-5.6-luna | 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [C077](traces/codex/C-SP-013/C077-fff81926515c.zip) | C-SP-013 | gpt-5.6-luna | 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [MP05](traces/codex/C-SP-013/MP05-1c308a854d87.zip) | C-SP-013 | gpt-5.6-luna | 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [MS42](traces/codex/C-SP-008/MS42-1ce6cc771ae5.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 → 2 | task_complete | all completed | – |
| [C007](traces/codex/C-SP-006/C007-7ea26cbacf2e.zip) | C-SP-006 | gpt-5.6-luna | 3 → 2 → 2 | task_complete | all completed | – |
| [C008](traces/codex/C-SP-005/C008-36b7ed088ba7.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 → 3 | task_complete | all completed | – |
| [C008](traces/codex/C-SP-008/C008-6d723ba75fdc.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [C011](traces/codex/C-SP-005/C011-a5757edd8fd7.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [C031](traces/codex/C-SP-005/C031-7da608f0239b.zip) | C-SP-005 | gpt-5.6-luna | 3 → 2 → 2 | task_complete | all completed | – |
| [C033](traces/codex/C-SP-008/C033-b4b412923511.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [C033](traces/codex/C-SP-013/C033-2ed0008eec9d.zip) | C-SP-013 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | mixed outcomes | – |
| [C039](traces/codex/C-SP-006/C039-5b06198af134.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [C062](traces/codex/C-SP-008/C062-0ec52af7be2a.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | mixed outcomes | – |
| [C062](traces/codex/C-SP-009/C062-92e05b74d72e.zip) | C-SP-009 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [C068](traces/codex/C-SP-005/C068-9769bc082f03.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [MP02](traces/codex/C-SP-005/MP02-2e8528be9356.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 → 3 | task_complete | all completed | – |
| [MP02](traces/codex/C-SP-008/MP02-1825074b267f.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [MP04](traces/codex/C-SP-013/MP04-aaac3a7ce6a5.zip) | C-SP-013 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | mixed outcomes | – |
| [MP16](traces/codex/C-SP-005/MP16-78d42db223ce.zip) | C-SP-005 | gpt-5.6-luna | 2 → 3 → 3 | task_complete | all completed | – |
| [MP20](traces/codex/C-SP-006/MP20-3a5bd6813e88.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [MP22](traces/codex/C-SP-001/MP22-37714d290c5a.zip) | C-SP-001 | gpt-5.4-mini | 2 → 2 → 2 | task_complete | all completed | – |
| [MP23](traces/codex/C-SP-006/MP23-c99ae996e421.zip) | C-SP-006 | gpt-5.6-luna | 3 → 2 → 2 | task_complete | all completed | – |
| [MP24](traces/codex/C-SP-009/MP24-b9552fcc1b51.zip) | C-SP-009 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [MS02](traces/codex/C-SP-008/MS02-7da3614b3e5e.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [MS11](traces/codex/C-SP-005/MS11-a0610cf40e1c.zip) | C-SP-005 | gpt-5.6-luna | 2 → 3 → 2 | task_complete | all completed | – |
| [MS14](traces/codex/C-SP-005/MS14-61ab04518982.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 → 3 | task_complete | all completed | – |
| [MS14](traces/codex/C-SP-008/MS14-b6d25a92c53e.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [MS42](traces/codex/C-SP-006/MS42-ce5727eca4bc.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 → 2 | task_complete | all completed | – |
| [C007](traces/codex/C-SP-005/C007-4ce9f8ee80c6.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C007](traces/codex/C-SP-008/C007-a8d81d68b9a7.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C008](traces/codex/C-SP-001/C008-7ec5b4796c0c.zip) | C-SP-001 | gpt-5.4-mini | 2 → 2 | task_complete | all completed | – |
| [C009](traces/codex/C-SP-005/C009-0ce0946ec61b.zip) | C-SP-005 | gpt-5.6-luna | 2 → 3 | task_complete | all completed | – |
| [C009](traces/codex/C-SP-005/C009-bb2c6313e419.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C009](traces/codex/C-SP-013/C009-3efbd108efb6.zip) | C-SP-013 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C011](traces/codex/C-SP-008/C011-f27f425e3b52.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C049](traces/codex/C-SP-009/C049-451ade190786.zip) | C-SP-009 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C055](traces/codex/C-SP-005/C055-7a5195c94506.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C058](traces/codex/C-SP-006/C058-d5530edf9af0.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C058](traces/codex/C-SP-015/C058-02f8a194b9c5.zip) | C-SP-015 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [C069](traces/codex/C-SP-006/C069-795fb4263d7c.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP01](traces/codex/C-SP-005/MP01-8e8bfcc9c11a.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP01](traces/codex/C-SP-008/MP01-d39234068a4b.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP05](traces/codex/C-SP-006/MP05-63377d35cdff.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP05](traces/codex/C-SP-008/MP05-6b6b8f4f9fe4.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP06](traces/codex/C-SP-005/MP06-fbb3322de3dc.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP06](traces/codex/C-SP-014/MP06-b43b2f9f9666.zip) | C-SP-014 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP07](traces/codex/C-SP-005/MP07-7fac5575d06b.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | mixed outcomes | – |
| [MP07](traces/codex/C-SP-008/MP07-03534dd98c1f.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | mixed outcomes | – |
| [MP08](traces/codex/C-SP-008/MP08-6ea2c39c9753.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP12](traces/codex/C-SP-005/MP12-d4c480a7b32d.zip) | C-SP-005 | gpt-5.6-luna | 3 → 3 | task_complete | all completed | – |
| [MP15](traces/codex/C-SP-009/MP15-47cccffadc9b.zip) | C-SP-009 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP19](traces/codex/C-SP-009/MP19-8ff20a9ab5cc.zip) | C-SP-009 | gpt-5.6-luna | 2 → 2 | task_complete | mixed outcomes | – |
| [MP20](traces/codex/C-SP-001/MP20-1d0ba90cf611.zip) | C-SP-001 | gpt-5.4-mini | 2 → 2 | task_complete | mixed outcomes | – |
| [MP21](traces/codex/C-SP-001/MP21-d94e7dc496de.zip) | C-SP-001 | gpt-5.4-mini | 2 → 2 | task_complete | all completed | – |
| [MP21](traces/codex/C-SP-006/MP21-5dfefe2ea3e1.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MP22](traces/codex/C-SP-005/MP22-d6439b5ac36f.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MS23](traces/codex/C-SP-005/MS23-7f8847fafe08.zip) | C-SP-005 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MS30](traces/codex/C-SP-008/MS30-8cfa8abdc27a.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MS30](traces/codex/C-SP-013/MS30-5874813e9469.zip) | C-SP-013 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MS41](traces/codex/C-SP-006/MS41-bbc73bb3a50a.zip) | C-SP-006 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |
| [MS41](traces/codex/C-SP-008/MS41-d7e8d7bc3636.zip) | C-SP-008 | gpt-5.6-luna | 2 → 2 | task_complete | all completed | – |

## DeepSeek Harness + SP

The archived sessions each contain one wave.
