# WordFit guide

[Back to WordFit](../README.md)

## Installation

The standalone HTML is recommended: download and open it in a current Chrome, Edge, Firefox or Safari browser that supports `DecompressionStream("deflate-raw")`. The desktop packages call the system browser instead of providing a separate native editor.

- **Windows:** extract the archive, run `Open WordFit.cmd`.
- **macOS:** extract the archive, open `WordFit.app`, an unsigned launcher. If your system blocks it, open the included standalone HTML instead.
- **Linux:** extract the TAR.GZ and run `./wordfit` or open the HTML. For Debian or Ubuntu, `sudo apt install ./wordfit_1.0.0_all.deb`.
- **Mobile / ChromeOS / PWA:** extract the web bundle onto a compatible HTTPS static host, visit its URL, and choose Install or Add to Home Screen if supported. No APK or IPA is distributed. Download and editor behavior varies by browser and OS.

## Conversion options

Select one or more DOCX files, choose the desired settings, then download each resulting file. The input file is retained.

- **Auto-expand rows and text:** converts exact table-row and line heights to minimum heights and removes restrictive wrapping settings.
- **Stable columns:** preserves valid table-grid widths instead of changing individual columns as content grows.
- **Fit oversized tables:** scales widths toward available page space, including known nested-table bounds.
- **Make blanks fillable:** detects common underscores, dotted blanks, bracketed placeholders and likely blank cells. Uses editable multiline Word content controls.
- **Reflow floating objects:** optionally converts supported floating pictures to inline images and removes floating-table positioning. Off by default because placement may change.

## Compatibility

WordFit uses standard transitional OOXML. Legacy DOC and RTF must be saved as standard DOCX first. Encrypted, enforced-editing-protected, signed, macro-enabled, strict OOXML and ZIP64/multipart documents are not supported.

Limits: 50 MiB per input, 250 MiB declared expanded ZIP data, and 32 MiB per XML part read.

Microsoft Word desktop is recommended for filling content controls. Word for web, LibreOffice and other editors may interpret controls and page layout differently.

Blank detection is heuristic. Turn off the fields option for layout changes only. Text boxes, floating objects, merged or nested tables, section-specific layouts and fixed-page-count submissions can need manual review. Rows may grow onto additional pages. WordFit does not implement Word's rendering engine or guarantee a fixed page count. Check official or submission-critical forms against the original and keep a backup.

## Privacy and architecture

The browser reads the ZIP, validates package limits, parses selected document/header/footer XML, applies requested transformations, and rebuilds the ZIP with unchanged entries carried through. If no adjustments are needed, output is byte-identical. Document content stays in memory; the offline app has zero external runtime dependencies and makes no document upload requests. The hosted PWA caches app assets only. Browser and OS history may retain filenames, and the hosting provider may log page access. WordFit is not a malware scanner or sanitizer.

The app reports processing time (package read, XML changes and output creation). Small synthetic samples processed in milliseconds during development, including 9.4 ms on a GitHub release test runner. These are observations, not a universal performance guarantee.

## Development

```sh
python3 scripts/build.py
node --test tests/core.test.cjs
python3 tests/test_packages.py
npm install
npx playwright install chromium
npm run test:browser
```

On Windows, use `py -3` or `python`. Packaging uses the Python standard library; Playwright is a development-only dependency. Builds are written to `build/release/` and `build/site/`. The latter can be hosted over HTTPS or locally with `python3 -m http.server 8080 --bind 127.0.0.1 --directory build/site`.

For maintainers, see [releasing](RELEASING.md). GitHub Pages deployment requires the repository's Pages source set to GitHub Actions.

### README visual assets

The README images are original offline-rendered documentation assets, not required by the app. Their 3D coordinates are projected into a fixed camera view to illustrate changing form geometry. The animation plays once and ends on the flexible layout. Static PNG fallbacks and plain-text descriptions provide the same information. To regenerate, with Pillow and NumPy installed, run `python3 scripts/render_readme.py`. 
