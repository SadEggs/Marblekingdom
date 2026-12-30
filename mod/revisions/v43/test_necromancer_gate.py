"""Execute actual necromancer entry at Android-like ASLR bias.
This tests whether the existing hook gates on Corpse.canrevive before calling
its original spawning routine. It is not a complete Unity physics/device test.
"""
from zipfile import ZipFile
from unicorn import Uc,UC_ARCH_ARM64,UC_MODE_ARM,UC_HOOK_CODE,UC_HOOK_MEM_READ
from unicorn import arm64_const as r
from army_limit43 import loads as segments
import struct

B=0x73b4000000
H=0x5000000000
BODY,PARENT,ARMY,LIST,ARRAY,ARENA,CORPSE,SETCLS,STAT,SEEN=[H+i*4096 for i in range(1,11)]
SP=H+0xff000
X=[getattr(r,f'UC_ARM64_REG_X{i}') for i in range(31)]
APK='marblekingdom-pt2-4.0.1-v42-report-only.apk'

def execute(flag):
    with ZipFile(APK) as z:image=z.read('lib/arm64-v8a/libil2cpp.so')
    u=Uc(UC_ARCH_ARM64,UC_MODE_ARM)
    for _,f,o,v,fs,ms in segments(image):
        lo=v&~4095;end=(v+ms+4095)&~4095
        u.mem_map(B+lo,end-lo,((f&4)>>2)|(f&2)|((f&1)<<2));u.mem_write(B+v,image[o:o+fs])
    u.mem_map(H,0x100000,3)
    def put(a,x,n=8):u.mem_write(a,int(x).to_bytes(n,'little'))
    put(BODY+0x188,PARENT);put(PARENT+0x30,ARMY);put(ARMY+0xf0,10,4)
    put(PARENT+0x20,LIST);put(LIST+0x10,ARRAY);put(LIST+0x18,0,4);put(ARRAY+0x18,8)
    put(PARENT+0x38,ARENA)
    put(B+0x1b316b8,SETCLS);put(SETCLS+0xb8,STAT);put(STAT+0xb4,120,4)
    put(B+0x1b31338,128);put(B+0x1b31330,SEEN)
    # Distinct mock corpse component to detect whether the hook ever asks
    # Unity for it or reads its canrevive flag. GameObject lives separately.
    put(CORPSE+0x838,flag,1)
    calls=[];reads=[]
    def hook(u,pc,size,_):
        a=pc-B
        if a==0x2000110:
            calls.append('original_spawn');u.emu_stop();return
        if a==0x1744190:ret=0;calls.append('diagnostic_log')
        elif a==0x1539630:
            ret=int(u.reg_read(X[0])==0);calls.append('Unity_null_check')
        elif a==0x153be00:ret=1234;calls.append('corpse_instance_id')
        elif a==0xa9d76c:raise AssertionError('unexpected null exception')
        elif (0x2000000<=a<0x2002000) or a==0xb62d70:return
        else:raise AssertionError(f'unmocked call {a:#x}')
        u.reg_write(X[0],ret);u.reg_write(r.UC_ARM64_REG_PC,u.reg_read(X[30]))
    def read(u,access,address,size,value,_):
        if CORPSE+0x800<=address<CORPSE+0x900:reads.append((address,size))
    u.hook_add(UC_HOOK_CODE,hook);u.hook_add(UC_HOOK_MEM_READ,read)
    u.reg_write(X[0],BODY);u.reg_write(X[1],CORPSE);u.reg_write(X[2],0)
    u.reg_write(X[30],H+0xfe000);u.reg_write(r.UC_ARM64_REG_SP,SP)
    u.emu_start(B+0xb62d70,B+0x2000110,count=10000)
    assert u.reg_read(r.UC_ARM64_REG_PC)==B+0x2000110
    # emu_start's end address stops before hook fires there.
    assert u.reg_read(X[0])==BODY and u.reg_read(X[1])==CORPSE
    assert not reads,reads
    return calls

if __name__=='__main__':
    a=execute(0);b=execute(1);assert a==b
    print('PASS actual B62D70 -> injected hook -> original spawn trampoline at nonzero load bias')
    print('PASS changing mocked Corpse.canrevive has no effect on entry; no corpse component read occurred')
    print('LIMIT managed null checks and instance ID are mocked; this is not proof of completed in-game spawn')
