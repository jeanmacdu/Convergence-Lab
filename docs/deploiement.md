# Déploiement de la version à tester

Le jeu (dossier `assets3d/web/`, branche `a-tester`) est un site statique. Pendant la semaine Convergence Lab, il est hébergé sur un poste privé de l'équipe et exposé en HTTPS par un tunnel Cloudflare temporaire (trycloudflare.com).

## URL publique

<https://hometown-tribes-gentleman-pete.trycloudflare.com/>

L'adresse est attribuée au hasard par Cloudflare et **change à chaque redémarrage du tunnel**. Le site de l'équipe (`frontend/app/game/page.tsx`) affiche le jeu à cette adresse, écrite en dur à défaut de la variable `NEXT_PUBLIC_GAME_URL` : une nouvelle URL oblige à mettre à jour ce fichier ou cette variable.

## Redéployer

Le poste sert une copie exacte de `assets3d/web/` à la date du dernier déploiement. Pour redéployer, envoyer le contenu de la branche (et non les fichiers locaux non commités) :

```bash
git fetch origin && git archive origin/a-tester assets3d/web | ssh <hôte> 'tar -x --strip-components=2 -C <dossier du site>'
```

Aucun redémarrage n'est nécessaire et l'URL ne change pas.

## Fonctionnement

- Un serveur statique écoute uniquement sur l'interface locale du poste.
- `cloudflared` ouvre un tunnel temporaire vers ce port : pas de compte, pas de jeton, pas de DNS.
- Les deux tournent en services utilisateur relancés au démarrage.

## Limites

- Le poste doit rester allumé et connecté : s'il s'éteint, le jeu est hors ligne.
- Les tunnels temporaires Cloudflare n'ont aucune garantie de disponibilité : convient pour des tests, pas pour une mise en production.
- Le premier chargement télécharge environ 76 Mo.

Pour une mise en ligne durable, l'image Docker du jeu (`assets3d/web/dockerfile`, publiée par la CI) peut être déployée sur n'importe quel hébergeur.
