# Chapter 14: Text classification

Notebook: `ed3_chapter14_text-classification.ipynb` (in this folder)
Main diagram: `diagram_word2vec.png` (animated: `diagram_word2vec.gif`)

## Key ideas

- Text must become numbers. Word embeddings map each word to a dense vector.
- Words used in similar contexts end up with similar vectors.
- Word2Vec's skip-gram trains by predicting neighbouring words from a centre word.
- The embedding vectors then feed a classifier such as an RNN or a pooled dense layer.

## How to use the diagram

Open `diagram_word2vec.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
