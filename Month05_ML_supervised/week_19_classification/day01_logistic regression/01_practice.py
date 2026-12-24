import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

values = np.array([-4, -1, 0, 1, 4])

result = sigmoid(values)

print(result)


probabilities = np.array([
    0.12, 0.25, 0.45, 0.50, 0.65, 0.85, 0.95
])

threshold = 0.5


predictions = (probabilities >= 0.5).astype(int)

print(predictions)

