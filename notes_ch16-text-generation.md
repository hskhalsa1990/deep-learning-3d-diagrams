# Chapter 16: Text generation

Notebook: `ed3_chapter16_text-generation.ipynb` (in this folder)
Main diagram: `diagram_transformer.png` (animated: `diagram_transformer.gif`)

## Key ideas

- A language model predicts the next token from all the tokens before it.
- Generation repeats: predict, choose a token, append it, and predict again.
- Sampling settings such as temperature control how varied the output is.
- The transformer stack in the diagram is the core of this loop.

## How to use the diagram

Open `diagram_transformer.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
