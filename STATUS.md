# Public checkout status

Snapshot: 29 December 2026, based on public revision `d800ea037a2dabb8e130345073d5694a88fdc90d`.

- **Runs locally:** the offline suite passed 62 tests with `uv run --no-project --with pytest==9.2.0 python -m pytest -q tests`. It exercises selected integration fixtures, not full simulator conformance.
- **Needs external inputs:** baseline battles require pinned Showdown and agent checkouts, separate runtimes, inference assets and a legal team. The team used for the historical M0 games is not distributed and its hash alone cannot reconstruct it. See [M0](docs/status/M0_BASELINE_REPRODUCTION.md) and [provenance](docs/research/artifact_license_and_provenance.md).
- **Not validated:** the educational v0 policy is not a validated competitive agent. Its historical training tensors and checkpoints are not distributed.
- **CI:** an offline-test workflow is present in this change; a successful hosted run has not yet been observed.
- **Next:** build a pinned bootstrap and doctor around legally obtainable inputs, then verify both baseline battles in a fresh environment. Do not claim historical team reproduction without the original input.

This is an independent fan research project, not affiliated with or endorsed by the Pokémon rights holders or Pokémon Showdown.
