# galia-videos — règles pour Claude

Ce repo produit les vidéos courtes de Galia (Instagram Reels, TikTok, YouTube Shorts) : un script, des voix ElevenLabs, une animation 3D cartoon rendue en code. Tout est en français.

## Avant toute chose
1. Lire `LECONS.md` en entier. Ces règles l'emportent sur tes habitudes.
2. Lire `sujets.md` pour choisir le prochain sujet non coché, et parcourir `episodes/` pour ne pas refaire une histoire déjà faite.

## Fabriquer un épisode
- Un épisode = un dossier `episodes/NNN-titre-court/` avec `episode.json` (le script) et `audio/` (une prise par réplique).
- `episode.json` : `animal` (`chien` par défaut, ou `chat`), `animaux` (liste des animaux visibles ensemble, par ex. `["chat", "chien"]`), `serie` (`{nom, partie, sur}` pour une histoire en plusieurs vidéos) et une liste de `beats` (un beat = un plan). Champs d'un beat : `shot` (`hook`, `petCU` — alias `dogCU` —, `ownerCU`, `phoneCU`, `wide`), `scene` (`salon` par défaut, `cuisine`, `veto`, `parc`, `chambre`), `animal` (l'animal qui parle dans ce plan), `perso` (`elle` par défaut, ou `sitter` : la pet-sitter à la place de la propriétaire), `mood` (`worried`, `phone`, `calm`, `deadpan`, `smug`, `sad`, combinables avec une virgule), `zoom` [début, fin], `day`, `app`, `title`, `hold` (secondes de silence après le plan), `lines`.
- Champs d'une réplique : `who` (`w` elle, `wo` elle hors champ, `s` la pet-sitter, `d` l'animal du plan, `p` toute voix au téléphone), `text`, `tag` (indications de jeu ElevenLabs), `audio` (nom du fichier), et en option `trim` [a, b], `face` (expression), `ding` (seconde où la coche de l'appli apparaît).
- Le chronométrage est automatique : on n'écrit jamais de temps à la main, sauf `trim` et `ding`.

## Commandes
- `engine/run.sh episodes/NNN-… check` : construit et rend 8 images clés (`out/keys_sheet.jpg`), en environ 2 minutes. À regarder avant le rendu complet.
- `engine/run.sh episodes/NNN-…` : rendu complet et mp4 final (`out/NNN-….mp4`), en environ 10 minutes pour 30 secondes.
- `engine/drive.sh out/NNN-….mp4 NNN-….mp4` : version de moins de 7 Mo à déposer sur le Drive (dossier Galia › Vidéos TikTok).
- Dépendances : Python 3 avec numpy, ffmpeg, Node avec Playwright, Chrome (variables `PLAYWRIGHT` et `CHROME`).

## Modifier le moteur
- La scène 3D et les plans sont dans `engine/web/toon.html` ; la chronologie, les sous-titres et le mixage dans `engine/build.py`.
- Un nouveau décor, plan ou accessoire se code une fois dans le moteur et sert ensuite à tous les épisodes.
- Après une modification du moteur, relancer `check` sur l'épisode 001 pour vérifier que rien n'a cassé.

## Ne jamais
- Montrer ou prononcer une dose, un diagnostic ou un nom de médicament.
- Inventer un écran de l'appli : utiliser les vraies captures de `engine/web/`.
- Publier : la publication reste faite par Roméo.
