# SMA Amitiés — Objectif et problématique

## 1. Présentation

**SMA Amitiés** est une simulation pédagogique développée avec NetLogo. Un système multi-agents (SMA) représente plusieurs entités, appelées agents, qui agissent dans un environnement partagé et interagissent selon des règles définies.

Dans cette simulation, les agents sont des personnages représentés par des silhouettes humaines. Ils se déplacent, rencontrent d’autres personnages et peuvent créer des liens d’amitié. Chaque personnage possède un centre d’intérêt et une sociabilité individuelle. Au départ, aucun lien n’existe ; le réseau se construit pendant la simulation.

Le modèle permet d’étudier le passage des comportements individuels à une organisation collective : **l’émergence d’un réseau d’amitiés**.

## 2. Objectif général

**Comprendre comment des interactions locales entre des individus peuvent faire émerger un réseau d’amitiés, sans organisation centrale ni réseau prédéfini.**

Il s’agit de relier les règles appliquées par chaque personnage aux résultats observés à l’échelle de la population : nombre de relations, présence de personnes isolées et vitesse de formation du réseau.

## 3. Problématique

> Comment un réseau d’amitiés se construit-il à partir des déplacements et des rencontres de personnages ayant des sociabilités et des centres d’intérêt différents, et dans quelles conditions ce réseau réduit-il l’isolement ?

Cette problématique se décline en quatre questions :

1. **Sociabilité :** une plus grande disposition à créer des relations permet-elle d’intégrer davantage de personnages au réseau ?
2. **Affinités :** partager un centre d’intérêt favorise-t-il les liens entre personnages semblables ?
3. **Possibilités de rencontre :** élargir le voisinage accessible accélère-t-il la formation des amitiés ?
4. **Relations existantes :** se rapprocher de ses amis aide-t-il à rencontrer de nouvelles personnes ou limite-t-il l’exploration ?

Une question traverse l’ensemble de ces expériences : **avoir davantage d’amitiés dans une population signifie-t-il que moins de personnes restent isolées ?**

## 4. Objectifs pédagogiques

À l’issue de l’activité, les étudiants doivent être capables de :

- Identifier les agents, leurs caractéristiques, leur environnement et leurs interactions.
- Expliquer comment des règles individuelles produisent un résultat collectif.
- Distinguer une règle programmée, une hypothèse et un résultat observé.
- Construire une comparaison en ne modifiant qu’un paramètre à la fois.
- Interpréter les indicateurs du réseau et repérer ce qu’ils ne permettent pas de conclure.
- Répéter une expérience pour tenir compte du hasard.
- Discuter les simplifications et les limites d’une simulation sociale.

## 5. Comment fonctionne le modèle ?

### Les agents et l’environnement

| Élément | Représentation dans la simulation |
| --- | --- |
| Agent | Un personnage qui se déplace et peut créer des amitiés. |
| Centre d’intérêt | Sport (bleu), musique (orange) ou lecture (vert), attribué au hasard. |
| Sociabilité individuelle | Valeur aléatoire entre 0 et 1, conservée pendant l’exécution. |
| Environnement | Espace en deux dimensions dont les bords se rejoignent : sortir d’un côté fait réapparaître de l’autre. |
| Relation | Lien d’amitié réciproque et persistant entre deux personnages. |
| Temps | Un tick représente une journée fictive ; une exécution dure au maximum 100 jours. |

Le fond illustré sert de décor : il ne définit ni obstacles ni lieux de rencontre particuliers.

### Les règles individuelles

À chaque journée, chaque personnage :

1. Se déplace en s’orientant soit vers un ami existant, selon le réglage d’attraction, soit selon une variation aléatoire de sa direction.
2. Recherche les autres personnages situés dans son rayon de rencontre et, s’il en trouve, en choisit un au hasard.
3. Si ce partenaire n’est pas déjà un ami, peut créer un lien avec lui selon une probabilité liée à sa sociabilité et à leur éventuel intérêt commun.

La probabilité utilisée lors du tour du personnage est :

```text
chance (%) = sociabilite-moyenne × sociabilité individuelle
             + bonus-affinite si les deux intérêts sont identiques
```

Cette probabilité est plafonnée à 100 %. Le curseur `sociabilite-moyenne` règle donc un facteur commun ; il ne donne pas une probabilité identique à tous les personnages. Le partenaire n’a pas de décision d’acceptation distincte dans ce modèle.

Les liens créés sont conservés. Ils peuvent ensuite influencer les déplacements et donc les rencontres futures : les interactions passées contribuent à transformer les conditions des interactions suivantes.

### Pourquoi parler d’émergence ?

Aucune règle ne demande de construire un réseau précis, de donner le même nombre d’amis à chacun ou de former des groupes de couleurs. Le programme définit les comportements et les possibilités d’interaction ; la configuration finale du réseau résulte de leur répétition et du hasard.

Des regroupements peuvent apparaître, mais des communautés distinctes ne sont pas garanties à chaque exécution.

## 6. Relier la problématique aux indicateurs

| Dimension étudiée | Indicateur | Interprétation et précaution |
| --- | --- | --- |
| Quantité de relations | **Amities** | Nombre total de liens ; ne renseigne pas à lui seul sur leur répartition. |
| Participation au réseau | **Avec des amis (%)** | Part de la population ayant au moins un ami ; ne mesure pas le nombre d’amis de chacun. |
| Isolement | **Isoles** | Nombre de personnages sans aucun ami. |
| Nombre moyen d’amis | **Amis / personne** | Moyenne pouvant masquer des écarts entre personnages. |
| Dynamique du réseau | **Evolution des amities** | Permet de repérer une croissance rapide, lente ou un plateau. |

Pour une population fixe, certains indicateurs sont liés :

```text
Amis / personne = 2 × Amities / population
Avec des amis (%) = 100 × (population − Isoles) / population
```

Il faut donc examiner ensemble la **quantité de liens** et la **présence d’isolés**, plutôt que considérer les quatre compteurs comme quatre mesures indépendantes.

Par exemple, dans une population de 20 personnages, 10 amitiés peuvent former 10 paires et ne laisser aucun isolé. Ces mêmes 10 amitiés peuvent aussi relier entièrement un groupe de 5 personnages et laisser les 15 autres isolés. Dans les deux cas, la moyenne est de 1 ami par personne : la moyenne seule ne décrit pas l’intégration de la population. Cet exemple est une illustration mathématique, pas un résultat de simulation.

Les liens entre couleurs et la présence de communautés nécessitent une observation ou des mesures complémentaires ; les compteurs affichés ne les quantifient pas directement.

## 7. Démarche proposée aux étudiants

Les quatre expériences détaillées dans [Scénarios étudiants](SCENARIOS_ETUDIANTS.md) permettent d’explorer la problématique.

Pour chacune :

1. Formuler une hypothèse sur l’effet du paramètre étudié.
2. Comparer deux conditions en gardant les autres paramètres identiques.
3. Relever les indicateurs aux jours 10, 30 et 100.
4. Répéter chaque condition cinq fois.
5. Comparer les résultats et leur variabilité.
6. Expliquer les observations à partir des règles des agents, puis discuter les limites de cette explication.

**Production attendue :** une courte analyse argumentée avec les réglages utilisés, un tableau de résultats, une illustration du réseau et une réponse à la question : « Quel paramètre réduit le plus l’isolement dans nos expériences, et produit-il aussi le plus d’amitiés ? »

## 8. Portée et limites

Cette simulation est un outil pour apprendre à raisonner sur les systèmes multi-agents. Elle simplifie fortement les relations sociales : trois centres d’intérêt, une sociabilité fixe, des rencontres locales et une création probabiliste des liens. Elle ne représente ni les conflits, ni les ruptures, ni les changements d’intérêt ou la diversité des contextes sociaux.

Comme les amitiés ne disparaissent jamais et que la population reste fixe pendant une exécution, le nombre de liens ne peut pas diminuer et le nombre d’isolés ne peut pas augmenter. Ces propriétés résultent des règles choisies ; elles ne constituent pas une découverte sur les sociétés humaines.

Les conclusions portent sur le modèle et les conditions expérimentées. Une interprétation concernant des populations réelles demanderait des données et une validation spécifiques.

## 9. Formulation courte pour présenter l’activité

> Cette activité vise à comprendre comment un réseau d’amitiés peut émerger des interactions entre des personnages autonomes. En faisant varier la sociabilité, les affinités, le rayon de rencontre et l’attraction vers les amis, les étudiants étudient la formation des relations et la persistance de l’isolement. Ils confrontent leurs hypothèses aux indicateurs de la simulation et apprennent à distinguer le fonctionnement d’un modèle des comportements sociaux réels.
