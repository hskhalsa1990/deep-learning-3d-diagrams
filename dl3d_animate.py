"""Export a rotating 3D view of a Scene as an animated GIF."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.animation import FuncAnimation, PillowWriter  # noqa: E402

from dl3d_diagrams import Scene  # noqa: E402
from dl3d_render import _autoscale, _box_faces  # noqa: E402
import numpy as np  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection  # noqa: E402


def _draw(ax, scene: Scene) -> None:
    if scene.edges:
        segs = [np.array([a, b]) for a, b in scene.edges]
        ax.add_collection3d(Line3DCollection(segs, colors="#9aa5b1", linewidths=0.8, alpha=0.7))
    if len(scene.nodes):
        ax.scatter(scene.nodes[:, 0], scene.nodes[:, 1], scene.nodes[:, 2], s=120, c="#2b6cb0")
    for center, size, _ in scene.boxes:
        ax.add_collection3d(Poly3DCollection(_box_faces(center, size),
                                             facecolor="#6fa8e6", edgecolor="#1d3f66", alpha=0.5))
    if scene.bars:
        xs, ys, hs = zip(*[(x, y, h) for x, y, h, _ in scene.bars])
        ax.bar3d(xs, ys, np.zeros(len(hs)), 0.6, 0.6, hs, color="#2b6cb0", alpha=0.85)
    for (x, y, z), text in scene.labels:
        ax.text(x, y, z, text, fontsize=8, color="#444", ha="center")


def animate(scene: Scene, out_dir: Path, frames: int = 60, fps: int = 15) -> Path:
    fig = plt.figure(figsize=(6, 5), facecolor="white")
    ax = fig.add_subplot(111, projection="3d")
    ax.set_axis_off()
    ax.set_title(scene.title)
    _draw(ax, scene)
    _autoscale(ax, scene)

    def update(i):
        ax.view_init(elev=18, azim=-72 + 360 * i / frames)
        return []

    anim = FuncAnimation(fig, update, frames=frames, blit=False)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"diagram_{scene.name}.gif"
    anim.save(path, writer=PillowWriter(fps=fps))
    plt.close(fig)
    return path
