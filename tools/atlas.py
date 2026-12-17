"""Build a single static document from reviewed local inputs."""
import json
import math
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text())


def graph():
    data = read('atlas/works.json')
    works = {w['id']:w for w in data['works']}
    # The topic screen supplies a comparison without a reference list.
    key = 'MED:34103504'
    paper = read('evidence/search.json')['records'][key]
    doi = 'https://doi.org/' + paper['doi']
    if any((w['doi'] or '').lower() == doi for w in works.values()):
        raise ValueError('Reconcile satellite cell identifiers before updating the atlas')
    works[key] = dict(id=key, title=paper['title'], year=paper['year'], doi=doi, refs=[])
    refs = {i:set(w['refs']) for i,w in works.items()}
    for i,w in works.items():
        w['size'] = len(refs[i])
        w['out'] = sorted(refs[i] & works.keys())
        w['incoming'] = sorted(k for k,r in refs.items() if i in r)
        del w['refs']
        w['rank'] = {}
        for seed in data['seeds']:
            n = len(refs[i] & refs[seed])
            den = len(refs[i])*len(refs[seed])
            w['rank'][seed] = [n,n/math.sqrt(den) if den else None]
    data.update(works=works, claims=read('evidence/claims.json'),
                transfers=read('atlas/transfer.json'))
    return data


def render():
    payload = json.dumps(graph(),ensure_ascii=False).replace('<',r'\u003c')
    return Path('atlas/template.html').read_text().replace('__DATA__',payload)


if __name__ == '__main__':
    Path('atlas/index.html').write_text(render())
