# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| `response_keys` | `task.response_keys` | `A/S/D/F/H/J/K/L` | `paper_001` | Methods, Experiment 1, RT baseline and learning task | `direct` | Four fingers on each hand. |
| `motor_pair_coverage` | `task.motor_pair_repetitions` | `4` | `paper_001` | Methods, Experiment 1: all pairwise transitions appeared at least four times | `direct` | Seeded Eulerian traversal guarantees equal ordered-pair coverage. |
| `motor_warmup` | `task.motor_warmup_trials` | `5` | `paper_001` | Methods, Experiment 1: first five baseline trials excluded | `adapted` | Five seeded warm-up targets precede the fully balanced sequence. |
| `motor_intertrial` | `timing.motor_white_interval_s` | `0.10 s` | `paper_001` | Methods, Experiment 1: all squares white for 100 ms | `direct` | Begins only after a correct motor response. |
| `practice_trials` | `task.practice_trial_count` | `15` | `paper_001` | Methods, Experiment 1: 15 simplified trials | `direct` | Three distinct emoji mapped to H/J/K. |
| `practice_deadline` | `timing.practice_response_window_s` | `3600 s operational ceiling` | `paper_001` | Methods, Experiment 1: unrestricted trial duration | `adapted` | A one-hour ceiling operationalizes unrestricted response without a framework-specific infinite duration. |
| `learning_exposure` | `task.learning_block_count`, `task.learning_trials_per_block` | `5 × 88 = 440; 55 per stimulus` | `paper_001` | Methods, Experiment 3: 55 iterations of each of eight stimuli | `adapted` | Five balanced blocks provide breaks while preserving exact exposure. |
| `learning_deadline` | `timing.learning_response_window_s` | `2.50 s` | `paper_001` | Methods, Experiment 1 | `direct` | Timeout leads to faster-response feedback. |
| `feedback_duration` | `timing.feedback_duration_s` | `0.75 s` | `paper_001` | Methods, Experiment 1; Figure 1c | `direct` | Correct, incorrect, and timeout branches use the same duration. |
| `structured_mapping` | `task.structured_mapping` | `shape > colour > pattern` | `paper_001` | Figure 1b | `adapted` | Uses the paper's illustrated assignment as a stable distributable default. |
| `unstructured_mapping` | `task.unstructured_mapping` | `Figure 3i pseudorandom assignment` | `paper_001` | Figure 3i; Methods, Experiment 3 | `direct` | Same three-feature stimuli, mapping chosen to minimize intuitive hierarchy. |
| `mapping_group` | `subinfo_fields.mapping_structure` | `structured` or `unstructured` | `paper_001` | Experiments 1 and 3 | `adapted` | Experimenter-facing group choice unifies the two protocols in one package. |
| `qa_counts` | `config_qa.yaml`, simulation profiles | `1 pair coverage; 3 practice; 8 learning` | `paper_001` | Full task mechanism | `inferred` | Short profiles cover every phase and all learning stimuli without changing single-trial semantics. |
