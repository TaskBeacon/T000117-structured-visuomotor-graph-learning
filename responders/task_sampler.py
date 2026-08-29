from __future__ import annotations

from dataclasses import dataclass
import random
from typing import Any

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


class ScriptedResponder:
    def start_session(self, session: SessionInfo, rng: Any) -> None:
        return None

    def on_feedback(self, feedback: Feedback) -> None:
        return None

    def end_session(self) -> None:
        return None

    def act(self, observation: Observation) -> Action:
        keys = [str(key).lower() for key in observation.valid_keys]
        if not keys:
            return Action(key=None, rt_s=None)
        correct_key = str(observation.task_factors.get("correct_key", "")).lower()
        if correct_key in keys:
            return Action(key=correct_key, rt_s=0.05)
        return Action(key="space" if "space" in keys else keys[0], rt_s=0.05)


@dataclass
class TaskSamplerResponder:
    error_rate: float = 0.12
    timeout_rate: float = 0.05
    mean_rt_s: float = 0.55
    rt_sd_s: float = 0.08

    def __post_init__(self) -> None:
        self._rng: Any = None

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def on_feedback(self, feedback: Feedback) -> None:
        return None

    def end_session(self) -> None:
        self._rng = None

    def _random(self) -> float:
        return float(self._rng.random()) if hasattr(self._rng, "random") else random.random()

    def _normal(self, mean: float, sd: float) -> float:
        if hasattr(self._rng, "normal"):
            return float(self._rng.normal(mean, sd))
        if hasattr(self._rng, "gauss"):
            return float(self._rng.gauss(mean, sd))
        return random.gauss(mean, sd)

    def act(self, observation: Observation) -> Action:
        keys = [str(key).lower() for key in observation.valid_keys]
        if not keys:
            return Action(key=None, rt_s=None)
        correct_key = str(observation.task_factors.get("correct_key", "")).lower()
        phase = str(observation.phase)
        if correct_key not in keys:
            return Action(key="space" if "space" in keys else keys[0], rt_s=0.05)
        if phase.startswith("motor_response") or phase.startswith("practice_response"):
            return Action(key=correct_key, rt_s=0.05)
        if self._random() < self.timeout_rate:
            return Action(key=None, rt_s=None, meta={"kind": "timeout"})
        chosen = correct_key
        if self._random() < self.error_rate:
            chosen = next(key for key in keys if key != correct_key)
        rt_s = max(0.12, self._normal(self.mean_rt_s, self.rt_sd_s))
        return Action(key=chosen, rt_s=rt_s, meta={"kind": "learning_response"})
