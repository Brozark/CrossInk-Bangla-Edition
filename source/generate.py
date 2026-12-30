"""Generate the include for the OPTIONAL upstream source port."""
from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve().parent
out=Path(sys.argv[1])/'lib/EpdFont/BanglaLayouts.inc'
with out.open('x') as f:
 for name,key in [('REG',0xf8c6dfed), ('BOLD',0xf7a7fea7)]:
  data=(here/'build'/(name+'.layout')).read_bytes()
  val=2166136261
  for x in data:val=((val^x)*16777619)&0xffffffff
  if val!=key:raise ValueError('Unexpected Noto layout')
  print('alignas(4) static constexpr uint8_t kBangla'+name+'[] = {',file=f)
  for i in range(0,len(data),20):print('  '+','.join(map(str,data[i:i+20]))+',',file=f)
  print('};',file=f)
