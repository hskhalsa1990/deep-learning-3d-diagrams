# Chapter 7: A deep dive into Keras

Notebook: `ed3_chapter07_deep-dive-keras.ipynb` (in this folder)
Main diagram: `diagram_resnet.png` (animated: `diagram_resnet.gif`)

## Key ideas

- Keras offers the Sequential, functional and subclassing styles.
- Reusable blocks, like a residual block, are easier to build with the functional API.
- The ResNet diagram shows a block whose output is its input plus a learned change.
- Callbacks and custom training loops give fine control over training.

## How to use the diagram

Open `diagram_resnet.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
