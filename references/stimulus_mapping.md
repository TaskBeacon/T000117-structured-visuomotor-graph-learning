# Stimulus Mapping

## Mapping Table

| Condition | Stage/Phase | Stimulus IDs | Participant-Facing Content | Source Paper ID | Evidence (quote/figure/table) | Implementation Mode | Asset References | Notes |
|---|---|---|---|---|---|---|---|---|
| `red_square_dots` | `learning` | `red_square_dots` | Red square containing black dots | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/red_square_dots.png` | SVG source retained beside PNG runtime render. |
| `red_square_stripes` | `learning` | `red_square_stripes` | Red square containing vertical black stripes | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/red_square_stripes.png` | SVG source retained beside PNG runtime render. |
| `purple_square_dots` | `learning` | `purple_square_dots` | Purple square containing black dots | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/purple_square_dots.png` | SVG source retained beside PNG runtime render. |
| `purple_square_stripes` | `learning` | `purple_square_stripes` | Purple square containing vertical black stripes | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/purple_square_stripes.png` | SVG source retained beside PNG runtime render. |
| `red_circle_dots` | `learning` | `red_circle_dots` | Red circle containing black dots | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/red_circle_dots.png` | SVG source retained beside PNG runtime render. |
| `red_circle_stripes` | `learning` | `red_circle_stripes` | Red circle containing vertical black stripes | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/red_circle_stripes.png` | SVG source retained beside PNG runtime render. |
| `purple_circle_dots` | `learning` | `purple_circle_dots` | Purple circle containing black dots | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/purple_circle_dots.png` | SVG source retained beside PNG runtime render. |
| `purple_circle_stripes` | `learning` | `purple_circle_stripes` | Purple circle containing vertical black stripes | `paper_001` | Figure 1b; Figure 3i | `generated_reference_asset` | `assets/purple_circle_stripes.png` | SVG source retained beside PNG runtime render. |
| `motor_baseline` | `motor_response` | `motor_box_1..8`, `motor_target_1..8` | Eight spatially aligned squares; target green, others white | `paper_001` | Figure 1d; Methods, Experiment 1 | `psychopy_builtin` | `n/a` | A/S/D/F/H/J/K/L positions run left to right. |
| `simplified_practice` | `practice_response` | `practice_cat`, `practice_frog`, `practice_panda` | One of three highly distinguishable emoji | `paper_001` | Methods, Experiment 1 | `psychopy_builtin` | `n/a` | Deterministic H/J/K mapping with unrestricted response time. |
| `correct_feedback` | `practice_feedback`, `learning_feedback` | `feedback_correct` | Yellow star and `+1` | `paper_001` | Figure 1c; Methods, Experiment 1 | `psychopy_builtin` | `n/a` | Binary positive feedback for 750 ms. |
| `incorrect_feedback` | `practice_feedback`, `learning_feedback` | `feedback_incorrect` | Red cross | `paper_001` | Figure 1c; Methods, Experiment 1 | `psychopy_builtin` | `n/a` | Binary negative feedback for 750 ms. |
| `timeout_feedback` | `learning_feedback` | `feedback_timeout` | Chinese prompt to respond faster | `paper_001` | Methods, Experiment 1 | `psychopy_builtin` | `n/a` | Appears after a 2.5 s timeout. |
