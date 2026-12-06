# Chapter 15: Language models and the Transformer

Notebook: `ed3_chapter15_language-models-and-the-transformer.ipynb` (in this folder)
Main diagram: `diagram_transformer.png` (animated: `diagram_transformer.gif`)

## Key ideas

- Self-attention lets every token look at every other token in the sequence.
- Attention weights show which tokens influence each other.
- Multi-head attention runs several attention patterns in parallel.
- Mixture of Experts routes each token to a few specialised feed-forward networks.

## How to use the diagram

Open `diagram_transformer.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
