from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense

model = Sequential()

model.add(Embedding(1000, 64))
model.add(LSTM(64))
model.add(Dense(1000, activation='softmax'))

model.summary()