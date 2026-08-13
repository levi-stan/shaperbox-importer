# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Windows support: the Cableguys data folder (`%APPDATA%\Cableguys\ShaperBox3\`), plugin path (`C:\Program Files\Common Files\VST3\ShaperBox 3.vst3`), and DAW-running detection (via `tasklist` instead of `ps`) now resolve per-platform.
- CI now also runs the test suite on `windows-latest`.

### Fixed
- Console output on Windows no longer crashes on preset names containing non-ASCII characters (the default console codepage can't encode them); stdout/stderr are now reconfigured to UTF-8.
- DAW-running detection now recognizes `FL64.exe`, FL Studio's actual Windows process name — previously only "fl studio" was matched, which never appears verbatim on Windows.

## [0.2.0]

### Changed
- **License changed from PolyForm Noncommercial 1.0.0 to MIT** — the project is now OSI-approved open source. Commercial use is permitted.

## [0.1.0]

### Added
- Initial release.
- Bulk-import `.vstpreset` files into ShaperBox 3 on macOS.
- Support for `.fst` (FL Studio plugin-state) files by extracting the embedded `#zip#` chunk.
- Auto-backup of `~/Library/Cableguys/ShaperBox3/` before any writes.
- DAW-running detection (refuses to proceed unless `--force`).
- Dry-run mode.
- Console entry point: `shaperbox-import`.

[Unreleased]: https://github.com/PhillipAmend/shaperbox-importer/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/PhillipAmend/shaperbox-importer/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/PhillipAmend/shaperbox-importer/releases/tag/v0.1.0
