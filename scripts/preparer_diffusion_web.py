"""Prépare une copie Web avec le décor PNG intégré, sans changer l'original."""
from pathlib import Path
import base64
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
source = (root / 'Sims_Amities_Pedagogique.nlogox').read_text()
image = base64.b64encode((root / 'fig-sims-1.png').read_bytes()).decode('ascii')
chunks = '\n'.join('    "' + image[i:i+8000] + '"' for i in range(0, len(image), 8000))
helper = '''
; Le décor est intégré au modèle pour éviter un fichier externe sur le Web.
to dessiner-decor-integre
  let decor bitmap:from-base64 decor-base64
  let largeur round (world-width * patch-size)
  let hauteur round (world-height * patch-size)
  let facteur min (list (largeur / bitmap:width decor) (hauteur / bitmap:height decor))
  let largeur-image max (list 1 (round (bitmap:width decor * facteur)))
  let hauteur-image max (list 1 (round (bitmap:height decor * facteur)))
  bitmap:copy-to-drawing (bitmap:scaled decor largeur-image hauteur-image)
    ((largeur - largeur-image) / 2) ((hauteur - hauteur-image) / 2)
end

to-report decor-base64
  report reduce [[a b] -> word a b] (list
''' + chunks + '\n  )\nend\n'
code = ET.fromstring(source).find('code').text
assert code.count('import-drawing "fig-sims-1.png"') == 1
web_code = 'extensions [bitmap]\n\n' + code.replace('import-drawing "fig-sims-1.png"', 'dessiner-decor-integre') + helper
result = re.sub(r'<code><!\[CDATA\[.*?\]\]></code>', lambda _: '<code><![CDATA[' + web_code + ']]></code>', source, count=1, flags=re.S)
destination = root / 'docs' / 'Sims_Amities_Web.nlogox'
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(result)
# Vérifie que le décor intégré est identique à la source.
assert base64.b64decode(''.join(re.findall(r'"([A-Za-z0-9+/=]+)"', chunks))) == (root / 'fig-sims-1.png').read_bytes()
assert ET.fromstring(result).find('widgets') is not None
print(f'Copie préparée : {destination} ({destination.stat().st_size} octets)')
