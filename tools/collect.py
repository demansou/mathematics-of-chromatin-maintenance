"""Opt-in network refresh. Review all differences before accepting a new snapshot."""
from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

seeds = ['W2292591922', 'W2623322007']
extra = ['10.1111/acel.70070', '10.1371/journal.pone.0161096',
         '10.1111/j.2517-6161.1951.tb00088.x', '10.1371/journal.pone.0221457']


def query(rule):
    params = dict(filter=rule, select='id,title,doi,publication_year,referenced_works',
                  per_page=100, cursor='*')
    while params['cursor']:
        url = 'https://api.openalex.org/works?' + urlencode(params)
        with urlopen(url, timeout=60) as f:
            data = json.load(f)
        for w in data['results']:
            yield dict(id=w['id'].split('/')[-1], year=w['publication_year'],
                       title=w['title'], doi=w['doi'],
                       refs=sorted(set(r.split('/')[-1] for r in w['referenced_works'])))
        params['cursor'] = data['meta']['next_cursor'] if data['results'] else None


def collect():
    roots = list(query('openalex:' + '|'.join(seeds)))
    assert len(roots) == 2
    refs = sorted(set().union(*(w['refs'] for w in roots)))
    works = {w['id']: w for w in roots}
    for rule in ['cites:'+'|'.join(seeds), 'doi:'+'|'.join(extra)] + [
            'openalex:'+'|'.join(refs[i:i+40]) for i in range(0,len(refs),40)]:
        works.update({w['id']:w for w in query(rule)})
    assert all(any((w['doi'] or '').lower().endswith(d) for w in works.values()) for d in extra)
    return dict(retrieved=datetime.now(timezone.utc).date().isoformat(),
                source='OpenAlex', seeds=seeds, works=[works[k] for k in sorted(works)])


if __name__ == '__main__':
    Path('atlas/works.json').write_text(json.dumps(collect(), ensure_ascii=False, indent=1)+'\n')
