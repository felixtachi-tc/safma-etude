# safma-etude

Etude auprès des potentiel client de SAFMA.

## Site vitrine

Le dossier `site-vitrine/` contient le site public SAFMA. L’application Flask sert sa page d’accueil sur `/`, ainsi que les ressources `/styles.css` et `/favicon.svg`. Les routes existantes `/webhook` et `/admin/...` sont conservées.

Pour Railway, le service Flask existant doit garder la racine du dépôt comme **Root Directory** ; il démarre avec la commande déjà définie dans le `Procfile`. Le dossier `site-vitrine/` inclut également un `Dockerfile` si le site doit être déployé comme service statique séparé.
