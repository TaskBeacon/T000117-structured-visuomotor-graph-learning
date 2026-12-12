from __future__ import annotations

from contextlib import nullcontext
from pathlib import Path

import pandas as pd
from psychopy import core

from psyflow import (
    BlockUnit,
    StimBank,
    StimUnit,
    SubInfo,
    TaskSettings,
    context_from_config,
    initialize_exp,
    initialize_triggers,
    load_config,
    parse_task_run_options,
    runtime_context,
    set_trial_context,
)

from src.run_trial import run_trial
from src.utils import (
    build_pairwise_motor_sequence,
    build_practice_sequence,
    enrich_learning_conditions,
    resolve_mapping,
    summarize_learning,
    validate_protocol,
)


MODES = ("human", "qa", "sim")
DEFAULT_CONFIG_BY_MODE = {
    "human": "config/config.yaml",
    "qa": "config/config_qa.yaml",
    "sim": "config/config_scripted_sim.yaml",
}


def _merge_dict(base: dict, override: dict) -> dict:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge_dict(merged[key], value)
        else:
            merged[key] = value
    return merged


def _load_profile_config(task_root: Path, config_path: Path) -> dict:
    profile = load_config(str(config_path))
    if config_path.name == "config.yaml":
        return profile
    base = load_config(str(task_root / "config" / "config.yaml"))
    base["raw"] = _merge_dict(base["raw"], profile["raw"])
    base["task_config"].update(profile["task_config"])
    base["stim_config"].update(profile["stim_config"])
    base["trigger_config"].update(profile["trigger_config"])
    if profile["subform_config"]["subinfo_fields"]:
        base["subform_config"] = profile["subform_config"]
    return base


def _show_screen(
    stim_bank,
    win,
    kb,
    trigger_runtime,
    *,
    stim_ids: list[str],
    phase: str,
    trigger: int | None,
    continue_key: str,
    mapping_structure: str,
    **format_values,
) -> None:
    unit = StimUnit(phase, win, kb, runtime=trigger_runtime)
    for stim_id in stim_ids:
        if format_values and stim_id.endswith("_text"):
            unit.add_stim(stim_bank.get_and_format(stim_id, **format_values))
        else:
            unit.add_stim(stim_bank.get(stim_id))
    set_trial_context(
        unit,
        trial_id=phase,
        phase=phase,
        deadline_s=None,
        valid_keys=[continue_key],
        block_id=phase,
        condition_id=phase,
        task_factors={"mapping_structure": mapping_structure},
        stim_id="+".join(stim_ids),
    )
    trigger_runtime.send(trigger)
    unit.wait_and_continue(keys=[continue_key])


def _run_scheduled_block(
    *,
    conditions,
    block_id: str,
    block_idx: int,
    settings,
    win,
    kb,
    stim_bank,
    trigger_runtime,
) -> list[dict]:
    block = (
        BlockUnit(
            block_id=block_id,
            block_idx=block_idx,
            settings=settings,
            window=win,
            keyboard=kb,
            n_trials=len(conditions),
        )
        .add_condition(list(conditions))
        .run_trial(
            lambda win_arg, kb_arg, settings_arg, condition_arg: run_trial(
                win_arg,
                kb_arg,
                settings_arg,
                condition_arg,
                stim_bank,
                trigger_runtime,
                block_id=block_id,
                block_idx=block_idx,
            )
        )
    )
    return block.get_all_data()


def run(options) -> None:
    task_root = Path(__file__).resolve().parent
    cfg = _load_profile_config(task_root, Path(options.config_path))

    validate_protocol(cfg["raw"], options.mode)
    output_dir: Path | None = None
    runtime_scope = nullcontext()
    runtime_ctx = None
    if options.mode in ("qa", "sim"):
        runtime_ctx = context_from_config(task_dir=task_root, config=cfg, mode=options.mode)
        output_dir = runtime_ctx.output_dir
        runtime_scope = runtime_context(runtime_ctx)

    with runtime_scope:
        settings = TaskSettings.from_dict(cfg["task_config"])
        if options.mode == "human":
            subject_data = SubInfo(cfg["subform_config"]).collect()
        else:
            participant_id = "qa117" if options.mode == "qa" else "sim117"
            if runtime_ctx is not None and runtime_ctx.session is not None:
                participant_id = str(runtime_ctx.session.participant_id or participant_id)
            subject_data = {
                "subject_id": participant_id,
                "mapping_structure": str(settings.default_mapping_structure),
            }
        settings.add_subinfo(subject_data)
        settings.run_mode = options.mode
        # The first two blocks already use PsyFlow seeds. Preserve the learning
        # order and make the saved block seeds describe the labels actually drawn.
        settings.block_seed[2:] = [int(settings.overall_seed) + i for i in range(2, settings.total_blocks)]
        mapping_structure = str(settings.mapping_structure).strip().lower()
        mapping = resolve_mapping(settings, mapping_structure)

        if options.mode in ("qa", "sim") and output_dir is not None:
            output_dir.mkdir(parents=True, exist_ok=True)
            settings.save_path = str(output_dir)
            prefix = "qa" if options.mode == "qa" else "sim"
            settings.res_file = str(output_dir / f"{prefix}_trace.csv")
            settings.log_file = str(output_dir / f"{prefix}_psychopy.log")
            settings.json_file = str(output_dir / f"{prefix}_settings.json")

        settings.triggers = cfg["trigger_config"]
        trigger_runtime = (
            initialize_triggers(mock=True)
            if options.mode in ("qa", "sim")
            else initialize_triggers(cfg)
        )
        win, kb = initialize_exp(settings)
        stim_bank = StimBank(win, cfg["stim_config"]).preload_all()
        settings.save_to_json()

        continue_key = str(settings.continue_key).lower()
        all_data: list[dict] = []

        trigger_runtime.send(settings.triggers.get("experiment_start"))
        _show_screen(
            stim_bank,
            win,
            kb,
            trigger_runtime,
            stim_ids=["instruction_text"],
            phase="instruction",
            trigger=settings.triggers.get("instruction_onset"),
            continue_key=continue_key,
            mapping_structure=mapping_structure,
        )

        _show_screen(
            stim_bank,
            win,
            kb,
            trigger_runtime,
            stim_ids=["motor_instruction_text"],
            phase="motor_instruction",
            trigger=settings.triggers.get("motor_instruction_onset"),
            continue_key=continue_key,
            mapping_structure=mapping_structure,
        )
        trigger_runtime.send(settings.triggers.get("motor_block_start"))
        motor_conditions = build_pairwise_motor_sequence(
            settings.response_keys,
            int(settings.motor_pair_repetitions),
            int(settings.motor_warmup_trials),
            int(settings.block_seed[0]),
        )
        all_data.extend(
            _run_scheduled_block(
                conditions=motor_conditions,
                block_id="motor_baseline",
                block_idx=0,
                settings=settings,
                win=win,
                kb=kb,
                stim_bank=stim_bank,
                trigger_runtime=trigger_runtime,
            )
        )
        trigger_runtime.send(settings.triggers.get("motor_block_end"))

        _show_screen(
            stim_bank,
            win,
            kb,
            trigger_runtime,
            stim_ids=["practice_instruction_text"],
            phase="practice_instruction",
            trigger=settings.triggers.get("practice_instruction_onset"),
            continue_key=continue_key,
            mapping_structure=mapping_structure,
        )
        trigger_runtime.send(settings.triggers.get("practice_block_start"))
        practice_conditions = build_practice_sequence(
            settings.practice_mapping,
            int(settings.practice_trial_count),
            int(settings.block_seed[1]),
        )
        all_data.extend(
            _run_scheduled_block(
                conditions=practice_conditions,
                block_id="simplified_practice",
                block_idx=1,
                settings=settings,
                win=win,
                kb=kb,
                stim_bank=stim_bank,
                trigger_runtime=trigger_runtime,
            )
        )
        trigger_runtime.send(settings.triggers.get("practice_block_end"))

        preview_ids = ["preview_title_text"] + [
            f"{stimulus_id}_preview" for stimulus_id in settings.conditions
        ]
        _show_screen(
            stim_bank,
            win,
            kb,
            trigger_runtime,
            stim_ids=preview_ids,
            phase="mapping_preview",
            trigger=settings.triggers.get("mapping_preview_onset"),
            continue_key=continue_key,
            mapping_structure=mapping_structure,
        )
        _show_screen(
            stim_bank,
            win,
            kb,
            trigger_runtime,
            stim_ids=["learning_instruction_text"],
            phase="learning_instruction",
            trigger=settings.triggers.get("learning_instruction_onset"),
            continue_key=continue_key,
            mapping_structure=mapping_structure,
        )

        previous_learning: dict[str, str] | None = None
        weights = settings.resolve_condition_weights()
        for learning_index in range(int(settings.learning_block_count)):
            block_idx = learning_index + 2
            block_id = f"learning_{learning_index + 1:02d}"
            trigger_runtime.send(settings.triggers.get("learning_block_start"))
            block = BlockUnit(
                block_id=block_id,
                block_idx=block_idx,
                settings=settings,
                window=win,
                keyboard=kb,
                seed=settings.block_seed[block_idx],
                n_trials=int(settings.learning_trials_per_block),
            ).generate_conditions(
                condition_labels=list(settings.conditions),
                weights=weights,
                order="random",
            )
            learning_conditions, previous_learning = enrich_learning_conditions(
                block.conditions or [],
                mapping,
                settings.stimulus_features,
                mapping_structure,
                previous_learning,
            )
            block.add_condition(learning_conditions).run_trial(
                lambda win_arg, kb_arg, settings_arg, condition_arg: run_trial(
                    win_arg,
                    kb_arg,
                    settings_arg,
                    condition_arg,
                    stim_bank,
                    trigger_runtime,
                    block_id=block_id,
                    block_idx=block_idx,
                )
            )
            block_rows = block.get_all_data()
            all_data.extend(block_rows)
            trigger_runtime.send(settings.triggers.get("learning_block_end"))

            if learning_index + 1 < int(settings.learning_block_count):
                block_summary = summarize_learning(block_rows)
                _show_screen(
                    stim_bank,
                    win,
                    kb,
                    trigger_runtime,
                    stim_ids=["block_break_text"],
                    phase=f"learning_break_{learning_index + 1}",
                    trigger=settings.triggers.get("block_break_onset"),
                    continue_key=continue_key,
                    mapping_structure=mapping_structure,
                    block_num=learning_index + 1,
                    total_blocks=int(settings.learning_block_count),
                    accuracy=block_summary["accuracy"],
                )

        summary = summarize_learning(all_data)
        _show_screen(
            stim_bank,
            win,
            kb,
            trigger_runtime,
            stim_ids=["good_bye_text"],
            phase="good_bye",
            trigger=settings.triggers.get("good_bye_onset"),
            continue_key=continue_key,
            mapping_structure=mapping_structure,
            accuracy=summary["accuracy"],
            timeout_rate=summary["timeout_rate"],
            mean_correct_rt_ms=summary["mean_correct_rt_ms"],
        )
        trigger_runtime.send(settings.triggers.get("experiment_end"))

        pd.DataFrame(all_data).to_csv(settings.res_file, index=False)
        trigger_runtime.close()
        core.quit()


def main() -> None:
    task_root = Path(__file__).resolve().parent
    options = parse_task_run_options(
        task_root=task_root,
        description="Run structured visuomotor graph learning in human, QA, or sim mode.",
        default_config_by_mode=DEFAULT_CONFIG_BY_MODE,
        modes=MODES,
    )
    run(options)


if __name__ == "__main__":
    main()
