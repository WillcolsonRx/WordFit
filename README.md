<div align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/wordfit-motion.png">
    <img src="assets/readme/wordfit-motion.gif" alt="WordFit — forms that adapt. A 3D scanner reveals expandable Word form rows." width="920">
  </picture>

  **An ultra-lightweight, offline DOCX form optimizer. Fix cramped rows, stabilize columns, and make blanks fillable in Word — without reformatting by hand.**

  [![CI](https://github.com/WillcolsonRx/WordFit/actions/workflows/ci.yml/badge.svg)](https://github.com/WillcolsonRx/WordFit/actions/workflows/ci.yml)
  [![Release](https://img.shields.io/github/v/release/WillcolsonRx/WordFit?style=flat&color=43a9a0)](https://github.com/WillcolsonRx/WordFit/releases/latest)
  [![License](https://img.shields.io/badge/license-MIT-43a9a0)](LICENSE)

  **[Launch WordFit — no download](https://willcolsonrx.github.io/WordFit/)** · [Download latest release](https://github.com/WillcolsonRx/WordFit/releases/latest) · [Offline HTML](https://github.com/WillcolsonRx/WordFit/releases/latest/download/WordFit_Offline.html) · [Container package](https://github.com/WillcolsonRx/WordFit/pkgs/container/wordfit)
</div>

## Download & run

| Operating system | Direct downloads (v1.1.0) |
| :--- | :--- |
| **Windows** | [x64 .exe](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-windows-x64.exe) · [ARM64 .exe](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-windows-arm64.exe) |
| **macOS** | [Apple Silicon app](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-macos-arm64.zip) · [Intel app](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-macos-x64.zip) |
| **Linux** | [x64 executable](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-linux-x64) · [ARM64 executable](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-linux-arm64) · [DEB](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/wordfit_1.1.0_all.deb) |
| **Any modern browser** | [40.2 KiB offline HTML](https://github.com/WillcolsonRx/WordFit/releases/latest/download/WordFit_Offline.html) · [Portable ZIP](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-portable.zip) |
| **Android / iOS / iPadOS / ChromeOS** | [Open the web app](https://willcolsonrx.github.io/WordFit/) · [PWA bundle](https://github.com/WillcolsonRx/WordFit/releases/download/v1.1.0/WordFit-1.1.0-web-pwa.zip) |

**Three steps:** Launch WordFit → choose a DOCX → download and fill the result in Microsoft Word. Try the built-in sample first.

Native desktop executables embed the HTML and open your default browser. No bundled browser, Python, Node.js, or Go installation needed. Windows/macOS downloads are not publisher-signed or notarized; use the HTML fallback if your OS blocks them. Linux binaries may require `chmod +x`. Mobile uses a web app, not an APK/IPA. [Installation guide](docs/GUIDE.md#installation) · [Checksums](https://github.com/WillcolsonRx/WordFit/releases/latest/download/SHA256SUMS.txt)

## What changes

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/form-reflow.png">
  <img src="assets/readme/form-reflow.gif" alt="Before: fixed-height address cell clips additional lines. After: more lines fit as the row grows, while column widths stay fixed." width="920">
</picture>

- Expand rows and wrap text; keep table columns stable and fit oversized tables.
- Convert common blanks into native, multiline Word fields.
- Process multiple documents locally and see conversion changes and timings.

**9.4 ms** was recorded for the small synthetic sample in the v1.0.0 CI browser test; complex files take longer. The standalone engine is 40.2 KiB, with zero runtime package dependencies. Illustrations are not live Word previews.

## Self-host / develop

The [public OCI container](https://github.com/WillcolsonRx/WordFit/pkgs/container/wordfit) serves WordFit without storing documents. Includes Linux x64 and ARM64 images.

```bash
docker run --rm -p 127.0.0.1:8080:8080 ghcr.io/willcolsonrx/wordfit:1.1.0
```

Open `http://localhost:8080`. Or clone and build the portable app with `python3 scripts/build.py`; compile the native loader with `go build .`.

## Compatibility

Standard, unencrypted DOCX up to 50 MiB. Save legacy DOC/RTF as DOCX first. Heuristic field detection, complex tables, floating objects and exact pagination require review; protected and unsupported Word formats are rejected. [Full guide](docs/GUIDE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)

<sub>Static visuals: [3D hero](assets/readme/wordfit-motion.png) · [Form comparison](assets/readme/form-reflow.png). [Attribution](NOTICE).</sub>
