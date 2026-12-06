# Chapter 10: Interpreting what ConvNets learn

Notebook: `ed3_chapter10_interpreting-what-convnets-learn.ipynb` (in this folder)
Main diagram: `diagram_cnn.png` (animated: `diagram_cnn.gif`)

## Key ideas

- Visualising feature maps shows which patterns each layer responds to.
- Early layers respond to simple edges and colours; deeper layers respond to parts and objects.
- Class activation maps show which image regions drove a prediction.
- Use these views to check that a model is looking at the right evidence.

## How to use the diagram

Open `diagram_cnn.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
