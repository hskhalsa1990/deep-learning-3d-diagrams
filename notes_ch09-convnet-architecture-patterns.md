# Chapter 9: ConvNet architecture patterns

Notebook: `ed3_chapter09_convnet-architecture-patterns.ipynb` (in this folder)
Main diagram: `diagram_resnet.png` (animated: `diagram_resnet.gif`)

## Key ideas

- Deeper networks are hard to train because gradients shrink as they travel back.
- Residual connections let the signal skip a block, so the network learns changes instead.
- Batch normalisation and careful depth choices also help.
- Compare the residual block in the diagram with a plain stack of convolutions.

## How to use the diagram

Open `diagram_resnet.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
