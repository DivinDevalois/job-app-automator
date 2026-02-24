Job App Automator 🚀
Ce projet permet d'automatiser le suivi des candidatures d'alternance en centralisant les offres dans un Google Sheets via une API personnalisée et un flux d'automatisation d'emails.

🛠 Technologies utilisées
Backend : Python 3.12, FastAPI, Uvicorn.

Automatisation : n8n (déployé via Docker).

Base de données : Google Sheets API (via gspread).

Conteneurisation : Docker & Docker Compose.

Système d'exploitation : Pop!_OS (Linux).

📋 Prérequis
Docker et Docker Compose installés.

Un compte Google Cloud avec les API Google Sheets et Drive activées.

Un fichier credentials.json (Compte de service Google) à la racine du projet.

Un fichier Google Sheets formaté avec les colonnes nécessaires (ID, Entreprise, Poste, Statut, etc.).

🚀 Étapes de lancement
1. Préparation de l'environnement
Cloner le dépôt et s'assurer que le fichier credentials.json est présent à la racine.

2. Configuration du fichier .env (Optionnel)
Assure-toi que l'ID de ton Google Sheet est correctement renseigné dans le code de main.py.

3. Lancement des services avec Docker
Depuis le terminal, à la racine du projet, exécute la commande suivante pour lancer l'API et n8n en arrière-plan :

Bash
docker-compose up -d
4. Accès aux interfaces
API FastAPI (Documentation Swagger) : http://localhost:8000/docs.

n8n (Interface d'automatisation) : http://localhost:5678.

🤖 Flux d'automatisation (n8n)
Le workflow n8n est configuré pour :

Écouter les nouveaux emails entrants via le protocole IMAP.

Filtrer les messages contenant le mot-clé "candidature" dans le sujet.

Exclure les notifications automatiques (ex: LinkedIn) via un bloc de condition (IF).

Ajouter automatiquement une nouvelle ligne dans le Google Sheets avec le statut "Candidature envoyée".

🔐 Sécurité
Le fichier credentials.json et le dossier venv/ sont exclus du suivi Git via le fichier .gitignore pour protéger les accès API et les données personnelles.