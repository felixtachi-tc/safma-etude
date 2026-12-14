# Site vitrine SAFMA

## Prévisualisation locale

Ouvrir `index.html` dans un navigateur, ou lancer un serveur statique depuis ce dossier :

```powershell
python -m http.server 8080
```

Puis ouvrir `http://localhost:8080`.

## Avec l’application Flask de ce dépôt

L’application sert la page sur `/` et les ressources statiques sur `/styles.css` et `/favicon.svg`. Sur Railway, le service Flask existant peut garder la racine du dépôt et son `Procfile` actuel.

## Déploiement comme service statique séparé

Si tu préfères isoler la vitrine de l’application Flask, crée un nouveau service Railway à partir du dépôt et définis **Root Directory** sur `site-vitrine`. Railway détectera le `Dockerfile`. Aucun build command ni start command personnalisé n’est nécessaire. Le conteneur Nginx écoute sur le port `PORT` fourni par Railway. Tu peux ensuite générer un domaine depuis **Settings → Networking**.

Pour tester le conteneur localement, depuis ce dossier :

```powershell
docker build -t safma-site .
docker run --rm -p 8080:8080 -e PORT=8080 safma-site
```

Puis ouvrir `http://localhost:8080`.

## Déploiement indépendant sur Netlify

Créer un nouveau site Netlify lié au dépôt et choisir :

- Base directory : `site-vitrine`
- Build command : laisser vide
- Publish directory : `.`
