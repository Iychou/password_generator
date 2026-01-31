# CryptoPass - Générateur de Mots de Passe Sécurisés

## Description

CryptoPass est une application web moderne avec une interface graphique futuriste qui génère des mots de passe hautement sécurisés. Le traitement de génération des mots de passe est effectué par Python en utilisant le module `random` pour une sécurité optimale.

## Fonctionnalités

- **Interface graphique moderne** avec un design cyber/futuriste
- **Génération sécurisée** de mots de passe via Python
- **Longueur personnalisable** de 6 à 32 caractères
- **Options de caractères configurables** :
  - Lettres majuscules (A-Z)
  - Lettres minuscules (a-z)
  - Chiffres (0-9)
  - Symboles spéciaux (!@#$ etc.)
- **Indicateur de force** du mot de passe
- **Copie en un clic** dans le presse-papier
- **Animations fluides** et effets visuels

##  Installation et Utilisation

### Prérequis
- Python 3.6 ou supérieur
- Un navigateur web moderne (Chrome, Firefox, Edge, Safari)

### Étape 1 : Démarrer le serveur Python

Ouvrez un terminal et exécutez :

```bash
python password_generator.py
```

Vous devriez voir :
```
Serveur Python démarré sur le port 8000
Prêt à générer des mots de passe sécurisés!
```

### Étape 2 : Ouvrir l'interface web

1. Ouvrez le fichier `index.html` dans votre navigateur
2. Ou naviguez vers `file:///chemin/vers/index.html`

### Étape 3 : Générer des mots de passe

1. Ajustez la longueur du mot de passe avec le curseur (6-32 caractères)
2. Sélectionnez les types de caractères à inclure
3. Cliquez sur "⚡ GÉNÉRER"
4. Utilisez "📋 COPIER" pour copier le mot de passe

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

##  Personnalisation

Vous pouvez modifier les couleurs dans les variables CSS :

```css
:root {
    --cyber-cyan: #00ffff;
    --cyber-pink: #ff00ff;
    --cyber-purple: #9d00ff;
    --dark-bg: #0a0a0f;
    --card-bg: #151520;
}
```

##  Sécurité

- Génération côté serveur (Python) pour plus de sécurité
- Utilisation du module `random` de Python
- Pas de stockage des mots de passe générés
- Communication locale (localhost)
Créé avec ❤️ et Python 🐍
