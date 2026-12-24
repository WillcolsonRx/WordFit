<div align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/wordfit-motion.png">
    <img src="assets/readme/wordfit-motion.gif" alt="WordFit — forms that adapt. A 3D stack of Word forms is scanned and the fixed-height rows expand." width="920">
  </picture>

  **Make existing Word forms expand as you type. No rebuilding. No uploads.**

  [![CI](https://github.com/WillcolsonRx/WordFit/actions/workflows/ci.yml/badge.svg)](https://github.com/WillcolsonRx/WordFit/actions/workflows/ci.yml)
  [![Release](https://img.shields.io/github/v/release/WillcolsonRx/WordFit?style=flat&color=43a9a0)](https://github.com/WillcolsonRx/WordFit/releases/latest)
  [![License](https://img.shields.io/badge/license-MIT-43a9a0)](LICENSE)

  **[Download](https://github.com/WillcolsonRx/WordFit/releases/latest)** · [Read the guide](docs/GUIDE.md) · [Contribute](CONTRIBUTING.md)
</div>

## What changes

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/form-reflow.png">
  <img src="assets/readme/form-reflow.gif" alt="Illustration: a fixed-height address cell on the left cannot show extra lines; the right-hand row expands to display the same address without moving column boundaries." width="920">
</picture>

- **Expandable rows** and wrapped text instead of fixed-height clipping.
- **Stable columns** and oversized tables fitted to available page width.
- **Native Word fields** created from common blanks and placeholders.
- **Batch conversion** with per-file modification counts and elapsed time.

The 40.2 KiB engine works entirely in the browser with zero runtime dependencies. It rewrites selected DOCX XML parts, keeps other package entries, and never overwrites the input. The animations are illustrative, not live Word previews or speed benchmarks.

## Get WordFit

| Platform | Download |
| :--- | :--- |
| Any compatible browser — recommended | [Standalone HTML](https://github.com/WillcolsonRx/WordFit/releases/download/v1.0.0/WordFit_Offline.html) |
| Windows | [Launcher ZIP](https://github.com/WillcolsonRx/WordFit/releases/download/v1.0.0/WordFit-1.0.0-windows.zip) |
| macOS | [App ZIP](https://github.com/WillcolsonRx/WordFit/releases/download/v1.0.0/WordFit-1.0.0-macos.zip) |
| Linux / Debian / Ubuntu | [TAR.GZ](https://github.com/WillcolsonRx/WordFit/releases/download/v1.0.0/WordFit-1.0.0-linux.tar.gz) · [DEB](https://github.com/WillcolsonRx/WordFit/releases/download/v1.0.0/wordfit_1.0.0_all.deb) |
| Android / iOS / iPadOS / ChromeOS | [Self-hostable PWA](https://github.com/WillcolsonRx/WordFit/releases/download/v1.0.0/WordFit-1.0.0-web-pwa.zip) |
| USB / portable | [Portable ZIP](https://github.com/WillcolsonRx/WordFit/releases/download/v1.0.0/WordFit-1.0.0-portable.zip) |

**Quick start:** Open the HTML in a modern browser → choose a DOCX → download the adjusted copy → fill it in Microsoft Word. Try the built-in sample without selecting a file.

[All releases](https://github.com/WillcolsonRx/WordFit/releases) · [SHA-256 checksums](downloads/SHA256SUMS.txt) · [Platform instructions](docs/GUIDE.md#installation)

## Know the limits

Uses standard, unencrypted DOCX files up to 50 MiB. Save legacy DOC/RTF as DOCX first. Desktop packages are browser launchers; the mobile option is a PWA, not a native APK/IPA. Complex tables, floating objects, protected documents and exact pagination require review or may be unsupported. [Full compatibility and security notes](docs/GUIDE.md#compatibility).

## Develop

```sh
git clone https://github.com/WillcolsonRx/WordFit.git
cd WordFit
python3 scripts/build.py
npm test
```

[Developer guide](docs/GUIDE.md#development) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) · [Attribution](NOTICE)

<sub>Motion-free assets: [3D hero](assets/readme/wordfit-motion.png) · [Form comparison](assets/readme/form-reflow.png). Made for everyday forms, not a replacement for Word's layout engine.</sub>
