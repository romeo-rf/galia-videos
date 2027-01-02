# Leçons apprises

À relire **avant chaque vidéo**. Chaque retour de Roméo devient une règle ici, et si possible une vérification automatique dans le skill. Une erreur ne doit arriver qu'une fois.

Format : `- [date] règle — pourquoi (retour d'origine)`

## Histoire et script
- [2026-12-29] Le script commence toujours par une **douleur** vécue par le propriétaire, jamais par une info ou par l'appli — « faut que ça commence avec une douleur ».
- [2026-12-29] De l'humour, pas un cours : un dialogue propriétaire / animal, l'animal commente face caméra — style animoco.
- [2026-12-29] Le hook (titre en haut + première réplique) doit donner envie de s'arrêter dans la première seconde.
- [2026-12-30] Le titre du hook est court (une ligne ou deux, moins de 40 signes), dans un bandeau navy en haut, et ne cache **jamais** un visage ; il ajoute quelque chose que la première réplique ne dit pas, sinon on l'enlève — « le titre est soit inutile soit mal présenté » (retour sur 004 : le titre couvrait les yeux de la pet-sitter).
- [2026-12-30] Le moment de la journée suit l'histoire : un « traitement du matin » se joue de jour (`day`).
- [2026-12-29] Le scénario est validé par Roméo **avant** toute voix ou animation, pour économiser des tokens et des crédits.
- [2026-12-29] Pas de réplique gratuite qui n'apporte rien (le « Bonjour » de Gaston a été retiré) — « le chien répète bonjour pour aucune raison ».
- [2026-12-29] Galia arrive comme la solution à la fin, montrée sur un vrai écran ; une seule fonction par vidéo.
- [2026-12-30] Pour plus de réalisme, on peut ajouter des personnages (pet-sitter, clinique, famille) — « n'hésite pas à ajouter d'autres personnages ».
- [2026-12-30] **Un seul animal** dans une vidéo de 30 secondes : chien et chat ensemble, c'est trop — « il y a un chien et un chat, ce qui est trop pour la vidéo ; pour une vidéo plus longue ça aurait pu marcher » (retour sur 003).
- [2026-12-30] Une vidéo peut être plus longue, ou une histoire en plusieurs parties : la partie 1 finit sur la douleur et « À suivre… », la dernière partie apporte Galia (champ `serie` de l'épisode) — « une vidéo qui commence avec une histoire et se termine sur une autre ».
- [2026-12-30] Vidéos longues de 60 à 90 s pour raconter une vraie histoire (adoption, départ en vacances, plusieurs animaux) : là, on peut changer de lieu quand l'histoire avance et avoir deux animaux — « fais des vidéos de 60 à 90 pour vraiment avoir le temps de raconter une histoire qui change de scène » (lot 006-010).
- [2026-12-30] On peut préparer les vidéos d'avance, par lots de 3 à 5 scripts validés ensemble — pour qu'un retour sur une vidéo publiée ne force pas à refaire tout un stock.

## Sécurité et promesses
- [2026-12-29] Aucune dose, aucun diagnostic, aucun nom de médicament montré ou prononcé. Le réflexe montré en cas de doute : appeler le vétérinaire.
- [2026-12-30] Exception : les noms de médicaments visibles sur la **vraie** capture de l'appli (`app-accueil.png`) sont acceptés ; on n'en écrit ni n'en prononce aucun dans le script, les sous-titres ou la légende — « garde la capture, je m'en fous que ça soit un vrai médicament » (retour sur l'épisode 002).
- [2026-12-29] Galia **enregistre et partage**, elle ne donne pas de conseils médicaux : la légende le rappelle.
- [2026-12-29] « Gratuit » est la seule promesse de prix autorisée.

## Personnages et animation
- [2026-12-29] Les corps restent fixes : seuls la tête, la bouche, les yeux, les sourcils et les oreilles bougent — « juste la bouche et la tête c'est suffisant ».
- [2026-12-29] Le dynamisme vient des changements de plan, des zooms lents sur celui qui parle et des changements de lieu.
- [2026-12-30] Le moteur a `salon`, `cuisine`, `veto`, `parc`, `chambre` (champ `scene`), mais on **ne change de lieu que si l'histoire le demande** (elle est chez elle puis part chez le véto ; elle appelle depuis ses vacances). Sinon, toute la vidéo reste dans un seul lieu, et le dynamisme vient des cadrages — « faire changer de scène, ça n'a aucun intérêt pour ces vidéos » (retour sur 003-005, remplace la règle des 3 lieux).
- [2026-12-30] Deux animaux : Gaston le chien et un chat tigré gris (champ `animal` de l'épisode, `chien` ou `chat`) ; alterner, les chats étant majoritaires dans la base Galia — « créer un chat est une bonne idée » (retour sur l'épisode 002).
- [2026-12-29] Style cartoon simple (réf. Werewolf Undercover) : pas trop de détails — « trop de détail sur le chien et la femme ».
- [2026-12-29] La propriétaire est une femme blanche, cheveux châtain foncé lisses avec chignon, yeux blancs à pupille noire, sourcils épais, boucles d'oreilles perles (réf. image fournie par Roméo).
- [2026-12-29] Quand un personnage tient un objet, cacher le bras au repos du même côté : jamais trois bras — « elle a 3 bras ».
- [2026-12-29] Le téléphone est collé à l'oreille et suit la tête (il est attaché à la tête, pas au corps).
- [2026-12-29] Vérifier les images clés de **chaque** plan avant le rendu complet : membres, objets, cadrage, sous-titres.

## Voix
- [2026-12-29] Une prise par réplique (generations_count 1), une réplique par appel.
- [2026-12-29] Les prises ElevenLabs répètent parfois un mot (« Bonjour. Bonjour. », « Mince ! Mince ! ») : retranscrire chaque prise et couper avec `trim` si le texte ne correspond pas.
- [2026-12-29] Lancer les générations une par une : en parallèle, le plan gratuit refuse (« Free generations are busy »).
- [2026-12-29] Voix : Gaston = Barbu `z7CsRcSt1mjWPk2rlNTR`, elle = Manon `PAkyj7pUBjJ55Frp5XIJ`, compagnon (téléphone) = Basile `Plzju78RSY0L8LE5GEyH`.
- [2026-12-30] Voix de la pet-sitter = Paula M (bibliothèque) `r77acJhQ7tAysM3mQTBA` ; voix de la clinique vétérinaire au téléphone = Marine (bibliothèque) `6FXyooAOTqUK8m2HWm32`.
- [2026-12-30] Autres voix (bibliothèque) : bénévole du refuge = Lisa `SS96pcQPRECLpa3gaFwY`, vétérinaire = Clarris `MtmOw0YCJmdnFGEjqlkh`, accueil de la pension = Emi `Crnn8UaAugljbB6XhAKo`, Mamie = Grandma Clo `EMuO6fFLrXKOryHzij6K`.
- [2026-12-30] Voix du chat = Gaspard (Theatrical and Wry, bibliothèque ElevenLabs) `33ritDQDbehrbmfcJgxF`, distincte de Gaston — Roméo a choisi « une voix de la bibliothèque » (épisode 002).
- [2026-12-29] Le plan gratuit ElevenLabs n'autorise pas l'usage commercial : plan Starter nécessaire pour publier.
- [2026-12-30] Compte ElevenLabs passé au plan **Starter** : usage commercial autorisé, et plus de refus « Free generations are busy » ; les prises s'enchaînent sans attendre — « j'ai pris l'abonnement ElevenLabs » (épisode 002).

## Livraison
- [2027-01-02] **Déposer une vidéo dans le dossier Drive « Vidéos TikTok » = la publier** : un workflow Zapier publie aussitôt tout nouveau fichier de ce dossier en Reel Instagram et en Short YouTube public, et envoie le mail TikTok. Ne jamais y déposer une vidéo sans l'accord explicite de Roméo, pour cette vidéo-là ; par défaut, la livraison = SendUserFile + repo seulement — 013 a été publiée par erreur à la place de 003 (« attention à ne pas la publier automatiquement », « il aurait fallu que tu publies la vidéo 3 et pas la vidéo 13 »).
- [2026-12-31] (remplacée par la règle du 2027-01-02 ci-dessus : le dépôt sur le Drive demande l'accord de Roméo) Chaque vidéo finie va **aussi sur le Drive**, dossier Galia › Vidéos TikTok (id `1P31nZBjdV3kSs9vq2zy0ptNb2VojXTUz`), en plus du repo GitHub : `engine/drive.sh out/NNN.mp4 NNN.mp4` fait une version de moins de 7 Mo, car le connecteur Drive refuse les fichiers au-delà d'environ 7,5 Mo ; Roméo a choisi cette version allégée — « mets les vidéos sur le drive en plus du repo github ».

## Visuel et marque
- [2026-12-29] L'écran de l'appli est une **vraie** capture de Galia (`engine/web/app-accueil.png`, issue de galia-pet.fr), jamais une maquette inventée — « le visuel ne correspond pas à l'application et aux couleurs ».
- [2026-12-30] Captures réelles fournies par Roméo : `app-vaccins.png` (écran Vaccins, **interface en espagnol**) et `app-fiche.png` (fiche de Nala) ; `"app": "vaccins"` / `"app": "fiche"`.
- [2026-12-30] Deuxième vraie capture : l'écran du Cercle « Vos partages » (`engine/web/app-cercle.png`, fournie par Roméo) ; on la choisit avec `"app": "cercle"` sur le plan (sinon l'accueil). Pour une nouvelle fonction, demander une vraie capture à Roméo plutôt que réutiliser une capture qui ne la montre pas.
- [2027-01-02] Capture réelle de l'écran « Évolution du poids » (`engine/web/app-poids.png`, fournie par Roméo) ; `"app": "poids"`. Sur cette capture, le moteur **anime la courbe** qui se dessine de gauche à droite : on anime la vraie capture plutôt que de dessiner un faux écran — « ça peut être mieux si tu crées toi-même une animation d'une courbe de poids » (épisode 013).
- [2027-01-02] Galia ne suit pas les repas : une histoire de nourriture se raccroche à une vraie fonction (ici le poids), jamais à un « suivi des repas » inventé — pour ne pas promettre une fonction qui n'existe pas (sujet « Chacun nourrit le chien au cas où », épisode 013).
- [2026-12-29] Couleurs de marque : bleu #6698ED, corail #FF8E72, jaune #FFD166, navy #1A2B45.
- [2026-12-29] Format 9:16, 1080×1920 ; sous-titres dans la zone sûre, sur fond sombre (jaune = elle, blanc = l'animal, bleu = au téléphone).
