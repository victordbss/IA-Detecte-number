import os
import json
import ui
import threading

CELL_SIZE = 20


class DrawView(ui.View):
	def __init__(self, grid_size):
		self.grid_size = grid_size
		self.background_color = "white"
		self.grid = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]
		self.current_color = 1  # 1 = Noir, 0 = Blanc
	
	def draw(self):
		for row in range(self.grid_size):
			for col in range(self.grid_size):
				if self.grid[row][col] == 1:
					ui.set_color("black")
				else:
					ui.set_color("white")
				x = col * CELL_SIZE
				y = row * CELL_SIZE
				ui.Path.rect(x, y, CELL_SIZE, CELL_SIZE).fill()
	
	def touch_moved(self, touch):
		x, y = touch.location
		col = int(x // CELL_SIZE)
		row = int(y // CELL_SIZE)
		if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
			self.grid[row][col] = self.current_color
		self.set_needs_display()
		
				




def load_data(data_file):
	print("Chargement des donées de " + data_file)
	if os.path.exists(data_file):
		with open(data_file, "r") as f:
			print("Données chargées")
			return json.load(f)
	return 0


def save_data(data_file, num, grid):
	print("Sauvegarde des données pour " + str(num) + " ...")
	if os.path.exists(data_file):
		with open(data_file, "r") as f:
			data = json.load(f)
		
		if str(num) in data:
			data[str(num)].append(grid)
		else:
			print(f"Clé {num} non trouvée dans le fichier JSON.")
		
		
		with open(data_file, "w") as f:
			json.dump(data, f, indent=None)
		print("Données sauvegardées avec succès.")	
			
	else:
		print("Fichier non trouvé")

def create_new_data_file(file_name, cell_size, possibilite):
	if not file_name.endswith(".json"):
		file_name += ".json"
	
	data = {"image size" : cell_size,
					"possibilites" : possibilite}
	for number in possibilite:
		data[number] = []
	
	with open(file_name, "w") as f:
		json.dump(data, f, indent=4)
	
	print("le fichier " + file_name + " a été créer avec succès !")
	return file_name

def clear_view(view):
	for subview in view.subviews:
		view.remove_subview(subview)


def enter_data(data_input, data, data_file):
	enter_data_list = []
	for num in data_input:
		for _ in range(int(data_input[num])):
			enter_data_list.append(num)
	
	print(enter_data_list)
	
	grid_size = int(data["image size"])	
	v = ui.View(frame=(0, 0, grid_size * CELL_SIZE, grid_size * CELL_SIZE + 200))
	v.present('fullscreen')
	
	for num in enter_data_list:
		clear_view(v)
		save_event = threading.Event()
		
		info_label = ui.Label(0,0, 100, 20)
		info_label.text = str(num)
		info_label.alignment = ui.ALIGN_CENTER
		info_label.font = ('Arial Rounded MT Bold', 20)
		info_label.text_color = "white"
		
		v.add_subview(info_label)
		
		drawview = DrawView(grid_size)
		drawview.frame = (0, 100, grid_size * CELL_SIZE, grid_size * CELL_SIZE)
		v.add_subview(drawview)
		
		save_button = ui.Button(title='Sauvegarder', frame=(10, grid_size * CELL_SIZE + 100, grid_size * CELL_SIZE - 20, 40))
		save_button.background_color = 'lightblue'
		save_button.tint_color = 'white'
		save_button.action = lambda sender: save_draw(drawview.grid, num, data_file, save_event)
		v.add_subview(save_button)
		
		save_event.wait()
	
	v.close()
	print("Les données ont été encodées avec succès !")
	
	

def save_draw(grid, num, data_file, event):
	save_grid = [num for arr in grid for num in arr]
	save_data(data_file, num, save_grid)
	print(save_grid)
	event.set()


def main():

	response = input("Quel data base utilser ?")
	data_file = ""

	if response == "":
		current_directory = os.getcwd()
		files = os.listdir(current_directory)
		for f in files:
			if f.endswith('.json'):
				data_file = f
				break
		if data_file == "":
			print("aucune data valide")
			main()
		
	elif response == "new":
		file_name = input("Nom du fichier :")
		file_image_size = input("Taille des images :")
		possibilite = []
		while response != "":
			response = input("Possibilité numéro " + str((len(possibilite) + 1)) + " :")
			if response != "":
				possibilite.append(int(response))
			
		data_file = create_new_data_file(file_name, file_image_size, possibilite)
	else:
		if not response.endswith(".json"):
			response += ".json"
		data_file = response
	

	data = load_data(data_file)
	
	if data == 0:
		print("aucune data trouvée...")
	else:
		
		image_size = data["image size"]
		print("image size = " + str(image_size))
		list_possibilite = data["possibilites"]
		print(f"Possibilitées : {list_possibilite}")
		
		
		while response != "end":
			response = input("Que faire ?")
			
			if response.startswith("encode"):
				
				parts = response.split()
				
				if len(parts) == 2 and parts[1].isdigit():
					input_value = int(parts[1])
					inputdata = {nombre: input_value for nombre in data["possibilites"]}
				else:
					inputdata = {}
					for nombre in data["possibilites"]:
						inputdatanumber = input("Nombre de dessin à encoder pour " + str(nombre) + " :")
						inputdata[nombre] = inputdatanumber
				print(inputdata)
				enter_data(inputdata, data, data_file)
			
			elif response == "affiche":
				data = load_data(data_file)
				for elem in data:
					for num in data[str(elem)]:
						print(num)
				
			elif response == "remove data":
				response = input("Etes vous sur de vouloir supprimer " + data_file + " ?")
				if response == "oui":
					os.remove(data_file)
					print("Le fichier " + data_file + " a été supprimé")
					main()
				
			elif response == "end":
				pass
			else:
				print("mauvaise commande")
		




	

