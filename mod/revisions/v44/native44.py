"""v44 ARM64 changes, relative to exactly the signed v43. No absolute runtime pointers."""
import sys, struct
from pathlib import Path
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'v43'))
from army_limit43 import loads, Ks, KS_ARCH_ARM64, KS_MODE_LITTLE_ENDIAN, LIB, OUT as SRC, ZipFile

NATIVE='9681fd81e7cca70cb78b70f38c1df7aac17c8100b1be27c3c65b92c630636cd2'
DATA=0x1b34000
class Patch:
    def __init__(self,src):
        assert sha256(src).hexdigest()==NATIVE
        self.d=bytearray(src);self.seg=list(loads(src));self.sites={}
        self.h,_,self.off,self.va,s,ms=self.seg[-1]
        assert self.va==0x2000000 and s==ms and self.off+s==len(src)
        self.ks=Ks(KS_ARCH_ARM64,KS_MODE_LITTLE_ENDIAN)
    def asm(self,a,text):return bytes(self.ks.asm(text,addr=a,as_bytes=True)[0])
    def append(self,text):
        self.d.extend(bytes(-len(self.d)%16));pc=self.va+len(self.d)-self.off
        self.d.extend(self.asm(pc,text));return pc
    def replace(self,pc,old,new):
        pos=next(o+pc-v for _,f,o,v,s,_ in self.seg if f==5 and v<=pc<v+s)
        assert pc not in self.sites and self.d[pos:pos+4]==self.asm(pc,old),hex(pc)
        code=self.asm(pc,new);assert len(code)==4
        self.sites[pc]=pos;self.d[pos:pos+4]=code
    def hook(self,pc,old,text):self.replace(pc,old,'b '+hex(self.append(text)))
    def finish(self):
        n=len(self.d)-self.off;struct.pack_into('<QQ',self.d,self.h+32,n,n)
        return bytes(self.d)

def necro(p):
    # A single death creates two GameObjects. Pair their Unity IDs only for
    # non-skeleton deaths, at the unique map Insert call in Body.Die. No
    # managed pointers are retained. Both main-thread collectors consume the
    # SAME record. Bounded rolling window: missing/expired IDs fail closed.
    # monotonic seq at DATA, 2x4096 bucket heads then 65536 16-byte entries
    h,f,o,v,s,ms=p.seg[-2];end=DATA+0x9000+0x100000
    assert f==6 and v+s==v+ms==0x1b31984 and v+ms<DATA<end<p.va
    struct.pack_into('<Q',p.d,h+40,end-v)
    p.hook(0xb65914,'bl 0xb80058',f'''
        bl 0xb80058
        mov x0,x28
        mov x1,xzr
        bl 0x1535b48
        cbz x0,done
        mov x1,xzr
        bl 0x153be00
        mov w19,w0
        mov x0,x20
        mov x1,xzr
        bl 0x153be00
        cbz w19,done
        cbz w0,done
        adrp x9,#{DATA:#x}
        ldr w10,[x9]
        add w10,w10,#1
        str w10,[x9]
        add x11,x9,#1,lsl #12
        add x12,x9,#5,lsl #12
        add x13,x9,#9,lsl #12
        uxth w14,w10
        add x13,x13,x14,lsl #4
        eor w14,w19,w19,lsr #12
        and w14,w14,#0xfff
        eor w15,w0,w0,lsr #12
        and w15,w15,#0xfff
        ldr w16,[x11,x14,lsl #2]
        ldr w17,[x12,x15,lsl #2]
        stp w19,w0,[x13]
        stp w16,w17,[x13,#8]
        str w10,[x11,x14,lsl #2]
        str w10,[x12,x15,lsl #2]
        done: b 0xb65918''')
    # w0=id, w1=0 for battle, 4 for map. Both links survive consumption.
    claim=p.append(f'''
        cbz w0,miss
        adrp x9,#{DATA:#x}
        ldr w10,[x9]
        add x11,x9,#1,lsl #12
        add x11,x11,x1,lsl #12
        eor w12,w0,w0,lsr #12
        and w12,w12,#0xfff
        ldr w13,[x11,x12,lsl #2]
        add x11,x9,#9,lsl #12
        loop: cbz w13,miss
        sub w14,w10,w13
        lsr w14,w14,#16
        cbnz w14,miss
        uxth w14,w13
        add x15,x11,x14,lsl #4
        ldr w16,[x15,x1]
        cmp w16,w0
        b.eq take
        add x16,x15,#8
        ldr w14,[x16,x1]
        cmp w14,w13
        b.hs miss
        mov w13,w14
        b loop
        take: str xzr,[x15]
        mov w0,#1
        ret
        miss: mov w0,wzr
        ret''')
    # Reject skeleton components before distance/transform work. The collision
    # route also needs a valid pair, which type 19 cannot receive (B657D4).
    p.hook(0xb62884,'mov x0,x19','''cbz x22,skip
        ldrb w8,[x22,#0x38]
        cbz w8,skip
        mov x0,x19
        b 0xb62888
        skip: b 0xb62924''')
    # After v43 cap/identity guards, before any mutation/constructor.
    p.hook(0x20012e0,'mov x0,x20',f'''mov w0,w23
        mov w1,wzr
        bl {claim:#x}
        cbnz w0,take
        b 0x20011b0
        take: mov w8,#1
        mov x0,x20
        b 0x20012e4''')
    # A consumed map representation is still cleaned up by stock code, but
    # never contributes to Query's count or to the collision roster.
    p.hook(0xb803b4,'sub w21,w19,#1',f'''mov x0,x23
        mov x1,xzr
        bl 0x153be00
        mov w1,#4
        bl {claim:#x}
        sub w21,w19,w0
        adrp x8,#0x181a000
        ldr x8,[x8,#0x5c8]
        ldr x0,[x8]
        b 0xb803b8''')
    p.hook(0xb80714,'ldr x1,[x24]',f'''mov x0,x19
        mov x1,xzr
        bl 0x1535b48
        cbz x0,skip
        mov x1,xzr
        bl 0x153be00
        mov w1,#4
        bl {claim:#x}
        cbz w0,discard
        ldr x1,[x24]
        b 0xb80718
        discard: b 0xb80824
        skip: b 0xb8085c''')

def build(src):
    p=Patch(src);necro(p)
    from exhume import reward
    reward(p)
    return p.finish()
