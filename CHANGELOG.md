# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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

[Unreleased]: https://github.com/JoshTalks/voi_oiwer/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/JoshTalks/voi_oiwer/releases/tag/v0.1.0
