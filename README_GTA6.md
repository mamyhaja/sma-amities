# GTA 6 — une ville multi-agents pédagogique

**Ouvrir [GTA6_SMA_Pedagogique.nlogox](GTA6_SMA_Pedagogique.nlogox) avec NetLogo 7**, choisir un scénario puis cliquer **Setup / Initialiser** et **Go / Pause**. **Un pas** avance une seule fois. La simulation s'arrête à 300 pas par défaut. L'onglet *Info* contient aussi les règles et les limites.

Cette création originale est une analogie fictive pour expliquer les SMA et l'IA symbolique. Elle ne décrit ni les mécaniques officielles ni le code de GTA 6. Les personnages sont autonomes : il n'y a pas de commande de joueur. Aucune extension externe n'est nécessaire. Le décor est chargé depuis `assets/gta6/ville-cotiere.png`, fourni avec le modèle.

## Conditions initiales

| Scénario | Argent par personnage | Relation du duo | Pression par personnage |
| --- | ---: | ---: | ---: |
| Reference | 1 000 | 60 | 20 |
| Precarite | 100 | 60 | 20 |
| Conflit | 1 000 | 20 | 20 |
| Surveillance | 1 000 | 60 | 80 |

Ces quatre choix réappliquent les trois valeurs de leur ligne à chaque **Setup**. Choisir **Personnalise** pour conserver les trois valeurs saisies sur les curseurs.

Les autres valeurs initiales sont : 100 PNJ, 8 policiers, santé 80, endurance 70, concentration 80, planque 40, carburant 75, véhicule 85, épargne 0 et réputation 0. Tous les états physiques et sociaux sont entre 0 et 100 ; l'argent et l'épargne sont positifs ou nuls. Chaque protagoniste a ses propres ressources ; seule la relation et la planque sont communes.

Les paramètres initiaux, le nombre d'agents et la graine exigent une nouvelle initialisation. `communication-rate`, `event-probability` et `duree` peuvent agir pendant l'exécution. Un tick est un pas abstrait ; il n'est pas assimilé à une journée réelle.

## La ville et les agents

Jason est orange, Lucia rose, les citoyens gris et les policiers bleus. Le trait rose relie le duo. Les citoyens inquiets deviennent rouges. Les pictogrammes identifient les lieux : maison violette pour la planque, croix verte pour les soins, pompe jaune pour la station, voiture orange pour le garage et mallette cyan pour le travail. Le décor montre une ville côtière avec palmiers et bâtiments pastel. Les routes et bâtiments illustrés sont décoratifs ; les lieux actifs restent les zones de rayon 2 patches autour des pictogrammes. Les agents peuvent traverser les bâtiments dessinés. Les bords sont fermés et les agents évitent la mer.

Le modèle n'utilise pas d'itinéraires routiers : les agents se dirigent vers les lieux en ligne droite. Le carburant et l'état du véhicule sont des attributs des protagonistes. Sans véhicule utilisable, ils marchent plus lentement. Les deux moniteurs sous la ville montrent leur action courante.

## Les règles symboliques

Chaque protagoniste choisit une action principale par pas, dans cet ordre :

| Condition | Action |
| --- | --- |
| Santé < 35 | Rejoindre les soins et récupérer de la santé |
| Énergie < 25 ou concentration < 20 | Rejoindre la planque ; se reposer jusqu'à énergie ≥ 85 et concentration ≥ 80 |
| Pression > 70 | Rejoindre la planque et réduire la pression |
| Carburant < 20 | Rejoindre la station, acheter du carburant |
| Véhicule < 30 | Rejoindre le garage, réparer |
| Relation < 40 | Communiquer avec son partenaire |
| Argent < 200 | Choisir entre travail et action risquée |
| Planque < 35 et argent ≥ 40 | Entretenir la planque |
| Argent > 800 | Mettre 50 unités à l'abri dans l'épargne |
| Sinon | Communiquer selon le curseur ou explorer |

Le repos commencé est poursuivi jusqu'à récupération suffisante. La recherche d'un travail conserve sa destination après les interruptions dues aux besoins prioritaires. Le choix travail/action risquée est tiré une fois par recherche de travail, et non à chaque pas du trajet.

Les frais de vie retirent 3 unités par agent et par pas. Le travail rapporte 35 unités ; avec un partenaire à proximité, une coopération peut ajouter 15 unités à chacun. Sa probabilité est la force de la relation divisée par 100. Le compteur compte les événements, pas les paires distinctes : deux coopérations peuvent se produire pendant un même tick.

Une action risquée rapporte 60 unités, augmente la réputation et la pression, et rend l'agent détectable pendant 8 pas. Les témoins proches augmentent la pression ; les policiers poursuivent les alertes actives. Une intervention à moins de 1,5 patch applique une amende plafonnée à l'argent disponible et termine l'alerte. La pression seule ne provoque pas d'intervention ; elle influe sur les décisions et diminue avec le temps.

La relation se dégrade lentement et les communications la renforcent. La qualité de la planque améliore la récupération d'énergie. Les soins minimaux sont gratuits si nécessaire. En cas d'argent insuffisant à la station ou au garage, l'agent cherche des ressources. L'épargne est protégée mais n'est pas retirable dans cette version.

Les événements touchent chaque protagoniste avec `event-probability` % de probabilité par pas : gain de 25 unités, perte de 8 points de santé, de 12 points d'état du véhicule ou de 10 points d'énergie, à probabilités égales.

## Hypothèses et indicateurs

La prise de risque est une hypothèse programmée :

```text
risque (%) = borne entre 0 et 100 de :
10 + (200 - min(200, argent)) / 5 + (100 - relation) / 5
   - pression / 4 - concentration / 10
```

La précarité et une relation faible augmentent donc le risque **par construction**. La comparaison ne peut pas démontrer que la pauvreté cause des infractions dans le monde réel. Elle permet d'observer les conséquences et les interactions des hypothèses choisies.

Les compteurs présentent les infractions, interventions, coopérations, événements et les ressources du duo. Les graphiques montrent les états et les interactions cumulées. L'indice conventionnel de sécurité est :

```text
securite-ville = borne entre 0 et 100 de :
100 - 3 × infractions des 30 derniers pas - inquiétude moyenne des PNJ / 2
```

Sans PNJ, l'inquiétude moyenne est définie à 0. Cet indice et tous les coefficients sont fictifs. L'indice final peut revenir à 100 même si des infractions ont eu lieu auparavant : il mesure une fenêtre récente, alors que le compteur d'infractions est cumulatif.

## Activité pour les étudiants

1. Initialiser **Reference**, graine 42. Identifier agents, états, règles et environnement. Comparer les indicateurs aux pas 0, 100 et 300.
2. Rejouer avec la même graine : la trajectoire doit être identique si tous les réglages restent identiques.
3. Comparer les quatre scénarios avec les mêmes graines de 1 à 10. Examiner les moyennes **et** la dispersion, sans privilégier une seule partie.
4. Passer en **Personnalise** et modifier un facteur : relation, nombre de policiers, communication ou événements.
5. Discuter : quelles différences proviennent directement d'une formule ? Quels effets résultent des déplacements, interruptions, interactions ou événements ? Que faudrait-il observer pour valider ces hypothèses ?

La graine commune facilite les comparaisons mais ne garantit pas des événements identiques : les décisions différentes consomment les tirages dans un ordre différent.

## Comparaison automatique et sauvegarde

Dans **Outils → BehaviorSpace**, lancer **comparaison-scenarios** : 4 scénarios × 10 graines, 300 pas, mesures finales. Les autres paramètres sont fixés dans l'expérience. Les résultats déjà calculés sont dans [output/GTA6_comparaison_scenarios.csv](output/GTA6_comparaison_scenarios.csv).

Pour lancer la même expérience sur ce Mac :

```bash
cd /Users/mamyhaja/These-Rakotobe/Diffusion_SMA/LSV/sims
JAVA_HOME='/Applications/NetLogo 7.0.4/runtime/Contents/Home' \
  '/Applications/NetLogo 7.0.4/netlogo-headless.sh' \
  --model "$PWD/GTA6_SMA_Pedagogique.nlogox" \
  --experiment comparaison-scenarios \
  --table /private/tmp/GTA6_comparaison_scenarios.csv --threads 2
```

**Sauvegarder** exporte le monde dans un fichier choisi. **Reprendre** importe ce fichier, puis **Go** poursuit la simulation. Utiliser le même modèle pour la reprise. Ces boutons utilisent les fonctions natives `export-world` et `import-world` de NetLogo Desktop ; la copie pour navigateur est préparée séparément dans `docs/GTA6_Web.nlogox`.

## Sources et vérification

- [GTA6_SMA.nls](GTA6_SMA.nls) : source du code, intégrée dans le fichier `.nlogox` autonome.
- [scripts/construire_gta6.py](scripts/construire_gta6.py) : régénération du modèle et de son interface ; réutilise les formes de personnages du modèle Amitiés existant, sans le modifier.
- [scripts/VerifierGTA.java](scripts/VerifierGTA.java) : vérification avec le moteur officiel, reproductibilité, valeurs extrêmes, règles ciblées et sauvegarde/reprise.
- [output/GTA6_verification.txt](output/GTA6_verification.txt) : journal de vérification.
- [output/GTA6_apercu.png](output/GTA6_apercu.png) : vue de la ville après 100 pas du scénario Precarite, graine 42.

Après modification du code : `python3 scripts/construire_gta6.py`. Le modèle Amitiés existant reste indépendant.

## Résultats de démonstration — 9 décembre 2026

Exécution réelle avec NetLogo 7.0.4 : 40 simulations de 300 pas. Moyennes sur dix graines ; minimum–maximum entre parenthèses. Les autres paramètres sont ceux de l’expérience intégrée.

| Scénario | Infractions | Interventions | Coopérations | Sécurité finale / 100 |
| --- | ---: | ---: | ---: | ---: |
| Reference | 0.5 (0.0–2.0) | 0.4 (0.0–2.0) | 1.5 (0.0–6.0) | 98.9 (95.5–100.0) |
| Precarite | 4.6 (2.0–6.0) | 2.7 (1.0–5.0) | 10.6 (6.0–19.0) | 100.0 (100.0–100.0) |
| Conflit | 0.9 (0.0–2.0) | 0.6 (0.0–2.0) | 2.3 (0.0–5.0) | 98.3 (93.8–100.0) |
| Surveillance | 1.0 (0.0–2.0) | 0.5 (0.0–2.0) | 0.3 (0.0–2.0) | 97.2 (92.6–100.0) |

La précarité produit ici plus de coopérations **et** plus d’infractions : les agents recherchent des ressources plus tôt. Le scénario de surveillance ne garantit pas une amélioration finale ; la pression initiale modifie aussi les déplacements et le temps passé au refuge. Ces observations décrivent uniquement cette configuration fictive. Une relation initialement faible peut être réparée par la communication ; le modèle n’impose pas un conflit permanent.

Vérifications réussies : quatre scénarios, répétition identique à graine fixée, bornes des états, zéro ressources/PNJ/policiers, événements à 100 %, sauvegarde/reprise avec trajectoire identique, soins, coopération et intervention policière. Le journal est disponible ci-dessus. L’interface a été chargée par le moteur officiel et la vue de la ville contrôlée visuellement ; les dialogues de fichiers sont fournis pour NetLogo Desktop.

Empreinte SHA-256 de la version avec décor utilisée pour la comparaison historique sur 40 simulations :

`f5301c61b01a285a9a2e00b8e7b38b9156794f5bb40c382eb08c1357d6129e8d`


## Décor et pictogrammes — 9 décembre 2026

Le fond original [ville-cotiere.png](assets/gta6/ville-cotiere.png) a été généré avec l’outil intégré **imagegen**. Consigne : « vue aérienne orthographique d’une ville côtière inspirée de GTA6/Vice City, palmiers, bâtiments pastel, rues lisibles et mer à droite ». Le [prompt complet](assets/gta6/PROMPT.txt) est conservé avec l’image.

Les cinq pictogrammes sont des formes natives NetLogo, intégrées au modèle puis estampillées dans le dessin. Aucun agent permanent supplémentaire n’est créé. La couche visuelle utilise `with-local-randomness` : les résultats des 40 simulations sont identiques avant et après ajout du décor.

Pour déplacer la simulation, extraire [GTA6_simulation.zip](output/GTA6_simulation.zip) et ouvrir le modèle en conservant le sous-dossier `assets/gta6`. Sans l’image, le fond coloré de secours et les pictogrammes permettent encore d’exécuter le modèle. Après une modification visuelle, rouvrir le modèle puis cliquer **Setup / Initialiser**.


## Diffusion publique — préparation du 9 décembre 2026

La page [GTA6](docs/gta6.html) propose la simulation dans NetLogo Web et le téléchargement Desktop. Destination prévue après push et déploiement : <https://mamyhaja.github.io/sma-amities/gta6.html>. Cette adresse ne confirme pas à elle seule une publication.

La copie [GTA6_Web.nlogox](docs/GTA6_Web.nlogox) intègre le PNG en base64, charge le dessin avec l’extension `import-a` et emploie une section CDATA pour le code. Cinq repères graphiques immobiles restent au-dessus du décor, sans participer aux décisions ni aux interactions. La couche visuelle reste isolée de la suite aléatoire du modèle.

Les boutons de sauvegarde/reprise de fichiers sont retirés de la copie Web ; le téléchargement Desktop conserve ces fonctions et BehaviorSpace. Le modèle Desktop courant a été conservé tel qu’il était enregistré : scénario Conflit, 100 PNJ, 13 policiers, endurance initiale 55, carburant 35 et événements à 42 %. Les tableaux précédents décrivent le protocole de référence, qui reste fixé explicitement dans BehaviorSpace.

Vérification réelle dans Google Chrome : compilation, Setup avec décor et cinq pictogrammes, puis Go jusqu’à l’arrêt à 300 pas, sans erreur. Voir [le journal Web](output/GTA6_verification_web.txt). Les trajectoires Web et Desktop ne sont pas déclarées identiques : cette copie finale a été validée dans le navigateur.

Après modification du modèle ou du décor : `python3 scripts/preparer_gta6_web.py`, puis publier les fichiers préparés dans `docs/`. La page Amitiés existante comporte un lien vers GTA6.

Références : [hébergement NetLogo Web](https://netlogo-web.org/docs/hosting-sharing), [extension Import-A](https://github.com/NetLogo/ImportA-Extension#import-a).
