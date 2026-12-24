# Releasing WordFit

Use semantic versioning. Update `VERSION`, `package.json`, README distribution links and visual size claims where needed, and CHANGELOG. Run all tests. Build with Python 3.11+ and copy `build/release/*` to `downloads/` (remove superseded files), then commit the source and matching packages together.

The release workflow validates committed checksums and tests, then attempts to create a GitHub release for the version. It skips an existing release instead of replacing immutable published assets. GitHub Pages uses the static PWA artifact and requires repository Pages settings to use GitHub Actions. A repository owner can also run either workflow manually in Actions.

For a manual release, create a tag matching VERSION and upload all files from `build/release/` using the GitHub Releases interface. Consumers can verify a file against SHA256SUMS.txt before opening it.

Windows: `Get-FileHash <filename> -Algorithm SHA256`

macOS: `shasum -a 256 <filename>`

Linux: `sha256sum -c SHA256SUMS.txt`

Archives use fixed timestamps and ordering. Exact compression bytes may vary with Python/zlib versions; the integrity manifest always describes the actual emitted files.
