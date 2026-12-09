# SMA pédagogique — Des Sims aux groupes d’amis

Simulation exemple pour les étudiants — projet `sma-amities`.

**Nouveau modèle indépendant :** [GTA 6 — ville multi-agents](README_GTA6.md), avec Jason, Lucia, PNJ, policiers, quatre scénarios et comparaison BehaviorSpace. Ouvrir [GTA6_SMA_Pedagogique.nlogox](GTA6_SMA_Pedagogique.nlogox) avec NetLogo 7.

**Diffusion GTA6 préparée :** [page Web](docs/gta6.html), [modèle pour navigateur](docs/GTA6_Web.nlogox) et [archive Desktop](docs/GTA6_simulation.zip). URL prévue après publication : <https://mamyhaja.github.io/sma-amities/gta6.html>.

**Fichier prêt à ouvrir avec NetLogo 7 :** `Sims_Amities_Pedagogique.nlogox`.

La version historique corrigée `Sims_Amities_Pedagogique.nlogo` est également conservée. `Code_Sims_Amities.nls` contient une copie du code ; ouvrir le modèle complet pour disposer des curseurs et des formes.

Version `.nlogox` convertie par le chargeur officiel et vérifiée avec le moteur NetLogo 7.0.4.


**Présentation pédagogique :** [Objectif et problématique de la SMA Amitiés](OBJECTIF_PROBLEMATIQUE_SMA_AMITIES.md).

**Activité étudiants :** [Quatre scénarios à comparer selon les indicateurs](SCENARIOS_ETUDIANTS.md).

Le fond de la simulation utilise `fig-sims-1.png`, chargé à chaque initialisation. Garder cette image dans le même dossier que le modèle. Ce décor ne modifie ni les déplacements ni les rencontres.

## Manipulation
1. Cliquer **Initialiser** : 40 personnages sont créés, sans amitié. Puis cliquer **Démarrer / Pause**. Un jour correspond à un tick ; la simulation s’arrête à 100 jours.
2. Les silhouettes humaines bleues représentent les personnes intéressées par le sport ; orange par la musique ; verts par la lecture.
3. Les traits sont des liens d’amitié. Observer les compteurs et le graphique.
4. Tester **bonus-affinite** (0 puis 60), **sociabilite-moyenne** (15 puis 70), et **attraction-amis** (0 puis 80).
5. Relancer plusieurs fois chaque configuration pour tenir compte du hasard.

**Attention :** changer `population` exige de cliquer à nouveau sur Initialiser. Les autres paramètres sont modifiables pendant l'exécution.

## Question aux étudiants
Comment des personnages suivant quelques règles individuelles arrivent-ils à construire un réseau social sans organisation centrale ?

## Passage vers NetTango
NetTango Builder peut importer un modèle NetLogo puis permettre de construire une interface par blocs. Le fichier fourni ici est un modèle NetLogo, **pas** encore une interface NetTango préconfigurée.

Ce modèle est une création pédagogique, pas une reproduction du jeu Les Sims. Chaque personnage a un intérêt et une sociabilité entre 0 (très timide) et 1 (très extraverti). Les liens représentent des amitiés persistantes ; les connaissances ne sont pas représentées séparément.

## Comparer le début au jour 30
Après **Initialiser**, saisir `repeat 30 [ go ]` dans le centre de commandes, ou cliquer 30 fois sur **Une journee**. Observer les relations, les personnages populaires et ceux qui restent isolés. Les groupes distincts ne sont pas garantis à chaque exécution.

Comme les phéromones d’*Ants* favorisent de nouveaux passages, les amitiés favorisent ici de nouvelles rencontres. Ces mécanismes différents illustrent l’émergence : des règles individuelles simples font apparaître une organisation collective.

## Corrections et vérification — 7 décembre 2026
- Réparation du format des boutons et ajout des formes de personnages et de liens manquantes.
- Population initiale fixée à 20, probabilité plafonnée à 100 %, orientation protégée lorsque deux amis occupent la même position.
- Versions `.nlogo` et `.nlogox` exécutées dans NetLogo 7.0.4 sans interface graphique. Pour la version `.nlogox`, 10 graines (1 à 10) vérifiées jusqu’au jour 100, avec absence de liens au départ et apparition de liens au jour 30.
- Vérification d’une probabilité nulle (aucun lien), de 10 et 100 personnages, des paramètres maximaux et d’amis superposés : aucune erreur. Avec les paramètres initiaux, 5 à 13 liens au jour 30 selon ces 10 graines. Ces résultats illustratifs ne constituent pas une validation des relations humaines.


## Diffusion GitHub — sma-amities

Dépôt prévu : <https://github.com/mamyhaja/sma-amities>.
Page prévue après activation de GitHub Pages : <https://mamyhaja.github.io/sma-amities/>.
Ces adresses sont des destinations prévues ; leur présence ici ne prouve pas une publication.

La page [SMA Amitiés](docs/index.html) propose de lancer la simulation dans NetLogo Web.
La copie [Sims_Amities_Web.nlogox](docs/Sims_Amities_Web.nlogox) intègre le décor PNG via l’extension Bitmap : aucun fichier image séparé n’est nécessaire pour cette copie.
Les règles, les formes et les réglages de l’original `.nlogox` sont conservés, dont la population actuellement réglée à **40**. Les indications et résultats du 7 décembre ci-dessus portent sur le scénario historique à 20 personnages.

### Publier depuis le navigateur

1. Sur <https://github.com/new>, créer le dépôt public `mamyhaja/sma-amities`.
2. Extraire `output/sma-amities-github.zip`, puis ajouter le **contenu** du dossier `sma-amities` au dépôt avec **uploading an existing file** / **Add file → Upload files**. Conserver les dossiers `docs` et `scripts` ; ne pas déposer seulement l’archive ZIP.
3. Dans **Settings → Pages**, choisir **Deploy from a branch**, la branche **main** et le dossier **/docs**, puis **Save**.
4. Attendre la publication de GitHub Pages et ouvrir l’adresse indiquée par GitHub.
5. Cliquer **Lancer la simulation**, puis **Initialiser** et **Démarrer / Pause**. Vérifier le décor, les personnages, les compteurs et l’arrêt au jour 100.

GitHub Pages héberge les fichiers ; le moteur de simulation est fourni par NetLogo Web.
Voir la [documentation officielle de diffusion NetLogo Web](https://netlogo-web.org/docs/hosting-sharing).

### Mettre à jour la copie Web

Après une modification du modèle `.nlogox` ou de son décor :

```bash
python3 scripts/preparer_diffusion_web.py
```

Publier ensuite la copie régénérée dans `docs/`. Le script laisse les modèles originaux inchangés.

### Vérification du 8 décembre 2026

- Copie Web chargée dans NetLogo 7.0.4 : initialisation, 20 silhouettes humaines et progression jusqu’au jour 30 réussies ; décor exporté et contrôlé visuellement.
- Comparaison original/copie sur les graines 1, 2 et 3 avec les réglages alors courants (95 personnages), jusqu’au jour 100 : mêmes positions, sociabilités, intérêts, liens et indicateurs. Respectivement 569, 574 et 550 liens.
- Le PNG intégré est identique octet par octet au fichier source.
- La compilation et l’exécution dans **NetLogo Web**, ainsi que le lien public GitHub Pages, restent à vérifier : navigateur automatisé indisponible et résolution DNS GitHub impossible dans la session de préparation.

### Réglages initiaux — 8 décembre 2026

Population : 40 ; sociabilité : 30 % ; bonus d’affinité : 15 % ; rayon de rencontre : 2,5 ; attraction vers les amis : 10 %. Affichage ralenti à 5 images par seconde et lancement Web avec le curseur de vitesse à -0,5. Les curseurs restent modifiables pendant la simulation ; une modification de population nécessite une nouvelle initialisation.
