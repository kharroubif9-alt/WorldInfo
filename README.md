# # WorldInfo – Country Explorer

## Présentation du projet

**WorldInfo – Country Explorer** est une application développée en Python qui permet aux utilisateurs de rechercher des pays et de consulter leurs informations principales à travers une API externe.

Le projet utilise l'API **REST Countries** pour récupérer les données des pays et les enregistrer dans un fichier JSON afin de pouvoir les consulter ultérieurement.

## Objectifs

- Apprendre à utiliser une API REST avec Python.
- Récupérer et exploiter des données provenant d'une source externe.
- Enregistrer et gérer des données dans un fichier JSON.
- Organiser un projet Python en plusieurs modules.
- Travailler en équipe avec Git et GitHub.

## Fonctionnalités

L'application propose un menu interactif permettant de :

1. Ajouter un pays à la bibliothèque.
2. Afficher la liste des pays enregistrés.
3. Rechercher un pays dans la bibliothèque.
4. Quitter l'application.

Pour chaque pays, les informations disponibles sont :

- Nom du pays
- Capitale
- Population
- Région
- Langues
- Devises

## Technologies utilisées

- **Python** : langage de programmation.
- **REST Countries API** : récupération des informations des pays.
- **Requests** : communication avec l'API.
- **JSON** : stockage des données.
- **Git et GitHub** : gestion des versions et collaboration.

## Organisation du projet

```text
WorldInfo/
│
├── api.py
├── donnees.py
├── produit.py
├── main.py
├── countries.json
├── .gitignore
└── README.md
```

### Description des fichiers

- `api.py` : connexion à l'API REST Countries et récupération des informations.
- `donnees.py` : lecture et sauvegarde des données dans le fichier JSON.
- `produit.py` : gestion des opérations d'ajout, d'affichage et de recherche des pays.
- `main.py` : menu principal et interaction avec l'utilisateur.
- `countries.json` : stockage des pays enregistrés.
- `.gitignore` : exclusion des fichiers inutiles du dépôt Git.

## Installation et exécution

### 1. Cloner le dépôt

```bash
git clone https://github.com/kharroubif9-alt/WorldInfo.git
```

### 2. Accéder au dossier

```bash
cd WorldInfo
```

### 3. Installer la bibliothèque Requests

```bash
pip install requests
```

### 4. Lancer l'application

```bash
python main.py
```

## Source des données

Les informations des pays sont récupérées à partir de l'API :
  https://restcountries.com

Une connexion Internet est nécessaire pour récupérer les informations depuis l'API.

## Équipe du projet

Projet réalisé dans le cadre d'un travail universitaire en équipe :

- Ranim Ben Mezhoud
- Farah Kharroubi
- Issra Cherni

## Conclusion

Ce projet nous permet de mettre en pratique nos connaissances en Python, notamment les appels API, la manipulation des fichiers JSON, la gestion des erreurs et le travail collaboratif avec GitHub.
