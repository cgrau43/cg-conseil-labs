"""Offline publication scan: paths and risk classes only, never matched values."""
from pathlib import Path
import argparse
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {'.git', '__pycache__', '.venv'}
# Public brand destinations expected in this repository.
ALLOWED_URLS = {
    'https://cg-conseil.com',
    'https://www.cg-conseil.com',
    'https://www.linkedin.com/company/cg-conseil-infra',
    'https://www.linkedin.com/in/christian-grau-07234818',
    'https://creativecommons.org/licenses/by-nc/4.0/',
    'https://creativecommons.org/licenses/by-nc/4.0/legalcode',
}
# Binary files reviewed by a human, pinned to their exact content.
REVIEWED_BINARIES = {
    'exemples/exemple-compte-rendu-pra.pdf':
        '00490ec28456112dd15420cfada9627efb173f56730f968f6524f1e44dfcb257',
    'exemples/exemple-compte-rendu-pra.png':
        'f220b904c9063916346b7b2d00b88d0eae8bb93a8bf8335049f320994237eda0',
}
PATTERNS = {
    'ADDRESS_IPV4': r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])',
    'ADDRESS_IPV6_OR_WWPN': r'(?<!\w)(?:[0-9a-fA-F]{1,4}:){3,}[0-9a-fA-F:]+',
    'PRIVATE_KEY': r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
    'AUTH_VALUE': r'(?i)\b(?:Bearer|Basic)\s+[A-Za-z0-9+/_.=-]{16,}',
    'LOCAL_USER_PATH': r'/(?:home|Users)/[^\s/]+',
    'URL_REVIEW': r'https?://[^\s<>\])\'"]+',
    'ASSIGNED_CREDENTIAL': r'''(?im)^\s*["']?(?:\w*_)?(?:password|passwd|client_secret|access_token|refresh_token|api_key|secret)["']?\s*[:=]\s*["'][^"'\n]+["']''',
}


def risks(text, private_terms=()):
    found = set()
    for kind, pattern in PATTERNS.items():
        matches = re.findall(pattern, text)
        if not matches:
            continue
        if kind == 'URL_REVIEW':
            if any(m.rstrip('.,);') not in ALLOWED_URLS for m in matches):
                found.add(kind)
            continue
        found.add(kind)
    if any(re.search(r'(?<!\w)' + re.escape(term) + r'(?!\w)', text, re.I)
           if len(term) <= 4 else term.casefold() in text.casefold()
           for term in private_terms if term):
        found.add('PRIVATE_TERM')
    return sorted(found)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--deny-list', type=Path, help='Private terms file outside this repository')
    args = parser.parse_args()
    terms = []
    if args.deny_list:
        path = args.deny_list.resolve()
        if path.is_relative_to(ROOT):
            print('FAIL PRIVATE_LIST_INSIDE_REPOSITORY')
            return 1
        try:
            terms = path.read_text(encoding='utf-8').splitlines()
        except (OSError, UnicodeError):
            print('FAIL PRIVATE_LIST_UNAVAILABLE')
            return 1
    failed = False
    count = 0
    for path in sorted(ROOT.rglob('*')):
        if any(part in IGNORED for part in path.relative_to(ROOT).parts):
            continue
        if path.is_dir() and not path.is_symlink():
            continue
        relative = path.relative_to(ROOT).as_posix()
        count += 1
        if path.is_symlink():
            findings = ['SYMLINK_REVIEW']
        else:
            try:
                text = path.read_text(encoding='utf-8')
                findings = risks(text, terms)
                # A confidential filename is itself a disclosure; do not echo it.
                if risks(relative, terms):
                    relative = '[REDACTED_PATH]'
                    findings.append('FILENAME_REVIEW')
            except UnicodeError:
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                reviewed = REVIEWED_BINARIES.get(relative) == digest
                findings = [] if reviewed else ['UNREADABLE_OR_BINARY']
            except OSError:
                findings = ['UNREADABLE_OR_BINARY']
        for kind in findings:
            print(f'FAIL {relative}: {kind}')
            failed = True
    if not failed:
        print(f'PASS {count} files; no detected pattern')
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
