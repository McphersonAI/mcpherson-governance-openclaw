from pathlib import Path
from hashlib import sha256
from io import BytesIO
import tarfile, gzip, sys, json

def digest(b):
    return sha256(b).hexdigest()

def read(b):
    files={}
    with tarfile.open(fileobj=BytesIO(b)) as t:
        for m in t:
            if not m.isfile() or not m.name.startswith('package/') or any(s in ('','.','..') for s in m.name.split('/')) or m.name in files or m.mode not in (420,493):
                raise ValueError(m.name,m.mode)
            files[m.name]=(t.extractfile(m).read(),m.mode)
    return files

def checked(path,h):
    data=Path(path).read_bytes()
    if digest(data)!=h: raise ValueError(path)
    return data

primary,secondary,edge,out=sys.argv[1:]
out=Path(out)
out.mkdir()
target='8d91734ee064af242f73c57f716d770fbc0a48f53e08be17648fa515c83c1f17'
npm=checked(edge,target)
for lane,path,h,old,version in [
 ('primary',primary,'89b25d28e45c738913c0a41ac52291b0f7d04dafda3c018d186a1ae33fe1ec16','3de1c4f66e598d2565629ac262e21353ef8ee48bbc7eb6b630b8f42244515e09','0.13.0'),
 ('secondary',secondary,'1d4e84fe2cc4f9678997cae414dfd990c5f6621d1d2d662b232c9db658396dd1','285c419aba3493aeb605dc0872678eb8a75d6bd3932dc42d672c9e39eb3b9ced','1.7.0')]:
    files=read(checked(path,h))
    main=lane=='primary'
    key='package/'+('edge/' if main else '')+'installer.tgz'
    if digest(files[key][0])!=old: raise ValueError(key)
    files[key]=(npm,files[key][1])
    def change(name,fn):
        k='package/'+name
        data,mode=files[k]
        result=fn(data.decode()).encode()
        if data==result: raise ValueError(k)
        files[k]=(result,mode)
    notice='package/DISTRIBUTION.md'
    files[notice]=(read(npm)[notice][0],files[notice][1])
    note='Confirm the installed package with `npm ls --global --prefix "$HOME/.local/observa-edge-1.7.0" --depth=0`. The 1.7.0 launcher still prints 1.6.0 with `--version`. Use the package version and archive checksum for identification.'
    if main:
        for prefix in ('','plugins/openclaw-connector/'):
            for name in ('package.json','openclaw.plugin.json'):
                change(prefix+name,lambda s:s.replace('0.12.0',version))
        change('CHANGELOG.md',lambda s:'# 0.13.0\n\nBundles the signed-registry Edge Basic 1.7.0 installer. Observation settings and existing Standard profiles are unchanged.\n\n'+s)
        def update(s):
            a,b=s.split('## Enroll an existing Edge profile in Standard')
            return (a+'CLI_NOTE'+'\n\n'+'## Existing installations\n\nKeep your existing Standard package and profile in place. For Basic upgrades, preserve your installer and profile backup and follow the Edge migration guide.\n\n## Connector compatibility'+b.split('## Connector compatibility')[1]).replace('0.12.0',version).replace('1.6.0','1.7.0').replace('CLI_NOTE',note).replace(old,target).replace('This staged connector','This connector').replace(' or Ubuntu 24.04 x64','. Prior Linux support includes Ubuntu 24.04 x64')
        change('README.md',update)
    else:
        change('index.mjs',lambda s:s.replace(old,target))
        change('package.json',lambda s:json.dumps(dict(json.loads(s),version=version,description='Export the verified Observa Edge Basic 1.7.0 installer for OpenClaw.'),indent=2)+'\n')
        change('README.md',lambda s:f"""# Observa Edge Basic installer 1.7.0

This optional installer exports the same Edge archive as the McPherson Governance Connector 0.13.0 and npm. Choose one installation method. Keep existing Standard profiles pinned. Back up existing installations before any upgrade.

Use Node 24.22.1 and a fresh OpenClaw 2026.11.6 profile. Verify the downloaded file against the GitHub release checksum and review capabilities before installing. The force option permits replacement. Export to a new file.

```sh
shasum -a 256 -c mcphersonai-observa-edge-basic-openclaw-1.7.0.tgz.sha256 &&
openclaw plugins install ./mcphersonai-observa-edge-basic-openclaw-1.7.0.tgz --force --accept-capabilities &&
openclaw observa-edge-installer ./mcpherson-ai-observa-edge-basic-openclaw-1.7.0.tgz &&
echo '{target}  mcpherson-ai-observa-edge-basic-openclaw-1.7.0.tgz' | shasum -a 256 -c - &&
npm install --offline --ignore-scripts --no-audit --no-fund --global --prefix "$HOME/.local/observa-edge-1.7.0" ./mcpherson-ai-observa-edge-basic-openclaw-1.7.0.tgz
```

{note}

Use the separate Edge profile and follow the installed Edge README. Initial Lite pairing requires npm registry authentication of both packages. Keep the existing installation and evidence if verification fails. See DISTRIBUTION.md for terms.
""")
    buf=BytesIO()
    with gzip.GzipFile(fileobj=buf,mode='wb',mtime=0) as g,tarfile.open(fileobj=g,mode='w',format=tarfile.USTAR_FORMAT) as t:
        for k,(data,mode) in sorted(files.items()):
            m=tarfile.TarInfo(k)
            m.mode,m.size=mode,len(data)
            t.addfile(m,BytesIO(data))
    data=buf.getvalue()
    if read(data)!=files: raise ValueError(lane)
    (out/(lane+'.tgz')).write_bytes(data)
    name=json.loads(files['package/package.json'][0])['name']
    archive=name[1:].replace('/','-')+'-'+version+'.tgz'
    (out/(archive+'.sha256')).write_text(digest(data)+'  '+archive+'\n')
    meta=dict(name=name,version=version,archive=archive,sha256=digest(data),embedded=target,files=[dict(path=k,mode=oct(mode),size=len(d),sha256=digest(d)) for k,(d,mode) in sorted(files.items())])
    (out/(lane+'.json')).write_text(json.dumps(meta,indent=2)+'\n')
    print(archive,len(files),digest(data))
