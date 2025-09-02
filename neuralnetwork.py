import numpy as np
import pickle

class NeuralNetwork:
    def __init__(self, sizes):
        self.num_layers = len(sizes)
        self.sizes = sizes
        # Initialisation des poids et biais avec des valeurs aléatoires
        self.biases = [np.random.randn(y, 1) for y in sizes[1:]]
        self.weights = [np.random.randn(y, x) for x, y in zip(sizes[:-1], sizes[1:])]
        self.cost = Cost()

    def feedforward(self, a):
        # Propagation avant du signal à travers le réseau
        for b, w in zip(self.biases, self.weights):
            a = sigmoid(np.dot(w, a) + b)
        return a

    def backprop(self, x, y):
        nabla_b = [np.zeros(b.shape) for b in self.biases]
        nabla_w = [np.zeros(w.shape) for w in self.weights]
        
        # Propagation avant pour calculer les activations et les z-values
        activation = x
        activations = [x]  # Liste pour stocker les activations, couche par couche
        zs = []  # Liste pour stocker les z-vecteurs, couche par couche
        for b, w in zip(self.biases, self.weights):
            z = np.dot(w, activation) + b
            zs.append(z)
            activation = sigmoid(z)
            activations.append(activation)

        # Rétropropagation
        delta = self.cost.delta(zs[-1], activations[-1], y)
        nabla_b[-1] = delta
        nabla_w[-1] = np.dot(delta, activations[-2].T)
        
        # Boucle sur les autres couches (direction inverse)
        for l in range(2, self.num_layers):
            z = zs[-l]
            sp = sigmoid_prime(z)
            delta = np.dot(self.weights[-l+1].T, delta) * sp
            nabla_b[-l] = delta
            nabla_w[-l] = np.dot(delta, activations[-l-1].T)
        
        return (nabla_b, nabla_w)
    
    def train(self, training_data, epochs, mini_batch_size, eta):
        for j in range(epochs):
            print(f"epoch : {j} / {epochs}")
            mini_batches = self.create_mini_batches(training_data, mini_batch_size)
            for mini_batch in mini_batches:
                self.update_mini_batch(mini_batch, eta)
    
    def create_mini_batches(self, data, mini_batch_size):
        np.random.shuffle(data)
        mini_batches = [data[k:k + mini_batch_size] for k in range(0, len(data), mini_batch_size)]
        return mini_batches

    def update_mini_batch(self, mini_batch, eta):
        nabla_b = [np.zeros(b.shape) for b in self.biases]
        nabla_w = [np.zeros(w.shape) for w in self.weights]
        for x, y in mini_batch:
            delta_nabla_b, delta_nabla_w = self.backprop(x, y)
            nabla_b = [nb + dnb for nb, dnb in zip(nabla_b, delta_nabla_b)]
            nabla_w = [nw + dnw for nw, dnw in zip(nabla_w, delta_nabla_w)]
        self.weights = [w - (eta / len(mini_batch)) * nw for w, nw in zip(self.weights, nabla_w)]
        self.biases = [b - (eta / len(mini_batch)) * nb for b, nb in zip(self.biases, nabla_b)]

    def evaluate(self, test_data):
        test_results = [(np.argmax(self.feedforward(x)), np.argmax(y)) for (x, y) in test_data]
        return sum(int(x == y) for (x, y) in test_results)

    def save(self, filename):
        # Sauvegarde de l'état du réseau dans un fichier
        with open(filename, 'wb') as f:
            pickle.dump(self, f)
        print(f"Réseau sauvegardé dans {filename}")

    @staticmethod
    def load(filename):
        # Chargement de l'état du réseau à partir d'un fichier
        with open(filename, 'rb') as f:
            network = pickle.load(f)
        print(f"Réseau chargé depuis {filename}")
        return network

class Cost:
    def delta(self, z, a, y):
        return a - y

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def sigmoid_prime(z):
    return sigmoid(z) * (1 - sigmoid(z))


