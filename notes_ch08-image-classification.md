# Chapter 8: Image classification

Notebook: `ed3_chapter08_image-classification.ipynb` (in this folder)
Main diagram: `diagram_cnn.png` (animated: `diagram_cnn.gif`)

## Key ideas

- Convolution applies the same small filter across the whole image.
- Each filter produces one feature map that highlights a pattern, such as an edge.
- Pooling reduces the spatial size, which lowers computation and adds robustness.
- The CNN diagram stacks these steps from input image to class prediction.

## How to use the diagram

Open `diagram_cnn.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
