from pathlib import Path
from urllib.parse import urlparse
import subprocess
from atlas import read, graph, render
from model import scenarios
from proofs import names


def check():
    data = graph()
    works = data['works']
    original = read('atlas/works.json')['works']
    assert len(works) == len(original) + 1
    assert set(works) == {w['id'] for w in original} | {'MED:34103504'}
    assert all(urlparse(w['doi']).scheme=='https' and urlparse(w['doi']).hostname=='doi.org'
               for w in works.values() if w['doi'])
    assert all(a in works and b in works and a!=b and k and m and limit
               for a,b,k,m,limit in data['transfers'])
    ids = set()
    for c in data['claims']:
        assert c['work'] in works and c['id'] not in ids
        assert all(c[k] for k in 'locator finding type limit'.split())
        ids.add(c['id'])
    hypotheses = read('hypotheses/register.json')
    assert [h['id'] for h in hypotheses]==[f'H{i}' for i in range(1,8)]
    theorems = set(names())
    for h in hypotheses:
        assert all(h[k] for k in ('title priority confidence motivation sources model assumptions '
                                  'alternative prediction falsifier available missing theorems').split())
        assert set(h['sources']) <= ids and set(h['theorems']) <= theorems
    html = render()
    assert Path('atlas/index.html').read_text()==html
    subprocess.run(['node','--check'],input=html.split('<script>')[1].split('</script>')[0],text=True,check=True)
    explorer = Path('growth/index.html').read_text()
    subprocess.run(['node','--check'],input=explorer.split('<script>')[1].split('</script>')[0],text=True,check=True)
    for name,s in scenarios().items():
        assert Path('evidence',name).read_text()==s
    print(len(works),'works,',len(ids),'claims,',len(hypotheses),'hypotheses. Regeneration matched.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Do not run verification with optimization enabled')
    check()
