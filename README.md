# IA Number Detector

---

## Table des matières

1. [Présentation](#présentation)  
2. [Fonctionnalités](#fonctionnalités)  
3. [Installation](#installation)  
4. [Utilisation détaillée](#utilisation-détaillée)  

---

## Présentation

Ce projet permet de détecter les chiffres dessinés à la main sur iPad à l'aide de Pythonista.  
Le programme utilise un **réseau neuronal** pour reconnaître les chiffres et propose des interfaces pour créer de nouvelles données, entraîner le réseau et tester ses performances.

---

## Fonctionnalités

- Créer une base de données de dessins de chiffres (0-9).  
- Entraîner un réseau neuronal à partir de cette base de données.  
- Tester le modèle pour reconnaître des chiffres dessinés en direct.  
- Interface utilisateur interactive pour dessiner les chiffres sur iPad.  
- Sauvegarde automatique des dessins dans des fichiers JSON.  
- Chargement de modèles neuronaux existants pour tester ou continuer l’entraînement.  

---

## Installation

1. Installer **Pythonista** sur iPad.  
2. Copier tous les fichiers du dépôt dans Pythonista.  
3. Activer le **venv** si nécessaire pour installer `numpy` :  

```bash
pip install numpy
```
## Utilisation détaillée

1. Ouvrir `main.py` et exécuter le script.
2. Le programme demande :
```text
> Quel programme ouvrir >
```
- data : gérer la base de données de dessins.
- training : entraîner ou tester le réseau neuronal.

### Mode data : création et gestion de la base de données
1. Le programme demande quel fichier JSON utiliser :
```text
Quel data base utiliser ?
```
- Entrer new pour créer un nouveau fichier de données.

- Entrer le nom d’un fichier JSON existant pour l’utiliser.

#### Création d’un nouveau fichier :

- Nom du fichier : nom du JSON qui contiendra les dessins.
- Taille des images : nombre de cases par côté de la grille.
- Possibilités : entrer les chiffres que vous souhaitez enregistrer (ex : 0, 1, 2 …).
- L’interface de dessin s’ouvre ensuite pour encoder les dessins pour chaque chiffre.

#### Commandes disponibles dans le mode data :

- encode [number] : encoder des dessins pour un chiffre spécifique.
- affiche : afficher toutes les données enregistrées dans le fichier JSON.
- remove data : supprimer le fichier JSON actuel.
- end : quitter le mode data.

### Mode training : entraîner ou charger un réseau neuronal

1. Entrer le nom du fichier JSON contenant les données.
- Si rien n’est entré, le programme sélectionne automatiquement un fichier JSON existant.
2. Choisir l’action :
```text
New or Load ?
```
1. New : créer un nouvel entraînement.
- Entrer le nombre d’epochs pour l’entraînement.
- Le programme entraîne un réseau neuronal sur les dessins de la base.
- Sauvegarde automatique du réseau après entraînement.
2. Load : charger un réseau neuronal existant (.pkl) pour tester ou continuer l’entraînement.

#### Tester le réseau :

1. Une interface de dessin s’ouvre.

2. Dessiner un chiffre et le programme affiche :
```text
Sortie prédite : [chiffre]
```

- Possibilité de tester plusieurs dessins à la suite.

#### Sauvegarde du réseau :

- Après entraînement, le programme propose de sauvegarder le réseau neuronal dans un fichier .pkl.

- Si un fichier existe déjà, il demande si vous voulez écraser ou entrer un nouveau nom.
