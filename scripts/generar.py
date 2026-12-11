#!/usr/bin/env python3
"""Genera el buscador local de forma determinista o comprueba su consistencia."""
import argparse
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
MARK = '@@FUENTES_JSON@@'
HOSTS = {
    'archivogeneral.carm.es',
    'www.archivo.diputacionalicante.es',
    'censoarchivos.cultura.gob.es',
}


def render(root=ROOT):
    rows = json.loads((root / 'fuentes.json').read_text(encoding='utf-8'))
    if not isinstance(rows, list):
        raise ValueError('fuentes.json debe contener una lista de registros')
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get('url'), str):
            raise ValueError('Cada registro debe incluir una URL oficial')
        url = urlsplit(row['url'])
        if url.scheme != 'https' or url.netloc not in HOSTS:
            raise ValueError('URL fuera de los archivos oficiales del piloto')
    template = (root / 'buscador.html.in').read_text(encoding='utf-8')
    if template.count(MARK) != 1:
        raise ValueError('La plantilla debe contener exactamente un marcador de datos')
    # Evita, entre otros casos, que un valor de datos pueda cerrar el bloque JSON.
    embedded = json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    return template.replace(MARK, embedded).encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='No escribe; falla si index.html no coincide')
    args = parser.parse_args()
    dest = ROOT / 'index.html'
    try:
        expected = render()
        if args.check:
            if not dest.is_file() or dest.read_bytes() != expected:
                print('index.html no coincide. Ejecuta python3 scripts/generar.py.', file=sys.stderr)
                return 1
        else:
            dest.write_bytes(expected)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
