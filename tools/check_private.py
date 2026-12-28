# Looks for user names and local paths inside a Fusion archive before it is published. Needs zstd.
import getpass,struct,subprocess,sys,zipfile,zlib
f=sys.argv[1]; b=open(f,"rb").read(); n=0; bad={}; T=[getpass.getuser().lower().encode(),b"/users/",b"gmail"]
for i in zipfile.ZipFile(f).infolist():
    x,y=struct.unpack("<HH",b[i.header_offset+26:i.header_offset+30]); o=i.header_offset+30+x+y; d=b[o:o+i.compress_size]
    if i.compress_type==93: d=subprocess.run(["zstd","-dc"],input=d,capture_output=True).stdout
    elif i.compress_type==8: d=zlib.decompress(d,-15)
    assert len(d)==i.file_size,i.filename; n+=1
    for w in (d.lower(),d.replace(b"\0",b"").lower()):
        for t in T:
            if t in w: bad.setdefault(i.filename,set()).add(t.decode())
print(f"{f}: {n} entries, {len(bad)} with private data",*list(bad.items())[:5]); sys.exit(bool(bad))
