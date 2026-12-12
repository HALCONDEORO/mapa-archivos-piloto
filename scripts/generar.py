#!/usr/bin/env python3
"""Genera el buscador local de forma determinista o comprueba su consistencia."""
import argparse
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
MARK = '@@FUENTES_JSON@@'
TERRITORY_MARK = '@@COBERTURA_JSON@@'
HOSTS = {
    'archivogeneral.carm.es',
    'www.archivo.diputacionalicante.es',
    'censoarchivos.cultura.gob.es',
    'archivos.castillalamancha.es',
    'www.juntadeandalucia.es',
    'pares.cultura.gob.es',
    'internet.ahdv-geah.org',
    'artxiboa.mendezmende.org',
    'agn.navarra.es',
    'iglesianavarra.org',
    'aheb.albadoc.com',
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
        if row.get('estado_enlace') == 'aviso_certificado':
            if row.get('alternativa_url') not in {
                    'https://censoarchivos.cultura.gob.es/CensoGuia/fondoDetail.htm?id=607501',
                    'https://www.diputacionalicante.es/areas/archivo-diputacion/'} or not row.get('alternativa_etiqueta'):
                raise ValueError('Alternativa oficial no aprobada para el aviso de certificado')
    territorial = json.loads((root / 'territorios-ine.json').read_text(encoding='utf-8'))
    expected_codes = {f'{n:02}' for n in range(1, 53)}
    if set(territorial['territorios']) != expected_codes:
        raise ValueError('La relación territorial debe contener los 52 códigos INE')
    counts = dict.fromkeys(territorial['territorios'], 0)
    for row in rows:
        code, municipality = row.get('codigo_territorio'), row.get('ine')
        if code not in counts:
            raise ValueError('Código territorial INE inválido')
        if municipality and (not isinstance(municipality, str) or len(municipality) != 5
                             or not municipality.isascii() or not municipality.isdigit()
                             or municipality[:2] != code):
            raise ValueError('Código municipal INE incompatible con el territorio')
        counts[code] += 1
    coverage = [dict(codigo=k, territorio=v, fichas=counts[k],
                     estado='Muestra parcial' if counts[k] else 'Sin fichas en este corte')
                for k, v in territorial['territorios'].items()]
    template = (root / 'buscador.html.in').read_text(encoding='utf-8')
    if template.count(MARK) != 1 or template.count(TERRITORY_MARK) != 1:
        raise ValueError('La plantilla debe contener exactamente un marcador de datos')
    # Evita, entre otros casos, que un valor de datos pueda cerrar el bloque JSON.
    embedded = json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    coverage_json = json.dumps(coverage, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    return template.replace(MARK, embedded).replace(TERRITORY_MARK, coverage_json).encode('utf-8')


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
