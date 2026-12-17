#!/usr/bin/env python3
"""Read one member from Factorio runtime JSON format 6; never run game code."""
import argparse
import json
from pathlib import Path
import sys


KINDS = {'attribute': 'attributes', 'method': 'methods', 'operator': 'operators'}


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Duplicate JSON key')
    return obj


def reject_constant(_):
    raise ValueError('Invalid JSON number')


def named_entries(entries):
    if not isinstance(entries, list):
        raise ValueError('Expected a list of named entries')
    result = {}
    for entry in entries:
        name = entry.get('name') if isinstance(entry, dict) else None
        if not isinstance(name, str) or not name.strip() or name in result:
            raise ValueError('Missing or duplicate entry name')
        result[name] = entry
    return result


def lookup(doc, class_name, member, kind=None):
    if not isinstance(doc, dict) or (doc.get('application'), doc.get('stage'),
                                     doc.get('api_version')) != ('factorio', 'runtime', 6):
        raise ValueError('Expected Factorio runtime JSON format 6')
    version = doc.get('application_version')
    if not isinstance(version, str) or not version.strip():
        raise ValueError('Missing application_version')
    classes = named_entries(doc.get('classes'))
    # Keep ordinary member lookup independent of operators such as inventory[index].
    kinds = ('attributes', 'methods') if kind is None else (KINDS[kind],)
    visited = set()
    name = class_name
    found = None
    while name is not None:
        if not isinstance(name, str) or not name:
            raise ValueError('Invalid class name')
        if name in visited:
            raise ValueError('Cyclic class inheritance')
        visited.add(name)
        cls = classes[name]
        for category in kinds:
            entries = named_entries(cls.get(category, []))
            if member in entries and found is None:
                found = {'application_version': version, 'api_version': doc['api_version'],
                         'requested_class': class_name, 'declared_class': name,
                         'kind': category, 'member': entries[member]}
        # Even a direct hit is invalid if the rest of the ancestry is broken.
        name = cls.get('parent')
    if found is None:
        raise ValueError('Member not found; check class, release and --kind')
    return found


def render(record, max_bytes):
    # Complete selected entry, not a silently clipped contract. Refuse oversize.
    text = json.dumps(record, ensure_ascii=False, allow_nan=False, indent=2) + '\n'
    if len(text.encode('utf-8')) > max_bytes:
        raise ValueError('Selected entry exceeds output budget; increase --max-bytes explicitly')
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runtime_api', type=Path)
    parser.add_argument('class_name')
    parser.add_argument('member')
    parser.add_argument('--kind', choices=KINDS, help='default: attributes and methods only')
    parser.add_argument('--max-bytes', type=int, default=12000)
    args = parser.parse_args()
    try:
        doc = json.loads(args.runtime_api.read_text(encoding='utf-8'),
                         object_pairs_hook=unique_object, parse_constant=reject_constant)
        record = lookup(doc, args.class_name, args.member, args.kind)
        output = render(record, args.max_bytes).encode('utf-8')
    except (OSError, KeyError, TypeError, RecursionError, UnicodeError, json.JSONDecodeError) as error:
        print(f'Lookup failed: {type(error).__name__}; check file, class and format', file=sys.stderr)
        return 2
    except ValueError as error:
        print(f'Lookup failed: {str(error)[:120]}', file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output)
    return 0


if __name__ == '__main__':
    sys.exit(main())
