from collections import Counter

from src.utils import (
    build_pairwise_motor_sequence,
    enrich_learning_conditions,
    structured_graph_distance,
)


KEYS = ["a", "s", "d", "f", "h", "j", "k", "l"]


def test_pairwise_motor_sequence_covers_every_directed_transition_four_times():
    rows = build_pairwise_motor_sequence(KEYS, pair_repetitions=4, warmup_trials=5, seed=117117)
    pairwise = [row.target_key for row in rows[5:]]
    transitions = Counter(zip(pairwise, pairwise[1:]))
    assert len(pairwise) == 257
    assert transitions == Counter({(a, b): 4 for a in KEYS for b in KEYS})


def test_graph_distance_matches_nested_hand_couplet_finger_levels():
    assert structured_graph_distance("a", "a") == 0
    assert structured_graph_distance("a", "s") == 2
    assert structured_graph_distance("a", "d") == 4
    assert structured_graph_distance("a", "h") == 6


def test_learning_conditions_preserve_mapping_and_transition_annotations():
    mapping = {"one": "a", "two": "s"}
    features = {
        "one": {"shape": "square", "color": "red", "pattern": "dots"},
        "two": {"shape": "square", "color": "red", "pattern": "stripes"},
    }
    rows, last = enrich_learning_conditions(
        ["one", "two"], mapping, features, "structured", previous=None
    )
    assert rows[1].previous_stimulus_id == "one"
    assert rows[1].feature_change_count == 1
    assert rows[1].graph_path_distance == 2
    assert last["stimulus_id"] == "two"
