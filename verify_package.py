"""Verify all listed package files, including original source hashes; stdlib only."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).absolute().parent
EXPECTED = {
    'memory_mcp.py': '380749735c5eba04c56b9d9eff99aed5fd93c1e79879a0d4b2cdcaa94a0b0599',
    'memory_mcp_v030_rc1.py': 'aca07f65dbfd4fe3946fc4006505812241c2fb1d187b59ee0ec3ab02cd690a2b',
}

def main():
    seen = set()
    for line in (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        rel = Path(name)
        if rel.is_absolute() or '..' in rel.parts or name in seen:
            raise SystemExit(f'Invalid manifest entry: {name}')
        seen.add(name)
        path = ROOT / rel
        if not path.is_file():
            raise SystemExit(f'Missing: {name}')
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected or (name in EXPECTED and actual != EXPECTED[name]):
            raise SystemExit(f'Hash mismatch: {name}')
    if not EXPECTED.keys() <= seen:
        raise SystemExit('Original source files absent from manifest')
    print(f'PACKAGE SHA-256 PASS: {len(seen)} listed files; original source hashes PASS')
    print('Manifest verification detects changes, not authenticity of an unsigned archive.')

if __name__ == '__main__':
    main()
