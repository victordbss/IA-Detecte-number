import datacreator as dc
import neuralnetwork as nn
import os
import numpy as np
import ui
import threading
import json

CELL_SIZE = 20

def main():
	response = input("> Quel programme ouvrir >")
	if response == "data":
		dc.main()
	elif response == "training":
		
		data_file = input("Data file :")
		if data_file == "":
			current_directory = os.getcwd()
			files = os.listdir(current_directory)
			data_file = ""
			for f in files:
				if f.endswith('.json'):
					data_file = f
					break
		print(f"Fichier selectionne : {data_file}")
		response = input("New or Load ?")
		
		if response == "new":
			new_training(data_file)
		elif response == "load":
			load_training(data_file)
			

def load_training(data_file):

	nn_data = data_file.rsplit(".", 1)[0] + ".pkl"

	if nn_data and os.path.exists(nn_data):
		print(f"Chargement du réseau neuronal depuis {nn_data}...")
		neuralnet = nn.NeuralNetwork.load(nn_data)
		print("Chargement terminé !")

		data = dc.load_data(data_file)
		response = input("tester modèle ?")
		if response == "oui":
			test_model(data, neuralnet)
	else:
		print("Fichier de réseau neuronal introuvable.")




def save_training(data_file, neuralnet):
	response = input("Voulez vous sauvegarder cet entrainement ?")
	if response == "oui":
		response = input("Nom du fichier d'entrainement :")
		if response != "":
			if not response.endswith(".pkl"):
				response += ".pkl"
				neuralnet.save(response)
			else:
				neuralnet.save(response)
		else:
			
			savename = data_file.rsplit(".", 1)[0] + ".pkl"
			
			if os.path.exists(savename):
				print(f"Le fichier {savename} existe déjà ...")
				save_training(data_file, neuralnet)
			else:
				neuralnet.save(savename)
		print("Données de l'entrainement enregistrées")
	else:
		print("Données non enregistrées")


		
def new_training(data_file):		
	numepoch = int(input("Epochs :"))
	
	
	data = dc.load_data(data_file)
	print("training...")
	nn_size = [int(data["image size"]) ** 2, 128, 64, 32, 16, 1 ]
	training_data = []
	for pos in data["possibilites"]:
		for image in data[str(pos)]:
			digitlist = []
			for digit in image:
				digitlist.append([digit])
			new_data = (np.array(digitlist), np.array([[pos]]))
			training_data.append(new_data)
	neuralnet = nn.NeuralNetwork(nn_size)
	neuralnet.train(training_data, epochs = numepoch, mini_batch_size=1, eta=0.5)
	
	print("Entrainement fini !")
	save_training(data_file, neuralnet)

	test_model(data, neuralnet)
		
		
def test_model(data, neuralnet):
	response = ""
	while response != "end":
		value_test = test_data(int(data["image size"]))
		
		print(f"Sortie prédite {round(neuralnet.feedforward(value_test)[0][0])}")		
		response = input("Nouvel essais ?")	
		
		
def test_data(grid_size):
	enter_data = []
	
	v = ui.View(frame=(0, 0, grid_size * CELL_SIZE, grid_size * CELL_SIZE + 200))
	v.present('fullscreen')
	save_event = threading.Event()
	
	drawview = dc.DrawView(grid_size)
	drawview.frame = (0, 0, grid_size * CELL_SIZE, grid_size * CELL_SIZE)
	
	v.add_subview(drawview)
	
	save_button = ui.Button(title='OK', frame=(10, grid_size * CELL_SIZE + 50, grid_size * CELL_SIZE - 20, 40))
	save_button.background_color = 'lightblue'
	save_button.tint_color = 'white'
	save_button.action = lambda sender: save_draw(save_event)
	v.add_subview(save_button)
	save_event.wait()
	dc.clear_view(v)
	v.close()
	grid = [num for arr in drawview.grid for num in arr]
	test_data = np.array(grid).reshape(-1,1)
	return test_data
	

def save_draw(event):
	event.set()

main()



