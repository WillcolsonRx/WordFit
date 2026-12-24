<div align="center">
  <img src="assets/icon-192.png" width="76" alt="WordFit icon">

  <h1>WordFit</h1>
  <p><strong>Stop resizing Word forms. Start filling them.</strong></p>
  <p>A tiny, offline-first DOCX layout optimizer. Make fixed-height rows expandable, stabilize table columns, and turn common blanks into native Word fields — without rebuilding the document.</p>

  <a href="https://github.com/WillcolsonRx/WordFit/releases"><img alt="Version 1.0.0" src="https://img.shields.io/badge/version-1.0.0-2458d7"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-green"></a>
  <img alt="Runtime dependencies: zero" src="https://img.shields.io/badge/runtime%20dependencies-0-green">
  <img alt="Standalone HTML: 40.2 KiB" src="https://img.shields.io/badge/offline%20app-40.2%20KiB-2458d7">

  **[Download WordFit](#download)** · **[How it works](#how-it-works)** · **[Compatibility](#compatibility)** · **[Build from source](#development)**
</div>

## The problem

Forms look fine until someone types a long name, address, declaration or project title. Fixed-height rows clip text, columns shift and underscored blanks stop behaving like fields. WordFit adjusts the formatting inside an existing Word document so the next round of editing is easier.

No account. No AI service. No document uploads to a server. No Word installation needed for the conversion itself.

| Before | After WordFit |
| :--- | :--- |
| Fixed row height; longer text can be clipped | Minimum row height; the row can grow |
| Columns resize unpredictably as you type | Existing column proportions stabilized |
| Tables wider than available page space | Widths scaled toward available page space |
| Underscores, common placeholders and likely blank cells | Editable plain-text content controls |
| Downloading a form requires retyping its layout | Edit the resulting DOCX in Word |

## Download

All packages contain the same lightweight engine. **The standalone HTML file is the recommended option.** Download it, open it in a modern browser, select a DOCX, and save the result. Nothing to install.

| Platform | Package | How to run |
| :--- | :--- | :--- |
| Any compatible desktop browser | [Standalone HTML](https://github.com/WillcolsonRx/WordFit/raw/refs/heads/main/downloads/WordFit_Offline.html) | Double-click the downloaded file |
| Windows (x64 / ARM64) | [Windows ZIP](https://github.com/WillcolsonRx/WordFit/raw/refs/heads/main/downloads/WordFit-1.0.0-windows.zip) | Extract, run `Open WordFit.cmd` |
| macOS (Intel / Apple Silicon) | [macOS ZIP](https://github.com/WillcolsonRx/WordFit/raw/refs/heads/main/downloads/WordFit-1.0.0-macos.zip) | Extract, open `WordFit.app`; if macOS blocks the unsigned launcher, use its included standalone HTML instead |
| Linux (x64 / ARM64 and others) | [Linux TAR.GZ](https://github.com/WillcolsonRx/WordFit/raw/refs/heads/main/downloads/WordFit-1.0.0-linux.tar.gz) | Extract, run `./wordfit` or open the HTML |
| Debian / Ubuntu | [Architecture-independent DEB](https://github.com/WillcolsonRx/WordFit/raw/refs/heads/main/downloads/wordfit_1.0.0_all.deb) | `sudo apt install ./wordfit_1.0.0_all.deb` |
| Portable ZIP / USB drive | [Portable ZIP](https://github.com/WillcolsonRx/WordFit/raw/refs/heads/main/downloads/WordFit-1.0.0-portable.zip) | Extract and open the HTML |
| Android, iOS, iPadOS, ChromeOS, desktop PWA | [Self-hostable web/PWA ZIP](https://github.com/WillcolsonRx/WordFit/raw/refs/heads/main/downloads/WordFit-1.0.0-web-pwa.zip) | Extract on an HTTPS static host; use browser's install/Add to Home Screen option where available |

[SHA-256 checksums](downloads/SHA256SUMS.txt) · [Release page](https://github.com/WillcolsonRx/WordFit/releases)

Desktop packages are **browser launchers**, not native Word replacements. The macOS app is unsigned; the Windows ZIP is not an MSI or EXE. Mobile support is via a compatible web browser / PWA, not an APK, IPA, or app-store listing. The Debian package uses the system's default browser and depends on `xdg-utils`.

### Quick start

1. Open WordFit and select one or more Word `.docx` files (or drag them onto the drop area).
2. Keep the four recommended options enabled, or toggle individual adjustments.
3. Download the converted `*_WordFit.docx`. The original file is never overwritten.
4. Open it in Microsoft Word. Click the new placeholders, type normally, and review the layout.

No file handy? Use **Try a sample form** to generate a synthetic form in the browser.

## Features

- **Auto-expand rows and text:** changes exact heights to minimum heights and removes restrictive wrapping/fit-text settings.
- **Stable columns:** uses existing table-grid widths to keep proportions instead of letting every column resize with content.
- **Page-width fit:** scales oversized tables using the document's available page width and sensible nested-table bounds when known.
- **Native Word controls:** detects underscores, dotted blanks, common bracketed placeholders, and likely blank cells; inserts multiline, editable text controls.
- **Optional floating-object reflow:** converts supported floating pictures to inline images and removes selected floating-table positioning. Off by default because placement may change.
- **Batch conversion:** multiple files, per-file results, elapsed processing time and modification counts.
- **Preservation-first:** rewrites selected Word XML parts rather than rendering and rebuilding the entire document. Existing media and unrelated parts are carried through.

## Performance

**41,163 bytes** (40.2 KiB) for the standalone app, including its interface, ZIP engine, XML transformations and sample form. There are **zero runtime package dependencies**, no model weights and no backend.

WordFit reports measured conversion time per file in milliseconds; timing includes package reading, XML transformation and output creation, not the user's file picker or download. On a small synthetic form during development, processing took about 17 ms. This is a single illustrative observation, not a benchmark, and it is not a promise of sub-100-ms performance on every document. File size, compression, browser, processor, and layout complexity all matter.

Use the built-in sample to reproduce a quick local measurement; run the browser test to verify output structure. No comparative speed or accuracy claims are made against other projects.

## How it works

```text
DOCX input
   │
   ├── Validate ZIP package and limits
   ├── Read relevant WordprocessingML parts
   ├── Apply selected layout/field transformations
   ├── Repackage changed XML + carry untouched entries forward
   └── Download editable DOCX + per-file conversion report
```

WordFit uses the browser's ZIP/DEFLATE primitives, DOMParser, XMLSerializer, Blob and File APIs. It processes document, header and footer XML, optionally adds a placeholder style, and preserves the other package entries rather than interpreting them. The original download is byte-identical if no modifications are necessary.

The app does not implement Word's page-layout engine. Word or another compatible editor remains responsible for rendering, pagination and future edits.

## Compatibility

| Requirement | Supported |
| :--- | :--- |
| Standard, unencrypted `.docx` (transitional OOXML) | Yes |
| Current Chrome / Edge / Firefox / Safari | Browser must support `DecompressionStream("deflate-raw")` |
| Desktop Windows / macOS / Linux / ChromeOS | Via modern browser |
| Android / iOS / iPadOS | Via modern browser, preferably HTTPS/PWA; download and editor behavior varies |
| Word desktop | Recommended for filling native content controls |
| Word for web / LibreOffice / other editors | Editing fidelity and content-control support vary |
| Legacy `.doc` / `.rtf` | Save as standard DOCX first |
| Encrypted, enforced-protection, signed or macro-enabled documents | Rejected rather than silently modified |
| Strict OOXML, ZIP64 and multipart ZIP | Not supported |

Limits: 50 MiB input per file; 250 MiB total declared expanded ZIP content; 32 MiB per XML part read. A modern browser is required even for desktop launcher packages. See [browser API compatibility](https://developer.mozilla.org/en-US/docs/Web/API/DecompressionStream/DecompressionStream).

### Read before using on an official form

- Blank detection is heuristic; a decorative blank may be mistaken for a field. Turn it off when you want layout changes only.
- Text boxes, floating objects, complex merged/nested tables, section-specific layouts, unusual fonts, and exact page-count requirements can need manual review.
- Rows become able to grow; the number of pages may increase. WordFit does not shrink arbitrary content to a fixed number of pages.
- Do not rely on the conversion alone for legal, financial, regulatory or submission-critical documents. Check the result against the original and keep a backup.
- No OCR, PDF conversion, Word layout rendering, or editing of password-protected files.

## Privacy and security

In the standalone version, all document processing runs in the browser and there are no external runtime dependencies, analytics, telemetry, or document upload requests. The hosted PWA caches only app assets, not selected documents; clearing a session or refreshing removes in-memory results. The normal browser and OS download history may still retain filenames. The source repository and hosted page may be served by providers with their own standard access logs.

WordFit is not antivirus or a document sanitizer; open documents from trusted sources. Report security issues using [SECURITY.md](SECURITY.md).

## Why this project?

WordFit is deliberately narrow. Its design is informed by the strengths of established open-source tools, without trying to duplicate their capabilities.

| Project | Their focus | WordFit's focus |
| :--- | :--- | :--- |
| [CyberChef](https://github.com/gchq/CyberChef) | Client-side, general-purpose data transformations | One task: changing a Word form's layout settings |
| [LocalSend](https://github.com/localsend/localsend) | Cross-platform local file sharing | Portable, browser-native document transformation |
| [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF) | Broad PDF-management toolkit | Lightweight editing preparation for existing DOCX files |
| [docxtemplater](https://github.com/open-xml-templating/docxtemplater) | Generating documents from templates and data | Adapting the existing layout of a DOCX for future manual filling |

The target is not a general-purpose office suite or mail-merge engine. It is a fast preflight step for forms that are already in Word.

## Development

The original application is one self-contained HTML file. Build packaging uses Python standard library only; browser regression tests use Playwright as a development dependency.

```sh
git clone https://github.com/WillcolsonRx/WordFit.git
cd WordFit
python3 scripts/build.py
```

On Windows, use `py -3 scripts/build.py` or `python scripts/build.py`. Packages are written to `build/release/` and the static PWA to `build/site/`.

```sh
node --test tests/core.test.cjs
python3 tests/test_packages.py
npm install
npx playwright install chromium
npm run test:browser
```

For a local PWA test, after building:

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory build/site
```

Open `http://127.0.0.1:8080`. For production, host `build/site` or the PWA ZIP contents on an HTTPS static server. GitHub Pages workflow is included; the repository owner needs to enable GitHub Actions as the Pages deployment source.

```text
WordFit_Offline.html   single-file application and transformation engine
assets/                original app icons
scripts/build.py       cross-platform distribution builder
tests/                 ZIP, package and browser regression tests
downloads/             verified distributable files and checksums
.github/workflows/     CI, release and optional Pages deployment
```

Test coverage and build verification are shown in [Actions](https://github.com/WillcolsonRx/WordFit/actions). See [CONTRIBUTING.md](CONTRIBUTING.md) for changes, [CHANGELOG.md](CHANGELOG.md) for versions, and [the release process](docs/RELEASING.md).

## License

[MIT](LICENSE). Use, modify and redistribute it, including commercially, subject to the license terms. Interface-design attribution is recorded in [NOTICE](NOTICE). WordFit is an independent project, not affiliated with Microsoft.

---

If WordFit saves you time on a form, consider starring the repository or reporting an example that doesn't work. Please share only synthetic or safely redacted documents.
