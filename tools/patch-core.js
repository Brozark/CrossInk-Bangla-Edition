/* Offline patch for the exact CrossInk 2.1.0 X3/X4 app. No device access.
 * Generated payload is appended by build/make-patcher.py from verified sources.
 * The HTML wrapper embeds this code verbatim. */
const BASE_SHA='77b2e517b656a8394d04cb44de70e3c4616b98e2cc3472da61776637199357bd';
const OUT_SHA='37620c84557b550c0ab76a6b6636f838878dce6674c3a996324c854619cf5ebe';
const hex = b => Array.from(b, n=>n.toString(16).padStart(2,'0')).join('');
const digest = async b => hex(new Uint8Array(await crypto.subtle.digest('SHA-256',b)));
function requireThat(b,msg){if(!b)throw Error(msg);}
function decode64(x){return Uint8Array.from(atob(x),c=>c.charCodeAt(0));}
async function patchApp(data,payload){
 requireThat(data.length===6202304,'Wrong size. Use the original v2.1.0 X3/X4 application file.');
 requireThat(await digest(data)===BASE_SHA,'Wrong SHA-256. No output was produced. Obtain the exact original app.');
 requireThat(data[0]===233&&data[1]===7&&data[12]===5&&data[13]===0&&data[23]===1,'Unexpected image header.');
 const dv=new DataView(data.buffer,data.byteOffset,data.byteLength), segs=[];
 let p=24;
 for(let i=0;i<7;i++){
  const addr=dv.getUint32(p,true), n=dv.getUint32(p+4,true); p+=8;
  requireThat(p+n<=data.length-33,'Invalid segment bounds.');
  segs.push({addr,bytes:data.slice(p,p+n)});p+=n;
 }
 const code=segs[3], at=0x42081a1e-code.addr;
 requireThat(segs[0].addr===0x3c3d0020&&segs[0].bytes.length===0x20acdc&&code.addr===0x42000020&&code.addr+code.bytes.length===0x423ca7d4,'Segment layout mismatch.');
 requireThat(hex(code.bytes.slice(at,at+8))==='31714ad94ed75ad1','Original instruction mismatch.');
 const entry=decode64(payload.entry), addon=decode64(payload.addon), reg=decode64(payload.reg), bold=decode64(payload.bold);
 requireThat(entry.length===8&&addon.length===348&&reg.length===23372&&bold.length===23444,'Patch payload mismatch.');
 const pad=new Uint8Array(65528);pad.set(reg);pad.set(bold,reg.length);
 const patchedCode=new Uint8Array(code.bytes.length+addon.length);patchedCode.set(code.bytes);patchedCode.set(entry,at);patchedCode.set(addon,code.bytes.length);code.bytes=patchedCode;
 segs.splice(3,0,{addr:0,bytes:pad});
 const out=new Uint8Array(6268192), ov=new DataView(out.buffer);out.set(data.slice(0,24));out[1]=segs.length;
 p=24;let checksum=0xef;
 for(const s of segs){ov.setUint32(p,s.addr,true);ov.setUint32(p+4,s.bytes.length,true);p+=8;
  if(s.addr===0)requireThat(p===0x210020,'Embedded table placement mismatch.');
  if((s.addr>>>24)===0x3c||(s.addr>>>24)===0x42)requireThat(p%65536===s.addr%65536,'Mapped address alignment mismatch.');
  requireThat(p+s.bytes.length<=out.length-33,'Output overflow.');out.set(s.bytes,p);p+=s.bytes.length;
  for(const v of s.bytes)checksum^=v;
 }
 p+=(15-p%16);requireThat(p===out.length-33,'Output checksum position mismatch.');out[p]=checksum;
 out.set(new Uint8Array(await crypto.subtle.digest('SHA-256',out.subarray(0,p+1))),p+1);
 requireThat(await digest(out)===OUT_SHA,'Final SHA-256 mismatch. No output was produced.');
 return out;
}
