# Plantastic
### TELECOM Nancy - PP2I 2023-2024

**Plantastic** a été fait dans le cadre du PP2I à TELECOM Nancy, il s'inscrit dans une démarche de développement durable car il répond à un des objectifs de développement durable (ODD) des Nations Unies, à savoir l'ODD 2 : Faim "Zéro".  La finalité de ce projet est de répondre à une question d’optimisation de rendement, de qualité et de quantité des plantes, fruits et légumes d’un potager.

## 1. Description du projet

L’objectif est alors de créer un site web : **Plantastic**, permettant à des  utilisateurs de s’identifier, puis de renseigner leur zone à cultiver et les plantes qu’ils souhaitent planter avec les contraintes à prendre en compte. L’algorithme implémenté permettra alors de renvoyer à chaque utilisateur, la meilleure disposition de potager pour un rendement optimal. 

## 2. Fonctionnalités
### 2.1. Organisation du Potager
* **Sélection de Zone de Culture** : L'utilisateur peut esquisser le contour de sa zone de culture en spécifiant des unités.
* **Sélection des Plantes** : L'utilisateur choisit les plantes à planter.
* **Algorithme de Disposition** : La fonctionnalité clé propose un **résultat algorithmique** pour optimiser la disposition des plantes et obtenir plus de fruits et légumes.
* **Associations de Plantes** : Affichage des **associations intéressantes** et des **associations à éviter** pour garantir une bonne cohabitation des espèces.

### 2.2. Informations et Base de Données
* **Base de Données de Plantes** : Catalogue de plantes disponibles.
* **Détails des Plantes** : Consultation d'informations pour chaque plante, incluant la **quantité d'eau** et la **période de plantation**.
* **Accessibilité et Ergonomie** : Le site est conçu pour être accessible et ergonomique pour tous les publics.

### 2.3. Espace Utilisateur Personnel
* **Connexion et Inscription** : L'utilisateur peut créer un compte et se connecter.
* **Espace Personnel** : Un profil permet de gérer les informations de l'utilisateur.
* **Plantes Aimées (Favoris)** : Les utilisateurs connectés peuvent sauvegarder leurs plantes favorites (Plantes aimées).

## 3. Technologies utilisées
Ce projet est une application web **Flask** développée en Python, utilisant une base de données SQLite pour stocker les informations.

* **Backend (Cœur de l'application) :**
    * **Python**
    * **Flask** (version 3.0.0) : Micro-framework web pour gérer les routes et la logique métier.
    * **Dépendances majeures** : `Jinja2`, `Werkzeug`.
* **Base de Données :**
    * **SQLite 3** : Base de données légère utilisée pour stocker les plantes, les utilisateurs et les favoris.
* **Schéma des Données :**
    * **`plants`** : Détails des plantes, incluant `name_plant`, `image`, `likes`, `dislikes`, `water_quantity`, et `planting_period`.
    * **`users`** : Comptes utilisateurs (`last_name`, `first_name`, `email`, `login`, `password`).
    * **`favorites`** : Relation de favoris entre utilisateurs et plantes (`user_id`, `plant_id`).

## 4. Installation et Setup
### 4.1. Prérequis
Avant de commencer, assurez-vous d'avoir installé les éléments suivants :
* **Python 3.8 ou supérieur**
* **Flask** (version 3.0.0)
* **SQLite 3**
* **pip** (gestionnaire de paquets Python)
### 4.2. Cloner le dépôt
```bash
git clone [URL_DU_DEPOT]
cd plantastic-pp2i1
```
### 4.3. Installer les dépendances sur un environnement virtuel
Il est recommandé d'utiliser un environnement virtuel pour gérer les dépendances du projet.
#### 4.3.1. Activer un environnement virtuel
```bash
python -m venv venv
source venv/bin/activate
# `.\venv\Scripts\activate.ps1`  #Sur Windows utilisez
```
(Pour désactiver l'environnement virtuel, utilisez la commande `deactivate`)
#### 4.3.2. Installer les dépendances
```bash
pip install -r requirements.txt
```

## 5. Lancer l'application
```bash
python app.py
```

## 6. Auteurs

- Lucine GIRAUD : lucine.giraud@telecomnancy.eu
- Lina LEKBOURI : lina.lekbouri@telecomnancy.eu
- Amine SALHI : amine.salhi@telecomnancy.eu
- Lancelot VANRULLEN : lancelot.vanrullen@telecomnancy.eu
