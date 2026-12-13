# Assistant IA local avec Docker Compose

## Présentation

Ce projet consiste à déployer un assistant d'intelligence artificielle local avec Docker Compose.

Il utilise deux services :
- Ollama : exécution du modèle d'intelligence artificielle.
- Streamlit : création de l'interface web.

Le modèle utilisé est llama3.2:1b.

## Installation

Cloner le projet puis ouvrir le dossier :

```bash
cd appli-ia
```

Construire et démarrer les services :

```bash
docker compose up -d --build
```

Télécharger le modèle :

```bash
docker compose exec ollama ollama pull llama3.2:1b
```

## Accès à l'application

Ouvrir dans un navigateur :

http://localhost:8501

## Améliorations

- Ajout d'un prompt système.
- Gestion des erreurs avec try/except.
- Conservation de l'historique des conversations.