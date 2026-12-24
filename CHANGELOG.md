# Changelog

## 1.1.0 — 2026-12-24

- Compiled Windows, macOS and Linux launchers for x64 and ARM64; macOS Finder app bundles.
- Native executable embeds the same 40.2 KiB HTML engine and opens the installed browser. No bundled browser or server upload.
- New GitHub Container Registry package workflow for Linux amd64 and arm64, plus a non-root static HTTP server mode.
- Faster one-shot README animation, prominent download paths, and clearer runtime / signing notes.
- Faster CI with native tests, core tests, package checks, and cancellation of superseded CI runs. Release still performs browser verification and cross-compilation.

## 1.0.0 — 2026-12-24

Initial public version.

- Local batch DOCX transformation and original-file preservation.
- Expandable rows, stable columns, oversized-table fitting and editable Word fields.
- Optional floating-picture/table reflow; warning for retained objects.
- Built-in sample form, conversion counts, elapsed processing time and offline download.
- Portable HTML and ZIP, Windows/macOS launcher ZIPs, Linux TAR.GZ and DEB, and static PWA distributions.
- MIT license, tests, release tooling and checksums.
