; SIMS SOCIAL : emergence d'un reseau d'amitie
; Modele pedagogique original inspire des jeux de simulation de vie.
; Un tick represente une journee fictive.

turtles-own [interet sociabilite]
globals [nouvelles-amities]

to setup
  clear-all
  ask patches [ set pcolor 9.7 ]
  import-drawing "fig-sims-1.png"
  create-turtles population [
    setxy random-xcor random-ycor
    set size 1.4
    set shape "person"
    set interet random 3
    set sociabilite random-float 1
    if interet = 0 [ set color blue ]
    if interet = 1 [ set color orange ]
    if interet = 2 [ set color green ]
  ]
  set nouvelles-amities 0
  reset-ticks
end

to go
  if ticks >= 100 [ stop ]
  set nouvelles-amities 0
  ask turtles [
    ; L'agent peut rechercher ses amis existants.
    ifelse (any? link-neighbors and random-float 100 < attraction-amis) [
      let ami one-of link-neighbors
      if distance ami > 0 [ face ami ]
      fd 0.8
    ] [
      rt (random 91 - random 91)
      fd 0.8
    ]
    ; Une rencontre peut se transformer en amitie.
    let rencontres other turtles in-radius rayon-rencontre
    if any? rencontres [
      let partenaire one-of rencontres
      if not link-neighbor? partenaire [
        let chance sociabilite-moyenne * sociabilite
        if interet = [interet] of partenaire [
          set chance chance + bonus-affinite
        ]
        set chance min (list 100 chance)
        if random-float 100 < chance [
          create-link-with partenaire [
            set color gray
            set thickness 0.16
          ]
          set nouvelles-amities nouvelles-amities + 1
        ]
      ]
    ]
  ]
  tick
end

to-report individus-isoles
  report count turtles with [not any? link-neighbors]
end

to-report pourcentage-avec-amis
  if not any? turtles [ report 0 ]
  report 100 * count turtles with [any? link-neighbors] / count turtles
end

to-report moyenne-amis
  if not any? turtles [ report 0 ]
  report (2 * count links) / count turtles
end

@#$#@#$#@
GRAPHICS-WINDOW
245
10
763
529
-1
-1
12.75
1
10
1
1
1
0
1
1
1
-20
20
-20
20
1
1
1
ticks
5.0

BUTTON
10
10
117
44
Initialiser
setup
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

BUTTON
125
10
233
44
Demarrer / Pause
go
T
1
T
OBSERVER
NIL
NIL
NIL
NIL
0

BUTTON
10
51
233
84
Une journee
go
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
0

SLIDER
10
105
232
138
population
population
10
100
40
5
1
NIL
HORIZONTAL

SLIDER
10
143
232
176
sociabilite-moyenne
sociabilite-moyenne
0
100
30
5
1
%
HORIZONTAL

SLIDER
10
181
232
214
bonus-affinite
bonus-affinite
0
100
15
5
1
%
HORIZONTAL

SLIDER
10
219
232
252
rayon-rencontre
rayon-rencontre
0.5
6
2.5
0.5
1
NIL
HORIZONTAL

SLIDER
10
257
232
290
attraction-amis
attraction-amis
0
100
10
5
1
%
HORIZONTAL

MONITOR
10
310
112
355
Amities
count links
0
1
11

MONITOR
125
310
232
355
Isoles
individus-isoles
0
1
11

MONITOR
10
364
112
409
Avec des amis (%)
pourcentage-avec-amis
1
1
11

MONITOR
125
364
232
409
Amis / personne
moyenne-amis
1
1
11

PLOT
10
422
232
583
Evolution des amities
Jours
Nombre
0.0
100.0
0.0
100.0
true
false
"" ""
PENS
"Amities" 1.0 0 -16777216 true "" "plot count links"

TEXTBOX
248
537
764
585
Bleu = sport  |  Orange = musique  |  Vert = lecture  |  Trait = amitie
12
0.0
1

@#$#@#$#@
## OBJECTIF
Comprendre comment des amities et des groupes informels peuvent emerger sans chef ni plan central, uniquement par les rencontres et les affinites des personnages.

Modele pedagogique original inspire de la simulation de vie. Il ne reproduit pas le code ni les mecanismes internes des Sims.

## MODE D'EMPLOI
Le reglage initial cree 40 personnages sans aucune relation. Un tick represente un jour.

1. Cliquer sur Initialiser.
2. Cliquer sur Demarrer / Pause.
3. Observer les lignes (amities) et les compteurs.
4. Modifier les curseurs pendant la simulation pour observer leur effet. Le curseur population necessite une nouvelle initialisation.

## REGLES DES AGENTS
- Chaque personnage possede un centre d'interet (sport, musique ou lecture) et une sociabilite individuelle comprise entre 0 et 1.
- Chaque jour, il se deplace aleatoirement ou se dirige vers un ami selon attraction-amis.
- Il choisit au hasard une personne assez proche (rayon-rencontre).
- Si elle n'est pas deja son amie, une amitie est creee suivant une probabilite egale a sociabilite-moyenne x sociabilite + bonus-affinite si leurs centres d'interet sont identiques (probabilite plafonnee a 100 %).
- Les amities persistent dans cette premiere version.

## EXPERIMENTATIONS
A : sociabilite-moyenne = 15, bonus-affinite = 0.
B : sociabilite-moyenne = 15, bonus-affinite = 60.
C : sociabilite-moyenne = 70, bonus-affinite = 0.
Pour chaque scenario : Initialiser, simuler 100 jours, comparer nombre d'amities, personnes isolees et amis par personne. Refaire plusieurs fois car le modele est aleatoire.

## POINT DE VIGILANCE
Les lignes montrent des relations, et non necessairement des groupes distincts : pour analyser formellement des communautes, il faudrait calculer les composantes connexes ou appliquer une methode de detection des communautes. Aucune conclusion empirique sur les relations humaines ne peut etre tiree sans donnees et validation.


## COMPARAISON AVEC ANTS
Dans Ants, les fourmis deposent des pheromones qui favorisent de nouveaux passages ; des pistes collectives emergent. Ici, les personnages creent des amities qui favorisent de nouvelles rencontres ; un reseau social emerge. Les mecanismes sont differents, mais illustrent tous deux une organisation collective issue de regles individuelles simples.

## OBSERVER LE JOUR 30
Initialiser puis utiliser Une journee 30 fois, ou saisir repeat 30 [ go ] dans le centre de commandes. Comparer les personnages initialement isoles au reseau obtenu. Des groupes distincts ne sont pas garantis a chaque execution.
@#$#@#$#@
default
true
0
Polygon -7500403 true true 150 5 40 250 150 205 260 250

circle
false
0
Circle -7500403 true true 0 0 300

person
false
0
Circle -7500403 true true 110 5 80
Polygon -7500403 true true 105 90 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285 180 195 195 90
Rectangle -7500403 true true 127 79 172 94
Polygon -7500403 true true 195 90 240 150 225 180 165 105
Polygon -7500403 true true 105 90 60 150 75 180 135 105
@#$#@#$#@
NetLogo 6.4.0
@#$#@#$#@
setup
repeat 20 [ go ]
@#$#@#$#@

@#$#@#$#@

@#$#@#$#@

@#$#@#$#@
default
0.0
-0.2 0 0.0 1.0
0.0 1 1.0 0.0
0.2 0 0.0 1.0
link direction
true
0
Line -7500403 true 150 150 90 180
Line -7500403 true 150 150 210 180
@#$#@#$#@

@#$#@#$#@

