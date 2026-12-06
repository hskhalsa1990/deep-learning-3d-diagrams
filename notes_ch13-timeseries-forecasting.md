# Chapter 13: Time series forecasting

Notebook: `ed3_chapter13_timeseries-forecasting.ipynb` (in this folder)
Main diagram: `diagram_rnn.png` (animated: `diagram_rnn.gif`)

## Key ideas

- Time series data has order, so the model must remember what came before.
- An RNN reuses one cell at every time step and carries a hidden state forward.
- The LSTM adds gates that decide what to keep, forget and output.
- Compare the unrolled RNN with the LSTM cell diagram to see where memory lives.

## How to use the diagram

Open `diagram_rnn.png` next to the notebook. Match each block or layer in the picture to the code cell that defines it, then run the notebook and compare the shapes printed there with the diagram.
