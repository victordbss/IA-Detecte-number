import ui
import json
import os

# Taille de la grille (nombre de cases)
GRID_SIZE = 20

# Taille des cases (pixels)
CELL_SIZE = 20

# Chemin du fichier JSON
DATA_FILE = "numbers_data.json"

# Classe de dessin
class DrawView(ui.View):
    def __init__(self, label):
        self.background_color = 'white'
        self.grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.label = label
        self.current_color = 1  # 1 = Noir, 0 = Blanc

    def draw(self):
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                if self.grid[row][col] == 1:
                    ui.set_color('black')
                else:
                    ui.set_color('white')
                x = col * CELL_SIZE
                y = row * CELL_SIZE
                ui.Path.rect(x, y, CELL_SIZE, CELL_SIZE).fill()

    def touch_moved(self, touch):
        x, y = touch.location
        row = int(y // CELL_SIZE)
        col = int(x // CELL_SIZE)
        if 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE:
            self.grid[row][col] = self.current_color
        self.set_needs_display()
        self.update_label()

    def update_label(self):
        recognized_number = self.recognize_number()
        self.label.text = f"Nombre détecté : {recognized_number}"

    def recognize_number(self):
        # Charger les données enregistrées
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
            # Comparer le dessin actuel aux dessins enregistrés
            for number, drawings in data.items():
                if self.grid in drawings:
                    return number
        return "Inconnu"

# Sauvegarder les données dans un fichier JSON
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

# Charger les données existantes
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {}

# Fonction principale
def main():
    data = load_data()
    print(data["1"])
    # Créer l'interface utilisateur
    v = ui.View(frame=(0, 0, GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE + 50))
    
    # Label pour afficher le nombre détecté
    label = ui.Label(frame=(0, GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE, 50))
    label.text = "Nombre détecté : Inconnu"
    label.alignment = ui.ALIGN_CENTER
    label.font = ('<system-bold>', 20)
    
    # Vue de dessin
    draw_view = DrawView(label)
    draw_view.frame = (0, 0, GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE)
    
    # Ajouter les éléments à la vue principale
    v.add_subview(draw_view)
    v.add_subview(label)
    
    # Afficher la vue
    v.present('sheet')
    
    # Attendre la fin du dessin
    draw_view.wait_modal()
    
    # Sauvegarder le dessin
    recognized_number = draw_view.recognize_number()
    if recognized_number == "Inconnu":
        print("Dessin inconnu. Sauvegardez-le comme un nouveau nombre.")
        number = input("Quel nombre avez-vous dessiné (0-9) ? ")
        if number.isdigit() and 0 <= int(number) <= 9:
            number = int(number)
            if str(number) not in data:
                data[str(number)] = []
            data[str(number)].append(draw_view.grid)
            save_data(data)
            print("Dessin sauvegardé !")
        else:
            print("Entrée invalide.")
    else:
        print(f"Nombre détecté automatiquement : {recognized_number}")

# Lancer le programme
if __name__ == '__main__':
    main()
    
    
    
# Filtrer les fichiers JSON
json_files = [f for f in files if f.endswith('.json')]

# Affiche les fichiers JSON
print("Fichiers JSON :", json_files)


import os

# Récupère le chemin du dossier contenant le script
current_directory = os.getcwd()

# Liste les fichiers du dossier
files = os.listdir(current_directory)

# Affiche les fichiers
print("Fichiers dans le dossier :", files)


response = input("Entrez une commande : ")

if response.startswith("encode"):
    # Vérifie si un nombre suit la commande "encode"
    parts = response.split()
    if len(parts) == 2 and parts[1].isdigit():
        input_value = int(parts[1])
        inputdata = {nombre: input_value for nombre in data["possibilites"]}
    else:
        inputdata = {}
        for nombre in data["possibilites"]:
            inputdatanumber = input("Nombre de dessin à encoder pour " + str(nombre) + " :")
            inputdata[nombre] = int(inputdatanumber)
    
    print(inputdata)
    
    
    
    
    
def enter_data(data_input, data):
    grid_size = int(data["image size"])
    
    # Création de la vue principale
    v = ui.View(frame=(0, 0, grid_size * CELL_SIZE, grid_size * CELL_SIZE + 100))
    
    # Vue de dessin
    drawview = DrawView(data_input, data)
    drawview.frame = (0, 0, grid_size * CELL_SIZE, grid_size * CELL_SIZE)
    v.add_subview(drawview)
    
    # Bouton sous la zone de dessin
    save_button = ui.Button(title='Sauvegarder', frame=(10, grid_size * CELL_SIZE + 10, grid_size * CELL_SIZE - 20, 40))
    save_button.background_color = 'lightblue'
    save_button.tint_color = 'white'
    save_button.action = lambda sender: save_data(drawview.grid, data_input)
    v.add_subview(save_button)
    
    # Présenter la vue
    v.present('fullscreen')

# Fonction pour sauvegarder le dessin
def save_data(grid, data_input):
    print("Dessin sauvegardé :", grid)
    # Vous pouvez ajouter du code ici pour encoder le dessin et l'enregistrer dans un fichier JSON.
    
    
    
    
def enter_data(data_input, data):
    # Création de la vue principale
    v = ui.View(frame=(0, 0, int(data["image size"]) * CELL_SIZE, int(data["image size"]) * CELL_SIZE + 100))
    
    # Création du label
    label = ui.Label(frame=(0, 0, v.width, 50))
    label.text = "Dessinez le chiffre demandé"
    label.alignment = ui.ALIGN_CENTER
    label.font = ("<system>", 20)
    label.background_color = "#f0f0f0"
    
    # Création de la zone de dessin
    drawview = DrawView(data_input, data)
    drawview.frame = (0, 50, int(data["image size"]) * CELL_SIZE, int(data["image size"]) * CELL_SIZE)
    
    # Ajout du label et de la zone de dessin à la vue principale
    v.add_subview(label)
    v.add_subview(drawview)
    
    # Affichage de la vue
    v.present('fullscreen')
    
    
    
    
def save_data(data_file, num, grid):
    print(f"Sauvegarde des données pour {num} ...")
    if os.path.exists(data_file):
        with open(data_file, "r") as f:
            data = json.load(f)
        
        # Ajoute le dessin sous la clé correspondante
        if str(num) in data:
            data[str(num)].append(grid)
        else:
            print(f"Clé {num} non trouvée dans le fichier JSON.")

        # Sauvegarde les données mises à jour
        with open(data_file, "w") as f:
            json.dump(data, f, indent=4)
        print("Données sauvegardées avec succès.")
    else:
        print("Fichier non trouvé.")
        
        
def backprop(self, x, y):
    """Return a tuple ``(nabla_b, nabla_w)`` representing the
    gradient for the cost function C_x.  ``nabla_b`` and
    ``nabla_w`` are layer-by-layer lists of numpy arrays, similar
    to ``self.biases`` and ``self.weights``."""
    nabla_b = [np.zeros(b.shape) for b in self.biases]
    nabla_w = [np.zeros(w.shape) for w in self.weights]
    # feedforward
    activation = x
    activations = [x]  # list to store all the activations, layer by layer
    zs = []  # list to store all the z vectors, layer by layer
    for b, w in zip(self.biases, self.weights):
        z = np.dot(w, activation) + b
        zs.append(z)
        activation = sigmoid(z)
        activations.append(activation)

    # backward pass
    delta = (self.cost).delta(zs[-1], activations[-1], y)
    nabla_b[-1] = delta
    nabla_w[-1] = np.dot(delta, activations[-2].T)  # .T instead of .transpose()
    
    for l in range(2, self.num_layers):
        z = zs[-l]
        sp = sigmoid_prime(z)
        delta = np.dot(self.weights[-l+1].T, delta) * sp
        nabla_b[-l] = delta
        nabla_w[-l] = np.dot(delta, activations[-l-1].T)  # .T instead of .transpose()
        
    return (nabla_b, nabla_w)
    
    
import numpy as np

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

class Cost:
    def delta(self, z, a, y):
        return a - y

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def sigmoid_prime(z):
    return sigmoid(z) * (1 - sigmoid(z))

# Exemple d'utilisation
sizes = [2, 5, 1]  # Réseau avec 2 entrées, 5 neurones dans la couche cachée et 1 sortie
nn = NeuralNetwork(sizes)

# Données d'entraînement : 2 entrées et 1 sortie
training_data = [
    (np.array([[1], [0]]), np.array([[1]])),
    (np.array([[0], [0]]), np.array([[0]])),
    (np.array([[1], [0]]), np.array([[1]])),
    (np.array([[1], [1]]), np.array([[0]]))
]

# Entraînement du réseau
nn.train(training_data, epochs=10000, mini_batch_size=1, eta=3.0)

# Test avec les mêmes données d'entraînement
for x, y in training_data:
    print(f"Entrée : {x.T} | Sortie attendue : {y.T} | Sortie prédite : {nn.feedforward(x).T}")
    
    
    
    
list1 = [0, 2, 4]
list2 = [1.2, 2.1, 3]

# Trouver le nombre le plus proche
closest_number = min(list2, key=lambda x: min(abs(x - num) for num in list1))

print(closest_number)  # Résultat : 2.1

def load_training(data_file):
	nn_data = input("Quel fichier utiliser ?")
	
	# Recherche d'un fichier .pkl existant
	if nn_data == "":
		current_directory = os.getcwd()
		files = os.listdir(current_directory)
		nn_data = ""
		for f in files:
			if f.endswith('.pkl'):
				nn_data = f
				break
	else:
		if not nn_data.endswith(".pkl"):
			nn_data += ".pkl"
	
	# Chargement du réseau neuronal
	if nn_data and os.path.exists(nn_data):
		print(f"Chargement du réseau neuronal depuis {nn_data}...")
		neuralnet = nn.NeuralNetwork.load(nn_data)
		print("Chargement terminé !")
		
		# Charger les données et tester le réseau
		data = dc.load_data(data_file)
		test_model(data, neuralnet)
	else:
		print("Fichier de réseau neuronal introuvable.")
