"""Local, read-only verification of image format, layout fonts and emulator evidence."""
from pathlib import Path
import hashlib, struct, re, sys
if not __debug__: raise RuntimeError("Assertions must be enabled")
root=Path(__file__).resolve().parents[1]
def sha(x):return hashlib.sha256(x).hexdigest()
if len(sys.argv)!=3: raise SystemExit('Usage: python checks/verify.py ORIGINAL.bin PATCHED.bin')
base=Path(sys.argv[1]).read_bytes()
app=Path(sys.argv[2]).read_bytes()
assert sha(base)=='77b2e517b656a8394d04cb44de70e3c4616b98e2cc3472da61776637199357bd'
assert sha(app)=='37620c84557b550c0ab76a6b6636f838878dce6674c3a996324c854619cf5ebe'
def parse(b):
 assert b[0]==0xe9 and b[12:14]==b'\x05\0' and b[23]==1 and len(b)<=0x640000
 assert bytes.fromhex(sha(b[:-32]))==b[-32:]
 ptr=24; xor=0xef; seg=[]
 for i in range(b[1]):
  addr,size=struct.unpack_from('<II',b,ptr);ptr+=8
  if addr>>24 in (0x3c,0x42):assert (addr-ptr)%65536==0
  chunk=b[ptr:ptr+size];assert len(chunk)==size
  for x in chunk:xor^=x
  seg.append((addr,chunk));ptr+=size
 assert b[-33]==xor and ptr+(-ptr-1)%16==len(b)-33
 print('C3 app',len(b),'bytes,',b[1],'segments, spare',0x640000-len(b),'SHA256',sha(b))
 return seg
a=parse(base);b=parse(app)
assert b[:3]==a[:3] and b[5:]==a[4:] and b[3][0]==0
off=0x42081a1e-a[3][0];old=a[3][1];new=b[4][1]
assert a[3][0]==b[4][0] and new[:off]==old[:off] and new[off+8:len(old)]==old[off+8:]
assert len(new)==len(old)+348
for pt,scale in ((12,1600),(14,1867),(16,2133)):
 f=(root/f'SD/fonts/AksharBengali/AksharBengali_{pt}.cpfont').read_bytes()
 pos=[m.start() for m in re.finditer(b'CPSH',f)]
 assert len(pos)==2
 for i,loc,face in zip(pos,[0x210020,0x215b6c],['REG','BOLD']):
  ver,res,s,n,key=struct.unpack_from('<HHIII',f,i+4)
  data=f[i+20:i+20+n]
  assert ver==2 and s==scale and app[loc:loc+n]==data==(root/f'source/build/{face}.layout').read_bytes()
  print(pt,face,n,hex(key),'layout identical')
pages=root/'evidence/pages'
for p,q in [('size12-page','ref12-page'),('try2-page','full-page'),('big2-page','full-page'),('ota-otapage','full-page'),('size16-page','ref16-page'),('size16-second','ref16-second')]:
 x=(pages/(p+'.png')).read_bytes();assert x==(pages/(q+'.png')).read_bytes()
 print(p,q,'PNG identical',sha(x))
assert (pages/'small-page.png').read_bytes()!=(pages/'try2-page.png').read_bytes()
log=(root/'evidence/ota.log').read_text()
assert log.count('SD firmware update complete, restarting')==2
print('Two SD updates completed in the recorded log')
