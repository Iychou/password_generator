# CryptoPass - Générateur de Mots de Passe Sécurisés

## Description

CryptoPass est une application web moderne avec une interface graphique futuriste qui génère des mots de passe hautement sécurisés. 
Le traitement de génération des mots de passe est effectué par Python en utilisant le module `random` pour une sécurité optimale.

##  Architecture Technique

### Backend Python (password_generator.py)
- Serveur HTTP simple sur le port 8000
- Utilise `random.choice()` pour la génération aléatoire
- API REST avec endpoint `/generate`
- Support CORS pour les requêtes cross-origin

### Frontend (index.html)
- HTML5, CSS3, JavaScript vanilla
- Design responsive et mobile-friendly
- Polices : Orbitron (titres) et Fira Code (code)
- Thème cyber avec animations CSS
  
Créé avec ❤️ et Python 🐍
