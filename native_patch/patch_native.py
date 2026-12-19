import os, struct
root=os.path.dirname(os.path.abspath(__file__))
outdir=os.environ.get('OUT_DIR','/tmp/mkbuild')
base=os.environ.get('BASE_LIB','/tmp/mk-il2cpp/libil2cpp.so')
out=os.path.join(outdir,'libil2cpp_resurrection_ui.so')
payload=open(os.path.join(outdir,'mk_disband.bin'),'rb').read(); d=bytearray(open(base,'rb').read())
# original library VA/file mappings
BASE_DELTA=0x4000; RX_DELTA=0x4d8000; PAYLOAD_VA=0x20c0000; PAYLOAD_OFF=0x1be8000

def branch(pc,target):
    imm=(target-pc)//4
    if not -(1<<25)<=imm<(1<<25): raise ValueError((hex(pc),hex(target)))
    return struct.pack('<I',0x14000000&(0xffffffff) | (imm & 0x3ffffff))
def put_va(va,b):
    # code/data address mapping for original base sections
    off=va-RX_DELTA if va>=0x2000000 else va-BASE_DELTA
    d[off:off+len(b)]=b
# hooks: GCtrl custom update wrapper, Body resurrection and death wrappers
for pc,t in [(0x20095b8,PAYLOAD_VA),(0xb62d70,PAYLOAD_VA+0xa08),(0xb63a58,PAYLOAD_VA+0x980)]:
    # actual symbol addresses are read from nm below; hardcoded after compile
    pass
# read symbols robustly from nm
import subprocess
nm=subprocess.check_output(['nm','-n',os.path.join(outdir,'mk_disband.elf')],text=True)
s={line.split()[-1]:int(line.split()[0],16) for line in nm.splitlines() if len(line.split())>=3}
for pc,t in [(0x20095b8,s['mk_disband_wrapper']),(0xb62d70,s['mk_body_resur_wrapper']),(0xb63a58,s['mk_body_die_wrapper'])]: put_va(pc,branch(pc,t))
# zero state outside existing .mk.data ring and extend RW load by 0x30
state=0x1b31990; state_off=state-0xc000
d[state_off:state_off+0x30]=b'\0'*0x30
# pad and place payload at its linked virtual address
if len(d)<PAYLOAD_OFF: d.extend(b'\0'*(PAYLOAD_OFF-len(d)))
d[PAYLOAD_OFF:PAYLOAD_OFF+len(payload)]=payload
# update RX PT_LOAD (vaddr 0x2000000) file/mem sizes to include gap+payload
# update RW PT_LOAD (vaddr 0x1842e80) by 0x20
phoff=struct.unpack_from('<Q',d,32)[0]; phentsz=struct.unpack_from('<H',d,54)[0]; phnum=struct.unpack_from('<H',d,56)[0]
for i in range(phnum):
 off=phoff+i*phentsz; typ=struct.unpack_from('<I',d,off)[0]
 if typ!=1: continue
 p_offset,p_vaddr,p_paddr,p_filesz,p_memsz=struct.unpack_from('<QQQQQ',d,off+8)
 if p_vaddr==0x2000000:
  end=PAYLOAD_VA+len(payload); new=end-p_vaddr
  struct.pack_into('<Q',d,off+32,new); struct.pack_into('<Q',d,off+40,new)
 if p_vaddr==0x1842e80:
  struct.pack_into('<Q',d,off+32,p_filesz+0x30); struct.pack_into('<Q',d,off+40,p_memsz+0x30)
open(out,'wb').write(d)
print(out,hex(len(d)), 'payload',hex(s['mk_disband_wrapper']),hex(s['mk_body_resur_wrapper']),hex(s['mk_body_die_wrapper']))
