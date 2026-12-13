#!/usr/bin/env python3
"""Gera public/icones.js com os ícones Tabler (traço) que o Painel usa.

Os SVG vêm do repositório OpenDesign (github.com/AndrExAgris/OpenDesign), clonado ao lado deste:
    python3 ferramentas/gerar_icones.py [pasta-do-OpenDesign]
Para usar um ícone novo, acrescente o nome em NOMES e rode de novo.
"""
import json
import re
import sys
from pathlib import Path

NOMES = [
    'layout-dashboard', 'server', 'tool', 'bookmarks', 'settings', 'arrow-left', 'cpu', 'network',
    'database', 'memory', 'search', 'photo', 'alert-circle', 'alert-triangle', 'cloud-off', 'code', 'external-link',
]

raiz = Path(__file__).resolve().parent.parent
od = Path(sys.argv[1]) if len(sys.argv) > 1 else raiz.parent / 'OpenDesign'
pasta = od / 'icones' / 'tabler' / 'outline'
icones = {}
for nome in NOMES:
    svg = (pasta / f'{nome}.svg').read_text()
    corpo = re.search(r'>\s*(.*)</svg>', svg, re.S).group(1)
    elementos = re.findall(r'<(?:path|circle|rect|line|polyline|polygon|ellipse)\b[^>]*/>', corpo)
    elementos = [re.sub(r'\s+', ' ', e).replace(' />', '/>') for e in elementos if 'stroke="none"' not in e]
    icones[nome] = ''.join(elementos)

linhas = ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v)}' for k, v in icones.items())
(raiz / 'public' / 'icones.js').write_text(f"""'use strict';
/* Gerado por ferramentas/gerar_icones.py: ícones Tabler (MIT) copiados do repositório OpenDesign.
   Não edite à mão. <svg class="icone" data-i="nome"></svg> é preenchido sozinho; no código, use svgIcone(nome). */
const ICO = {{
{linhas}
}};

function svgIcone(nome) {{
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('class', 'icone');
  preencherIcone(svg, nome);
  return svg;
}}

function preencherIcone(svg, nome) {{
  svg.setAttribute('viewBox', '0 0 24 24');
  svg.setAttribute('fill', 'none');
  svg.setAttribute('stroke', 'currentColor');
  svg.setAttribute('stroke-width', '2');
  svg.setAttribute('stroke-linecap', 'round');
  svg.setAttribute('stroke-linejoin', 'round');
  svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = ICO[nome] || '';
}}

document.addEventListener('DOMContentLoaded', () => {{
  document.querySelectorAll('svg[data-i]').forEach((svg) => preencherIcone(svg, svg.dataset.i));
}});
""")
print(f'public/icones.js: {len(icones)} ícones')
