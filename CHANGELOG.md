# Changelog

## Flat layout
- Whole project moved to one flat folder (no sub folders) for easy upload from a phone.
- Python modules renamed to `dl3d_*.py` and `ml_*.py`; imports and tests updated.
- Diagrams are now `diagram_<name>.png` and `diagram_<name>.gif` in the top folder.
- Viewer files (`index.html`, `scenes.json`, `viewer_*.ts/js`) are in the top folder, so GitHub Pages can serve the root.
- Notebooks prefixed `ed1_`, `ed2_`, `ed3_`; README now shows every diagram.
- Older entries below use the old folder names.

## 0.3.0
- Merged into the Deep Learning with Python notebooks repository under `3d_diagrams/`.
- README updated with a pointer from the top-level project.

## 0.2.0
- Split diagram logic into `src/dl3d` package with tests.
- Added self-attention 3D bar diagram.
- Added CLI, CI workflow and GitHub Pages viewer.

## 0.1.0
- Initial interactive HTML viewer with neural network, CNN and RNN diagrams.

## 0.4.0
- Added `code_examples/` with the same forward pass in 11 language files
  (Python NumPy/Keras/PyTorch, JavaScript, C++, Java, Go, Rust, R, Julia, C#, Ruby).
- Verified output 0.9405 for Python (NumPy), JavaScript and C++.

## 0.5.0
- Added `ml_pipeline/`: pandas data prep, scikit-learn baselines, and a NumPy deep neural network trained from scratch.
- Results table written to `ml_pipeline/reports/results.csv`.

## 0.6.0
- Added `ml_pipeline/cleaning.py` (IQR outlier clipping, median imputation, cleaning report).
- Added `ml_pipeline/visualize.py` (five figures including a 3D feature plot).

## 0.7.0
- Added GAN and Transformer 3D diagrams.
- Added `scripts/animate.py` and rotating GIFs for every diagram in `diagrams/gif/`.

## 0.8.0
- Fixed transformer block labels overlapping the blocks.
- Added Makefile and run_tests.py (runs tests without pytest).
- Added a gallery to the README.

## 0.9.0
- Added Autoencoder and LSTM cell 3D diagrams (PNG and GIF).
- Regenerated the Transformer GIF.
- New test for the autoencoder bottleneck.

## 1.0.0
- Packaged as `dl3d` (pyproject.toml) with a `dl3d-generate` console command.
- CLI with validation, logging and `--gif` option.
- Dockerfile, pre-commit (ruff), CI matrix for Python 3.10 to 3.12.
- CONTRIBUTING and SECURITY documents.
- License still to be chosen (`TBD` in pyproject.toml).

## 1.1.0
- JSON export of all scenes (`dl3d-generate --json FILE`) and `docs/scenes.json`.
- Interactive viewer now shows all eight diagrams, generated from the JSON instead of hard-coded scenes.

## 1.2.0
- Viewer rewritten in strict TypeScript (`web/src/`), compiled to `docs/js/`.
- Runtime validation of scene JSON (`parseSceneMap`).
- CI job for TypeScript typecheck and build.

## 1.3.0
- code_examples expanded to cover 40 languages (see code_examples/README.md for status per language).
- Verified runnable examples: C, Perl, Bash, POSIX sh, TypeScript, SQL (SQLite), x86-64 Assembly building block, plus earlier Python, JavaScript and C++.

## 1.4.0
- Added 15 more languages: AWK and bc (tested), Ada, Clojure, D, Nim, Zig, OCaml, Pascal, Racket, Scheme, Tcl, Crystal, Raku, Gleam.

## 1.5.0
- `code_examples/run_examples.py` runs and verifies every example whose toolchain is installed.
- `make examples` target and a CI job running the runner in strict mode.
- bc output with a leading dot is normalised before checking.

## 1.6.0
- Regenerated all PNG and GIF artifacts (the transformer GIF was stale).
- `scripts/check_artifacts.py` and `make check` verify every diagram has a non-empty PNG and GIF.

## 1.7.0
- Added U-Net (encoder, decoder, skip connections) and Diffusion (forward noising steps) 3D diagrams, with PNG and GIF.
- Tests for both new diagrams.

## 1.8.0
- U-Net labels moved clear of the blocks.

## 2.0.0
- New diagrams: ResNet residual block, Vision Transformer (ViT), Word2Vec skip-gram. Total: 13.
- Chapter guide `docs/CHAPTERS.md` links each notebook chapter (2 to 18) to diagrams with explanations.
- License set to MIT (`LICENSE`). The parent notebooks are also MIT.
- CI runs tests with coverage and fails below 60 percent. Install dev extras for `pytest-cov`.
- Release notes in `RELEASE_NOTES.md`.

## 2.1.0
- New diagrams: Mixture of Experts, CLIP contrastive matching, Graph neural network. Total: 16.
- Label clean-up for ResNet and CLIP.
- Stdlib coverage tool (`tools/measure_coverage.py`, `make coverage`). Measured statement coverage: 97.9 percent. CI threshold 80 percent.
- Tests for CLI, export, animation, rendering, cleaning edge cases and the new diagrams.
- Solidity: full fixed-point forward pass with a sigmoid (Taylor-series exp). Verified by `solidity/emulate.py`, which gives 0.9405.
- Solidity itself has not been compiled in this environment.

## 2.2.0
- New diagrams: Variational autoencoder and Multi-head attention. Total: 18.
- Full x86-64 assembly forward pass (`assembly/forward.s`) using libm exp, tested through the runner.
- Solidity: full forward pass with sigmoid (already in 2.1.0), verified by the Python emulator.
- Detailed chapter pages in `docs/chapters/` (chapters 2 to 18, with key ideas and how to use each diagram).
- Removed unused imports and fixed a messy expression in the multi-head diagram.

## 2.2.1
- Viewer tabs show diagram titles instead of keys; compiled `docs/js/` updated.
- Browser check of the viewer (headless Chromium): 18 tabs load, tab switching and drag work, no runtime errors. Script: `tools/check_viewer.js`.
- ResNet: output and input labels are no longer clipped, and the output path is drawn.
- Verification status is listed in RELEASE_NOTES.md.

## 2.2.2
- ResNet diagram redrawn with staggered blocks, so the 3D structure is visible; labels placed clear of the blocks.

## 3.0.0
- New diagrams: Diffusion U-Net (timestep conditioning), Seq2Seq (encoder and decoder), Transformer decoder (masked self-attention, cross-attention, feed-forward). Total: 21.
- Viewer: zoom with buttons and mouse wheel, reset view, full-screen button, and tap on the canvas to move to the next diagram. Tabs show titles and are larger on phones.
- Viewer checked in headless Chromium: 21 tabs, tap, zoom, full screen, no errors. Script: tools/check_viewer.js.
- Breaking: the viewer's data now has 21 scenes; anything reading docs/scenes.json by fixed count must be updated.
