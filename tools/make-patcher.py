"""Generate a self-contained offline HTML patcher from the checked-in payload."""
from pathlib import Path
import json,base64
root=Path(__file__).resolve().parents[1]
b=root/'source/build'
payload={k:base64.b64encode((b/f).read_bytes()).decode() for k,f in [('entry','entry'),('addon','addon'),('reg','REG.layout'),('bold','BOLD.layout')]}
template=(root/'tools/patcher-template.html').read_text()
out=template.replace('/* PATCH_CORE */',(root/'tools/patch-core.js').read_text()).replace('/* PATCH_PAYLOAD */','const PAYLOAD='+json.dumps(payload)+';')
(root/'Patch-Firmware.html').write_text(out)
