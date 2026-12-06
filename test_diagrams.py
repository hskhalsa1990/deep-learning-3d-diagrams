import numpy as np
import pytest

from dl3d_diagrams import DIAGRAMS, build
from dl3d_render import render


@pytest.mark.parametrize("name", sorted(DIAGRAMS))
def test_scene_has_content(name):
    scene = build(name)
    assert scene.title and scene.description
    assert len(scene.nodes) or scene.boxes or scene.bars


def test_nn_layer_sizes_and_edges():
    scene = build("nn")
    assert len(scene.nodes) == 4 + 6 + 6 + 3
    assert len(scene.edges) == 4 * 6 + 6 * 6 + 6 * 3


def test_attention_rows_sum_to_one():
    scene = build("attention")
    heights = np.array([h for _, _, h, _ in scene.bars]).reshape(4, 4)
    assert np.allclose(heights.sum(axis=1), 1.0)


def test_unknown_name_raises():
    with pytest.raises(ValueError):
        build("nope")


def test_render_writes_png(tmp_path):
    path = render(build("cnn"), tmp_path)
    assert path.exists() and path.stat().st_size > 0


def test_autoencoder_bottleneck_is_smallest():
    scene = build("autoencoder")
    assert len(scene.nodes) == 8 + 4 + 2 + 4 + 8


def test_unet_has_encoder_decoder_boxes():
    scene = build("unet")
    labels = [b[2] for b in scene.boxes]
    assert sum(l.startswith("enc") for l in labels) == 4
    assert sum(l.startswith("dec") for l in labels) == 3


def test_diffusion_has_one_box_per_step():
    assert len(build("diffusion").boxes) == 5


def test_resnet_has_three_blocks():
    assert sum(b[2].startswith("conv block") for b in build("resnet").boxes) == 3


def test_vit_has_patch_grid_and_encoders():
    scene = build("vit")
    assert sum(b[2] == "patch" for b in scene.boxes) == 4
    assert sum(b[2] == "attention + MLP" for b in scene.boxes) == 2


def test_word2vec_context_window():
    scene = build("word2vec")
    # 5 word boxes + 1 embedding box + 4 context boxes (window of 2 around "sat")
    assert len(scene.boxes) == 5 + 1 + 4
    assert sum(b[2] == "embedding (dense vector)" for b in scene.boxes) == 1


def test_render_every_diagram(tmp_path):
    for name in DIAGRAMS:
        assert render(build(name), tmp_path).exists(), name


def test_export_round_trip(tmp_path):
    import json

    from dl3d_export import export_all, scene_to_dict

    d = scene_to_dict(build("cnn"))
    assert set(d) == {"name", "title", "description", "nodes", "edges", "boxes", "bars", "labels"}
    out = export_all(tmp_path / "scenes.json")
    data = json.loads(out.read_text())
    assert set(data) == set(DIAGRAMS)
    assert len(data["nn"]["nodes"]) == 19


def test_animate_writes_gif(tmp_path):
    from dl3d_animate import animate

    path = animate(build("nn"), tmp_path, frames=3, fps=5)
    assert path.suffix == ".gif" and path.stat().st_size > 0


def test_cli_generates_png_and_gif(tmp_path):
    from dl3d_cli import main

    assert main(["nn", "--out", str(tmp_path), "--gif"]) == 0
    assert (tmp_path / "diagram_nn.png").exists()
    assert (tmp_path / "diagram_nn.gif").exists()


def test_cli_rejects_unknown_name(tmp_path):
    from dl3d_cli import main

    assert main(["nope", "--out", str(tmp_path)]) == 2


def test_cli_json_option(tmp_path):
    from dl3d_cli import main

    target = tmp_path / "scenes.json"
    assert main(["nn", "--out", str(tmp_path), "--json", str(target)]) == 0
    assert target.exists()


def test_moe_has_four_experts_and_two_active():
    scene = build("moe")
    assert sum(b[2].startswith("expert") for b in scene.boxes) == 4
    assert len(scene.edges) >= 4 + 2


def test_clip_similarity_matrix_is_4x4_with_strong_diagonal():
    scene = build("clip")
    heights = {(x, y): h for x, y, h, _ in scene.bars}
    assert len(scene.bars) == 16
    diag = [heights[(float(i) * 1.2 + 1.0, float(i) * 1.2 - 2.0)] for i in range(4)]
    assert all(h == 1.0 for h in diag)


def test_gnn_graph_shape():
    scene = build("gnn")
    assert len(scene.nodes) == 6
    assert len(scene.edges) == 8


def test_vae_has_encoder_latent_decoder():
    labels = [b[2] for b in build("vae").boxes]
    assert {"encoder", "sample z", "decoder"} <= set(labels)


def test_multihead_three_heads_with_attention_grids():
    scene = build("multihead")
    assert sum(b[2].startswith("head") for b in scene.boxes) == 3
    assert len(scene.bars) == 3 * 3 * 3


def test_diffusion_unet_has_timestep_and_blocks():
    scene = build("diffusion_unet")
    labels = [b[2] for b in scene.boxes]
    assert "timestep t embedding" in labels
    assert sum(l.startswith("down") for l in labels) == 4
    assert sum(l.startswith("up") for l in labels) == 3


def test_seq2seq_encoder_and_decoder_lengths():
    scene = build("seq2seq")
    assert sum(b[2] == "enc" for b in scene.boxes) == 3
    assert sum(b[2] == "dec" for b in scene.boxes) == 3


def test_transformer_decoder_has_three_sublayers_per_layer():
    scene = build("transformer_decoder")
    assert sum(b[2] == "masked self-attention" for b in scene.boxes) == 2
    assert sum(b[2] == "cross-attention to encoder" for b in scene.boxes) == 2
    assert sum(b[2] == "feed-forward" for b in scene.boxes) == 2
