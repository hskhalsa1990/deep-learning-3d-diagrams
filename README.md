# Deep Learning 3D Diagrams

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Diagrams](https://img.shields.io/badge/diagrams-21-orange)

**21 3D diagrams of deep learning architectures** (neural net, CNN, RNN/LSTM, attention, Transformer, GAN, U-Net, diffusion and more), made with Python and matplotlib. Each diagram comes as a static PNG, a rotating GIF and an interactive viewer in the browser. The repo also holds the *Deep Learning with Python* notebooks, a small pandas + scikit-learn + NumPy pipeline, and the same forward pass written in 40+ programming languages.

The whole project is **flat**: every file is in the top folder, no sub folders. Prefixes tell you what a file is (see [File guide](#file-guide)).

<p align="center">
  <img src="diagram_transformer.gif" width="520" alt="Rotating 3D Transformer diagram">
</p>

## Gallery

Click a picture to open its rotating GIF.

<table>
<tr>
<td align="center"><a href="diagram_nn.gif"><img src="diagram_nn.png" width="280" alt="Neural network"></a><br><b>Neural network</b><br><sub><code>nn</code></sub></td>
<td align="center"><a href="diagram_cnn.gif"><img src="diagram_cnn.png" width="280" alt="CNN pipeline"></a><br><b>CNN pipeline</b><br><sub><code>cnn</code></sub></td>
<td align="center"><a href="diagram_rnn.gif"><img src="diagram_rnn.png" width="280" alt="Unrolled RNN"></a><br><b>Unrolled RNN</b><br><sub><code>rnn</code></sub></td>
</tr>
<tr>
<td align="center"><a href="diagram_attention.gif"><img src="diagram_attention.png" width="280" alt="Self-attention weights"></a><br><b>Self-attention weights</b><br><sub><code>attention</code></sub></td>
<td align="center"><a href="diagram_gan.gif"><img src="diagram_gan.png" width="280" alt="GAN"></a><br><b>GAN</b><br><sub><code>gan</code></sub></td>
<td align="center"><a href="diagram_transformer.gif"><img src="diagram_transformer.png" width="280" alt="Transformer stack"></a><br><b>Transformer stack</b><br><sub><code>transformer</code></sub></td>
</tr>
<tr>
<td align="center"><a href="diagram_autoencoder.gif"><img src="diagram_autoencoder.png" width="280" alt="Autoencoder"></a><br><b>Autoencoder</b><br><sub><code>autoencoder</code></sub></td>
<td align="center"><a href="diagram_lstm.gif"><img src="diagram_lstm.png" width="280" alt="LSTM cell"></a><br><b>LSTM cell</b><br><sub><code>lstm</code></sub></td>
<td align="center"><a href="diagram_unet.gif"><img src="diagram_unet.png" width="280" alt="U-Net"></a><br><b>U-Net</b><br><sub><code>unet</code></sub></td>
</tr>
<tr>
<td align="center"><a href="diagram_diffusion.gif"><img src="diagram_diffusion.png" width="280" alt="Diffusion process"></a><br><b>Diffusion process</b><br><sub><code>diffusion</code></sub></td>
<td align="center"><a href="diagram_resnet.gif"><img src="diagram_resnet.png" width="280" alt="ResNet residual block"></a><br><b>ResNet residual block</b><br><sub><code>resnet</code></sub></td>
<td align="center"><a href="diagram_vit.gif"><img src="diagram_vit.png" width="280" alt="Vision Transformer (ViT)"></a><br><b>Vision Transformer (ViT)</b><br><sub><code>vit</code></sub></td>
</tr>
<tr>
<td align="center"><a href="diagram_word2vec.gif"><img src="diagram_word2vec.png" width="280" alt="Word2Vec (skip-gram)"></a><br><b>Word2Vec (skip-gram)</b><br><sub><code>word2vec</code></sub></td>
<td align="center"><a href="diagram_moe.gif"><img src="diagram_moe.png" width="280" alt="Mixture of Experts"></a><br><b>Mixture of Experts</b><br><sub><code>moe</code></sub></td>
<td align="center"><a href="diagram_clip.gif"><img src="diagram_clip.png" width="280" alt="CLIP contrastive matching"></a><br><b>CLIP contrastive matching</b><br><sub><code>clip</code></sub></td>
</tr>
<tr>
<td align="center"><a href="diagram_gnn.gif"><img src="diagram_gnn.png" width="280" alt="Graph neural network"></a><br><b>Graph neural network</b><br><sub><code>gnn</code></sub></td>
<td align="center"><a href="diagram_vae.gif"><img src="diagram_vae.png" width="280" alt="Variational autoencoder"></a><br><b>Variational autoencoder</b><br><sub><code>vae</code></sub></td>
<td align="center"><a href="diagram_multihead.gif"><img src="diagram_multihead.png" width="280" alt="Multi-head attention"></a><br><b>Multi-head attention</b><br><sub><code>multihead</code></sub></td>
</tr>
<tr>
<td align="center"><a href="diagram_diffusion_unet.gif"><img src="diagram_diffusion_unet.png" width="280" alt="Diffusion U-Net"></a><br><b>Diffusion U-Net</b><br><sub><code>diffusion_unet</code></sub></td>
<td align="center"><a href="diagram_seq2seq.gif"><img src="diagram_seq2seq.png" width="280" alt="Sequence-to-sequence"></a><br><b>Sequence-to-sequence</b><br><sub><code>seq2seq</code></sub></td>
<td align="center"><a href="diagram_transformer_decoder.gif"><img src="diagram_transformer_decoder.png" width="280" alt="Transformer decoder"></a><br><b>Transformer decoder</b><br><sub><code>transformer_decoder</code></sub></td>
</tr>
</table>

Which diagram goes with which book chapter: see [CHAPTERS.md](CHAPTERS.md). Short notes per chapter: [notes_README.md](notes_README.md).

## Quick start

```bash
pip install -r requirements.txt
python generate.py              # writes diagram_*.png
python make_gifs.py             # writes diagram_*.gif
python generate.py gan nn       # only selected diagrams
python run_tests.py             # tests (work without pytest)
```

Or install as a package and use the command line tool:

```bash
pip install -e ".[dev]"
dl3d-generate --gif             # PNG + GIF in the current folder
dl3d-generate --json scenes.json
```

Docker: `docker build -t dl3d . && docker run -v $PWD/out:/out dl3d`

## Interactive viewer

`index.html` loads `scenes.json` and lets you drag to rotate, zoom and switch diagrams.

```bash
python -m http.server 8000
# open http://localhost:8000/index.html
```

To publish it free on GitHub Pages: Settings, Pages, Deploy from branch, `main`, folder `/ (root)`.

The viewer is written in TypeScript (`viewer_*.ts`) and compiled to the `viewer_*.js` files next to it:

```bash
npm install && npm run build
```

## Machine learning pipeline

`ml_*.py` is an end to end churn prediction example:

- **pandas**: builds and cleans the data (duplicates, missing values, outliers, text)
- **scikit-learn**: preprocessing, logistic regression and random forest baselines
- **Deep learning**: a two hidden layer neural network written in NumPy

```bash
python ml_run.py     # prints a results table, writes ml_results.csv and ml_fig_*.png
```

| Missing values | Distributions |
|---|---|
| <img src="ml_fig_missingness.png" width="420"> | <img src="ml_fig_distributions.png" width="420"> |

| Correlation | 3D feature view |
|---|---|
| <img src="ml_fig_correlation.png" width="420"> | <img src="ml_fig_features_3d.png" width="420"> |

## Code examples in many languages

The same tiny network (2 inputs, 3 ReLU units, 1 sigmoid output) is written in 40+ languages with the same weights. The expected output is `0.9405`.

```bash
python run_examples.py          # runs every example whose compiler is installed
```

See [README_code_examples.md](README_code_examples.md) for the status of each language.

## Notebooks

| Files | Book |
|---|---|
| `ed3_chapter*.ipynb` | Deep Learning with Python, 3rd edition notebooks |
| `ed2_chapter*.ipynb` | 2nd edition notebooks |
| `ed1_*.ipynb` | 1st edition notebooks |

## File guide

| Pattern | What it is |
|---|---|
| `diagram_*.png`, `diagram_*.gif` | Generated 3D diagrams |
| `dl3d_*.py` | Diagram scenes, renderer, animation, JSON export, command line tool |
| `ml_*.py`, `ml_fig_*.png`, `ml_results.csv` | Machine learning pipeline and its output |
| `test_*.py`, `run_tests.py`, `measure_coverage.py` | Tests and coverage tool |
| `generate.py`, `make_gifs.py`, `check_artifacts.py` | Helper scripts |
| `index.html`, `scenes.json`, `viewer_*.ts`, `viewer_*.js` | Interactive viewer |
| `notes_*.md`, `CHAPTERS.md` | Chapter notes |
| `forward.*`, `Forward.*`, `FORWARD.cob`, `README_code_examples.md` | Multi language examples |
| `ed1_`, `ed2_`, `ed3_` notebooks | Book notebooks |
| `github-workflow-ci.yml` | CI workflow (see below) |

### Turning on CI

GitHub only runs workflows from `.github/workflows/`. To enable CI, create that file in the GitHub website (Add file, Create new file, type `.github/workflows/ci.yml`) and paste the contents of `github-workflow-ci.yml`.

## Adding a diagram

1. Add a `build_<name>()` function in `dl3d_diagrams.py` that returns a `Scene`.
2. Register it in `DIAGRAMS`.
3. Add a test in `test_diagrams.py`, then run `python generate.py <name>`.

## Credits and license

MIT, see [LICENSE](LICENSE). The notebooks are from François Chollet's *Deep Learning with Python* repository (MIT) and keep his copyright notice. Original READMEs: `UPSTREAM_README_ed3.md`, `UPSTREAM_README_ed2.md`.
