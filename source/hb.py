import re, subprocess, sys, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
root=Path(sys.argv[1])
sys.path.insert(0,str(root/'lib/EpdFont/scripts'));sys.path.insert(0,str(root/'test/ot_shaper'))
import shaping_blob, compare_harfbuzz, uharfbuzz as hb
Path("glyphs.tsv").write_text("Weight\tScale\tRun\tHarfBuzz\tCrossInk\n")
print('HarfBuzz',hb.version_string())
text=' '.join(ET.fromstring(zipfile.ZipFile(sys.argv[2]).read('read.xhtml')).itertext())
words=list(dict.fromkeys(re.findall('[\u0980-\u09ff]+',text)))
print(len(words),words)
for weight,blob in [('Regular','REG'),('Bold','BOLD')]:
 f='/usr/share/fonts/truetype/noto/NotoSansBengali-'+weight+'.ttf'
 sys.modules['uharfbuzz']=None
 outlines,layout,n=shaping_blob.build(f,['bengali'])
 sys.modules['uharfbuzz']=hb
 ref=Path(weight+'.subset.ttf');ref.write_bytes(outlines)
 src=Path('build/'+blob+'.layout');print('exact layout',src.read_bytes()==layout)
 Path(weight+".regen").write_bytes(layout)
 assert src.read_bytes()==layout
 for scale in (1600,1867,2133):
  ppem=round(scale/64)
  expected=compare_harfbuzz.harfbuzz_lines(str(ref),words,scale,ppem,'bn')
  actual=subprocess.check_output(['./ot_shape_cli',str(src),str(scale),str(ppem),'bn'],input='\n'.join(words)+'\n',text=True).splitlines()
  assert len(expected)==len(actual)==len(words)
  mismatch=[(w,x,y) for w,x,y in zip(words,expected,actual) if x!=y]
  print(weight,scale,'matched',len(words)-len(mismatch),'/',len(words),mismatch[:4])
  assert not mismatch
  with open("glyphs.tsv","a",encoding="utf-8") as fp:
   for w,x,y in zip(words,expected,actual):print(weight,scale,w,x,y,sep="\t",file=fp)
