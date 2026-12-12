from copy import deepcopy
from pathlib import Path
import pytest
import yaml

from src.utils import validate_protocol, valid_latency

BASE = Path(__file__).resolve().parents[1] / "config"


def test_counts_and_registration():
    raw = yaml.safe_load((BASE / "config.yaml").read_text(encoding="utf8"))
    validate_protocol(raw, "human")
    for path in BASE.glob("config_*.yaml"):
        profile = yaml.safe_load(path.read_text(encoding="utf8"))
        data = deepcopy(raw)
        for field in ("task", "timing", "stimuli"):
            data[field].update(profile[field])
        mode = "sim" if "sim" in profile else "qa"
        data[mode] = profile[mode]
        validate_protocol(data, mode)
        with pytest.raises(ValueError):
            validate_protocol(data, "human")
    raw["task"]["structured_mapping"]["red_circle_dots"] = "l"
    with pytest.raises(ValueError):
        validate_protocol(raw, "human")


def test_invalid_latency():
    for value in [None, False, float("nan"), float("inf"), -0.1, 2.51]:
        assert valid_latency(value, 2.5) is None
    assert valid_latency(2.5, 2.5) == 2.5
