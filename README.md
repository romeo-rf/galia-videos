# galia-videos

Les vidéos courtes de Galia, fabriquées par Claude : script → voix ElevenLabs → animation 3D cartoon → mp4 9:16.

| Dossier ou fichier | Rôle |
|---|---|
| `LECONS.md` | Les règles apprises des retours sur chaque vidéo |
| `sujets.md` | La liste des sujets, cochés quand la vidéo est publiée |
| `CLAUDE.md` | Les instructions de travail pour Claude |
| `engine/` | Le moteur : scène 3D (`web/toon.html`), chronologie (`build.py`), rendu (`render.js`, `run.sh`) |
| `episodes/NNN-…/` | Un épisode : `episode.json` (le script) et `audio/` (les voix) |

## Boucle d'amélioration

1. Claude écrit le script d'un nouvel épisode et le fait valider.
2. Claude génère les voix, rend les images clés, puis la vidéo.
3. Roméo fait ses retours.
4. Chaque retour devient une règle dans `LECONS.md`, une vérification dans le skill ou une correction du moteur.

## Licences

Three.js (MIT), police Poppins (SIL OFL). Les voix générées avec le plan gratuit d'ElevenLabs ne sont pas utilisables commercialement.
