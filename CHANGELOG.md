# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.5] - 2026-12-16

### Fixed
- Phrase slots (a reference slot with any multi-word variation) are no longer
  scored against a variation picked by a whole-sentence word-overlap heuristic
  when that pick misses the best alignment. The scorer now computes the exact
  lattice edit distance and, when the heuristic falls short of it, uses the
  variations of an optimal path. Typical misses were verbatim variations listed
  first (`पहली पहली`, `में अम्म`) being charged against a hypothesis that matches
  a cleaner variation (`पहली`, `में`), and `है ना` / `हैं ना` being decided by
  words elsewhere in the sentence. Scores only go down, and only for affected
  rows (about 9% of rows on a 108k-case check, 1.6–8.5% fewer errors
  depending on the set); every other row's output is unchanged.

## [0.1.4] - 2026-07-13

### Changed
- Normalization now preserves the percent sign `%` instead of stripping it. A
  hypothesis such as `89%` is kept as a single token and can be matched against
  a lattice variant, rather than being reduced to `89`. This changes normalized
  output — and therefore scores — for any text containing `%`.

## [0.1.3] - 2026-07-10

### Changed
- Performance: the `refine_sentence` normalization table is now built once at
  import instead of being reconstructed on every call. Normalization is ~1.6x
  faster; output is unchanged and verified identical by the parity suite.

## [0.1.2] - 2026-07-09

### Changed
- Updated the PyPI project summary (`description`) to reference the Voice of
  India (VoI) ASR benchmark.

## [0.1.1] - 2026-07-09

### Changed
- Rewrote the README: describes the Voice of India (VoI) benchmark context and
  adds citations for the VoI paper and the original OIWER formulation.
- Bumped `pyo3` 0.24 → 0.29 (fixes the `nth`/`nth_back` out-of-bounds-read
  advisory; no API or behaviour change).
- CI: build/install with `pip install .` instead of `maturin develop` (no
  virtualenv on the runner), and upgraded GitHub Actions to their Node 24
  majors to clear the Node 20 deprecation warnings.

## [0.1.0] - 2026-07-09

### Added
- Initial release of `voi_oiwer`.
- `oiwer(hypothesis, reference_lists, input_language)` — Open-lattice Indic
  Word Error Rate over a reference lattice, returning score, alignment,
  per-slot operations, i/d/s counts, and per-word metadata.
- Rust DP alignment core (via PyO3), with Python-side indicnlp normalization.
- `abi3` wheels for CPython 3.8+ on Linux, macOS, and Windows.
- Golden test suite; validated bit-for-bit against the reference
  implementation across 14,714 lattices in 15 languages.

[Unreleased]: https://github.com/JoshTalks/voi_oiwer/compare/v0.1.5...HEAD
[0.1.5]: https://github.com/JoshTalks/voi_oiwer/releases/tag/v0.1.5
[0.1.4]: https://github.com/JoshTalks/voi_oiwer/releases/tag/v0.1.4
[0.1.3]: https://github.com/JoshTalks/voi_oiwer/releases/tag/v0.1.3
[0.1.2]: https://github.com/JoshTalks/voi_oiwer/releases/tag/v0.1.2
[0.1.1]: https://github.com/JoshTalks/voi_oiwer/releases/tag/v0.1.1
[0.1.0]: https://github.com/JoshTalks/voi_oiwer/releases/tag/v0.1.0
