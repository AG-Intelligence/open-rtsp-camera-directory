"""Validate the public data shape without network or dependencies."""
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit


def validate(data):
    assert len(data) >= 25
    assert len({b['id'] for b in data}) == len(data)
    for b in data:
        assert urlsplit(b['source']).scheme == 'https'
        assert b['checked'] and b['sampleModel'] and b['note']
        assert 1 <= b['port'] <= 65535
        assert b['protocol'] in ('rtsp', 'rtsps')
        for key in ('main', 'sub', 'nvrMain', 'nvrSub'):
            assert b['paths'][key] is None or b['paths'][key].startswith('/')
    return len(data)


if __name__ == '__main__':
    folder = Path(__file__).parent
    receipt = json.loads((folder/'provenance.json').read_text(encoding='utf-8'))
    actual = hashlib.sha256((folder/'cameras.json').read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    assert actual == receipt['source_sha256'], 'Canonical camera data hash mismatch'
    print('PASS:', validate(json.loads(Path(__file__).with_name('cameras.json').read_text(encoding='utf-8'))), 'documented profiles')
