"""Narrow interface to the pinned BMAD ticket store. Run from the repo root."""
import json
import subprocess
import sys
from pathlib import Path

import yaml


def ticket(root, action, *args):
    return json.loads(subprocess.check_output([
        sys.executable, '-B', 'tools/bmad/tickets.py', '--no-workspace',
        '--project-root', '.', action, root, *args]))


def check(base):
    covered = set()
    changed = set()
    if base:
        changed.update(subprocess.check_output(
            ['git', 'diff', '--no-renames', '--name-only', '-z', base, '--']
        ).decode().split('\0')[:-1])
        changed.update(subprocess.check_output(
            ['git','ls-files','-oz','--exclude-standard']).decode().split('\0')[:-1])
    for name in ['repository', 'research']:
        root = Path('_bmad-output/initiative-' + name)
        board = ticket(root, 'status')
        trace = ticket(root, 'trace')
        if board.get('problems') or not trace['clean']:
            sys.exit(str(board.get('problems') or trace))
        for item in board['tickets']:
            print(name, item['ref'], item['state'], item['title'])
            if item['status'] not in ['in-review', 'done']:
                continue
            info = ticket(root, 'find', item['ref'])
            plan = Path(info['plan']).resolve().relative_to(Path.cwd())
            _, meta, body = plan.read_text().split('---\n', 2)
            files = yaml.safe_load(meta)['files']
            if not files or not body.partition('## Evidence\n')[2].strip():
                sys.exit(f'Missing scope or evidence for {plan}')
            if str(plan) in changed:
                covered.update(files)
                covered.add(str(plan))
    if changed - covered:
        sys.exit('Outside reviewed plans: ' + str(sorted(changed - covered)))


def change(action, key, *args):
    name, ref = key.split(':')
    root = '_bmad-output/initiative-' + name
    info = ticket(root, 'find', ref)
    if action == 'start':
        if not args or not any(t['ref'] == ref for t in ticket(root, 'next')['ready_to_start']):
            sys.exit('Supply paths for a ready ticket')
        plan = Path(ticket(root, 'mark', ref, 'in-progress')['plan'])
        _, meta, _ = plan.read_text().split('---\n', 2)
        fields = yaml.safe_load(meta)
        fields.update(files=sorted(set(args)), covers=info['covers'])
        fields.update({k: info[k] for k in ('okrs','invariants','context')})
        plan.write_text('---\n' + yaml.safe_dump(fields, sort_keys=False) +
                        '---\n\n## Plan\n\n' + info['description'] +
                        '\n\n## Acceptance\n\n' + info['verify'] + '\n')
    elif action == 'review' and info['status'] == 'in-progress' and ' '.join(args).strip():
        with open(info['plan'], 'a') as f:
            f.write('\n## Evidence\n\n' + ' '.join(args) + '\n')
        ticket(root, 'mark', ref, 'in-review')
    else:
        sys.exit('Use start ID PATH... or review ID EVIDENCE')


if __name__ == '__main__':
    if sys.argv[1] in ['check', 'board']:
        check(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        change(*sys.argv[1:])
