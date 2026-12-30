"""v44 -> v45. One match-local Valhalla lock on Unity's game thread."""
import struct,sys
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'v44'))
from native44 import Patch,loads,Ks,KS_ARCH_ARM64,KS_MODE_LITTLE_ENDIAN,LIB
SRC=Path('marblekingdom-pt2-4.0.1-v44-exhume-necro.apk')
LOCK=0x1c3d000  # first byte past v44's two-index corpse cache, NOT an object field

class Rules(Patch):
    def __init__(self,src):
        assert sha256(src).hexdigest()=='4684bb44cb68c018658f61ab19d8dbec465abc306ba791b6dc0c371e9a16f452'
        self.d=bytearray(src);self.seg=list(loads(src));self.sites={}
        self.h,f,self.off,self.va,s,ms=self.seg[-1]
        assert f==5 and self.va==0x2000000 and s==ms and self.off+s==len(src)
        self.ks=Ks(KS_ARCH_ARM64,KS_MODE_LITTLE_ENDIAN)
        h,f,o,v,s,ms=self.seg[-2]
        assert f==6 and v+ms==LOCK and LOCK+1<self.va
        struct.pack_into('<Q',self.d,h+40,ms+1)
        # GCtrl.Awake resets the stock duplicate-dispatch byte. Manual calls
        # clear that byte too, so it cannot be used as a persistent lock.
        self.hook(0x200058c,'strb wzr,[x8,#0x370]',f'''
            strb wzr,[x8,#0x370]
            adrp x16,#{LOCK:#x}
            strb wzr,[x16]
            b 0x2000590''')
        # Common success path: spawned > 0 and no pending cancellation.
        # The toolbar directly calls 20021e8, NOT B9DD10, and remains exempt.
        self.hook(0x2002b34,'strb w8,[x9,#0x370]',f'''
            strb w8,[x9,#0x370]
            adrp x16,#{LOCK:#x}
            strb w8,[x16]
            b 0x2002b38''')
        # A stale ball from before activation may still collide in the scene.
        # Reject it using the original false/bounce route. Don't mark attempts.
        self.hook(0xb9dd10,'b 0x2000020',f'''
            adrp x16,#{LOCK:#x}
            ldrb w16,[x16]
            cbnz w16,blocked
            b 0x20021e8
            blocked: mov w0,wzr
            ret''')
        # Remove the old rule that treated *any* maximum of 999 as Valhalla.
        self.replace(0xba5460,'b 0x2000040','ldr w9,[x19,#0x6c]')
        # Both candidate builders filter BEFORE weighting, rolling and drawing.
        for pc,old in [(0xba26d4,'stp x30,x23,[sp,#-0x30]!'),(0xba3484,'str x30,[sp,#-0x30]!')]:
            self.hook(pc,old,f'''
                cmp w2,#44
                b.ne normal
                adrp x16,#{LOCK:#x}
                ldrb w16,[x16]
                cbz w16,normal
                mov w0,wzr
                ret
                normal: {old}
                b {pc+4:#x}''')

def build(src):return Rules(src).finish()
