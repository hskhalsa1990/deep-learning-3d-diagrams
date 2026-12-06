"""Scene builders. Each returns a Scene of 3D points, edges and surfaces."""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass
class Scene:
    name: str
    title: str
    description: str
    nodes: np.ndarray = field(default_factory=lambda: np.zeros((0, 3)))
    edges: list = field(default_factory=list)          # list of (3,) pairs
    boxes: list = field(default_factory=list)          # (center, size, label)
    bars: list = field(default_factory=list)           # (x, y, height, label)
    labels: list = field(default_factory=list)         # (xyz, text)


def build_nn() -> Scene:
    sizes = [4, 6, 6, 3]
    pts, idx = [], []
    for li, n in enumerate(sizes):
        layer = []
        for i in range(n):
            layer.append(len(pts))
            pts.append([(li - 1.5) * 2.2, (i - (n - 1) / 2) * 1.0, 0.0])
        idx.append(layer)
    edges = [(np.array(pts[a]), np.array(pts[b]))
             for la, lb in zip(idx[:-1], idx[1:]) for a in la for b in lb]
    labels = [([-3.3, 2.8, 0], "Input"), ([-1.1, 2.8, 0], "Hidden"),
              ([1.1, 2.8, 0], "Hidden"), ([3.3, 2.8, 0], "Output")]
    return Scene("nn", "Neural network",
                 "Each neuron is a node; each line is a learned weight.",
                 nodes=np.array(pts), edges=edges, labels=labels)


def build_cnn() -> Scene:
    stages = [(-5.0, 3.0, 3, "Input image"), (-2.4, 2.6, 8, "Conv + ReLU"),
              (0.2, 1.8, 8, "Max pool"), (2.6, 1.2, 16, "Conv + pool")]
    boxes, labels = [], []
    for x, size, n, name in stages:
        for k in range(n):
            z = (k - (n - 1) / 2) * 0.5
            boxes.append(((x, 0.0, z), (size, size, 0.12), name))
        labels.append(([x, -size / 2 - 2.2, 1.5], name))
    labels.append(([4.6, -2.6, 1.5], "Dense -> class"))
    return Scene("cnn", "CNN pipeline",
                 "Filters produce feature maps; pooling shrinks them.",
                 boxes=boxes, labels=labels)


def build_rnn(steps: int = 5) -> Scene:
    pts, edges, labels, boxes = [], [], [], []
    for i in range(steps):
        x = (i - (steps - 1) / 2) * 2.3
        boxes.append(((x, 0.0, 0.0), (1.4, 1.0, 1.0), "RNN cell"))
        bottom, top = np.array([x, -2.0, 0]), np.array([x, 2.2, 0])
        edges.append((bottom, np.array([x, -0.5, 0])))
        edges.append((np.array([x, 0.5, 0]), top))
        pts += [bottom, top]
        labels += [([x, -2.6, 0], f"x{i + 1}"), ([x, 2.7, 0], f"y{i + 1}")]
        if i < steps - 1:
            edges.append((np.array([x + 0.7, 0, 0]), np.array([x + 2.3 - 0.7, 0, 0])))
    return Scene("rnn", "Unrolled RNN",
                 "One shared cell reused at each time step; state flows forward.",
                 nodes=np.array(pts), edges=edges, boxes=boxes, labels=labels)


def build_attention(tokens=("The", "cat", "sat", "down")) -> Scene:
    # Deterministic toy attention weights (rows sum to 1 after softmax).
    rng = np.random.default_rng(0)
    logits = rng.normal(size=(len(tokens), len(tokens)))
    w = np.exp(logits) / np.exp(logits).sum(axis=1, keepdims=True)
    bars = []
    for i in range(len(tokens)):
        for j in range(len(tokens)):
            bars.append((float(j), float(i), float(w[i, j]),
                         f"{tokens[i]}->{tokens[j]}"))
    labels = [([j, -0.9, 0], t) for j, t in enumerate(tokens)]
    return Scene("attention", "Self-attention weights",
                 "Height is how strongly each token attends to another.",
                 bars=bars, labels=labels)


def build_gan() -> Scene:
    boxes, labels, edges = [], [], []
    gen = [(-4.0, 1.5), (-2.0, 2.0), (0.0, 2.5)]
    disc = [(2.0, 2.5), (4.0, 2.0), (6.0, 1.5)]
    for x, h in gen:
        boxes.append(((x, 0.0, 0.0), (1.2, h, 1.2), "G"))
    for x, h in disc:
        boxes.append(((x, 0.0, 0.0), (1.2, h, 1.2), "D"))
    noise = np.array([-6.0, 0.0, 0.0])
    edges.append((noise, np.array([-4.6, 0.0, 0.0])))
    for a, b in zip(gen[:-1], gen[1:]):
        edges.append((np.array([a[0] + 0.6, 0, 0]), np.array([b[0] - 0.6, 0, 0])))
    edges.append((np.array([0.6, 0, 0]), np.array([1.4, 0, 0])))
    for a, b in zip(disc[:-1], disc[1:]):
        edges.append((np.array([a[0] + 0.6, 0, 0]), np.array([b[0] - 0.6, 0, 0])))
    edges.append((np.array([0.0, 1.5, 0]), np.array([2.0, 1.5, 0])))  # fake image to D
    labels += [([-6.0, -1.5, 0], "noise z"), ([-2.0, -2.2, 0], "Generator"),
               ([4.0, -2.2, 0], "Discriminator"), ([1.0, 2.8, 0], "fake vs real")]
    return Scene("gan", "GAN",
                 "The generator turns noise into samples; the discriminator judges real vs fake.",
                 boxes=boxes, edges=edges, labels=labels)


def build_transformer(layers: int = 3) -> Scene:
    boxes, labels, edges = [], [], []
    for i in range(layers):
        z = i * 2.4 - (layers - 1) * 1.2
        boxes.append(((0.0, 0.0, z), (4.0, 2.0, 1.4), "Attention + FFN"))
        labels.append(([3.2, 0.0, z + 0.9], f"block {i + 1}"))
        if i < layers - 1:
            edges.append((np.array([0.0, 0.0, z + 0.7]), np.array([0.0, 0.0, z + 1.7])))
    labels.append(([0.0, -1.6, -(layers - 1) * 1.2 - 1.2], "tokens in"))
    labels.append(([0.0, 1.8, (layers - 1) * 1.2 + 1.2], "predictions out"))
    edges.append((np.array([0.0, -1.2, -(layers - 1) * 1.2 - 0.8]),
                  np.array([0.0, -1.0, -(layers - 1) * 1.2 - 0.5])))
    return Scene("transformer", "Transformer stack",
                 "Stacked blocks: each applies self-attention then a feed-forward layer.",
                 boxes=boxes, edges=edges, labels=labels)


def build_autoencoder() -> Scene:
    sizes = [8, 4, 2, 4, 8]  # encoder -> bottleneck -> decoder
    pts, idx = [], []
    for li, n in enumerate(sizes):
        layer = []
        for i in range(n):
            layer.append(len(pts))
            pts.append([(li - 2) * 2.0, (i - (n - 1) / 2) * 0.8, 0.0])
        idx.append(layer)
    edges = [(np.array(pts[a]), np.array(pts[b]))
             for la, lb in zip(idx[:-1], idx[1:]) for a in la for b in lb]
    labels = [([-4.0, 3.0, 0], "input"), ([0.0, 1.6, 0], "bottleneck (code)"),
              ([4.0, 3.0, 0], "reconstruction")]
    return Scene("autoencoder", "Autoencoder",
                 "Encoder compresses the input to a small code; decoder rebuilds it.",
                 nodes=np.array(pts), edges=edges, labels=labels)


def build_lstm() -> Scene:
    boxes, edges, labels = [], [], []
    boxes.append(((0.0, 0.0, 0.0), (3.6, 2.4, 1.2), "LSTM cell"))
    gates = [("forget", -1.2), ("input", -0.4), ("output", 0.4), ("candidate", 1.2)]
    for name, x in gates:
        boxes.append(((x, 0.0, 1.4), (0.5, 0.8, 0.5), name))
        edges.append((np.array([x, 0.0, 0.7]), np.array([x, 0.0, 1.0])))
    edges.append((np.array([-2.4, 0.0, 0.0]), np.array([-1.8, 0.0, 0.0])))   # cell state in
    edges.append((np.array([1.8, 0.0, 0.0]), np.array([2.4, 0.0, 0.0])))     # cell state out
    labels += [([x, 0.0, 2.2], name) for name, x in gates]
    labels += [([-2.6, 1.3, 0], "c(t-1)"), ([2.7, 1.3, 0], "c(t)"),
               ([0.0, -2.0, 0], "x(t), h(t-1)  ->  h(t)")]
    return Scene("lstm", "LSTM cell",
                 "Gates decide what to forget, store and output; the cell state carries memory.",
                 boxes=boxes, edges=edges, labels=labels)


def build_unet(depth: int = 3) -> Scene:
    boxes, edges, labels = [], [], []
    xs = [i * 2.6 - depth * 1.3 for i in range(depth + 1)]
    sizes = [2.6, 2.0, 1.5, 1.1]
    for i, x in enumerate(xs):
        boxes.append(((x, 0.0, 0.0), (1.0, sizes[i], 1.0), f"enc {i + 1}"))
        labels.append(([x, -sizes[i] / 2 - 1.8, -1.2], f"enc {i + 1}"))
    for i, x in enumerate(reversed(xs[:-1])):
        boxes.append(((x, 0.0, 2.6), (1.0, sizes[depth - 1 - i], 1.0), f"dec {i + 1}"))
        labels.append(([x, sizes[depth - 1 - i] / 2 + 1.6, 3.6], f"dec {i + 1}"))
    for a, b in zip(xs[:-1], xs[1:]):
        edges.append((np.array([a + 0.5, 0, 0]), np.array([b - 0.5, 0, 0])))      # down (pool)
    for a, b in zip(xs[1:], xs[:-1]):
        edges.append((np.array([a - 0.5, 0, 0]), np.array([b + 0.5, 0, 2.6])))    # up (upconv)
    for x in xs[:-1]:
        edges.append((np.array([x, 0, 0.5]), np.array([x, 0, 2.1])))              # skip connection
    return Scene("unet", "U-Net",
                 "Encoder shrinks the image; decoder grows it back; skip links keep fine detail.",
                 boxes=boxes, edges=edges, labels=labels)


def build_diffusion(steps: int = 5) -> Scene:
    boxes, edges, labels = [], [], []
    for i in range(steps):
        x = (i - (steps - 1) / 2) * 2.4
        noise = 0.2 + 0.8 * i / (steps - 1)            # more noise going forward
        boxes.append(((x, 0.0, 0.0), (1.6, 1.6, 0.3 + 0.2 * i), f"t={i}"))
        labels.append(([x, -1.6, 0], f"noise {noise:.1f}"))
        if i < steps - 1:
            edges.append((np.array([x + 0.9, 0, 0]), np.array([x + 2.4 - 0.9, 0, 0])))
    labels.append(([0.0, 2.2, 0], "forward: add noise  ->"))
    labels.append(([0.0, 2.9, 0], "<-  reverse: denoise (learned)"))
    return Scene("diffusion", "Diffusion process",
                 "Forward process adds noise step by step; a network learns to reverse it.",
                 boxes=boxes, edges=edges, labels=labels)


def build_resnet(blocks: int = 3) -> Scene:
    """Residual blocks staggered in depth so the 3D structure is visible."""
    boxes, edges, labels = [], [], []
    spacing_x, spacing_z = 4.2, 1.6
    size = (2.2, 1.6, 1.4)
    xs = [(i - (blocks - 1) / 2) * spacing_x for i in range(blocks)]
    zs = [(i - (blocks - 1) / 2) * spacing_z for i in range(blocks)]
    for i, (x, z) in enumerate(zip(xs, zs)):
        boxes.append(((x, 0.0, z), size, f"conv block {i + 1}"))
        labels.append(([x, 3.5, z], f"block {i + 1}: F(x)"))
        half = size[0] / 2
        if i == 0:
            edges.append((np.array([x - half - 1.4, 0, z]), np.array([x - half, 0, z])))   # input
        if i < blocks - 1:
            nx, nz = xs[i + 1], zs[i + 1]
            edges.append((np.array([x + half, 0, z]), np.array([nx - half, 0, nz])))       # main path
        else:
            edges.append((np.array([x + half, 0, z]), np.array([x + half + 1.4, 0, z])))   # output
        # skip connection: up from the input face, across the top, down to the output face
        top = 2.6
        edges.append((np.array([x - half, 0, z]), np.array([x - half, top, z])))
        edges.append((np.array([x - half, top, z]), np.array([x + half, top, z])))
        edges.append((np.array([x + half, top, z]), np.array([x + half, 0, z])))
    labels.append(([xs[0] - size[0] / 2 - 1.4, 0.0, zs[0] + 0.9], "input x"))
    labels.append(([xs[-1] + size[0] / 2 + 1.4, 0.0, zs[-1] + 0.9], "output"))
    return Scene("resnet", "ResNet residual block",
                 "Each block learns a change F(x) and adds the input x back through a skip connection.",
                 boxes=boxes, edges=edges, labels=labels)


def build_vit(patches: int = 4, layers: int = 2) -> Scene:
    boxes, edges, labels = [], [], []
    # image split into a grid of patches
    grid = 2
    for r in range(grid):
        for c in range(grid):
            boxes.append(((c * 1.3 - 0.65, r * 1.3 - 0.65, -6.0), (1.1, 1.1, 0.3), "patch"))
    labels.append(([0.0, -1.8, -6.0], "image -> patches"))
    # linear projection to tokens, then transformer blocks
    boxes.append(((0.0, 0.0, -3.5), (3.2, 1.2, 0.8), "linear projection"))
    edges.append((np.array([0.0, 0.0, -5.2]), np.array([0.0, 0.0, -4.0])))
    for i in range(layers):
        z = -1.0 + i * 2.2
        boxes.append(((0.0, 0.0, z), (4.0, 2.0, 1.2), "attention + MLP"))
        labels.append(([2.8, 0.0, z], f"encoder {i + 1}"))
        edges.append((np.array([0.0, 0.0, z - 1.2]), np.array([0.0, 0.0, z - 0.6])))
    last = -1.0 + (layers - 1) * 2.2
    boxes.append(((0.0, 0.0, last + 2.2), (1.6, 1.0, 0.6), "[CLS] -> class"))
    edges.append((np.array([0.0, 0.0, last + 0.6]), np.array([0.0, 0.0, last + 1.5])))
    return Scene("vit", "Vision Transformer (ViT)",
                 "An image becomes a row of patch tokens, which a standard transformer encoder processes.",
                 boxes=boxes, edges=edges, labels=labels)


def build_word2vec(context: int = 2) -> Scene:
    boxes, edges, labels = [], [], []
    words = ["the", "cat", "sat", "on", "mat"]
    centre = 2
    pts = []
    for i, w in enumerate(words):
        x = (i - 2) * 2.2
        is_centre = i == centre
        boxes.append(((x, 2.5, 0.0), (1.4, 0.6, 0.6), w))
        labels.append(([x, 3.4, 0], w))
        if is_centre:
            pts.append(np.array([x, 2.5, 0]))
    # skip-gram: centre word -> embedding layer -> predicted context words
    emb = np.array([0.0, 0.0, 0.0])
    boxes.append(((0.0, 0.0, 0.0), (2.6, 1.0, 1.0), "embedding (dense vector)"))
    edges.append((pts[0], emb + np.array([0.0, 0.5, 0.0])))
    for i, w in enumerate(words):
        if abs(i - centre) <= context and i != centre:
            x = (i - 2) * 2.2
            edges.append((emb + np.array([0.0, -0.5, 0.0]), np.array([x, -2.5, 0.0])))
            boxes.append(((x, -2.5, 0.0), (1.4, 0.6, 0.6), w))
            labels.append(([x, -3.4, 0], "context"))
    labels.append(([0.0, -0.9, 0], "predict neighbours"))
    return Scene("word2vec", "Word2Vec (skip-gram)",
                 "A centre word is turned into a dense vector, then used to predict its neighbouring words.",
                 boxes=boxes, edges=edges, labels=labels)


def build_moe(experts: int = 4) -> Scene:
    boxes, edges, labels = [], [], []
    boxes.append(((-4.0, 0.0, 0.0), (1.4, 1.0, 1.0), "input"))
    boxes.append(((-1.6, 0.0, 0.0), (1.8, 1.0, 1.0), "router"))
    labels.append(([-1.6, -1.2, 0], "gating network"))
    edges.append((np.array([-3.3, 0, 0]), np.array([-2.5, 0, 0])))
    for i in range(experts):
        y = (i - (experts - 1) / 2) * 1.8
        x = 1.4
        boxes.append(((x, y, 0.0), (1.6, 1.2, 1.0), f"expert {i + 1}"))
        labels.append(([x + 1.9, y, 0], f"expert {i + 1}"))
        edges.append((np.array([-0.7, 0, 0]), np.array([x - 0.8, y, 0])))
        # only the chosen (top-2) experts receive weight; the rest stay grey
        if i in (0, 2):
            edges.append((np.array([x + 0.8, y, 0]), np.array([4.2, 0, 0])))
    boxes.append(((5.2, 0.0, 0.0), (1.4, 1.0, 1.0), "weighted sum"))
    labels.append(([0.0, 3.0, 0], "top-2 experts run per token"))
    return Scene("moe", "Mixture of Experts",
                 "A router picks a few experts per input; only those experts run and their outputs are combined.",
                 boxes=boxes, edges=edges, labels=labels)


def build_clip(n: int = 4) -> Scene:
    boxes, edges, labels, bars = [], [], [], []
    boxes.append(((-5.0, 2.5, 0.0), (2.2, 1.0, 1.0), "image encoder"))
    boxes.append(((-5.0, -2.5, 0.0), (2.2, 1.0, 1.0), "text encoder"))
    labels.append(([-5.0, 4.2, 1.6], "images"))
    labels.append(([-5.0, -4.0, 1.6], "captions"))
    for i in range(n):
        for j in range(n):
            # similarity matrix: matching pairs (diagonal) are highest
            height = 1.0 if i == j else 0.15
            bars.append((float(i) * 1.2 + 1.0, float(j) * 1.2 - 2.0, height, f"sim {i},{j}"))
    edges.append((np.array([-3.8, 2.5, 0]), np.array([0.0, 0.0, 0])))
    edges.append((np.array([-3.8, -2.5, 0]), np.array([0.0, 0.0, 0])))
    labels.append(([3.0, -3.4, 0], "image x text similarity"))
    return Scene("clip", "CLIP contrastive matching",
                 "Images and captions are embedded separately; matching pairs get high similarity.",
                 boxes=boxes, edges=edges, labels=labels, bars=bars)


def build_gnn() -> Scene:
    graph_nodes = [(-3.0, 1.5, 0.0), (0.0, 2.5, 1.0), (3.0, 1.5, 0.0),
                   (-1.5, -1.5, -1.0), (1.5, -1.5, 1.0), (0.0, -3.0, 0.0)]
    graph_edges = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 4), (3, 5), (4, 5), (1, 3)]
    pts = [np.array(p, dtype=float) for p in graph_nodes]
    edges = [(pts[a], pts[b]) for a, b in graph_edges]
    labels = [(list(p), f"node {i}") for i, p in enumerate(graph_nodes)]
    labels.append(([0.0, 3.6, 0], "message passing: neighbours update each node"))
    return Scene("gnn", "Graph neural network",
                 "Each node gathers messages from its neighbours and updates its own state.",
                 nodes=np.array(pts), edges=edges, labels=labels)


def build_vae() -> Scene:
    boxes, edges, labels = [], [], []
    boxes.append(((-4.5, 0.0, 0.0), (2.0, 1.4, 1.0), "encoder"))
    boxes.append(((-1.2, 0.0, 0.0), (1.2, 0.8, 0.8), "mu"))
    boxes.append(((-1.2, -1.2, 0.0), (1.2, 0.8, 0.8), "log sigma"))
    boxes.append(((0.8, 0.0, 0.0), (1.4, 0.9, 0.9), "sample z"))
    boxes.append(((3.4, 0.0, 0.0), (2.0, 1.4, 1.0), "decoder"))
    boxes.append(((6.6, 0.0, 0.0), (1.6, 1.4, 1.0), "output x'"))
    edges.append((np.array([-3.4, 0.0, 0]), np.array([-1.8, 0.0, 0])))
    edges.append((np.array([-3.4, -0.2, 0]), np.array([-1.8, -1.2, 0])))
    edges.append((np.array([-0.6, 0.0, 0]), np.array([0.1, 0.0, 0])))
    edges.append((np.array([-0.6, -1.2, 0]), np.array([0.1, -0.4, 0])))
    edges.append((np.array([1.5, 0.0, 0]), np.array([2.4, 0.0, 0])))
    edges.append((np.array([4.4, 0.0, 0]), np.array([5.8, 0.0, 0])))
    labels.append(([-1.2, 1.2, 0], "encoder outputs mean and spread"))
    labels.append(([0.8, 1.4, 0], "z = mu + sigma * noise"))
    labels.append(([3.4, -1.9, 0], "loss: reconstruction + KL to N(0,1)"))
    return Scene("vae", "Variational autoencoder",
                 "The encoder outputs a mean and spread; sampling adds noise, which keeps the latent space smooth.",
                 boxes=boxes, edges=edges, labels=labels)


def build_multihead(heads: int = 3, tokens=("The", "cat", "sat")) -> Scene:
    boxes, edges, labels = [], [], []
    rng = np.random.default_rng(1)
    t = len(tokens)
    bars = []
    for h in range(heads):
        y = (h - (heads - 1) / 2) * 3.0
        boxes.append(((-5.5, y, 0.0), (1.4, 1.0, 1.0), f"head {h + 1}"))
        edges.append((np.array([-4.6, 0, 0]), np.array([-4.2, y, 0])))
        logits = rng.normal(size=(t, t))
        w = np.exp(logits) / np.exp(logits).sum(axis=1, keepdims=True)
        for i in range(t):
            for j in range(t):
                bars.append((float(j) * 1.1 - 2.0, y + (i - 1) * 0.9, float(w[i, j]) * 1.2,
                             f"h{h + 1} {tokens[i]}->{tokens[j]}"))
        edges.append((np.array([-1.0, y, 0]), np.array([1.5, 0.0, 0])))
    boxes.append(((3.0, 0.0, 0.0), (2.4, 1.6, 1.2), "concat + linear"))
    labels.append(([-5.5, heads * 1.6, 0], "each head attends differently"))
    labels.append(([3.0, -2.6, 1.6], "outputs joined back together"))
    return Scene("multihead", "Multi-head attention",
                 "Several heads run attention in parallel, each learning a different pattern; results are joined.",
                 boxes=boxes, edges=edges, labels=labels, bars=bars)


def build_diffusion_unet() -> Scene:
    """A U-Net that predicts the noise, conditioned on the timestep t."""
    boxes, edges, labels = [], [], []
    xs = [-5.0, -3.4, -1.8, -0.2]
    sizes = [2.6, 2.0, 1.5, 1.1]
    for i, x in enumerate(xs):
        boxes.append(((x, 0.0, 0.0), (1.0, sizes[i], 1.0), f"down {i + 1}"))
        if i < len(xs) - 1:
            edges.append((np.array([x + 0.5, 0, 0]), np.array([xs[i + 1] - 0.5, 0, 0])))
    for i, x in enumerate(reversed(xs[:-1])):
        boxes.append(((x + 0.0, 0.0, 2.6), (1.0, sizes[len(xs) - 2 - i], 1.0), f"up {i + 1}"))
        edges.append((np.array([x, 0, 0.5]), np.array([x, 0, 2.1])))        # skip link
    boxes.append(((1.8, 0.0, 0.0), (1.0, 0.9, 0.9), "bottleneck"))
    edges.append((np.array([0.3, 0, 0]), np.array([1.3, 0, 0])))
    edges.append((np.array([2.3, 0, 0]), np.array([2.8, 0, 2.6])))
    boxes.append(((3.4, 0.0, 2.6), (1.2, 1.4, 1.0), "predicted noise"))
    # timestep embedding feeds every block
    boxes.append(((-3.0, 3.2, 1.3), (6.0, 0.6, 0.6), "timestep t embedding"))
    for x in xs:
        edges.append((np.array([-3.0, 2.9, 1.3]), np.array([x, 0.6, 0.0])))
    labels.append(([-5.0, -2.2, 0], "noisy image x_t"))
    labels.append(([3.4, -1.6, 2.6], "predicted noise"))
    return Scene("diffusion_unet", "Diffusion U-Net",
                 "The U-Net predicts the noise in x_t; the timestep embedding tells every block how much noise to expect.",
                 boxes=boxes, edges=edges, labels=labels)


def build_seq2seq() -> Scene:
    """Encoder reads the source sentence; decoder writes the target one step at a time."""
    boxes, edges, labels = [], [], []
    src = ["je", "suis", "etudiant"]
    tgt = ["I", "am", "student"]
    for i, w in enumerate(src):
        x = (i - 1) * 2.2 - 6.0
        boxes.append(((x, -2.0, 0.0), (1.4, 0.8, 0.8), "enc"))
        labels.append(([x, -3.0, 0], w))
        if i < len(src) - 1:
            edges.append((np.array([x + 0.7, -2.0, 0]), np.array([x + 2.2 - 0.7, -2.0, 0])))
    boxes.append(((-1.0, 0.8, 0.0), (1.8, 0.9, 0.9), "context vector"))
    edges.append((np.array([-6.0 + 0.8, -1.5, 0]), np.array([-1.9, 0.8, 0])))
    for i, w in enumerate(tgt):
        x = (i - 1) * 2.2 + 2.0
        boxes.append(((x, 2.8, 0.0), (1.4, 0.8, 0.8), "dec"))
        labels.append(([x, 3.8, 0], w))
        edges.append((np.array([x, 2.4, 0]), np.array([x, 1.5, 0])) if i == 0 else
                     (np.array([x - 2.2 + 0.7, 2.8, 0]), np.array([x - 0.7, 2.8, 0])))
    edges.append((np.array([-0.1, 0.8, 0]), np.array([1.2, 2.4, 0])))
    labels.append(([-1.0, 1.8, 0], "encoder summary"))
    return Scene("seq2seq", "Sequence-to-sequence",
                 "An encoder compresses the source sentence into a context vector; a decoder writes the target word by word.",
                 boxes=boxes, edges=edges, labels=labels)


def build_transformer_decoder(layers: int = 2) -> Scene:
    """Decoder block: masked self-attention, then cross-attention to the encoder, then feed-forward."""
    boxes, edges, labels = [], [], []
    stages = [("masked self-attention", 2.0), ("cross-attention to encoder", 0.0), ("feed-forward", -2.0)]
    for L in range(layers):
        z = L * 3.0 - (layers - 1) * 1.5
        for name, y in stages:
            boxes.append(((0.0, y, z), (3.6, 1.2, 1.0), name))
            labels.append(([-2.6, y, z + 0.9], name))
        edges.append((np.array([0, 2.0 - 0.6, z]), np.array([0, 0.0 + 0.6, z])))
        edges.append((np.array([0, 0.0 - 0.6, z]), np.array([0, -2.0 + 0.6, z])))
        labels.append(([2.6, 2.0, z], f"decoder layer {L + 1}"))
        if L < layers - 1:
            edges.append((np.array([0, -2.6, z]), np.array([0, -2.6, z + 3.0 - 0.0])))
    encoder_z = (layers - 1) * 3.0 * 0.5 + 3.5
    boxes.append(((0.0, 0.0, encoder_z), (3.6, 1.6, 1.0), "encoder output (memory)"))
    edges.append((np.array([0, 0.0, encoder_z - 1.0]), np.array([0, 0.0, 0.8])))
    labels.append(([0.0, -3.3, -(layers - 1) * 1.5 - 1.2], "shifted target tokens in"))
    labels.append(([0.0, 3.4, (layers - 1) * 1.5 + 1.2], "next-token probabilities out"))
    return Scene("transformer_decoder", "Transformer decoder",
                 "Each decoder layer masks future tokens, attends to the encoder memory, then applies a feed-forward layer.",
                 boxes=boxes, edges=edges, labels=labels)


DIAGRAMS = {
    "nn": build_nn,
    "cnn": build_cnn,
    "rnn": build_rnn,
    "attention": build_attention,
    "gan": build_gan,
    "transformer": build_transformer,
    "autoencoder": build_autoencoder,
    "lstm": build_lstm,
    "unet": build_unet,
    "diffusion": build_diffusion,
    "resnet": build_resnet,
    "vit": build_vit,
    "word2vec": build_word2vec,
    "moe": build_moe,
    "clip": build_clip,
    "gnn": build_gnn,
    "vae": build_vae,
    "multihead": build_multihead,
    "diffusion_unet": build_diffusion_unet,
    "seq2seq": build_seq2seq,
    "transformer_decoder": build_transformer_decoder,
}


def build(name: str) -> Scene:
    try:
        return DIAGRAMS[name]()
    except KeyError as exc:
        raise ValueError(f"Unknown diagram {name!r}; choose from {sorted(DIAGRAMS)}") from exc
