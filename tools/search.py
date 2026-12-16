"""Compare a live Europe PMC search with the frozen screen. Never write on refresh."""
import html
import json
import re
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
API = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'


def normalize(response):
    """Only bibliographic fields. Keep the source namespace even for numeric IDs."""
    hits = response['resultList']['result']
    if response['hitCount'] != len(hits):
        raise ValueError('Incomplete result set. Review pagination before updating the screen.')
    records = {}
    for item in hits:
        key = f"{item['source']}:{item['id']}"
        if key in records:
            raise ValueError(f'Duplicate source ID {key}')
        records[key] = dict(title=re.sub('</?i>', '', html.unescape(item['title'])),
                            year=int(item['pubYear']), doi=item.get('doi','').lower())
    return dict(query=response['request']['queryString'], count=len(hits), records=records)


def candidates(atlas, snapshot):
    """Merge by normalized DOI, falling back to source ID for missing DOIs."""
    records = {}
    for work in atlas['works']:
        if set(atlas['seeds']).intersection(work['refs']):
            key = (work['doi'] or '').lower().removeprefix('https://doi.org/') or work['id']
            if key in records:
                raise ValueError(f'Duplicate atlas DOI {key}')
            records[key] = [work['id'], '']
    for source, item in snapshot['records'].items():
        key = item['doi'] or source
        row = records.setdefault(key, ['', ''])
        if row[1]:
            raise ValueError(f'Duplicate Europe PMC DOI {key}')
        row[1] = source
    return records


if __name__ == '__main__':
    frozen = json.loads((ROOT/'evidence/search.json').read_text())
    url = API+'?query='+quote(frozen['query'], safe='')+'&format=json&pageSize=100'
    print(url)
    with urlopen(url, timeout=90) as response:
        live = normalize(json.load(response))
    if live['query'] != frozen['query']:
        raise ValueError('Query changed')
    old, new = frozen['records'], live['records']
    print('Added', sorted(new.keys()-old.keys()))
    print('Removed', sorted(old.keys()-new.keys()))
    print('Metadata changed', sorted(k for k in new.keys() & old.keys() if old[k]!=new[k]))
