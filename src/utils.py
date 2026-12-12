from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import random
import math
from typing import Any, Iterable


KEY_ORDER = ("a", "s", "d", "f", "h", "j", "k", "l")


@dataclass(frozen=True)
class TrialSpec:
    """Immutable condition record compatible with ``BlockUnit`` distributions."""

    phase: str
    condition_id: str
    correct_key: str
    stimulus_id: str | None = None
    target_key: str | None = None
    target_position: int | None = None
    serial_position: int | None = None
    is_warmup: bool | None = None
    mapping_structure: str | None = None
    shape: str | None = None
    color: str | None = None
    pattern: str | None = None
    previous_stimulus_id: str | None = None
    previous_correct_key: str | None = None
    feature_change_count: int | None = None
    graph_path_distance: int | None = None
    serial_position_in_block: int | None = None


def build_pairwise_motor_sequence(
    keys: Iterable[str],
    pair_repetitions: int,
    warmup_trials: int,
    seed: int,
) -> list[TrialSpec]:
    """Build a seeded sequence containing every ordered key transition equally often."""

    key_list = [str(key).lower() for key in keys]
    if len(key_list) != len(set(key_list)) or not key_list:
        raise ValueError("Motor keys must be non-empty and unique.")
    repetitions = int(pair_repetitions)
    if repetitions < 1:
        raise ValueError("pair_repetitions must be at least 1.")

    rng = random.Random(int(seed))
    adjacency: dict[str, list[str]] = defaultdict(list)
    for source in key_list:
        for target in key_list:
            adjacency[source].extend([target] * repetitions)
        rng.shuffle(adjacency[source])

    start = rng.choice(key_list)
    stack = [start]
    circuit: list[str] = []
    while stack:
        vertex = stack[-1]
        if adjacency[vertex]:
            stack.append(adjacency[vertex].pop())
        else:
            circuit.append(stack.pop())
    pairwise_sequence = list(reversed(circuit))

    expected_edges = len(key_list) * len(key_list) * repetitions
    if len(pairwise_sequence) != expected_edges + 1:
        raise RuntimeError("Pairwise motor sequence did not cover the expected edges.")

    warmups = [rng.choice(key_list) for _ in range(max(0, int(warmup_trials)))]
    targets = warmups + pairwise_sequence
    return [
        TrialSpec(
            phase="motor_baseline",
            condition_id=f"motor_{target}",
            target_key=target,
            correct_key=target,
            target_position=key_list.index(target) + 1,
            serial_position=index + 1,
            is_warmup=index < len(warmups),
        )
        for index, target in enumerate(targets)
    ]


def build_practice_sequence(
    practice_mapping: dict[str, str],
    trial_count: int,
    seed: int,
) -> list[TrialSpec]:
    stimulus_ids = list(practice_mapping)
    if not stimulus_ids:
        raise ValueError("practice_mapping must not be empty.")
    rng = random.Random(int(seed))
    labels = [stimulus_ids[index % len(stimulus_ids)] for index in range(int(trial_count))]
    rng.shuffle(labels)
    return [
        TrialSpec(
            phase="practice",
            condition_id=stimulus_id,
            stimulus_id=stimulus_id,
            correct_key=str(practice_mapping[stimulus_id]).lower(),
            serial_position=index + 1,
        )
        for index, stimulus_id in enumerate(labels)
    ]


def resolve_mapping(settings: Any, mapping_structure: str) -> dict[str, str]:
    normalized = str(mapping_structure).strip().lower()
    if normalized not in {"structured", "unstructured"}:
        raise ValueError(f"Unsupported mapping structure: {mapping_structure}")
    raw = getattr(settings, f"{normalized}_mapping")
    mapping = {str(stimulus_id): str(key).lower() for stimulus_id, key in dict(raw).items()}
    expected = {str(item) for item in settings.conditions}
    if set(mapping) != expected:
        raise ValueError(f"{normalized}_mapping must cover exactly task.conditions")
    if set(mapping.values()) != set(str(key).lower() for key in settings.response_keys):
        raise ValueError(f"{normalized}_mapping must use every response key exactly once")
    return mapping


def feature_change_count(previous: dict[str, str] | None, current: dict[str, str]) -> int | None:
    if previous is None:
        return None
    return sum(previous[field] != current[field] for field in ("shape", "color", "pattern"))


def structured_graph_distance(previous_key: str | None, current_key: str) -> int | None:
    if previous_key is None:
        return None
    previous_index = KEY_ORDER.index(str(previous_key).lower())
    current_index = KEY_ORDER.index(str(current_key).lower())
    if previous_index == current_index:
        return 0
    previous_bits = (previous_index // 4, (previous_index % 4) // 2, previous_index % 2)
    current_bits = (current_index // 4, (current_index % 4) // 2, current_index % 2)
    if previous_bits[0] != current_bits[0]:
        return 6
    if previous_bits[1] != current_bits[1]:
        return 4
    return 2


def enrich_learning_conditions(
    labels: Iterable[str],
    mapping: dict[str, str],
    stimulus_features: dict[str, dict[str, str]],
    mapping_structure: str,
    previous: dict[str, str] | None,
) -> tuple[list[TrialSpec], dict[str, str] | None]:
    enriched: list[TrialSpec] = []
    prior = dict(previous) if previous else None
    for index, label in enumerate(labels):
        stimulus_id = str(label)
        features = {k: str(v) for k, v in dict(stimulus_features[stimulus_id]).items()}
        correct_key = mapping[stimulus_id]
        item = TrialSpec(
            phase="learning",
            condition_id=stimulus_id,
            stimulus_id=stimulus_id,
            correct_key=correct_key,
            mapping_structure=mapping_structure,
            shape=features["shape"],
            color=features["color"],
            pattern=features["pattern"],
            previous_stimulus_id=prior["stimulus_id"] if prior else None,
            previous_correct_key=prior["correct_key"] if prior else None,
            feature_change_count=feature_change_count(prior, features),
            graph_path_distance=structured_graph_distance(
                prior["correct_key"] if prior else None,
                correct_key,
            ),
            serial_position_in_block=index + 1,
        )
        enriched.append(item)
        prior = {"stimulus_id": stimulus_id, "correct_key": correct_key, **features}
    return enriched, prior


def summarize_learning(rows: Iterable[dict[str, Any]]) -> dict[str, float | int]:
    learning = [row for row in rows if row.get("phase") == "learning"]
    responded = [row for row in learning if not row.get("timed_out")]
    correct = [row for row in learning if row.get("response_correct")]
    correct_rts = [
        float(row["response_rt_s"])
        for row in correct
        if valid_latency(row.get("response_rt_s"), 2.5) is not None
    ]
    return {
        "trial_count": len(learning),
        "accuracy": len(correct) / len(learning) if learning else 0.0,
        "timeout_rate": (len(learning) - len(responded)) / len(learning) if learning else 0.0,
        "mean_correct_rt_ms": (sum(correct_rts) / len(correct_rts) * 1000.0) if correct_rts else 0.0,
    }


def valid_latency(value, deadline):
    if type(value) in (int, float) and math.isfinite(value) and 0 <= value <= deadline:
        return float(value)
    return None


def validate_protocol(raw, mode):
    """Reject short test profiles and drift from the fixed research design."""
    task = raw["task"]
    research = mode == "human"
    if (mode not in {"human", "qa", "sim"}
            or (research and ("qa" in raw or "sim" in raw or raw.get("responder")))
            or (not research and mode not in raw)):
        raise ValueError("Profile does not match run mode")
    fields = ("total_trials", "total_blocks", "motor_pair_repetitions", "motor_warmup_trials",
              "practice_trial_count", "learning_block_count", "learning_trials_per_block")
    expected = (717, 7, 4, 5, 15, 5, 88) if research else (77, 3, 1, 1, 3, 1, 8)
    if tuple(task[k] for k in fields) != expected:
        raise ValueError("Check motor, practice and learning counts")
    timing = raw["timing"]
    if research and tuple(timing[k] for k in ("motor_response_window_s", "motor_white_interval_s",
            "practice_response_window_s", "learning_response_window_s", "feedback_duration_s")) != (3600, .1, 3600, 2.5, .75):
        raise ValueError("Unexpected research timing")
    if tuple(task["response_keys"]) != KEY_ORDER or task["continue_key"] != "space":
        raise ValueError("Unexpected key positions")
    names = [f"{c}_{s}_{p}" for s in ("square", "circle") for c in ("red", "purple") for p in ("dots", "stripes")]
    if (task["conditions"] != names or task["condition_weights"] != dict.fromkeys(names, 1)
            or task["practice_mapping"] != dict(zip(("practice_cat","practice_frog","practice_panda"), "hjk"))):
        raise ValueError("Conditions, weights or practice mapping changed")
    for i, name in enumerate(names):
        color, shape, pattern = name.split("_")
        if (task["structured_mapping"][name] != "dfasklhj"[i]
                or task["unstructured_mapping"][name] != "ahjdflks"[i]
                or task["stimulus_features"][name] != dict(color=color, shape=shape, pattern=pattern)):
            raise ValueError("Unexpected stimulus mapping")
        for suffix in ("", "_preview"):
            if raw["stimuli"][name + suffix]["image"] != f"assets/{name}.png":
                raise ValueError("Incorrect stimulus asset")
