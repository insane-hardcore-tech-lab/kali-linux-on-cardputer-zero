#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Stream-verify local release files against a standard SHA256SUMS manifest.

Usage: python verify_release.py /path/to/SHA256SUMS
Files must be siblings of the manifest. Never writes or downloads files.
"""
import argparse
import hashlib
from pathlib import Path
import re
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    args = parser.parse_args()
    manifest = args.manifest.resolve()
    try:
        entries = []
        for line in manifest.read_text(encoding='utf-8-sig').splitlines():
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            match = re.fullmatch(r'([0-9a-fA-F]{64}) [ *](.+)', line)
            if not match:
                raise ValueError('Invalid SHA-256 manifest line')
            expected, name = match.groups()
            if name in ('.', '..') or any(c in name for c in '/\\:'):
                raise ValueError('Only sibling filenames are supported')
            target = manifest.parent / name
            if target.is_symlink() or target.resolve().parent != manifest.parent:
                raise ValueError('File escapes the manifest directory')
            entries.append((expected.lower(), name, target))
        if not entries:
            raise ValueError('No checksum entries found')
        failed = False
        for expected, name, target in entries:
            try:
                digest = hashlib.sha256()
                with target.open('rb') as stream:
                    for chunk in iter(lambda: stream.read(1024*1024), b''):
                        digest.update(chunk)
                ok = digest.hexdigest() == expected
                print(('OK: ' if ok else 'MISMATCH: ')+name)
                failed |= not ok
            except OSError as exc:
                print('ERROR: '+name+': '+str(exc), file=sys.stderr)
                failed = True
        return 1 if failed else 0
    except (OSError, UnicodeError, ValueError) as exc:
        print('ERROR: '+str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
