from army_limit43 import *
from unicorn import Uc,UC_ARCH_ARM64,UC_MODE_ARM,UC_HOOK_CODE
from unicorn import arm64_const as r
X=[getattr(r,'UC_ARM64_REG_X'+str(i)) for i in range(31)]
H=0x5000000000;SP=H+0xf0000;A=H+4096;C=H+8192;P=H+0x7000
src=ZipFile(SRC).read(LIB);patched=build(src)
h,_,o,v,_,_=next(e for e in loads(src) if e[3]==0x2000000)
restored=bytearray(patched[:len(src)])
for pos,n in [(h+32,16)]+[(o+pc-v,4) for pc in [g+0x28 for g in GUARDS]+[0x2005d0c,0x20012dc]]:restored[pos:pos+n]=src[pos:pos+n]
assert restored==src
for base in (0x7300600000,0x71018ac000):
 u=Uc(UC_ARCH_ARM64,UC_MODE_ARM);u.mem_map(H,0x100000)
 u.mem_map(base+v,(len(patched)-o+4095)&~4095,5);u.mem_write(base+v,patched[o:]);u.mem_map(base+0xb50000,0x10000,5)
 def put(a,val,n=8):u.mem_write(a,int(val).to_bytes(n,'little'))
 def wr(i,val):u.reg_write(X[i],val)
 def run(start,ok,no,sp):
    u.reg_write(r.UC_ARM64_REG_SP,sp);u.reg_write(r.UC_ARM64_REG_NZCV,0x90000000)
    def stop(u,pc,size,_):u.emu_stop()
    hooks=[u.hook_add(UC_HOOK_CODE,stop,begin=base+p,end=base+p) for p in (ok,no)]
    u.emu_start(base+start,base+no,count=100)
    for hook in hooks:u.hook_del(hook)
    pc=u.reg_read(r.UC_ARM64_REG_PC)-base;assert pc in (ok,no),hex(pc)
    return pc==ok
 for a,b,ra,rb,yes in [(60,60,60,60,1),(119,1,119,1,1),(1,119,1,119,1),(80,50,80,50,0),(119,2,119,2,0),(65,56,65,56,0),(1,1,90,31,0),(120,1,0,0,0),(5,0,5,0,1),(0xffffffff,1,1,1,0),(5,1,5,0xffffffff,0)]:
    for army,num,roster in [(A,a,ra),(C,b,rb)]:put(army+0xf0,num,4);put(army+0xe8,army+0x400);put(army+0x418,roster,4)
    put(A+0xa8,C);wr(19,A);wr(20,C);wr(21,C)
    for j,g in enumerate(GUARDS):
        for i in range(10,14):wr(i,0x5000+i)
        result=run(g,[0xb571a4,0xb58b60,0xb58dc4,0xb58fcc,0xb59290,0xb59394,0xb59464][j],[0xb57354,0xb58cec,0xb58f1c,0xb5903c,0xb592ec,0xb59404,0xb59314][j],SP)
        assert result==yes,(j,a,b,ra,rb,result)
        assert u.reg_read(r.UC_ARM64_REG_SP)==SP and u.reg_read(r.UC_ARM64_REG_NZCV)==0x90000000
        assert all(u.reg_read(X[i])==0x5000+i for i in range(10,14))
    wr(0,A);wr(1,C);assert run(0x2005d0c,0x2005cb4,0x2005c38,SP)==yes
 for army,roster,fight,yes in [(119,119,119,1),(119,119,120,0),(120,120,65,0),(126,1,6,0),(5,120,5,0),(25,15,121,0),(1,1,1,1)]:
    put(SP+16,P);put(P+0x30,A);put(A+0xf0,army,4);put(A+0x418,roster,4);wr(27,fight)
    assert run(0x20012dc,0x20012e0,0x20011b0,SP)==yes
 print('PASS',hex(base),'7 merge entries, garrison, necro boundary including mismatched counts; existing bytes outside 9 sites and size unchanged')
