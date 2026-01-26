#Utilisation de l'image officielle Python 3.11 comme base
FROM python:3.11-slim

#Copie tous les fichiers du contexte Docker (le dossier courant) vers /app
ADD . /app/

#Defini app comme repertoire par defaut
WORKDIR /app

#Mise en place de l'environnement virtuel de python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONBUFFERED=1

#cCopie de toutes les dépendances dans app
COPY requirements.txt . 
RUN pip install --no-cache-dir -r requirements.txt

#Exposition du port d'écoute 
EXPOSE 8000

#Faire tourner l'environnement complet django
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

