"""Stage a local successor without changing the historical package or publishing.

The expected digest must come from independent acceptance. This tool does not
authorize distribution, supply trust or change registry defaults.
"""
from pathlib import Path
import argparse, hashlib, json, shutil, tarfile

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def stage(source, installer, expected, out, fixture=False):
    require(not out.exists() and not out.is_symlink(), 'choose a new output directory')
    require(source.resolve() not in out.resolve().parents, 'output inside historical package')
    digest = lambda data: hashlib.sha256(data).hexdigest()
    old = source / 'edge/installer.tgz'
    require(digest(old.read_bytes()) == '7fbf8460e087317fc50b52cf5d7608f08bd46f7f351557905d736af7ca881aab', 'baseline mismatch')
    require(installer.is_file() and not installer.is_symlink(), 'regular installer required')
    data = installer.read_bytes()
    require(digest(data) == expected, 'archive mismatch')
    import io
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as t:
        names = t.getnames()
        require(len(names) == len(set(names)) and all(m.isfile() for m in t), 'ambiguous members')
        require({'package/invoice/index.mjs','package/invoice/profile.mjs','package/invoice/owner.mjs',
                 'package/invoice/policy.mjs','package/invoice/openclaw.plugin.json'} <= set(names), 'invoice adapter missing')
        invoice = json.load(t.extractfile('package/invoice/openclaw.plugin.json'))
        require(invoice.get('id') == 'observa-invoice' and
                invoice.get('contracts', {}).get('tools') == ['set_record_reviewed'], 'unexpected invoice contract')
        manifest = json.load(t.extractfile('package/package.json'))
        require(manifest['name'] == '@mcpherson-ai/observa-edge-basic-openclaw' and
                manifest['version'] == '1.6.0' and manifest['publishConfig']['tag'] == 'latest', 'wrong Edge identity')
        require('package/compatibility.mjs' in names, 'missing compatibility verifier')
        verifier = t.extractfile('package/compatibility.mjs').read()
        import re
        contract = manifest.get('observaInterop', {})
        require(contract.get('schema') == 'observa.interoperability/1' and
                contract.get('role') == 'openclaw' and contract.get('version') == manifest['version'] and
                contract.get('name') == manifest['name'] and
                contract.get('profiles') == [dict(runtime='openclaw/2026.11.6',route='q51_file_write',
                    contract='observa-stock-request-path-write/1',preset='file-sha256/1')], 'wrong interoperability profile')
        require('package/loop/foundation/sdk/contracts/interoperability.mjs' in names, 'missing profile validator')
        lines = re.findall(rb'^const registryKey = (.*);$', verifier, re.M)
        require(len(lines) == 1, 'missing registry verifier')
        key = json.loads(lines[0])
        require(key['keyid'] == ('isolated-npm' if fixture else
                'SHA256:DhQ8wR5APBvFHLF/+Tc+AYvPOdTpcIDqOhxsBHRwC7U'), 'wrong distribution scope')
        if not fixture:
            require(key['key'] == 'MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAEY6Ya7W++7aUPzvMTrezH6Ycx3c+HOKYCcNGybJZSCJq/fd7Qa8uuAKtdIkUQtQiEKERhAmE5lMMJhP8OkDOa2g==', 'registry verifier mismatch')
    shutil.copytree(source, out)
    for root in (out, out / 'plugins/openclaw-connector'):
        for name in ('package.json', 'openclaw.plugin.json'):
            path = root / name
            doc = json.loads(path.read_bytes())
            require(doc['version'] == '0.11.0', 'manifest drift')
            doc['version'] = '0.12.0'
            path.write_text(json.dumps(doc, indent=2, ensure_ascii=False)+'\n')
    target = out / 'edge/installer.tgz'
    target.write_bytes(data)
    require(target.read_bytes() == data, 'embedded archive mismatch')
    guide = out / 'README.md'
    original = guide.read_text()
    instructions = original[original.index('Use the canonical connector'):]
    start = instructions.index('## Stable release')
    end = instructions.index('\n## ', start+4)
    instructions = instructions[:start]+instructions[end:]
    instructions = instructions.replace('0.11.0','0.12.0').replace('1.5.0','1.6.0').replace('0.4.3','0.5.0')
    instructions = instructions.replace(digest(old.read_bytes()), expected)
    require(expected in instructions and digest(old.read_bytes()) not in instructions, 'guide digest drift')
    guide.write_text('# Governance Connector 0.12.0\n\nThis staged connector embeds OpenClaw Edge 1.6.0. Check the accepted archive SHA-256 before installation.\n\n'
        + expected + '\n\nUse a fresh observation profile on OpenClaw 2026.10.9. Keep Edge on its separate 2026.11.6 profile. '
        'Keep production Standard pinned. The optional Basic invoice tool is scoped to an owner-enrolled local SQLite invoice on a separate Edge profile. It does not add a Lite reader. '
        'Use only an authenticated, owner-approved pairing with a qualified Lite version. Never infer compatibility from version numbers.\n\n'+instructions)
    if fixture:
        guide.write_text('ISOLATED TEST ONLY. Never distribute.\n\n'+guide.read_text())
    else:
        guide.write_text('The first pairing checks the exact installed Edge and Lite files against npm registry signatures. '
            'If the proof is absent from the local cache, pairing needs one registry lookup for that build. '
            'The embedded installer by itself does not authenticate the peer. After verification, unchanged pairs work offline without renewal. '
            'Offline installations cannot discover new restrictions on their own. Stop on any failed check and retain all membership and evidence.\n\n'+guide.read_text())
    changes = out / 'CHANGELOG.md'
    changes.write_text('# Changelog\n\n## 0.12.0\n\nBundles Edge 1.6.0 with the optional Basic invoice tool. Preserve existing installations.\n\n'+changes.read_text().split('\n',1)[1])

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('installer', type=Path)
    parser.add_argument('sha256')
    parser.add_argument('output', type=Path)
    parser.add_argument('--fixture', action='store_true', help='local isolated tests only')
    args = parser.parse_args()
    stage(Path(__file__).resolve().parents[1]/'release/connector-0.11.0/package',args.installer,args.sha256,args.output,args.fixture)
