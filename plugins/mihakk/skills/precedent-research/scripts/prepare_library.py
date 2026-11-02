"""Materialize bundled original resources using only the Python standard library."""
import argparse,hashlib,json,sqlite3,tempfile,lzma
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
DB=ROOT/'resources/library.sqlite3'
_RESOURCE_BLOCKS={};_RESOURCE_CACHE=None

def contained(base,relative):
    rel=Path(relative)
    if rel.is_absolute() or '..' in rel.parts or ':' in relative:raise ValueError('Unsafe resource path')
    target=(base/rel).resolve()
    if not target.is_relative_to(base.resolve()) or target==base.resolve():raise ValueError('Resource escapes destination')
    return target

def resolve_resource(path):
    global _RESOURCE_CACHE
    if _RESOURCE_CACHE is None:
        digest=hashlib.sha256(DB.read_bytes()).hexdigest()[:16]
        _RESOURCE_CACHE=Path(tempfile.gettempdir())/('mihakk-library-'+digest)
        _RESOURCE_CACHE.mkdir(parents=True,exist_ok=True)
    connection=sqlite3.connect(DB.resolve().as_uri()+'?mode=ro',uri=True)
    try:
        row=connection.execute('SELECT published_sha256,published_bytes,storage,source,raw_offset FROM files WHERE path=?',(path,)).fetchone()
        if row is None:raise FileNotFoundError(path)
        sha,size,storage,source,offset=row;target=contained(_RESOURCE_CACHE,path)
        if target.exists() and target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest()==sha:return target
        if not 0<=size<=100*1024*1024:raise ValueError('Oversized resource')
        if storage=='package':data=contained(ROOT,source).read_bytes()
        elif storage=='inline':data=contained(ROOT,source).read_bytes()[-size:]
        elif storage=='block':
            if source not in _RESOURCE_BLOCKS:
                blob=connection.execute('SELECT raw_bytes,payload FROM blobs WHERE sha256=?',(source,)).fetchone()
                if blob is None or not 0<=blob[0]<=100*1024*1024:raise ValueError('Invalid block size')
                decoder=lzma.LZMADecompressor();block=decoder.decompress(blob[1],max_length=blob[0]+1)
                if not decoder.eof or decoder.unused_data or len(block)!=blob[0] or hashlib.sha256(block).hexdigest()!=source:raise ValueError('Invalid resource block')
                _RESOURCE_BLOCKS[source]=block
            data=_RESOURCE_BLOCKS[source][offset:offset+size]
        else:raise ValueError('Unknown resource storage')
        if len(data)!=size or hashlib.sha256(data).hexdigest()!=sha:raise ValueError('Resource integrity mismatch')
        target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);return target
    finally:connection.close()

def main():
    p=argparse.ArgumentParser();p.add_argument('--skill',required=True);p.add_argument('--destination');a=p.parse_args()
    connection=sqlite3.connect(DB.resolve().as_uri()+'?mode=ro',uri=True)
    try:
        row=connection.execute('SELECT original_path FROM skills WHERE entrypoint=?',(a.skill,)).fetchone()
        if row is None:raise ValueError('Unknown bundled skill')
        digest=hashlib.sha256(DB.read_bytes()).hexdigest()[:16]
        destination=Path(a.destination) if a.destination else Path(tempfile.gettempdir())/('mihakk-library-'+digest)
        destination.mkdir(parents=True,exist_ok=True);destination=destination.resolve()
        blocks={}
        for path,sha,size,storage,source,offset in connection.execute('SELECT path,published_sha256,published_bytes,storage,source,raw_offset FROM files ORDER BY path'):
            target=contained(destination,path)
            if target.exists() and target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest()==sha:continue
            if not 0<=size<=100*1024*1024:raise ValueError('Resource exceeds declared limit')
            if storage=='package':data=contained(ROOT,source).read_bytes()
            elif storage=='inline':data=contained(ROOT,source).read_bytes()[-size:]
            elif storage=='block':
                if source not in blocks:
                    blob=connection.execute('SELECT raw_bytes,payload FROM blobs WHERE sha256=?',(source,)).fetchone()
                    if blob is None or not 0<=blob[0]<=100*1024*1024:raise ValueError('Missing or oversized resource block')
                    decoder=lzma.LZMADecompressor();block=decoder.decompress(blob[1],max_length=blob[0]+1)
                    if not decoder.eof or decoder.unused_data or len(block)!=blob[0] or hashlib.sha256(block).hexdigest()!=source:raise ValueError('Invalid resource block')
                    blocks[source]=block
                data=blocks[source][offset:offset+size]
            else:raise ValueError('Unknown resource storage')
            if len(data)!=size or hashlib.sha256(data).hexdigest()!=sha:raise ValueError('Resource integrity mismatch')
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        original=contained(destination,row[0])
        print(json.dumps({'original_skill':str(original),'resource_base':str(original.parent),'files':'All bundled supporting files materialized and SHA-256 verified; no network used.'},ensure_ascii=False))
    finally:connection.close()

if __name__=='__main__':main()
