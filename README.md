# 🗳️ Application Web Campagne Électorale — Django

Application web complète pour présenter un candidat électoral avec :
- **Page d'accueil** : photo du candidat + biographie + bouton programme
- **Page Programme Électoral** : tous les secteurs et engagements
- **Galerie Photos** : photos du candidat en action
- **Page Contact** : formulaire de contact
- **Admin Django** : gestion complète du contenu

---

## 📁 Structure du projet

```
candidat_app/
├── manage.py
├── requirements.txt
├── db.sqlite3              ← créé automatiquement
├── candidat_project/       ← configuration Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── candidat/               ← application principale
│   ├── models.py           ← modèles de données
│   ├── views.py            ← logique des pages
│   ├── urls.py             ← routes URL
│   ├── admin.py            ← panneau d'administration
│   ├── forms.py            ← formulaire de contact
│   └── fixtures/
│       └── donnees_initiales.json
├── templates/
│   └── candidat/
│       ├── base.html
│       ├── accueil.html
│       ├── programme.html
│       ├── galerie.html
│       └── contact.html
├── static/
│   └── candidat/
│       ├── css/style.css
│       └── js/main.js
└── media/                  ← photos uploadées (créé automatiquement)
```

---

## 🚀 INSTALLATION ÉTAPE PAR ÉTAPE

### ÉTAPE 1 — Prérequis
Assurez-vous d'avoir Python 3.10+ installé :
```bash
python --version
# ou
python3 --version
```

### ÉTAPE 2 — Télécharger / Copier le projet
Placez le dossier `candidat_app` dans votre répertoire de travail.

### ÉTAPE 3 — Créer un environnement virtuel
```bash
# Aller dans le dossier du projet
cd candidat_app

# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Sur Windows :
venv\Scripts\activate
# Sur Mac / Linux :
source venv/bin/activate
```

### ÉTAPE 4 — Installer les dépendances
```bash
pip install -r requirements.txt
```

### ÉTAPE 5 — Créer la base de données
```bash
python manage.py migrate
```

### ÉTAPE 6 — Charger les données initiales (optionnel)
```bash
python manage.py loaddata candidat/fixtures/donnees_initiales.json
```

### ÉTAPE 7 — Créer un compte administrateur
```bash
python manage.py createsuperuser
```
Entrez un nom d'utilisateur, email et mot de passe.

### ÉTAPE 8 — Lancer le serveur de développement
```bash
python manage.py runserver
```

### ÉTAPE 9 — Ouvrir dans le navigateur
- **Site web** : http://127.0.0.1:8000/
- **Admin** : http://127.0.0.1:8000/admin/

---

## 🎛️ UTILISATION DE L'ADMINISTRATION

### Connexion
Allez sur http://127.0.0.1:8000/admin/ et connectez-vous avec les identifiants créés.

### Ajouter le candidat
1. Cliquez sur **"Candidats"**
2. Cliquez sur **"Ajouter un Candidat"**
3. Remplissez : Prénom, Nom, Titre, Biographie, Vision
4. Uploadez la **photo** du candidat
5. Ajoutez les réseaux sociaux (facultatif)
6. Cliquez **"Enregistrer"**

### Ajouter le programme électoral
1. Cliquez sur **"Secteurs du Programme"**
2. Cliquez sur **"Ajouter"**
3. Entrez le titre (ex: "Éducation"), choisissez l'icône et la couleur
4. Ajoutez la description générale
5. Dans la section **"Engagements"** (en bas), ajoutez les points d'engagement
6. Cliquez **"Enregistrer"**

### Ajouter des photos à la galerie
1. Cliquez sur **"Galerie Photos"**
2. Cliquez sur **"Ajouter"**
3. Entrez un titre et uploadez une image

### Voir les messages de contact
1. Cliquez sur **"Messages de contact"**
2. Cochez **"Lu"** pour marquer les messages lus

---

## 🌐 PAGES DE L'APPLICATION

| URL | Page |
|-----|------|
| `/` | Page d'accueil (candidat + biographie) |
| `/programme/` | Programme électoral complet |
| `/galerie/` | Galerie photos |
| `/contact/` | Formulaire de contact |
| `/admin/` | Panneau d'administration |

---

## 🔧 PERSONNALISATION

### Changer les couleurs
Modifiez les variables CSS dans `static/candidat/css/style.css` :
```css
:root {
  --navy: #0d1b3e;      /* Fond principal */
  --gold: #c9922a;      /* Couleur accent */
  --gold-light: #f0b94a; /* Accent clair */
}
```

### Changer le nom de la campagne
Dans `templates/candidat/base.html`, modifiez :
```html
<div class="logo-text">Campagne 2026</div>
```

---

## 📦 DÉPLOIEMENT EN PRODUCTION

Pour déployer sur un serveur (ex: PythonAnywhere, Heroku) :

1. Changer `DEBUG = False` dans `settings.py`
2. Mettre à jour `ALLOWED_HOSTS` avec votre domaine
3. Générer une vraie `SECRET_KEY`
4. Exécuter `python manage.py collectstatic`
5. Configurer un serveur web (Nginx + Gunicorn recommandé)

---

## 🆘 PROBLÈMES FRÉQUENTS

**Erreur "No module named django"**
→ Activez l'environnement virtuel : `source venv/bin/activate`

**Photos ne s'affichent pas**
→ Vérifiez que `Pillow` est installé : `pip install Pillow`

**Erreur de migration**
→ Supprimez `db.sqlite3` et relancez `python manage.py migrate`
