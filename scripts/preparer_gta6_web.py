#!/usr/bin/env python3
"""Copie Web autonome : decor integre et fonctions de fichiers Desktop retirees."""
from pathlib import Path
import base64
import re
import shutil
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
model=ET.parse(ROOT/'GTA6_SMA_Pedagogique.nlogox')
code=model.getroot().find('code')
s=code.text
old='''  if file-exists? "assets/gta6/ville-cotiere.png" [
    import-drawing "assets/gta6/ville-cotiere.png"
  ]'''
assert s.count(old)==1
s=s.replace(old,'  dessiner-fond-web')
s=s.replace('breed [policiers policier]', 'breed [policiers policier]\nbreed [reperes-visuels repere-visuel]')
# Dans le navigateur, l'image arrive apres les estampilles. Les reperes restent
# donc des objets graphiques au-dessus du dessin, sans comportement ni interaction.
a=s.index('  create-turtles 1 [',s.index('to dessiner-decor'))
b=s.index('\n  ]',a)+len('\n  ]')
s=s[:a]+'''  ajouter-repere -14 -14 violet "site-planque"
  ajouter-repere 10 12 (green + 1) "site-soins"
  ajouter-repere -12 12 yellow "site-station"
  ajouter-repere 12 -12 cyan "site-travail"
  ajouter-repere 0 0 orange "site-garage"'''+s[b:]
s+='''

to ajouter-repere [x y teinte symbole]
  create-reperes-visuels 1 [
    setxy x y set heading 0 set size 4.2
    set color teinte set shape symbole
  ]
end
'''

for procedure in ['sauvegarder','reprendre']:
    s,n=re.subn(r'(?m)^to '+procedure+r'\n.*?^end\n', '',s, count=1,flags=re.S|re.M)
    assert n==1
image=(ROOT/'assets/gta6/ville-cotiere.png').read_bytes()
encoded=base64.b64encode(image).decode('ascii')
chunks='\n'.join('    "'+encoded[i:i+8000]+'"' for i in range(0,len(encoded),8000))
s='extensions [import-a]\n\n'+s+'''

; NetLogo Web : decor integre, aucun acces au systeme de fichiers.
to dessiner-fond-web
  import-a:drawing fond-web-base64
end

to-report fond-web-base64
  report reduce [[a b] -> word a b] (list
'''+chunks+'\n  )\nend\n'
code.text=s
widgets=model.getroot().find('widgets')
for button in list(widgets.findall('button')):
    if button.text in ['sauvegarder','reprendre']:widgets.remove(button)
for view in widgets.findall('view'):view.set('frameRate','5')
info=model.getroot().find('info')
info.text=info.text.replace('La durée par défaut est 300 pas. Sauvegarder/Reprendre utilise export-world/import-world.', 'La durée par défaut est 300 pas. Cette copie Web intègre le décor.\nPour sauvegarder/reprendre un monde ou utiliser BehaviorSpace, télécharger la version Desktop.')
info.text=info.text.replace('Garder assets/gta6/ville-cotiere.png à côté du modèle, avec son arborescence.\nSans ce fichier, le modèle utilise le fond coloré de secours et les mêmes pictogrammes.', 'Le décor est intégré au fichier Web et ne nécessite aucune image séparée.')
info.text=info.text.replace('BehaviorSpace : ouvrir Outils > BehaviorSpace et sélectionner comparaison-scenarios.', 'Dans la version Desktop : ouvrir Outils > BehaviorSpace et sélectionner comparaison-scenarios.')
assert not re.search(r'\b(file-exists\?|import-drawing|user-file|user-new-file|export-world|import-world)\b',s)
ET.indent(model,space='  ')
destination=ROOT/'docs/GTA6_Web.nlogox'
xml=ET.tostring(model.getroot(),encoding='unicode')
# Le chargeur NetLogo Web attend le code brut dans une section CDATA.
xml=re.sub(r'<code>.*?</code>',lambda _: '<code><![CDATA['+s+']]></code>',xml,count=1,flags=re.S)
destination.write_text('<?xml version="1.0" encoding="utf-8"?>\n'+xml)
assert ET.parse(destination).getroot().find('code').text==s
assert base64.b64decode(encoded)==image
shutil.copyfile(ROOT/'output/GTA6_apercu.png',ROOT/'docs/gta6-apercu.png')
shutil.copyfile(ROOT/'output/GTA6_simulation.zip',ROOT/'docs/GTA6_simulation.zip')
print(f'Copie Web autonome : {destination.stat().st_size} octets')
