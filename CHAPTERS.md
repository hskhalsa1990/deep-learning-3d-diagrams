# Chapter guide: diagrams and notebooks

This guide links each chapter of *Deep Learning with Python* to the 3D diagrams in
this project. Notebooks live in this same folder (prefix `ed3_`), one per chapter. Diagrams
are generated with `dl3d-generate` (PNG) and `dl3d-generate --gif` (GIF).

| Chapter | Notebook | Diagrams | What to look for |
|---|---|---|---|
| 2 Mathematical building blocks | `ed3_chapter02_mathematical-building-blocks.ipynb` | `nn` | Neurons and weights; each line is a multiply-and-add |
| 3 Introduction to ML frameworks | `ed3_chapter03_introduction-to-ml-frameworks.ipynb` | `nn` | Layers stacked into a model |
| 4 Classification and regression | `ed3_chapter04_classification-and-regression.ipynb` | `nn` | A sigmoid or softmax output layer |
| 5 Fundamentals of ML | `ed3_chapter05_fundamentals-of-ml.ipynb` | `autoencoder` | A bottleneck forces the model to keep only useful information |
| 7 Deep dive into Keras | `ed3_chapter07_deep-dive-keras.ipynb` | `nn`, `resnet` | How layers and blocks are composed |
| 8 Image classification | `ed3_chapter08_image-classification.ipynb` | `cnn` | Filters slide over the image; pooling shrinks the feature maps |
| 9 ConvNet architecture patterns | `ed3_chapter09_convnet-architecture-patterns.ipynb` | `cnn`, `resnet` | Residual skip connections make deep networks trainable |
| 10 Interpreting ConvNets | `ed3_chapter10_interpreting-what-convnets-learn.ipynb` | `cnn` | Early layers see edges; later layers see objects |
| 11 Image segmentation | `ed3_chapter11_image-segmentation.ipynb` | `unet` | Encoder, decoder and skip links keep pixel-level detail |
| 12 Object detection | `ed3_chapter12_object-detection.ipynb` | `cnn`, `unet` | Feature maps feed detection heads |
| 13 Time series forecasting | `ed3_chapter13_timeseries-forecasting.ipynb` | `rnn`, `lstm` | A shared cell is reused at each time step |
| 14 Text classification | `ed3_chapter14_text-classification.ipynb` | `word2vec`, `rnn`, `seq2seq` | Words become dense vectors before the sequence model |
| 15 Language models and the Transformer | `ed3_chapter15_language-models-and-the-transformer.ipynb` | `transformer`, `attention`, `moe` | Self-attention weights decide which tokens matter to each other |
| 16 Text generation | `ed3_chapter16_text-generation.ipynb` | `transformer`, `attention`, `transformer_decoder` | Each new token is predicted from the previous ones |
| 17 Image generation | `ed3_chapter17_image-generation.ipynb` | `gan`, `autoencoder`, `diffusion`, `diffusion_unet`, `clip` | Generators learn from a discriminator, or by reversing noise |
| 18 Best practices for the real world | `ed3_chapter18_best-practices-for-the-real-world.ipynb` | all | Use the diagrams to explain a model to others |

## Notes on each diagram

- **nn**: a fully connected network. Each circle is a neuron, each line is a learned weight.
- **cnn**: filters produce feature maps, and pooling reduces their size.
- **rnn / lstm**: one cell is reused across time steps. The LSTM gates control memory.
- **attention**: a 3D bar chart of a self-attention weight matrix. Taller bars mean stronger attention.
- **transformer**: stacked blocks, each applying attention and then a feed-forward layer.
- **word2vec**: a centre word is embedded, then used to predict nearby words (skip-gram).
- **vit**: an image is cut into patches, each becomes a token, and a transformer encoder processes them.
- **resnet**: a block learns a change F(x), and the input x is added back through a skip connection.
- **unet**: the encoder shrinks the image, the decoder restores it, and skip links carry detail across.
- **gan**: a generator turns noise into samples, and a discriminator judges real from fake.
- **autoencoder**: encoder to a small code, then decoder back to the input.
- **diffusion**: noise is added step by step; a network learns to reverse it.

## Beyond the book

- **vit** (Vision Transformer) follows from chapter 15's transformer ideas applied to images.
- **moe** (Mixture of Experts) shows how large language models route tokens to a few experts.
- **clip** pairs an image encoder with a text encoder, and is used to guide image generation.
- **vae** (Variational autoencoder) adds a mean and spread to the autoencoder, so new samples can be drawn.
- **multihead** (Multi-head attention) runs several attention patterns side by side.
- **gnn** (Graph Neural Network) applies message passing to graph data, which the book does not cover.

Per-chapter explanations with key ideas and how to use each diagram: [notes_README.md](notes_README.md).

- **diffusion_unet**: a U-Net that predicts the noise in an image, with a timestep embedding telling each block how noisy the input is.
- **seq2seq**: an encoder reads the source sentence into a context vector; a decoder writes the target one word at a time.
- **transformer_decoder**: masked self-attention, then cross-attention to the encoder, then a feed-forward layer.
