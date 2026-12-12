from __future__ import annotations

from dataclasses import asdict, is_dataclass
from functools import partial
from typing import Any

from .utils import valid_latency
from psyflow import StimUnit, next_trial_id, set_trial_context


def _response_trigger_map(settings: Any, keys: list[str]) -> dict[str, int | None]:
    return {key: settings.triggers.get(f"response_{key}") for key in keys}


def _phase_context(
    unit: StimUnit,
    *,
    trial_id: int,
    phase: str,
    deadline_s: float | None,
    valid_keys: list[str],
    block_id: str,
    condition_id: str,
    task_factors: dict[str, Any],
    stim_id: str,
) -> None:
    set_trial_context(
        unit,
        trial_id=trial_id,
        phase=phase,
        deadline_s=deadline_s,
        valid_keys=valid_keys,
        block_id=block_id,
        condition_id=condition_id,
        task_factors=task_factors,
        stim_id=stim_id,
        stim_features=task_factors,
    )


def run_trial(
    win,
    kb,
    settings,
    condition,
    stim_bank,
    trigger_runtime,
    block_id=None,
    block_idx=None,
):
    """Run one pre-scheduled motor, practice, or learning trial."""

    trial_id = int(next_trial_id())
    if is_dataclass(condition):
        spec = asdict(condition)
    else:
        spec = dict(condition)
    phase = str(spec["phase"])
    condition_id = str(spec["condition_id"])
    correct_key = str(spec["correct_key"]).lower()
    response_keys = [str(key).lower() for key in settings.response_keys]
    block_id_value = str(block_id or phase)
    block_idx_value = int(block_idx or 0)
    mapping_structure = str(spec.get("mapping_structure") or settings.mapping_structure)
    make_unit = partial(StimUnit, win=win, kb=kb, runtime=trigger_runtime)

    task_factors = {
        **spec,
        "phase": phase,
        "correct_key": correct_key,
        "mapping_structure": mapping_structure,
        "block_idx": block_idx_value,
    }
    trial_data: dict[str, Any] = {
        "trial_id": trial_id,
        "run_mode": settings.run_mode,
        "subject_id": settings.subject_id,
        "synthetic_fixture": settings.run_mode != "human",
        "schedule_seed": settings.block_seed[block_idx_value],
        "is_warmup": spec.get("is_warmup"),
        "block_id": block_id_value,
        "block_idx": block_idx_value,
        "phase": phase,
        "condition_id": condition_id,
        "mapping_structure": mapping_structure,
        "stimulus_id": spec.get("stimulus_id"),
        "correct_key": correct_key,
        "response_key": "",
        "response_rt_s": None,
        "response_correct": False,
        "timed_out": False,
        "first_response_correct": None,
        "attempt_count": 0,
        "previous_stimulus_id": spec.get("previous_stimulus_id"),
        "previous_correct_key": spec.get("previous_correct_key"),
        "feature_change_count": spec.get("feature_change_count"),
        "graph_path_distance": spec.get("graph_path_distance"),
        "shape": spec.get("shape"),
        "color": spec.get("color"),
        "pattern": spec.get("pattern"),
    }

    if phase == "motor_baseline":
        target_position = int(spec["target_position"])
        motor_response_keys = [correct_key] + [key for key in response_keys if key != correct_key]
        response_key = ""
        first_rt = None
        attempt_count = 0
        while response_key != correct_key:
            attempt_count += 1
            unit = make_unit(unit_label=f"motor_response_attempt_{attempt_count}")
            for position in range(1, 9):
                unit.add_stim(stim_bank.get(f"motor_box_{position}"))
            unit.add_stim(stim_bank.get(f"motor_target_{target_position}"))
            _phase_context(
                unit,
                trial_id=trial_id,
                phase="motor_response",
                deadline_s=float(settings.motor_response_window_s),
                valid_keys=motor_response_keys,
                block_id=block_id_value,
                condition_id=condition_id,
                task_factors={**task_factors, "attempt": attempt_count},
                stim_id=f"motor_target_{target_position}",
            )
            unit.capture_response(
                keys=motor_response_keys,
                correct_keys=[correct_key],
                duration=float(settings.motor_response_window_s),
                onset_trigger=settings.triggers.get(f"motor_target_{target_position}"),
                response_trigger=_response_trigger_map(settings, motor_response_keys),
            ).to_dict(trial_data)
            response_key = str(unit.get_state("response", "") or "").lower()
            if attempt_count == 1:
                first_rt = unit.get_state("rt", None)
                trial_data["first_response_correct"] = response_key == correct_key

        trial_data.update(
            {
                "response_key": response_key,
                "response_rt_s": valid_latency(first_rt, settings.motor_response_window_s),
                "response_correct": True,
                "timed_out": False,
                "attempt_count": attempt_count,
            }
        )
        white_unit = make_unit(unit_label="motor_white_interval")
        for position in range(1, 9):
            white_unit.add_stim(stim_bank.get(f"motor_box_{position}"))
        _phase_context(
            white_unit,
            trial_id=trial_id,
            phase="motor_white_interval",
            deadline_s=float(settings.motor_white_interval_s),
            valid_keys=[],
            block_id=block_id_value,
            condition_id=condition_id,
            task_factors=task_factors,
            stim_id="motor_all_white",
        )
        white_unit.show(
            duration=float(settings.motor_white_interval_s),
            onset_trigger=settings.triggers.get("motor_white_interval"),
        ).to_dict(trial_data)
        return trial_data

    stimulus_id = str(spec["stimulus_id"])
    valid_keys = ["h", "j", "k"] if phase == "practice" else response_keys
    response_window = (
        float(settings.practice_response_window_s)
        if phase == "practice"
        else float(settings.learning_response_window_s)
    )
    response_unit = make_unit(unit_label=f"{phase}_response").add_stim(stim_bank.get(stimulus_id))
    _phase_context(
        response_unit,
        trial_id=trial_id,
        phase=f"{phase}_response",
        deadline_s=response_window if phase == "learning" else None,
        valid_keys=valid_keys,
        block_id=block_id_value,
        condition_id=condition_id,
        task_factors=task_factors,
        stim_id=stimulus_id,
    )
    onset_trigger = (
        settings.triggers.get("practice_cue")
        if phase == "practice"
        else settings.triggers.get(f"learning_stimulus_{settings.conditions.index(stimulus_id) + 1}")
    )
    response_unit.capture_response(
        keys=valid_keys,
        correct_keys=[correct_key],
        duration=response_window,
        onset_trigger=onset_trigger,
        response_trigger=_response_trigger_map(settings, valid_keys),
        timeout_trigger=settings.triggers.get("response_timeout") if phase == "learning" else None,
    ).to_dict(trial_data)

    response_key = str(response_unit.get_state("response", "") or "").lower()
    response_rt = response_unit.get_state("rt", None)
    timed_out = response_key == ""
    response_correct = response_key == correct_key
    trial_data.update(
        {
            "response_key": response_key,
            "response_rt_s": valid_latency(response_rt, response_window) if response_key else None,
            "response_correct": response_correct,
            "timed_out": timed_out,
            "first_response_correct": response_correct if response_key else None,
            "attempt_count": 1,
        }
    )

    if timed_out:
        feedback_id = "feedback_timeout"
        feedback_trigger = settings.triggers.get("feedback_timeout")
    elif response_correct:
        feedback_id = "feedback_correct"
        feedback_trigger = settings.triggers.get("feedback_correct")
    else:
        feedback_id = "feedback_incorrect"
        feedback_trigger = settings.triggers.get("feedback_incorrect")

    feedback_unit = make_unit(unit_label=f"{phase}_feedback").add_stim(stim_bank.get(feedback_id))
    _phase_context(
        feedback_unit,
        trial_id=trial_id,
        phase=f"{phase}_feedback",
        deadline_s=float(settings.feedback_duration_s),
        valid_keys=[],
        block_id=block_id_value,
        condition_id=condition_id,
        task_factors={
            **task_factors,
            "response_key": response_key,
            "response_correct": response_correct,
            "timed_out": timed_out,
        },
        stim_id=feedback_id,
    )
    feedback_unit.show(
        duration=float(settings.feedback_duration_s),
        onset_trigger=feedback_trigger,
    ).to_dict(trial_data)
    return trial_data
