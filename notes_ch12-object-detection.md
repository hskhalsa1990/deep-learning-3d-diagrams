# Chapter 12: Object detection

Notebook: `ed3_chapter12_object-detection.ipynb` (in this folder)
Main diagram: `diagram_cnn.png` (animated: `diagram_cnn.gif`)

## Key ideas

- Detection finds where objects are (bounding boxes) and what they are.
- A backbone CNN extracts feature maps, and detection heads predict boxes and classes.
- Non-maximum suppression removes duplicate overlapping boxes.
- Think of the CNN diagram as the backbone that every detector shares.

## How to use the diagram

Open `diagram_cnn.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
