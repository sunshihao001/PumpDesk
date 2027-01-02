#!/usr/bin/env python3
"""Read-only lookup of the local research corpus. No network, no native tool grants."""
import argparse
import collections
import hashlib
import json
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[1] / 'docs' / 'knowledge' / 'local'


def safe_path(root, relative):
    p = (root / relative).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError('corpus path escapes root')
    return p


def rows(root):
    records = [json.loads(s) for s in (root / 'manifest.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
    if len({r['id'] for r in records}) != len(records):
        raise ValueError('duplicate corpus ID')
    return records


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def emit(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=DEFAULT_ROOT)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('status')
    sub.add_parser('verify')
    search = sub.add_parser('search')
    search.add_argument('terms', nargs='+')
    search.add_argument('--limit', type=int, choices=range(1, 51), default=10)
    search.add_argument('--group', help='restrict to an exact group (see status)')
    read = sub.add_parser('read')
    read.add_argument('id')
    read.add_argument('--offset', type=int, default=0)
    read.add_argument('--length', type=int, default=12000)
    args = p.parse_args()
    root = args.root.resolve()
    try:
        data = rows(root)
        if args.command == 'status':
            emit({'root': str(root), 'count': len(data), 'groups': dict(collections.Counter(r['group'] for r in data)), 'scope': 'locally indexed corpus; not a claim that all historical chats were recovered'})
        elif args.command == 'verify':
            records = data + json.loads((root / 'archives.json').read_text(encoding='utf-8'))
            errors = []
            for r in records:
                path = safe_path(root, r['path'])
                if not path.is_file() or digest(path) != r['sha256']:
                    errors.append(r['path'])
            emit({'indexed_records': len(data), 'checked_files': len(records), 'ok': not errors, 'errors': errors})
            return int(bool(errors))
        elif args.command == 'read':
            if args.offset < 0 or not 1 <= args.length <= 40000:
                raise ValueError('invalid offset or length')
            r = next((r for r in data if r['id'] == args.id), None)
            if r is None:
                raise ValueError('unknown corpus ID')
            path = safe_path(root, r['path'])
            if digest(path) != r['sha256']:
                raise ValueError('source hash mismatch')
            text = path.read_text(encoding='utf-8', errors='replace')
            end = min(len(text), args.offset + args.length)
            emit({'record': r, 'offset': args.offset, 'next_offset': end if end < len(text) else None, 'total_chars': len(text), 'text': text[args.offset:end]})
        else:
            terms = list(dict.fromkeys(t.strip().casefold() for t in args.terms if t.strip()))
            if not terms:
                raise ValueError('empty search')
            hits = []
            for r in data:
                if args.group and r['group'] != args.group:
                    continue
                raw = safe_path(root, r['path']).read_text(encoding='utf-8', errors='replace')
                body = raw.casefold()
                title = (r['title'] + ' ' + r['id']).casefold()
                matched = [t for t in terms if t in body or t in title]
                if not matched:
                    continue
                score = 20 * len(matched) + 14 * sum(t in title for t in matched) + sum(min(body.count(t), 6) for t in matched)
                locations = [body.find(t) for t in matched if t in body]
                offset = max(0, min(locations) - 100) if locations else 0
                hits.append((score, r['id'], r, matched, offset, raw[offset:offset+300]))
            hits.sort(key=lambda x: (-x[0], x[1]))
            chosen, seen = [], set()
            for score, _, r, matched, offset, excerpt in hits:
                if r['sha256'] in seen:
                    continue
                seen.add(r['sha256'])
                chosen.append({'id': r['id'], 'title': r['title'], 'group': r['group'], 'path': r['path'], 'matched': matched, 'offset': offset, 'excerpt': excerpt, 'score': score})
                if len(chosen) >= args.limit:
                    break
            emit({'method': 'deterministic lexical search, not semantic authority or a verdict', 'terms': terms, 'matching_records': len(hits), 'results': chosen})
    except (OSError, ValueError, KeyError) as exc:
        p.exit(2, f'knowledge unavailable: {exc}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
