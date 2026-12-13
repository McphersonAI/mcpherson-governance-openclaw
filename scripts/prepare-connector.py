"""Stage a local successor without changing the historical package or publishing.

The expected digest must come from independent acceptance. This tool does not
authorize distribution, supply trust or change registry defaults.
"""
from pathlib import Path
import argparse, hashlib, json, shutil, tarfile

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def stage(source, installer, expected, out):
    require(not out.exists() and not out.is_symlink(), 'choose a new output directory')
    require(source.resolve() not in out.resolve().parents, 'output inside historical package')
    digest = lambda data: hashlib.sha256(data).hexdigest()
    old = source / 'edge/installer.tgz'
    require(digest(old.read_bytes()) == '7fbf8460e087317fc50b52cf5d7608f08bd46f7f351557905d736af7ca881aab', 'baseline mismatch')
    data = installer.read_bytes()
    require(digest(data) == expected, 'archive mismatch')
    import io
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as t:
        names = t.getnames()
        require(len(names) == len(set(names)) and all(m.isfile() for m in t), 'ambiguous members')
        manifest = json.load(t.extractfile('package/package.json'))
        require(manifest['name'] == '@mcpherson-ai/observa-edge-basic-openclaw' and
                manifest['version'] == '1.6.0' and manifest['publishConfig']['tag'] == 'latest', 'wrong Edge identity')
        require('package/compatibility.mjs' in names, 'missing compatibility verifier')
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
        'Keep production Standard pinned. OpenClaw invoice review remains unavailable. '
        'Use only an authenticated, owner-approved pairing with a qualified Lite version. Never infer compatibility from version numbers.\n\n'+instructions)
    changes = out / 'CHANGELOG.md'
    changes.write_text('# Changelog\n\n## 0.12.0\n\nBundles Edge 1.6.0 for independent compatibility checks. Preserve existing installations.\n\n'+changes.read_text().split('\n',1)[1])

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('installer', type=Path)
    parser.add_argument('sha256')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    stage(Path(__file__).resolve().parents[1]/'release/connector-0.11.0/package',args.installer,args.sha256,args.output)
