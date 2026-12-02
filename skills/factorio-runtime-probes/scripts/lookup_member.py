#!/usr/bin/env python3
"""Read one member from Factorio runtime JSON format 6; never run game code."""
import argparse
import json
from pathlib import Path
import sys


def lookup(doc, class_name, member):
    if (doc.get('application'), doc.get('stage'), doc.get('api_version')) != ('factorio', 'runtime', 6):
        raise ValueError('Expected Factorio runtime JSON format 6')
    if not isinstance(doc.get('application_version'), str):
        raise ValueError('Missing application_version')
    classes = {c['name']: c for c in doc['classes']}
    visited = set()
    name = class_name
    while name:
        if name in visited:
            raise ValueError('Cyclic class inheritance')
        visited.add(name)
        cls = classes[name]
        for kind in ('attributes', 'methods'):
            for entry in cls.get(kind, []):
                if entry['name'] == member:
                    return {'application_version': doc['application_version'],
                            'api_version': doc['api_version'], 'requested_class': class_name,
                            'declared_class': name, 'kind': kind, 'member': entry}
        name = cls.get('parent')
    raise ValueError('Member not found in class or inherited classes')


def render(record, max_bytes):
    # Complete selected entry, not a silently clipped contract. Refuse oversize.
    text = json.dumps(record, ensure_ascii=False, indent=2) + '\n'
    if len(text.encode('utf-8')) > max_bytes:
        raise ValueError('Selected entry exceeds output budget; increase --max-bytes explicitly')
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runtime_api', type=Path)
    parser.add_argument('class_name')
    parser.add_argument('member')
    parser.add_argument('--max-bytes', type=int, default=12000)
    args = parser.parse_args()
    try:
        record = lookup(json.loads(args.runtime_api.read_text(encoding='utf-8')),
                        args.class_name, args.member)
        print(render(record, args.max_bytes), end='')
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'Lookup failed: {error}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
