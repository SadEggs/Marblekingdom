"""Exercise the two necromancer routes from corpse flag to ArmyinFight list.
Only simulated objects. Native logic runs from signed APK. Unity world queries,
object lifetime/identity, metadata, copying and downstream Initialize are mocked.
No device access and no APK edits. Run python3 -B test_necromancer_chain.py
"""
from test_necromancer_gate import *
from io import BytesIO
from hashlib import sha256
from army_limit43 import LIB
COMP=CORPSE+0x800
DEAD,DEADTEAM,OBJLIST,CAST,NEWGO,NEWBODY,GAME,PREFAB,LEVELS,FIGHTERS,SKEL,COLLISION=[H+i*4096 for i in range(11,23)]
STOP=H+0xfe000

def sim(d,src_type,route='near',distance=.5,skill=True,seen=False,full=False):
    u=Uc(UC_ARCH_ARM64,UC_MODE_ARM)
    for _,f,o,v,fs,ms in segments(d):
        lo=v&~4095;hi=(v+ms+4095)&~4095
        u.mem_map(B+lo,hi-lo,((f&4)>>2)|(f&2)|((f&1)<<2));u.mem_write(B+v,d[o:o+fs])
    u.mem_map(H,0x100000,3)
    def put(a,val,n=8): u.mem_write(a,int(val).to_bytes(n,'little'))
    def get(a,n=8): return int.from_bytes(u.mem_read(a,n),'little')
    def x(i): return u.reg_read(X[i])
    def wr(i,v):u.reg_write(X[i],v)
    # Apply the real GOT relocations, link populated cells to synthetic klasses.
    cells={}
    for j,key in enumerate((0x728,0x5c8,0x740,0xa38,0xea0,0x8e0,0xb58,0x788,0x7b0,0x930,0xa00,0xf28,0xfb8,0x1018)):
        va=0x181a000+key
        c=B+struct.unpack_from('<Q',d,d.index(struct.pack('<QQ',va,1027))+16)[0]
        cells[key]=c;put(B+va,c);cl=H+0x20000+j*4096;put(c,cl);put(cl+0xe0,1,4);put(cl+0xb8,cl+0x100)
    put(get(cells[0xa38])+0xb8,STAT);put(STAT+0x28,FIGHTERS);put(STAT+0xb4,120,4)
    put(get(get(cells[0x728])+0xb8),GAME);put(GAME+0x30,PREFAB)
    for off in (0xc20,0xc03,0xbf6,0xc09):put(B+0x1909000+off,1,1)
    put(CAST+0x20,BODY);put(BODY+0x60,23,4);put(BODY+0x188,PARENT)
    put(PARENT+0x30,ARMY);put(PARENT+0x20,LIST);put(PARENT+0x38,ARENA)
    put(LIST+16,ARRAY);put(LIST+24,120 if full else 2,4);put(ARRAY+24,128)
    put(OBJLIST+24,1);put(OBJLIST+32,COMP)
    put(DEAD+0x188,DEADTEAM);put(DEAD+0x60,src_type,4)
    put(B+0x1b316b8,get(cells[0xa38]));put(B+0x1b31330,SEEN);put(B+0x1b31338,128)
    if seen:put(SEEN,1234,4);put(B+0x1b31340,1)
    put(SKEL+0x40,LEVELS);put(LEVELS+24,4);u.mem_write(LEVELS+32,struct.pack('<4f',2,100,1.5,120))
    events=[];reads=[]
    def hook(u,pc,size,user):
        a=pc-B;ret=0
        if a==0xbfd204:
            assert x(0)==CORPSE and x(1)==get(cells[0xf28]);ret=COMP
        elif a==0xc0aebc:
            assert x(0)==get(cells[0xea0]);ret=OBJLIST
        elif a==0x1535b0c:ret=x(0)
        elif a==0x1541878:
            pos=distance if x(0) in (COMP,CORPSE) else 0
            for i,v in enumerate((pos,0,0)):u.reg_write(r.UC_ARM64_REG_S0+i,struct.unpack('<I',struct.pack('<f',v))[0])
        elif a==0x1535b48:
            assert x(0) in (COMP,PARENT);ret=CORPSE if x(0)==COMP else PARENT
        elif a==0x156a310:assert x(0)==COLLISION;ret=CORPSE
        elif a==0x153665c:assert x(0)==CORPSE and x(1)==get(cells[0x1018]);ret=1
        elif a==0x1744190:pass
        elif a==0x1539630:ret=int(not x(0))
        elif a==0x1538ba8:ret=int(bool(x(0)))
        elif a==0x153be00:assert x(0)==CORPSE;ret=1234
        elif a==0x1538cf4:ret=x(0)
        elif a in (0x17435c0,0x17435e0):
            assert x(2)==0x90;u.mem_write(x(0),bytes(u.mem_read(x(1),x(2))));ret=x(0)
        elif a==0x17435b0:u.mem_write(x(0),bytes(x(2)));ret=x(0)
        elif a==0xba4be4:
            # Constructor mock passes through the native requested type; no type assigned by test.
            events.append(('ctor',x(1)));put(x(0),x(1),4);put(x(0)+0x3c,120,4)
        elif a==0xf78f54:assert x(0)==FIGHTERS and x(1)==19;ret=SKEL
        elif a==0xba4f18:ret=45
        elif a==0xc0b3b0:assert x(0)==PREFAB;ret=NEWGO
        elif a==0x154212c:pass
        elif a==0xbfd2ec:assert x(0)==NEWGO;ret=NEWBODY
        elif a==0xa9d4d0:pass
        elif a==0xb5fba0:
            assert x(0)==NEWBODY;events.append(('init',get(NEWBODY+0x60,4)))
        elif a==0x1538db0:assert x(0)==CORPSE and x(1)==0;events.append(('off',1234))
        elif a==0x153ccb4:assert x(0)==CORPSE;events.append(('destroy',1234))
        elif a==0xb62d70:assert x(1)==CORPSE;events.append(('try',1234));return
        elif 0x2000000<=a<0x20d0000 or 0xb50000<=a<=0xb66964:return
        else:raise AssertionError((hex(a),hex(x(30)-B)))
        wr(0,ret);u.reg_write(r.UC_ARM64_REG_PC,x(30))
    def access(u,typ,addr,size,value,user):
        if addr<=COMP+0x38<addr+size:reads.append(hex(u.reg_read(r.UC_ARM64_REG_PC)-B))
    u.hook_add(UC_HOOK_CODE,hook);u.hook_add(UC_HOOK_MEM_READ,access)
    def run(start,stop):
        u.reg_write(r.UC_ARM64_REG_SP,SP);wr(30,STOP)
        u.emu_start(B+start,stop,count=5000)
        assert u.reg_read(r.UC_ARM64_REG_PC)==stop and u.reg_read(r.UC_ARM64_REG_SP)==SP
    # AddComponent<Corpse>, TeamColor, Type test, write Corpse.canrevive.
    wr(28,DEAD);wr(0,CORPSE);run(0xb642bc,B+0xb64304)
    assert get(COMP+0x38,1)==int(src_type!=19)
    if skill:wr(0,CAST);run(0xb50424,STOP)
    wr(19,BODY);wr(20,COLLISION)
    if route=='near':run(0xb62818,B+0xb62934)
    else:run(0xb6691c,B+0xb66964)
    assert not reads,reads
    should_spawn=skill and (route!='near' or distance<1) and not seen and not full
    expected=[('try',1234)] if skill and (route!='near' or distance<1) else []
    if should_spawn:
        expected+=[('ctor',19),('init',19),('off',1234),('destroy',1234)]
        assert get(LIST+24,4)==3 and get(ARRAY+48)==NEWGO and get(NEWBODY+0x188)==PARENT
        assert get(NEWBODY+0x60,4)==19 and get(SEEN,4)==1234 and get(B+0x1b31340)==1
    else:assert get(LIST+24,4)==(120 if full else 2)
    assert events==expected,events
    return get(COMP+0x38,1),events

if __name__=='__main__':
    for apk in [APK,'marblekingdom-pt2-4.0.1-v42-local-report.apk']:
        with ZipFile(apk) as z:
            d=z.read('lib/arm64-v8a/libil2cpp.so');preset=ZipFile(BytesIO(z.read('assets/preset.zip')))
            fighters=preset.read('Streaming/Fighters.txt').decode().split('#')
            assert fighters[19].startswith('@PFb20骷髅') and fighters[23].startswith('@PFb24死灵法师')
        print(apk)
        for route in ['near','collision']:
            for k in (0,19):print(route,k,sim(d,k,route))
        for kw in [dict(seen=True),dict(full=True),dict(skill=False),dict(distance=1),dict(distance=1.1)]:sim(d,19,**kw)
        print('PASS: duplicate ID, cap, missing skill, distance >=1 rejected')
