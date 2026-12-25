# IBM Full Stack Developer Capstone | AutoAvis

Portail pédagogique de consultation des concessionnaires automobiles et de publication d'avis. Ce dépôt est une **adaptation personnelle** du projet Capstone IBM, et non une copie du dépôt de démarrage officiel.

## État d'avancement

| Fonctionnalité | État | Vérification |
|---|---|---|
| Pages Accueil, À propos et Contact (Django) | ✅ Réalisées | Pages HTTP 200 |
| Authentification Django classique (connexion / déconnexion) | ✅ Testée | POST `/login/` et `/logout/` : HTTP 302 |
| Inscription Django classique | ✅ Testée | POST `/register/` : HTTP 302 |
| Administration Django | ✅ Superutilisateur créé | Compte `admin` créé ; accès au panneau à vérifier |
| Frontend React avec Vite | ✅ Compilé | `npm run build` réussi |
| Intégration des fichiers React dans Django | ✅ Testée | `/react-register/` et `/static/assets/...` : HTTP 200 |
| Inscription React + API JSON Django | ✅ Testée | POST `/djangoapp/register` : HTTP 201, puis redirection vers `/` |
| API JSON de connexion | 🟡 Route créée | `/djangoapp/login` résolue ; test de connexion JSON à finaliser |
| API JSON de déconnexion | 🟡 Implémentation à vérifier | Endpoint POST prévu ; le laboratoire IBM demande GET |
| Concessionnaires, filtres et avis | 🟡 Prototype Django local | Tests automatisés disponibles, intégration IBM à poursuivre |
| Express.js + MongoDB | ⏳ Non intégrés | Requis pour la suite du cours |
| Analyse de sentiments IBM Cloud Code Engine | ⏳ Non intégrée | Requise pour la suite du cours |
| GitHub Actions / Docker | 🟡 Fichiers de configuration présents | Exécution CI et déploiement à vérifier |
| Kubernetes | ⏳ Non déployé | Requis pour la suite du cours |

> Les tests HTTP ci-dessus proviennent des journaux du laboratoire. La compilation React et le code HTTP 201 ne remplacent pas une validation complète de tous les scénarios utilisateur.

## Technologies

- **Backend :** Django 5.2, Python 3.11, SQLite
- **Frontend :** React et Vite
- **Styles :** CSS
- **Versionnement :** Git et GitHub (SSH)
- **Préparation au déploiement :** Dockerfile et workflow GitHub Actions

## Structure du projet

```text
xrwvm-fullstack_developer_capstone/
├── README.md
├── update-github.sh
├── Dockerfile
├── .github/workflows/
└── server/
    ├── manage.py
    ├── requirements.txt
    ├── config/
    │   ├── settings.py
    │   └── urls.py
    ├── dealers/
    │   ├── models.py
    │   ├── views.py
    │   └── forms.py
    ├── templates/
    └── frontend/
        ├── package.json
        ├── vite.config.js
        └── src/
            ├── App.jsx
            └── components/
                ├── Register.jsx
                └── Register.css
```

Les dossiers générés (`djangoenv`, `node_modules`, `dist`) et la base SQLite locale ne doivent pas être publiés dans Git.

## Installation dans IBM Skills Network

À partir du dépôt cloné :

```bash
cd /home/project/xrwvm-fullstack_developer_capstone
python3 -m venv djangoenv
source djangoenv/bin/activate
python3 -m pip install -r server/requirements.txt
cd server
python3 manage.py migrate
python3 manage.py seed_demo
python3 manage.py check
python3 manage.py createsuperuser
```

La commande `createsuperuser` n'est nécessaire que si aucun compte administrateur n'existe encore. Ne partagez pas ses identifiants.

### Construire React

```bash
cd /home/project/xrwvm-fullstack_developer_capstone/server/frontend
npm install
npm run build
```

Le build Vite est généré dans `frontend/dist`. Le fichier `vite.config.js` définit `base: '/static/'` ; Django doit pouvoir retrouver les ressources depuis `STATICFILES_DIRS`.

### Lancer Django

```bash
cd /home/project/xrwvm-fullstack_developer_capstone/server
source ../djangoenv/bin/activate
python3 manage.py runserver 0.0.0.0:8000
```

Dans Skills Network, ouvrir le port **8000** depuis l'outil de prévisualisation.

## Routes utiles

| URL | Fonction |
|---|---|
| `/` | Accueil Django |
| `/about/` | À propos |
| `/contact/` | Contact |
| `/login/` | Connexion Django classique |
| `/logout/` | Déconnexion Django classique (POST) |
| `/register/` | Inscription Django classique |
| `/react-register/` | Page d'inscription React |
| `/djangoapp/login` | API JSON de connexion (POST) |
| `/djangoapp/logout` | API JSON de déconnexion (POST prévu) |
| `/djangoapp/register` | API JSON d'inscription (POST) |
| `/admin/` | Administration Django |

## Tests

```bash
cd /home/project/xrwvm-fullstack_developer_capstone/server
python3 manage.py check
python3 manage.py test
python3 manage.py shell -c "from django.urls import reverse; print(reverse('api_register'))"
```

### Vérifier l'inscription React

1. Lancer Django et ouvrir `/react-register/`.
2. Vérifier que les fichiers `/static/assets/...` répondent avec HTTP 200.
3. Remplir le formulaire avec un **nouveau** compte de test.
4. Vérifier le retour HTTP 201 de `/djangoapp/register` et la redirection vers `/`.
5. Vérifier que le compte existe dans l'administration ou dans Django Shell.
6. Tester un nom d'utilisateur déjà existant et confirmer le message d'erreur.

### Vérifications restantes

- Connexion et déconnexion via l'interface **React**, y compris la session et le jeton CSRF.
- Compatibilité de l'API de déconnexion avec la méthode GET attendue par le laboratoire IBM (l'implémentation POST actuelle est plus sûre).
- Intégration Express/MongoDB, analyse de sentiments, CI/CD et déploiement.

## Mettre à jour GitHub

```bash
cd /home/project/xrwvm-fullstack_developer_capstone
./update-github.sh "Update project progress and documentation"
```

Vérifier les fichiers ajoutés avant de confirmer le commit. Ne jamais publier les clés privées SSH, les secrets, les environnements virtuels ou la base de données contenant des comptes utilisateurs.

## Sécurité et périmètre

Ce projet est actuellement configuré pour un **environnement de laboratoire**. Avant toute mise en production : définir `DJANGO_SECRET_KEY`, désactiver `DEBUG`, limiter `ALLOWED_HOSTS` et `CSRF_TRUSTED_ORIGINS`, sécuriser HTTPS et le stockage des sessions, et configurer correctement les fichiers statiques. Les données de démonstration et les coordonnées d'exemple sont fictives.

## Preuves pour l'évaluation

- Captures des pages À propos et Contact.
- Capture `sign-up.png` du formulaire React.
- URL publique GitHub du fichier `server/frontend/src/components/Register.jsx`.
- Résultats de tests des endpoints et des parcours utilisateur.

**Auteur du projet :** Khalid Yahouza Almou  
**Dépôt :** https://github.com/khalidPro2025/xrwvm-fullstack_developer_capstone
