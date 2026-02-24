# On part d'une image Linux légère avec Python 3.11
FROM python:3.11-slim

# On définit le dossier de travail dans le conteneur
WORKDIR /app

# On copie le fichier des dépendances
COPY requirements.txt .

# On installe les bibliothèques
RUN pip install --no-cache-dir -r requirements.txt

# On copie tout le reste (main.py, credentials.json, etc.)
COPY . .

# On expose le port 8000 pour que l'API soit accessible
EXPOSE 8000

# La commande pour démarrer l'API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]