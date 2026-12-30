"""Build an X3 app image from the exact supplied CrossInk 2.1.0 application.
Usage: python3 make.py firmware.bin AksharBengali_14.cpfont output.bin
Requires riscv64-unknown-elf GCC and GNU binutils in PATH. No device access.
"""
import sys,hashlib,struct,subprocess,os,re
from pathlib import Path
src,font,output=[Path(x).resolve() for x in sys.argv[1:]]
os.chdir(Path(__file__).resolve().parent)
if not __debug__:raise RuntimeError("Use Python without -O")
data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()=='77b2e517b656a8394d04cb44de70e3c4616b98e2cc3472da61776637199357bd'
assert data[0]==233 and data[1]==7 and data[23]==1 and data[12:14]==b'\x05\0'
assert hashlib.sha256(data[:-32]).digest()==data[-32:]
segs=[];pos=24
for i in range(7):
 addr,n=struct.unpack_from('<II',data,pos);pos+=8
 segs.append((addr,bytearray(data[pos:pos+n])));pos+=n
daddr,d=segs[0]; iaddr,code=segs[3]
assert daddr==0x3c3d0020 and len(d)==0x20acdc and iaddr==0x42000020 and iaddr+len(code)==0x423ca7d4
# One non-loadable ESP padding segment preserves every mapped virtual address.
# Physical offset 0x210020 is relative to the running app, never a fixed OTA slot.
base=0
d=bytearray()
daddr=0x210020
f=font.read_bytes()
faces=[m.start() for m in re.finditer(b'CPSH',f)]
assert len(faces)==2
header=''
for typ,index,expect in zip(['REG','BOLD'],faces,[(23372,4173783021),(23444,4154982055)]):
 version,reserved,scale,n,key=struct.unpack_from('<HHIII',f,index+4)
 assert version==2 and (n,key)==expect
 layout=f[index+20:index+20+n];assert len(layout)==n
 h=2166136261
 for b in layout:h=((h^b)*16777619)&0xffffffff
 assert key==h
 for suffix,val in [('KEY',key|1),('SIZE',n),('ADDR',daddr+len(d))]:header+=f'#define {typ}{suffix} 0x{val:08x}u\n'
 d.extend(layout);Path(typ+'.layout').write_bytes(layout)
assert len(d)<=65528
d.extend(bytes(65528-len(d)))
segs.insert(3,(0,d))
Path('faces.h').write_text(header)
def run(*args):subprocess.run(['riscv64-unknown-elf-'+args[0],*args[1:]],check=True)
run('gcc','-march=rv32imc','-mabi=ilp32','-Os','-ffreestanding','-nostdlib','-fno-stack-protector','-fno-pic','-mno-relax','-Wl,-T,patch.ld,--no-relax,--build-id=none','bridge.S','bangla.c','-o','bangla.elf')
for sec in ('entry','addon'):run('objcopy','-O','binary','-j','.'+sec,'bangla.elf',sec)
entry=Path('entry').read_bytes();addon=Path('addon').read_bytes()
off=0x42081a1e-iaddr
assert len(entry)==8 and len(addon)<=512 and code[off:off+8]==bytes.fromhex('31714ad94ed75ad1') and code[off:off+8] in addon
code[off:off+8]=entry
code.extend(addon);code.extend(bytes(-len(code)%4))
out=bytearray(data[:24]);out[1]=len(segs);checksum=0xef
for addr,seg in segs:
 out.extend(struct.pack('<II',addr,len(seg)))
 if seg is d:assert len(out)==daddr
 if addr in [segs[0][0],iaddr]:assert len(out)%65536==addr%65536
 out.extend(seg)
 for b in seg:checksum^=b
out.extend(bytes((15-len(out))%16));out.append(checksum)
out.extend(hashlib.sha256(out).digest())
assert len(out)<0x640000 and src!=output
output.write_bytes(out)
print(header, len(out),hashlib.sha256(out).hexdigest())
