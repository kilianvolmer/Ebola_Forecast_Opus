# Forecast code (runs from 2026-09-30 onward; 2026-10-07 adds SPILL_EXTRA_EVENTS; 2026-11-04 adds optional STEP_REVISIONS for known pending reclassifications; 2026-11-11 adds optional OBS_POST_ANCHOR for days already reported after the anchor; 2026-11-18 adds optional TRANSFORM_FROM_ROUNDED for underreporting transforms; 2026-11-25, 2026-12-02 and 2026-12-09 use the model unchanged; 2026-12-16 adds evaluate_previous.py to score an earlier run against INSP; 2026-12-23 and 2026-12-30 use the model unchanged); 2026-12-09 adds `eval_previous.py` to score earlier runs against a horizon date)

- `forecast_model.py <forecast_date>` — reads `params_<YYYY_MM_DD>.py`, simulates, writes the five CSVs to `forecasts/all/*/<forecast_date>_full.csv` and prints diagnostics.
- `params_<YYYY_MM_DD>.py` — every judgment call for that run as a named, commented constant.
- `validate.py <forecast_date>` — spec self-check; exits non-zero on violations.
- `run_output_*.txt`, `validate_output_*.txt` — captured output of the run.

Requires `numpy`, `scipy`. Seeded, so deterministic.
