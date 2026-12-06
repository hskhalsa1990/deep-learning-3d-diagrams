import numpy as np
from tensorflow import keras

model = keras.Sequential([
    keras.layers.Input(shape=(2,)),
    keras.layers.Dense(3, activation="relu"),
    keras.layers.Dense(1, activation="sigmoid"),
])
W1 = np.array([[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]).T   # Keras stores (in, out)
model.layers[0].set_weights([W1, np.zeros(3)])
model.layers[1].set_weights([np.array([[0.7], [0.8], [0.9]]), np.zeros(1)])

y = model.predict(np.array([[1.0, 2.0]]), verbose=0)
print(round(float(y[0, 0]), 4))
