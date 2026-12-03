# Final verification — v1.1.0

## Executed locally

| Check | Result |
| --- | --- |
| Editable installation | Passed with preinstalled pinned dependencies, Python 3.13.5 |
| Automated tests | 27 passed (see `results/test_log.txt`) |
| CSV input and seeded generation | Both full CLI runs passed |
| Numerical reproduction | All eight numerical CSV/JSON artifacts byte-identical to the committed outputs and each other |
| Validation edge cases | Duplicate column labels, invalid flags/stores, non-finite values, dates, incomplete panels, degenerate rain groups and invalid forecast windows rejected |
| Input protection | Output-path collision rejected; input unchanged |
| Notebook | Six code cells executed with saved outputs; no errors |
| README and documentation | All relative Markdown and HTML asset links resolve locally |
| Public PDFs | All 12 pages rendered and visually reviewed: report (2), portfolio poster (1), competition poster (1), slide PDF (8) |
| Original competition poster | Original A1 vector layout preserved; three enrollment IDs removed from public copy; original retained privately |
| Group photograph | Actual 1280 × 960 image recovered from earlier report Appendix B, cropped to 1115 × 515, mild contrast/sharpness adjustment and identifier masking; no fabricated detail |
| Academic originals | SHA-256 matches for all seven originally supplied files |

## Boundaries and release checks

- Fresh network installation/dependency resolution was not tested: a new local venv did not inherit the environment's installed build tools, so the successful editable installation used the existing Python environment with pinned packages. GitHub Actions is configured for 3.11 and 3.13 but remote runs are pending upload. No deployment is claimed.
- The photo is limited by the embedded original resolution and is not a newly captured full-HD photograph. Check team consent before publication; the private original includes precise location information and must not be uploaded.
- Numerical results refer to synthetic data; the original competition poster and daily classroom slides are historical artifacts with distinct protocols. See [source notes](source-notes.md).
- No repository license is assigned without appropriate contributor rights. Review the public content before publishing, and preserve team credits and AI-assisted implementation disclosure.

## Single-folder packaging update

All 54 files are retained inside one top-level project directory. The private archive is excluded by `.gitignore`; browser uploads require manual exclusion. Packaging changes only; source code, data, prior test results and academic originals are unchanged.
