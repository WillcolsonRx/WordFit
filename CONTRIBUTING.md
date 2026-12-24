# Contributing

Bug reports, improvements to document compatibility, and focused fixes are welcome.

1. Fork the repository and create a branch from `main`.
2. Use a synthetic DOCX for repro cases. Never share unredacted forms, personal data, or confidential documents.
3. Keep the standalone application dependency-free. Prefer targeted OOXML changes over a full document rebuild.
4. Run the tests in the README and regenerate distributions with `python3 scripts/build.py` if you changed the app or packaging. Include expected vs. actual behavior and a test.
5. Open a pull request describing the change, trade-offs and reproducible test results.

For layout transformations, verify the output in Word when possible; browser tests inspect the output XML but do not reproduce Word's pagination engine. Don't commit generated `build/`, personal files, or credentials. The maintained release binaries in `downloads/` are updated as part of a release.
