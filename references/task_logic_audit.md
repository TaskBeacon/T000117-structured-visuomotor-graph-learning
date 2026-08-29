# Task Logic Audit

This audit was derived directly from Trach and McDougle (2025), especially
Figure 1, Figure 3, and the Methods sections for Experiments 1 and 3. It was
written before the task runtime implementation.

## 1. Paradigm Intent

- Task: Structured Visuomotor Graph Learning
- Primary construct: learning and retrieval of structured visuomotor associations
- Manipulated factors: between-participant mapping structure (`structured` or
  `unstructured`); eight stimulus identities formed by two values on each of
  three visual dimensions (shape, colour, pattern); current and previous finger
  responses.
- Dependent measures: trial accuracy, response time, timeout rate, feature
  transition, response transition, and hierarchical graph path distance.
- Key citations: Trach & McDougle (2025), Figure 1, Figure 3, and Methods.

## 2. Block/Trial Workflow

### Block Structure

- Total blocks: one motor-baseline block, one 15-trial simplified practice
  block, and five 88-trial learning blocks.
- Trials per block: motor baseline contains five warm-up trials followed by a
  deterministic sequence covering every ordered pair of the eight response
  keys four times; practice contains 15 trials; learning contains 88 trials per
  block (440 total, 55 presentations of each of eight stimuli).
- Randomization/counterbalancing: the motor sequence is seeded and satisfies
  the pairwise-transition constraint. Practice and learning orders are seeded.
  Learning conditions are independently randomized and exactly balanced. The
  experimenter selects the mapping group in the subject form. The selected
  group stays fixed for the full session and is not disclosed to participants.
- Condition weight policy: the eight learning stimulus IDs have equal weights
  in `task.condition_weights`; runtime resolves them with
  `TaskSettings.resolve_condition_weights()`.
- Condition generation method: the motor baseline uses a documented custom
  generator because a simple label schedule cannot guarantee at least four of
  every ordered finger-to-finger transition. The learning phase uses built-in
  `BlockUnit.generate_conditions(...)`.
- Generated condition data shape: motor trials pass dictionaries containing
  the target key and serial position; practice trials pass emoji IDs and their
  correct keys; learning trials pass scalar stimulus IDs which `run_trial.py`
  resolves through the selected mapping table.
- Runtime-generated trial values: no core experimental factor is randomized
  inside `run_trial.py`. Mapping group, target identity, and correct key are
  determined before each trial reaches the trial runner.

### Trial State Machine

1. Motor baseline response
   - Onset trigger: target-position-specific motor onset.
   - Stimuli shown: eight squares spatially aligned to A/S/D/F and H/J/K/L;
     seven white and the target square green.
   - Valid keys: A, S, D, F, H, J, K, L.
   - Timeout behavior: no timeout; incorrect presses are recorded and the same
     display remains until the correct target key is pressed.
   - Next state: 100 ms all-white interval, then the next motor trial.
2. Simplified practice response
   - Onset trigger: practice cue onset.
   - Stimuli shown: one of three readily distinguishable emoji.
   - Valid keys: H, J, K.
   - Timeout behavior: unrestricted, matching the Methods.
   - Next state: 750 ms correct/incorrect feedback.
3. Learning response
   - Onset trigger: stimulus-specific learning onset.
   - Stimuli shown: one patterned geometric stimulus.
   - Valid keys: A, S, D, F, H, J, K, L.
   - Timeout behavior: after 2.5 s, show a 750 ms prompt to respond faster.
   - Next state: 750 ms correct/incorrect/timeout feedback, then the next trial.

## 3. Condition Semantics

For learning, the eight condition tokens are the full factorial combinations
of `square|circle`, `red|purple`, and `dots|stripes`.

- Structured mapping: shape selects hand, colour selects the finger couplet,
  and pattern selects the finger within a couplet, reproducing the example in
  Figure 1b. From left to right, keys are A/S/D/F/H/J/K/L.
- Unstructured mapping: the same eight feature conjunctions are assigned to
  keys using the pseudorandom arrangement shown in Figure 3i, minimizing
  learnable intuitive motor hierarchy while retaining identical stimuli.
- Outcome rules: response accuracy is deterministic. Feedback reports correct,
  incorrect, or too slow. No reward accumulation or adaptive remapping occurs.
- Participant-facing text source: all wording and static feedback are defined
  in config stimuli. Geometric cue artwork is stored as audited SVG assets.
- Localization strategy: wording and fonts can be changed in config without
  editing `run_trial.py`; stimulus IDs and response semantics remain stable.

## 4. Response and Scoring Rules

- Response mapping: motor and learning keys are A/S/D/F (left hand) and H/J/K/L
  (right hand); practice keys are H/J/K.
- Response key source: config fields and the selected config mapping table.
- Missing-response policy: learning trials time out at 2.5 s; motor baseline and
  simplified practice do not time out.
- Correctness logic: the normalized response key equals the precomputed correct
  key for the target/stimulus.
- Reward/penalty updates: none. Correct trials display `★ +1`, incorrect trials
  display `×`, and timeouts display a faster-response prompt for 750 ms.
- Running metrics: block/session accuracy, correct RT, timeouts, transition key,
  number of changed features, and graph path distance (0/2/4/6 for the
  structured hierarchy).

## 5. Stimulus Layout Plan

- Motor baseline screen:
  - Stimulus IDs: eight square positions plus one green target overlay.
  - Layout anchors: `[-420,-300,-180,-60,60,180,300,420]` px at y=0, with a
    90 px gap separating F and H.
  - Size/spacing: 62 px squares; explicit positions prevent overlap.
  - Readability check: target colour and spatial alignment must be visible at
    1280×720 and remain within the central horizontal field.
- Mapping preview screen:
  - Stimulus IDs: all eight feature-conjunction SVGs.
  - Layout anchors: a 4×2 grid at x `[-330,-110,110,330]` and y `[120,-120]`.
  - Size/spacing: 140×140 px SVGs with 220 px horizontal and 240 px vertical
    center spacing.
  - Readability check: every pattern, colour, and outline remains distinct;
    no key labels or mapping structure are shown.
- Learning screen:
  - Stimulus IDs: exactly one centered 190×190 px SVG.
  - No simultaneous labels or debug tokens are shown.

## 6. Trigger Plan

- Experiment: start `1`, end `2`.
- Blocks: motor baseline start/end `10/11`, practice start/end `12/13`, learning
  start/end `14/15`.
- Motor target onsets: `21` through `28`; all-white interval `29`.
- Practice cue onset `30`; learning stimulus onsets `41` through `48`.
- Responses: A/S/D/F/H/J/K/L use `61` through `68`; timeout `69`.
- Feedback: correct `71`, incorrect `72`, timeout `73`.
- Instructions/preview/break/goodbye: `80` through `84`.

## 7. Architecture Decisions (Auditability)

- `main.py` runtime flow style: one explicit mode-aware flow with three visible
  task phases.
- `utils.py` used: yes, only for the constrained motor sequence, deterministic
  session mapping resolution, graph-distance annotations, and summary helpers.
- Custom controller used: no; the paradigm has deterministic mappings and no
  adaptive controller.
- Custom condition generation: only for the motor baseline pairwise-transition
  constraint. Learning uses PsyFlow-native balanced generation.
- Legacy/backward-compatibility fallback logic required: no.

## 8. Inference Log

- Decision: use the Figure 1b example feature-to-level assignment
  (`shape > colour > pattern`) as the fixed structured mapping.
  - Why inference was required: the paper counterbalanced six assignments across
    participants; one distributable task needs a stable, auditable default.
  - Citation-supported rationale: Figure 1b provides the exact visible mapping.
- Decision: expose mapping group as an experimenter-facing subject-form choice.
  - Why inference was required: the paper used separate experiments/groups, but
    a reusable task package must support both structures without code changes.
  - Citation-supported rationale: Experiments 1 and 3 differ specifically in
    structured versus pseudorandom mapping while retaining the task procedure.
- Decision: five warm-up motor trials precede the pairwise-balanced sequence.
  - Why inference was required: the paper excluded the first five baseline
    trials but did not publish their exact identities.
  - Citation-supported rationale: Methods explicitly exclude the first five
    trials and require every ordered transition at least four times.
