# Déploiement de la version à tester

Le jeu (dossier `assets3d/web/`, branche `a-tester`) est un site statique. Il est hébergé sur le poste `hermes-pc` de Jean (alias SSH, joignable uniquement depuis sa machine) et exposé par un tunnel Cloudflare temporaire, en HTTPS.

## URL publique

Au 17/12/2026 (tunnel ouvert le 16/12 à 9 h 52) : <https://hometown-tribes-gentleman-pete.trycloudflare.com/>

L'adresse est attribuée au hasard par Cloudflare et **change à chaque redémarrage du tunnel** (redémarrage du poste, coupure réseau longue). Pour connaître l'adresse actuelle :

```bash
ssh hermes-pc '~/echoes-of-love/url.sh'
```

Le script interroge le tunnel lui-même (son port de métriques local, `/quicktunnel`) et, à défaut, le journal systemd. Il ne redémarre rien.

**Ne pas redémarrer le tunnel sans prévenir l'équipe** : le site de l'équipe (`frontend/app/game/page.tsx`, branche `development`) affiche le jeu à cette adresse, écrite en dur à défaut de la variable `NEXT_PUBLIC_GAME_URL`. Une nouvelle URL oblige à mettre à jour ce fichier ou cette variable.

## Redéployer

Depuis la racine du dépôt, après avoir poussé `a-tester` :

```bash
git fetch origin && git archive origin/a-tester assets3d/web | ssh hermes-pc 'tar -x --strip-components=2 -C ~/echoes-of-love/web'
```

La commande envoie exactement le contenu de la branche (pas les fichiers locaux non commités). Aucun redémarrage n'est nécessaire et l'URL ne change pas. Un fichier supprimé de la branche reste sur le serveur : pour repartir d'un dossier propre, vider `~/echoes-of-love/web` avant.

## Ce qui tourne sur le poste

Deux services systemd utilisateur, relancés automatiquement au démarrage :

| Service | Rôle |
|---|---|
| `echoes-of-love-web` | `python3 -m http.server` sur `127.0.0.1:8820`, sert `~/echoes-of-love/web` |
| `echoes-of-love-tunnel` | `cloudflared` en tunnel temporaire (trycloudflare.com) vers ce port |

Ils sont indépendants des autres services et tunnels du poste. Pas de compte, pas de jeton, pas de DNS.

```bash
ssh hermes-pc 'systemctl --user status echoes-of-love-web echoes-of-love-tunnel'    # état
ssh hermes-pc 'systemctl --user restart echoes-of-love-tunnel'                      # nouveau tunnel (nouvelle URL)
```

## Limites

- Le poste doit rester allumé et connecté : s'il s'éteint ou se met en veille, le jeu est hors ligne.
- Les tunnels temporaires Cloudflare n'ont aucune garantie de disponibilité : convient pour des tests, pas pour une mise en production.
- Le premier chargement télécharge environ 76 Mo.

## Tout retirer

```bash
ssh hermes-pc 'systemctl --user disable --now echoes-of-love-tunnel echoes-of-love-web && rm ~/.config/systemd/user/echoes-of-love-*.service && systemctl --user daemon-reload && rm -rf ~/echoes-of-love'
```
