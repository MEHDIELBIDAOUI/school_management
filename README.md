# Plateforme de Gestion d'École

Une application web complète pour la gestion administrative et pédagogique d'un établissement scolaire.

## 🚀 Fonctionnalités

### 🎯 Acteurs du Système
- **Administrateur**: Gestion complète du système (utilisateurs, classes, matières...)
- **Professeur**: Gestion des notes, absences, consultation de ses classes
- **Étudiant**: Consultation des notes, absences, emploi du temps

### 📋 Modules Principaux

#### 🎓 Gestion des Étudiants
- Ajout, modification, suppression d'étudiants
- Affectation aux classes
- Suivi des informations personnelles

#### 👨‍🏫 Gestion des Professeurs
- Ajout, modification, suppression de professeurs
- Assignation des matières et classes
- Gestion des emplois du temps

#### 📚 Gestion des Classes et Matières
- Création et gestion des classes
- Ajout des matières avec coefficients
- Organisation des programmes

#### 📊 Gestion des Notes
- Saisie des notes par matière
- Calcul automatique des moyennes
- Suivi des performances

#### 📅 Gestion des Absences
- Suivi des présences/absences
- Justification des absences
- Statistiques d'assiduité

#### ⏰ Emploi du Temps
- Création des plannings
- Gestion des salles et horaires
- Consultation par rôle

#### 📈 Tableaux de Bord
- Statistiques en temps réel
- Graphiques et indicateurs
- Interface adaptée par rôle

## 🛠️ Technologies Utilisées

- **Backend**: Django (Python)
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Base de données**: SQLite
- **Authentification**: Django Auth System
- **UI Framework**: Bootstrap 5 avec Crispy Forms
- **Graphiques**: Chart.js

## 📦 Installation

### Prérequis
- Python 3.8+
- pip

### Étapes d'installation

1. **Cloner le projet**
   ```bash
   git clone <repository-url>
   cd school_management
   ```

2. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

3. **Créer et appliquer les migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Créer un superutilisateur**
   ```bash
   python manage.py createsuperuser
   ```

5. **Démarrer le serveur de développement**
   ```bash
   python manage.py runserver
   ```

## 🏁 Démarrage Rapide

### Accès par défaut
- **URL**: http://localhost:8000
- **Admin**: 
  - Username: `admin`
  - Password: `admin123`

### Rôles et permissions

#### Administrateur
- Accès complet à toutes les fonctionnalités
- Gestion des utilisateurs et des paramètres système
- Vue d'ensemble de l'établissement

#### Professeur
- Gestion des notes et absences
- Accès aux classes assignées
- Consultation des emplois du temps

#### Étudiant
- Consultation de ses notes et absences
- Accès à son emploi du temps personnel
- Suivi de ses performances

## 📁 Structure du Projet

```
school_management/
├── core/                   # Application principale
│   ├── models.py          # Modèles de données
│   ├── views.py           # Logique métier
│   ├── forms.py           # Formulaires
│   ├── urls.py            # Routage
│   └── admin.py           # Administration
├── templates/             # Templates HTML
│   ├── base.html          # Template de base
│   └── core/              # Templates de l'application
├── static/                # Fichiers statiques
│   ├── css/               # Stylesheets
│   └── js/                # JavaScript
├── media/                 # Fichiers médias
├── manage.py              # Script de gestion Django
└── requirements.txt       # Dépendances Python
```

## 🔧 Configuration

### Variables d'environnement
Les paramètres principaux sont configurés dans `school_management/settings.py`:

- `DEBUG`: Mode de développement
- `DATABASE`: Configuration de la base de données
- `STATIC_URL`: URL des fichiers statiques
- `MEDIA_URL`: URL des fichiers médias

### Personnalisation
- Thème et styles: `static/css/style.css`
- Scripts personnalisés: `static/js/script.js`
- Templates: `templates/`

## 📊 Base de Données

### Modèles principaux
- **User**: Utilisateurs du système (étendu)
- **Student**: Informations spécifiques aux étudiants
- **Teacher**: Informations spécifiques aux professeurs
- **Classe**: Classes et niveaux
- **Subject**: Matières enseignées
- **Grade**: Notes et évaluations
- **Absence**: Suivi des absences
- **Schedule**: Emploi du temps

## 🚀 Déploiement

### En production
1. Configurer `DEBUG = False`
2. Configurer la base de données (PostgreSQL recommandé)
3. Configurer les fichiers statiques
4. Utiliser un serveur WSGI (Gunicorn, uWSGI)
5. Configurer un reverse proxy (Nginx)

### Variables de production
- `SECRET_KEY`: Clé secrète Django
- `ALLOWED_HOSTS`: Hôtes autorisés
- `DATABASE_URL`: URL de la base de données

## 🤝 Contribuer

1. Forker le projet
2. Créer une branche de fonctionnalité
3. Commiter les changements
4. Pousser vers la branche
5. Créer une Pull Request

## 📝 Licence

Ce projet est sous licence MIT.

## 📞 Support

Pour toute question ou problème, veuillez contacter l'équipe de développement.

---

**Développé avec ❤️ pour l'éducation**
