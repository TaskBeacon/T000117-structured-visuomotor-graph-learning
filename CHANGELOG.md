# CHANGELOG

## Unreleased

### Changed

- Record actual phase seeds, subject, mapping, warmups and run provenance.
- Validate counts, cue assets, hierarchy, key layout and timing before trials.

### Fixed

- Keep invalid and missing latencies out of correct-response averages.
- Separate diagnostic and research schedules and retain the 717-trial design.

## [0.1.0] - 2026-08-29

### Added

- Implemented the Experiment 1/3 visuomotor learning procedure with structured
  and same-stimulus unstructured mapping groups.
- Added a pairwise-balanced eight-finger motor RT baseline, simplified 15-trial
  familiarization, and 55 presentations per formal stimulus.
- Added eight reference-aligned SVG sources with rendered PNG runtime assets,
  plus config-driven Chinese instructions and feedback.
- Added reproducible transition annotations, QA and simulation profiles, and
  literature-to-parameter/stimulus traceability artifacts.
- Added an evidence-checked TaskBeacon task-flow figure covering motor,
  practice, structured, and unstructured trials.

### Changed

- Unified the structured Experiment 1 mapping and same-stimulus unstructured
  Experiment 3 mapping behind an experimenter-facing group selection.

### Fixed

- Ensured each ordered motor transition is represented equally while keeping
  trial identities, response capture, timing, and persistence PsyFlow-native.
- Made scheduled trial conditions immutable for BlockUnit distribution logging
  and aligned scripted simulation with the current correct motor key.
