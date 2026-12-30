"""Offline recovery alternative for users with Python 3. No compiler, no network.
Usage: python tools/apply-prebuilt.py ORIGINAL.bin OUTPUT.bin
Uses the same compiled patch and tables as Patch-Firmware.html.
"""
import hashlib, struct, sys
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
BASE="77b2e517b656a8394d04cb44de70e3c4616b98e2cc3472da61776637199357bd"
OUT="37620c84557b550c0ab76a6b6636f838878dce6674c3a996324c854619cf5ebe"
def check(v,m):
    if not v:raise ValueError(m)
if len(sys.argv)!=3:raise SystemExit(__doc__)
src,dst=map(Path,sys.argv[1:])
data=src.read_bytes()
check(len(data)==6202304 and sha(data)==BASE,"Wrong original file")
check(src.resolve()!=dst.resolve(),"Output must be separate")
b=Path(__file__).resolve().parents[1]/'source/build'
entry=(b/'entry').read_bytes();addon=(b/'addon').read_bytes()
reg=(b/'REG.layout').read_bytes();bold=(b/'BOLD.layout').read_bytes()
check((len(entry),len(addon),len(reg),len(bold))==(8,348,23372,23444),"Wrong payload length")
p=24;segments=[]
for _ in range(7):
    addr,n=struct.unpack_from('<II',data,p);p+=8
    segments.append((addr,bytearray(data[p:p+n])));p+=n
addr,code=segments[3];off=0x42081a1e-addr
check(code[off:off+8].hex()=="31714ad94ed75ad1","Wrong original code")
code[off:off+8]=entry;code.extend(addon)
pad=bytearray(65528);pad[:len(reg)]=reg;pad[len(reg):len(reg)+len(bold)]=bold
segments.insert(3,(0,pad))
out=bytearray(data[:24]);out[1]=8;checksum=0xef
for a,s in segments:
    out.extend(struct.pack('<II',a,len(s)));out.extend(s)
    for v in s:checksum^=v
out.extend(bytes((15-len(out))%16));out.append(checksum)
out.extend(hashlib.sha256(out).digest())
check(len(out)==6268192 and sha(out)==OUT,"Unexpected output")
with dst.open('xb') as f:f.write(out)
print(f"Verified {dst}: {len(out)} bytes, SHA256 {sha(out)}")
