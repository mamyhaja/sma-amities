# Quatre scénarios pour explorer la formation d’un réseau d’amis

Support étudiant — modèle `Sims_Amities_Pedagogique.nlogox` (NetLogo 7).

**Objectif :** expliquer comment les règles individuelles des personnages produisent un réseau d’amitiés, puis confronter ses hypothèses aux indicateurs. Les résultats attendus ci-dessous sont des hypothèses à tester, pas des résultats mesurés.

## 1. Comprendre les indicateurs

| Indicateur affiché | Ce qu’il mesure | Question à se poser |
| --- | --- | --- |
| **Amities** | Nombre total de liens d’amitié. Un lien relie deux personnages. | Le réseau contient-il beaucoup de relations ? |
| **Avec des amis (%)** | Pourcentage de personnages ayant au moins un ami. | Les relations touchent-elles toute la population ? |
| **Isoles** | Nombre de personnages sans aucun ami. | Qui reste à l’écart du réseau ? |
| **Amis / personne** | Nombre moyen d’amis : deux fois le nombre de liens, divisé par la population. | Combien d’amis un personnage a-t-il en moyenne ? |
| **Evolution des amities** | Nombre total de liens au fil des jours. | Les relations apparaissent-elles vite, lentement ou par paliers ? |

Les couleurs indiquent les centres d’intérêt : **bleu = sport**, **orange = musique**, **vert = lecture**.

**Deux précautions pour interpréter les indicateurs :**

- Pour une population fixe, **Amities** et **Amis / personne** expriment la même information sous deux formes. De même, **Isoles** et **Avec des amis (%)** sont liés : `Avec des amis (%) = 100 × (population − Isoles) / population`.
- Une moyenne élevée ne signifie pas que chacun a beaucoup d’amis. Un réseau peut contenir de nombreux liens et conserver des personnes isolées. Les compteurs ne mesurent ni les communautés, ni la répartition des liens entre couleurs.

## 2. Protocole commun

Chaque scénario compare **deux conditions A et B**, en ne faisant varier qu’un curseur.

| Curseur | Référence commune |
| --- | ---: |
| `population` | 20 |
| `sociabilite-moyenne` | 35 |
| `bonus-affinite` | 35 |
| `rayon-rencontre` | 2 |
| `attraction-amis` | 30 |

Ces valeurs constituent notre référence de travail : les régler explicitement, même si d’autres valeurs apparaissent à l’ouverture du fichier.

1. Écrire une prédiction avant de lancer chaque scénario.
2. Régler tous les curseurs selon la référence, puis appliquer la valeur A ou B indiquée dans le scénario.
3. Cliquer sur **Initialiser**. Vérifier au jour 0 : 0 amitié, 20 isolés, 0 % avec des amis et 0 ami par personne.
4. Relever les quatre compteurs aux jours **10, 30 et 100**. Pour s’arrêter exactement aux dates, utiliser **Une journee**, ou saisir successivement dans le centre de commandes :

   ```netlogo
   repeat 10 [ go ]
   repeat 20 [ go ]
   repeat 70 [ go ]
   ```

   Relever les indicateurs après chaque commande. Un tick correspond à une journée ; le modèle s’arrête au jour 100.
5. Recommencer **5 fois par condition**, en réinitialisant à chaque fois. Ne pas modifier les curseurs pendant une exécution.
6. Comparer les moyennes et les valeurs minimale et maximale, surtout aux jours 30 et 100. Conserver une capture du réseau et du graphique pour illustrer l’analyse.

**Option pour des comparaisons reproductibles :** après avoir réglé les curseurs, remplacer le clic sur Initialiser par `random-seed 1 setup` dans le centre de commandes. Répéter avec les graines 2 à 5 et utiliser les mêmes graines pour A et B. Le hasard reste présent ; une même graine permet de retrouver une exécution et de partager les conditions initiales entre A et B, mais ne garantit pas des rencontres identiques après modification d’un paramètre.

## 3. Scénario 1 — La sociabilité réduit-elle l’isolement ?

**Question :** une population plus disposée à créer des amitiés intègre-t-elle davantage de personnes ?

| Condition | `sociabilite-moyenne` | Autres curseurs |
| --- | ---: | --- |
| A — Faible sociabilité | 15 | Référence commune |
| B — Forte sociabilité | 70 | Référence commune |

**Hypothèse :** B pourrait produire plus vite des amitiés, un pourcentage plus élevé de personnages avec des amis et moins d’isolés.

**À observer :** suivre d’abord **Isoles** et **Avec des amis (%)**, puis regarder si l’augmentation des amitiés concerne aussi les derniers personnages isolés. Comparer le début de la courbe et son niveau au jour 100.

**Questions aux étudiants :**

- Une forte sociabilité suffit-elle à faire disparaître tous les isolés à chaque répétition ?
- L’écart entre A et B est-il surtout visible au jour 10, au jour 30 ou au jour 100 ?
- Peut-on obtenir davantage de liens sans réduire beaucoup le nombre d’isolés ?

**Clé d’interprétation :** chaque personnage conserve une sociabilité individuelle aléatoire entre 0 et 1. Le curseur multiplie cette valeur pour déterminer une probabilité de création de lien ; il ne donne pas la même probabilité à tous. Le bonus d’affinité reste actif dans les deux conditions.

## 4. Scénario 2 — Les intérêts communs rapprochent-ils les mêmes couleurs ?

**Question :** favoriser les affinités augmente-t-il seulement le nombre d’amitiés, ou change-t-il aussi les partenaires choisis ?

| Condition | `bonus-affinite` | Autres curseurs |
| --- | ---: | --- |
| A — Aucun bonus | 0 | Référence commune |
| B — Fort bonus | 60 | Référence commune |

**Hypothèse :** B pourrait favoriser les liens entre personnages de même couleur et augmenter le nombre total d’amitiés. Des liens entre couleurs différentes restent possibles.

**À observer :** comparer **Amities**, **Amis / personne** et **Isoles**. Examiner les couleurs des deux extrémités des liens, sans confondre proximité sur l’écran et amitié.

**Mesure complémentaire facultative**, à saisir au jour 30 puis au jour 100 dans le centre de commandes :

```netlogo
show count links with [[interet] of end1 = [interet] of end2]
show count links
```

La première valeur compte les liens entre personnages de même intérêt ; la seconde compte tous les liens. Calculer `100 × première valeur / seconde valeur` lorsque le total est supérieur à zéro. Cette proportion n’est pas un indicateur déjà affiché dans l’interface.

**Questions aux étudiants :**

- La proportion de liens de même couleur augmente-t-elle en B ?
- Observe-t-on des liens entre personnages de même couleur même sans bonus ?
- Un réseau plus riche en amitiés est-il nécessairement plus mélangé ?

**Clé d’interprétation :** le bonus s’ajoute à la probabilité lorsqu’une rencontre concerne deux personnages de même intérêt ; la probabilité totale est plafonnée à 100 %. Les intérêts sont attribués au hasard, donc les trois couleurs ne sont pas forcément aussi nombreuses. Comparer A et B sur plusieurs répétitions plutôt que supposer qu’un tiers des liens doit relier des personnages de même couleur.

## 5. Scénario 3 — Faut-il rencontrer plus de monde pour se faire des amis ?

**Question :** élargir le voisinage accessible accélère-t-il la construction du réseau ?

| Condition | `rayon-rencontre` | Autres curseurs |
| --- | ---: | --- |
| A — Rencontres très locales | 0.5 | Référence commune |
| B — Rencontres élargies | 4 | Référence commune |

**Hypothèse :** B pourrait réduire les journées sans partenaire accessible, accélérer l’apparition des liens et diminuer l’isolement.

**À observer :** comparer la progression du graphique, le nombre d’**Amities** au jour 10 et au jour 30, puis les **Isoles** au jour 100. Examiner la dispersion des résultats entre les cinq répétitions.

**Questions aux étudiants :**

- L’élargissement du rayon a-t-il un effet immédiat ou tardif ?
- A peut-elle rattraper B au jour 100 ?
- Doubler un rayon devrait-il doubler le nombre d’amitiés ? Pourquoi cette proportionnalité n’est-elle pas garantie ?

**Clé d’interprétation :** un personnage choisit au maximum un partenaire proche par jour lors de son propre tour. Un grand rayon augmente le choix accessible, mais ne crée pas une amitié avec chaque voisin. Un personnage peut aussi recevoir des liens pendant le tour des autres. La population et la taille du monde restent fixes pour isoler l’effet du rayon.

## 6. Scénario 4 — Retrouver ses amis aide-t-il à élargir son réseau ?

**Question :** se déplacer vers ses amis existants favorise-t-il de nouvelles relations ou limite-t-il l’exploration ?

| Condition | `attraction-amis` | Autres curseurs |
| --- | ---: | --- |
| A — Déplacements sans attraction vers les amis | 0 | Référence commune |
| B — Forte attraction vers les amis | 80 | Référence commune |

**Hypothèses concurrentes :** B pourrait rapprocher des personnages et favoriser de nouvelles rencontres autour d’amis communs. Elle pourrait aussi limiter l’exploration et concentrer les relations dans certaines parties du réseau. Le sens de l’effet doit être établi par les observations.

**À observer :** comparer **Amities** et **Isoles** ensemble, puis la forme de la courbe entre les jours 30 et 100. Regarder si des rassemblements spatiaux apparaissent et si tous les personnages en bénéficient.

**Questions aux étudiants :**

- B crée-t-elle plus de liens tout en laissant autant, voire davantage, de personnes isolées ?
- Des personnages proches sur l’écran sont-ils nécessairement tous amis ?
- Si B et A donnent des résultats similaires, est-ce vrai pour toutes les répétitions et tous les jours relevés ?

**Clé d’interprétation :** l’attraction agit uniquement sur les déplacements des personnages ayant déjà des amis. Elle ne modifie pas directement la probabilité de créer un lien. Au départ, personne n’a d’ami : son effet ne peut apparaître qu’après les premières relations. Les amitiés ne disparaissent jamais dans ce modèle ; une courbe qui plafonne indique un ralentissement des créations, pas une perte d’amis.

## 7. Tableau de relevé à compléter

Dupliquer ce tableau pour chaque scénario et chaque répétition.

**Scénario :** … — **Répétition / graine :** …

| Condition | Jour | Amities | Avec des amis (%) | Isoles | Amis / personne |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 10 | | | | |
| A | 30 | | | | |
| A | 100 | | | | |
| B | 10 | | | | |
| B | 30 | | | | |
| B | 100 | | | | |

Pour le scénario 2, ajouter si souhaité une colonne « liens de même intérêt (%) ».

## 8. Restitution attendue

Pour chaque scénario, produire un court paragraphe comprenant :

1. La prédiction initiale et le seul paramètre modifié.
2. Une comparaison chiffrée A/B, avec les moyennes et l’étendue des cinq répétitions à une même date.
3. Une explication reliant la règle individuelle aux changements du réseau.
4. Une limite de la conclusion : hasard, durée de 100 jours, indicateur insuffisant ou absence de données réelles.

**Question de synthèse :** parmi la sociabilité, les affinités, le rayon de rencontre et l’attraction vers les amis, quel réglage semble le plus efficace pour réduire l’isolement dans les conditions testées ? Est-ce aussi celui qui produit le plus d’amitiés ? Justifier avec les relevés.

Les observations décrivent le fonctionnement de ce modèle pédagogique. Elles ne suffisent pas à établir une loi sur les relations humaines réelles.
