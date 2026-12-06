"""Export every Scene to JSON so web viewers and other tools can render them."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from dl3d_diagrams import DIAGRAMS, Scene, build


def _pt(p) -> list[float]:
    return [float(v) for v in np.asarray(p, dtype=float).reshape(3)]


def scene_to_dict(scene: Scene) -> dict:
    return {
        "name": scene.name,
        "title": scene.title,
        "description": scene.description,
        "nodes": [_pt(p) for p in scene.nodes],
        "edges": [[_pt(a), _pt(b)] for a, b in scene.edges],
        "boxes": [{"center": _pt(c), "size": _pt(s), "label": lbl} for c, s, lbl in scene.boxes],
        "bars": [{"x": float(x), "y": float(y), "height": float(h), "label": lbl}
                 for x, y, h, lbl in scene.bars],
        "labels": [{"at": _pt(p), "text": t} for p, t in scene.labels],
    }


def export_all(out_path: Path) -> Path:
    payload = {name: scene_to_dict(build(name)) for name in DIAGRAMS}
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=1), encoding="utf-8")
    return out_path
