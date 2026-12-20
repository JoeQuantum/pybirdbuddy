# Working on pybirdbuddy

This Python distribution imports as `birdbuddy`. Its companion is
[JoeQuantum/ha-birdbuddy](https://github.com/JoeQuantum/ha-birdbuddy).
Read [ROADMAP.md](ROADMAP.md) before selecting a branch. For work on an
existing draft, read these files on main before switching branches.

## Development

- On the 0.0.25 baseline, use a dedicated Python 3.12 virtual environment.
  From this repository root run `python -m pip install -r requirements.test.txt`
  and `python -m pytest`. CI also covers Python 3.10 and 3.11.
- For the modernization and insights branches, read RECONCILIATION.md and
  MODERN_POSTCARDS.md. Use `make deps` then `make check` with Node available
  for Markdown lint. Check wheel and source distribution contents with
  `make build` after packaging or query changes.
- Keep integration dependencies separate. Verify the exact client revision in
  the companion manifest before attributing integration results to this checkout.
  Test local overrides separately from release validation.

## Contracts

- Preserve the fork's public interfaces used by HA. Keep authentication,
  retries, pagination, cache size and shutdown bounded. Verify the active
  account before returning cached data or acting on a feeder.
- Keep identify and collect explicit. Never automatically replay a mutation
  whose outcome is uncertain. Test ambiguous responses, cancellation, stale
  roles and account changes with synthetic fixtures.
- Use offline tests by default. Schema refresh, account probes, physical
  controls and live mutations require separate authorization. Keep tokens,
  signed media URLs, raw payloads and account identifiers out of commits and logs.
