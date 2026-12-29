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

root=Path(__file__).resolve().parent
primary,secondary,edge,directory=sys.argv[1:]
out=Path(directory)
out.mkdir()
manifest=[]
for lane,path in [('primary',primary),('secondary',secondary)]:
    info=json.loads((root/(lane+'.json')).read_text())
    files=read(checked(path,info.pop('previous')))
    inventory=info.pop('inventory')
    if sorted(files)!=[item['name'] for item in inventory]:
        raise ValueError('file set')
    buf=BytesIO()
    with gzip.GzipFile(filename='',fileobj=buf,mode='wb',mtime=0,compresslevel=9) as z,tarfile.open(fileobj=z,mode='w',format=tarfile.USTAR_FORMAT) as t:
        for item in inventory:
            name=item['name']
            data,mode=files[name]
            patch=root/lane/name[8:]
            if name.endswith('/installer.tgz'):
                data=checked(edge,info['embeddedEdgeSha256'])
            elif patch.is_file():
                data=patch.read_bytes()
            if dict(name=name,mode=oct(mode),size=len(data),sha256=digest(data))!=item:
                raise ValueError(name)
            m=tarfile.TarInfo(name)
            m.mode,m.size=mode,len(data)
            t.addfile(m,BytesIO(data))
    archive=info['archive']
    if digest(buf.getvalue())!=info['sha256']:
        raise ValueError(archive)
    (out/archive).write_bytes(buf.getvalue())
    (out/(archive+'.sha256')).write_text(info['sha256']+'  '+archive+'\n')
    manifest.append(info)
(out/'verification-v0.16.2.json').write_text(json.dumps(manifest,indent=2)+'\n')
