"""Render Scenes to static PNG files with matplotlib."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection  # noqa: E402

from dl3d_diagrams import Scene  # noqa: E402


def _box_faces(center, size):
    cx, cy, cz = center
    dx, dy, dz = (s / 2 for s in size)
    c = np.array([[cx + sx * dx, cy + sy * dy, cz + sz * dz]
                  for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)])
    order = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4),
             (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
    return [c[list(f)] for f in order]


def render(scene: Scene, out_dir: Path, dpi: int = 150) -> Path:
    fig = plt.figure(figsize=(9, 7), facecolor="white")
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title(scene.title, fontsize=14)
    ax.view_init(elev=18, azim=-72)
    ax.set_axis_off()

    if scene.edges:
        segs = [np.array([a, b]) for a, b in scene.edges]
        ax.add_collection3d(Line3DCollection(segs, colors="#9aa5b1", linewidths=0.7, alpha=0.6))
    if len(scene.nodes):
        ax.scatter(scene.nodes[:, 0], scene.nodes[:, 1], scene.nodes[:, 2],
                   s=160, c="#2b6cb0", edgecolors="white", depthshade=True)
    for center, size, _ in scene.boxes:
        faces = Poly3DCollection(_box_faces(center, size), facecolor="#6fa8e6",
                                 edgecolor="#1d3f66", alpha=0.45)
        ax.add_collection3d(faces)
    if scene.bars:
        xs, ys, hs = zip(*[(x, y, h) for x, y, h, _ in scene.bars])
        ax.bar3d(xs, ys, np.zeros(len(hs)), 0.6, 0.6, hs, color="#2b6cb0", alpha=0.85)
    for (x, y, z), text in scene.labels:
        ax.text(x, y, z, text, fontsize=9, color="#444", ha="center")

    _autoscale(ax, scene)
    fig.text(0.5, 0.02, scene.description, ha="center", fontsize=9, color="#555")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"diagram_{scene.name}.png"
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    return path


def _autoscale(ax, scene: Scene) -> None:
    pts = []
    if len(scene.nodes):
        pts.append(scene.nodes)
    for a, b in scene.edges:
        pts += [np.asarray(a), np.asarray(b)]
    for c, s, _ in scene.boxes:
        pts.append(np.asarray(c) + np.array(s) / 2)
        pts.append(np.asarray(c) - np.array(s) / 2)
    for x, y, h, _ in scene.bars:
        pts.append(np.array([x, y, h]))
    if not pts:
        return
    P = np.vstack([np.asarray(p, dtype=float).reshape(-1, 3) for p in pts])
    lo, hi = P.min(axis=0), P.max(axis=0)
    mid, span = (lo + hi) / 2, max((hi - lo).max(), 1.0) / 2 * 1.1
    ax.set_xlim(mid[0] - span, mid[0] + span)
    ax.set_ylim(mid[1] - span, mid[1] + span)
    ax.set_zlim(mid[2] - span, mid[2] + span)
