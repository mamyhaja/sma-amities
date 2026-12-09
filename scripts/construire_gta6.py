#!/usr/bin/env python3
"""Construit un modèle NetLogo 7 autonome à partir du code GTA6_SMA.nls."""
from pathlib import Path
import copy
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
template = ET.parse(ROOT / 'Sims_Amities_Pedagogique.nlogox').getroot()
m = ET.Element('model', version='NetLogo 7.0.4', snapToGrid='true')
ET.SubElement(m, 'code').text = (ROOT / 'GTA6_SMA.nls').read_text()
w = ET.SubElement(m, 'widgets')

def widget(tag, x, y, width, height, text=None, **attrs):
    e = ET.SubElement(w, tag, {k: str(v) for k,v in dict(x=x,y=y,width=width,height=height,**attrs).items()})
    e.text = text
    return e

widget('view', 510, 10, 535, 535, minPxcor=-20, maxPxcor=20,
       minPycor=-20,maxPycor=20,patchSize=13,wrappingAllowedX='false',
       wrappingAllowedY='false',frameRate=5,showTickCounter='true',
       tickCounterLabel='Pas',fontSize=10,updateMode=1)
for label,cmd,x,y,width,forever,disabled in [
    ('Setup / Initialiser','setup',10,10,155,False,False),
    ('Go / Pause','go',175,10,145,True,True),
    ('Un pas','go',330,10,160,False,True),
    ('Sauvegarder','sauvegarder',10,650,230,False,True),
    ('Reprendre','reprendre',260,650,230,False,False)]:
    widget('button',x,y,width,34,cmd,display=label,forever=str(forever).lower(),
           disableUntilTicks=str(disabled).lower(),kind='Observer',sizeVersion=0)
c = widget('chooser',10,55,480,45,display='scenario',variable='scenario',current=0)
# NetLogo XML chooser choices are typed strings.
for value in ['Reference','Precarite','Conflit','Surveillance','Personnalise']:
    ET.SubElement(c,'choice',type='string',value=value)
sliders = [
 ('nombre-pnj',0,200,100,10),('nombre-policiers',0,20,8,1),
 ('argent-initial',0,3000,1000,50),('relation-initiale',0,100,60,5),
 ('sante-initiale',0,100,80,5),('endurance-initiale',0,100,70,5),
 ('planque-initiale',0,100,40,5),('carburant-initial',0,100,75,5),
 ('pression-initiale',0,100,20,5),('communication-rate',0,100,15,1),
 ('event-probability',0,100,3,1),('graine',1,1000,42,1),
 ('duree',50,1000,300,50)]
for i,(name,lo,hi,value,step) in enumerate(sliders):
    col,row= i%2,i//2
    widget('slider',10+col*250,115+row*48,230,38,display=name,variable=name,
           min=lo,max=hi,default=value,step=step,direction='Horizontal',sizeVersion=0)
widget('note',10,462,480,175,
       'ANALOGIE FICTIVE — GTA 6 / SMA\nOrange : Jason ; rose : Lucia ; gris : PNJ ; bleu : police.\nLieux : planque, soins, station, travail, garage.\nChoisir un scénario puis Setup. Personnalise conserve vos trois réglages.\nLes réglages initiaux et la graine exigent Setup. Durée, communication et événements agissent en direct.\nUn pas = un temps abstrait ; aucun objectif de victoire.',
       fontSize=12,markdown='false',textColorLight=-16777216,textColorDark=-1,backgroundLight=0,backgroundDark=0)
widget('note',510,615,535,75,
       'REPERES : pompe = station ; croix = soins ; maison = planque.\nGarage = voiture ; mallette = travail.\nIllustration originale inspiree de GTA6 : les icones indiquent les lieux actifs.',
       fontSize=12,markdown='false',textColorLight=-16777216,textColorDark=-1,backgroundLight=0,backgroundDark=0)
monitors=[('Infractions','infractions'),('Interventions','interventions'),
 ('Cooperations','cooperations'),('Securite / 100','securite-ville'),
 ('Relation / 100','relationship-strength'),('Planque / 100','house-condition'),
 ('Argent du duo','sum [money] of protagonistes'),('Epargne du duo','sum [savings] of protagonistes'),
 ('Sante moyenne','mean [health] of protagonistes'),('Energie moyenne','mean [energy] of protagonistes'),
 ('Pression moyenne','mean [police-pressure] of protagonistes'),('Evenements','evenements')]
for i,(label,reporter) in enumerate(monitors):
    widget('monitor',1060+(i%2)*155,10+(i//2)*60,145,50,reporter,
           display=label,precision=1,fontSize=11,sizeVersion=0)
for i,name in enumerate(['Jason','Lucia']):
    widget('monitor',510+i*270,555,265,50,f'[action] of protagoniste {i}',
           display=f'{name} : action',precision=0,fontSize=11,sizeVersion=0)

def plot(x,y,title,pens):
    p=widget('plot',x,y,305,220,display=title,xMin=0,xMax=300,yMin=0,yMax=100,
             autoPlotX='true',autoPlotY='true',legend='true',xAxis='Pas',yAxis='Indice',sizeVersion=0)
    ET.SubElement(p,'setup'); ET.SubElement(p,'update')
    for title,color,expr in pens:
        pen=ET.SubElement(p,'pen',display=title,color=str(color),interval='1.0',mode='0',legend='true')
        ET.SubElement(pen,'setup'); ET.SubElement(pen,'update').text='plot '+expr
plot(1060,380,'Etats du systeme',[
    ('Relation',-2064490,'relationship-strength'),('Securite',-10899396,'securite-ville'),
    ('Pression',-13345367,'mean [police-pressure] of protagonistes')])
plot(1060,615,'Interactions cumulees',[
    ('Infractions',-2674135,'infractions'),('Cooperations',-10899396,'cooperations'),
    ('Interventions',-13345367,'interventions')])
ET.SubElement(m,'info').text='''## OBJECTIF
Analogie pédagogique fictive inspirée de GTA 6. Deux agents autonomes, Jason et Lucia,
interagissent avec des citoyens et des policiers dans une ville abstraite.
Aucune affirmation sur les mécaniques ou l'architecture du jeu commercial.

## UTILISATION
Choisir un scénario, cliquer Setup puis Go. Un pas avance une seule fois.
Setup remet le monde et les compteurs à zéro. Les scénarios Reference, Precarite,
Conflit et Surveillance imposent les trois paramètres du tableau pédagogique.
Choisir Personnalise pour conserver les valeurs saisies. Argent initial par protagoniste.
La graine contrôle les tirages : mêmes paramètres et même graine reproduisent le trajet.
La durée par défaut est 300 pas. Sauvegarder/Reprendre utilise export-world/import-world.

## REGLES SI... ALORS... (PAR PRIORITE)
Santé < 35 : soins ; énergie < 25 ou concentration < 20 : repos ; pression > 70 : refuge ;
carburant < 20 : station ; véhicule < 30 : garage ; relation < 40 : communiquer ;
argent < 200 : chercher des ressources ; planque < 35 : entretien si argent >= 40 ;
argent > 800 : épargner ; sinon communiquer avec une probabilité réglable ou explorer.
Le repos continue jusqu’à énergie >= 85 et concentration >= 80.
Une seule action principale par agent et par pas. Certains déplacements exigent plusieurs pas.
Les agents marchent si le véhicule ne peut plus rouler. Soins minimaux gratuits.
Les événements touchent chaque protagoniste avec event-probability % par pas.

## INTERACTIONS
Les frais de vie retirent 3 unités par protagoniste et par pas.
Le travail rapporte 35 unités ; deux partenaires proches peuvent recevoir un bonus de 15 chacun,
avec une probabilité égale à la relation / 100. Une action risquée rapporte 60 unités,
augmente la pression et produit une alerte de 8 pas. Des témoins proches augmentent la pression.
Le choix travail/action risquée est tiré une fois par recherche de travail, puis
le trajet est conservé même après une interruption pour un besoin prioritaire.
Les policiers poursuivent les alertes actives et interviennent à moins de 1,5 patch (amende de 50).
Les citoyens proches d'une alerte s'éloignent et leur inquiétude augmente.
Le fond est une illustration originale de ville côtière inspirée de GTA6.
Garder assets/gta6/ville-cotiere.png à côté du modèle, avec son arborescence.
Sans ce fichier, le modèle utilise le fond coloré de secours et les mêmes pictogrammes.
Les icônes identifient les lieux ; leurs zones logiques ont un rayon de 2 patches.
Routes et bâtiments illustrés sont décoratifs ; la mer logique reste évitée.
Le monde est borné : les agents tournent au bord et évitent la mer. Le trait rose est la relation du duo.

## INDICATEURS ET HYPOTHESES
Sécurité = max(0, min(100, 100 - 3 * infractions des 30 derniers pas - inquiétude moyenne / 2)).
Cet indice conventionnel mesure des effets propres au modèle ; ce n'est pas une statistique réelle.
Risque (%) = borne(10 + (200 - min(200, argent))/5 + (100 - relation)/5
                     - pression/4 - concentration/10).
Le lien entre pauvreté et risque est donc une hypothèse programmée, pas une découverte.
Les seuils, gains, coûts et probabilités sont fictifs. L'épargne est protégée mais non retirable.
Le carburant et l'état du véhicule appartiennent à chaque protagoniste ; aucun véhicule séparé.

## EXPERIMENTER
BehaviorSpace : ouvrir Outils > BehaviorSpace et sélectionner comparaison-scenarios.
Quatre scénarios, dix graines identiques par scénario, 300 pas, mesures finales.
Conserver les autres paramètres identiques et comparer dispersion et moyennes.
Voir README_GTA6.md pour le protocole et les limites.
'''
for tag in ['turtleShapes','linkShapes']:
    m.append(copy.deepcopy(template.find(tag)))
# Pictogrammes natifs NetLogo, colores et estampilles dans le dessin.
# Aucun agent permanent ni nouveau tirage aleatoire dans la simulation.
shapes = m.find('turtleShapes')
# Les couleurs des formes XML NetLogo 7 sont encodees en RGBA.
WHITE, DARK = '-1', str(0x111827FF)
def primitive(shape, tag, **attrs):
    return ET.SubElement(shape, tag, {k:str(v) for k,v in attrs.items()})
def rectangle(shape, x1, y1, x2, y2, color=WHITE):
    primitive(shape,'rectangle',startX=x1,startY=y1,endX=x2,endY=y2,
              color=color,filled='true',marked='false')
def polygon(shape, points, color=WHITE):
    item=primitive(shape,'polygon',color=color,filled='true',marked='false')
    for x,y in points: primitive(item,'point',x=x,y=y)
def circle(shape,x,y,d,color=WHITE,marked='false'):
    primitive(shape,'circle',x=x,y=y,diameter=d,color=color,filled='true',marked=marked)
for name in ['planque','soins','station','travail','garage']:
    shape=ET.SubElement(shapes,'shape',name='site-'+name,rotatable='false',editableColorIndex='0')
    circle(shape,5,5,290,DARK)
    circle(shape,17,17,266,WHITE,'true')
    circle(shape,30,30,240,DARK)
    if name == 'planque':
        polygon(shape,[(60,140),(150,60),(240,140)])
        rectangle(shape,85,135,215,235)
        rectangle(shape,135,175,165,235,DARK)
        rectangle(shape,100,155,122,180,DARK)
    elif name == 'soins':
        rectangle(shape,125,65,175,235)
        rectangle(shape,65,125,235,175)
    elif name == 'station':
        rectangle(shape,80,65,175,235)
        rectangle(shape,95,85,160,130,DARK)
        rectangle(shape,70,230,190,245)
        polygon(shape,[(175,100),(210,100),(232,130),(232,215),(218,230),(199,230),(189,215),(189,165),(203,165),(203,212),(218,212),(218,137),(204,118),(175,118)])
    elif name == 'travail':
        rectangle(shape,110,75,190,105)
        rectangle(shape,125,88,175,106,DARK)
        rectangle(shape,65,105,235,225)
        rectangle(shape,65,150,235,163,DARK)
        rectangle(shape,140,142,160,175)
    else:
        polygon(shape,[(57,125),(150,60),(243,125),(233,140),(150,85),(67,140)])
        rectangle(shape,78,130,222,230)
        rectangle(shape,98,145,202,230,DARK)
        polygon(shape,[(110,185),(122,160),(178,160),(190,185),(197,190),(197,215),(103,215),(103,190)])
        rectangle(shape,125,168,175,184,DARK)
        circle(shape,113,193,10,DARK); circle(shape,177,193,10,DARK)

exps=ET.SubElement(m,'experiments')
e=ET.SubElement(exps,'experiment',name='comparaison-scenarios',repetitions='1',sequentialRunOrder='true',runMetricsEveryStep='false',timeLimit='300')
ET.SubElement(e,'setup').text='setup'; ET.SubElement(e,'go').text='go'
metrics=ET.SubElement(e,'metrics')
for metric in ['infractions','interventions','cooperations','communications','securite-ville',
               'relationship-strength','sum [money + savings] of protagonistes',
               'mean [health] of protagonistes','mean [police-pressure] of protagonistes']:
    ET.SubElement(metrics,'metric').text=metric
values={'scenario':['"Reference"','"Precarite"','"Conflit"','"Surveillance"'],
        'graine':list(range(1,11)),'nombre-pnj':[100],'nombre-policiers':[8],
        'sante-initiale':[80],'endurance-initiale':[70],'planque-initiale':[40],
        'carburant-initial':[75],'communication-rate':[15],'event-probability':[3],'duree':[300]}
constants=ET.SubElement(e,'constants')
for name,vs in values.items():
    v=ET.SubElement(constants,'enumeratedValueSet',variable=name)
    for value in vs: ET.SubElement(v,'value',value=str(value))
ET.SubElement(m,'previewCommands').text='setup\nrepeat 30 [ go ]'
ET.indent(m,space='  ')
ET.ElementTree(m).write(ROOT/'GTA6_SMA_Pedagogique.nlogox',encoding='utf-8',xml_declaration=True)
print('GTA6_SMA_Pedagogique.nlogox construit')
