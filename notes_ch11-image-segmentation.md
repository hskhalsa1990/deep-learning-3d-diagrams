# Chapter 11: Image segmentation

Notebook: `ed3_chapter11_image-segmentation.ipynb` (in this folder)
Main diagram: `diagram_unet.png` (animated: `diagram_unet.gif`)

## Key ideas

- Segmentation assigns a class to every pixel, not just one label per image.
- A U-Net encoder compresses the image; the decoder rebuilds a full-size mask.
- Skip connections copy fine detail from the encoder to the decoder.
- The U-Net diagram shows these paths: down, up, and across.

## How to use the diagram

Open `diagram_unet.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
