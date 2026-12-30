import time,subprocess as s,sys,os,pathlib
n=sys.argv[1]
args=s.check_output(['sh','native/qemu/eink-qemu/turbo-args.sh','x3','ssd1677']).decode().split()
p=s.Popen(('qemu-system-riscv32 -machine x3 -drive file='+n+'.bin,if=mtd,format=raw -drive file='+n+'.img,if=sd,format=raw -chardev file,id=cdc,path='+n+'.log -serial null -global driver=misc.esp32s3.usb_serial_jtag,property=chardev,value=cdc -monitor stdio -display none -nic none -icount shift=0,sleep=on').split()+args,stdin=s.PIPE,stdout=open(n+'.hmp','w'),stderr=s.STDOUT,text=True)
def cmd(line):
 print(line,file=p.stdin,flush=True)
def steps(seq):
 for k in seq.split():
  if k=='quit':cmd('quit');p.wait();sys.exit()
  elif k.startswith('@'):cmd('screendump '+n+'-'+k[1:]+'.png -f png panel')
  elif k[0].isdigit():time.sleep(float(k))
  else:
   key='qom-set /machine/x3-keys '+k+' '
   cmd(key+'true');time.sleep(.18);cmd(key+'false');time.sleep(.85)
f=pathlib.Path(n+'.cmd')
steps(' '.join(sys.argv[2:]))
for _ in range(2400):
 if p.poll()!=None:break
 if f.exists():
  seq=f.read_text();f.unlink();steps(seq)
 time.sleep(.2)
if p.poll()==None:cmd('quit')
