"""Compile and check the dependencies of the complete public theorem list."""
import re
import subprocess
from pathlib import Path


def names():
    source = Path('lean/Chromatin.lean').read_text()
    if re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',source):
        raise ValueError('Forbidden declaration or proof shortcut')
    actual = re.findall(r'^theorem (\w+)',source,re.M)
    listed = re.findall(r'^#print axioms Chromatin\.(\w+)$',Path('lean/Audit.lean').read_text(),re.M)
    if len(set(actual)) < 24 or actual != listed or len(actual)!=len(set(actual)):
        raise ValueError('Incomplete audit manifest')
    return actual


def audit(report, expected):
    seen = []
    for line in report.splitlines():
        m = re.fullmatch(r"'Chromatin\.(\w+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",line)
        if not m or (m[2] and set(m[2].split(', ')) - {'Classical.choice','propext','Quot.sound'}):
            raise ValueError(line)
        seen.append(m[1])
    if seen != expected:
        raise ValueError('Audit output mismatch')


if __name__ == '__main__':
    expected = names()
    subprocess.run(['lake','build'],cwd='lean',check=True)
    report = subprocess.check_output(['lake','env','lean','Audit.lean'],cwd='lean',text=True)
    print(report,end='')
    audit(report,expected)
    print(len(expected),'theorems audited')
