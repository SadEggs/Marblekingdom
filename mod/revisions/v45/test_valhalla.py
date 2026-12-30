"""Real AArch64 candidate loops, GCtrl reset and Valhalla dispatch. Unity, hero spawning,
coroutines, log output, IL2CPP list access and metadata resolution are test doubles."""
from native45 import *
from io import BytesIO
from test_necromancer_gate import Uc, UC_ARCH_ARM64, UC_MODE_ARM, UC_HOOK_CODE, X, r, H, SP
from unicorn import UC_HOOK_INTR

def simulate(d,rows,B,legacy=False):
    u=Uc(UC_ARCH_ARM64,UC_MODE_ARM)
    for _,f,o,v,s,ms in loads(d):
        low=v&~4095;u.mem_map(B+low,((v+ms+4095)&~4095)-low,((f&4)>>2)|(f&2)|((f&1)<<2));u.mem_write(B+v,d[o:o+s])
    u.mem_map(H,0x100000,3)
    def put(a,n,size=8):u.mem_write(a,n.to_bytes(size,'little'))
    def get(a,size=8):return int.from_bytes(u.mem_read(a,size),'little')
    def reg(i,n):u.reg_write(X[i],n)
    def x(i):return u.reg_read(X[i])
    def go(start,end):
        u.reg_write(r.UC_ARM64_REG_SP,SP);reg(30,B+end)
        u.emu_start(B+start,B+end,count=65000)
        assert u.reg_read(r.UC_ARM64_REG_PC)==B+end and u.reg_read(r.UC_ARM64_REG_SP)==SP,hex(u.reg_read(r.UC_ARM64_REG_PC)-B)
    RC,ARMY,TEAM,CELL,KLASS,STATIC,SRC_LIST,DST,ARRAY,INFO=[H+i*4096 for i in range(1,11)]
    state=B+0x1b31000
    put(B+0x181aa38,CELL);put(CELL,KLASS);put(KLASS+0xe0,1,4);put(KLASS+0xb8,STATIC)
    put(STATIC+16,SRC_LIST);put(SRC_LIST+24,len(rows),4);put(B+0x181bec8,CELL)
    put(B+0x1909d92,1,1);put(B+0x1909d94,1,1);put(ARMY+0xb8,TEAM);put(TEAM+0x6c,1,1)
    put(DST+16,ARRAY);put(ARRAY+24,len(rows));put(B+0x1b31314,1,4)
    for i,row in enumerate(rows):
        obj=INFO+256*i
        put(obj+0x28,int(row[2]),4);put(obj+0x2c,int(row[3]),4)
        u.mem_write(obj+0x6c,struct.pack('<iff',int(row[6]),float(row[5]),float(row[7])))
    events=[];count=0
    def mock(u,pc,size,data):
        a=pc-B;value=0
        if a==0xf78f54:
            assert x(0)==SRC_LIST and x(1)<len(rows);value=INFO+256*x(1)
        elif a==0x2002338:
            events.append('effect');put(state+0x380,count,4)
            u.reg_write(r.UC_ARM64_REG_PC,B+0x2002aec);reg(5,count);return
        elif a==0x2000300:events.append(('result',x(0),x(1)))
        elif a in (0xa7a868,0xba2ad0):value=1
        elif a==0x2003100:put(state+0x590,0,1) # manual animation completed
        elif a==0x2000b24:pass
        elif a not in (0xa9d4d0,0x1539630,0x1539ce4,0xba2988,0xba2a2c):raise AssertionError(hex(a))
        reg(0,value);u.reg_write(r.UC_ARM64_REG_PC,x(30))
    for a in (0xf78f54,0x2002338,0x2000300,0xa7a868,0xba2ad0,0x2003100,0x2000b24,0xa9d4d0,0x1539630,0x1539ce4,0xba2988,0xba2a2c):
        u.hook_add(UC_HOOK_CODE,mock,begin=B+a,end=B+a)
    u.hook_add(UC_HOOK_INTR,lambda u,n,d:reg(0,2**64-1)) # diagnostic file unavailable
    def pool(timer=False,occasion=2,clock=100):
        put(ARMY+0x99,int(occasion==2),1);put(ARMY+0x9a,int(occasion==4),1)
        u.mem_write(RC+0x60,struct.pack('<f',clock));put(DST+24,0,4)
        reg(19,RC);reg(20,ARMY);reg(26,CELL)
        if timer:
            reg(23,DST);reg(25,CELL);reg(27,CELL);go(0xba2ecc,0xba2f9c)
        else:
            reg(22,DST);reg(24,CELL);reg(25,CELL);go(0xb9e974,0xb9ea48)
        return [(get(ARRAY+32+i*8)-INFO)//256 for i in range(get(DST+24,4))]
    def activate(route,spawned,ok):
        nonlocal count
        events.clear();count=spawned;reg(0,RC);reg(1,ARMY)
        if route=='manual':
            reg(20,ARMY);reg(21,RC);go(0x200b5ec,0x200b634);result=x(6)
        else:
            pc={'collision':0xb9bff0,'other':0xb9c228,'award':0xb9f870}[route];go(pc,pc+4);result=x(0)
        assert result==int(ok),(route,events,result)
        if ok:assert events==['effect',('result',int(route=='manual'),1)],events
        if not ok and spawned:assert not events,events
        assert not get(state+0x378,1) and not get(state+0x5d4,1)
    def reset():
        go(0x2000588,0x2000594);assert not get(state+0x370,1)
        if not legacy:assert not get(B+LOCK,1)
    reset();initial=pool();assert 44 in initial and 49 in initial
    if legacy:
        activate('manual',3,True);assert pool()==initial and get(RC+0x72,1)==0
        print('v44 reproduced: manual success leaves #44 in death-reward pool');return initial
    assert 44 not in pool(clock=64) and 44 in pool(clock=65)
    assert pool()==initial and not get(B+LOCK,1)
    timed=pool(True);normal=pool(occasion=1);city=pool(occasion=4)
    # Force timed eligibility solely in emulated memory; actual preset is occasion 2.
    def timer_eligible():
        put(INFO+44*256+0x28,3,4);result=pool(True);put(INFO+44*256+0x28,2,4);return result
    eligible=timer_eligible();assert 44 in eligible
    for route in ('manual','collision','other','award'):
        reset();assert pool()==initial
        activate(route,0,False);assert pool()==initial and not get(B+LOCK,1)
        activate(route,1,True);assert get(B+LOCK,1)==1 and pool()==[n for n in initial if n!=44]
        assert pool(True)==timed and pool(occasion=1)==normal and pool(occasion=4)==city
        assert timer_eligible()==[n for n in eligible if n!=44]
        for stale in ('collision','other','award'):activate(stale,1,False)
        activate('manual',2,True);activate('manual',0,False);activate('manual',1,True)
        assert 44 not in pool() and get(B+LOCK,1)==1
        # Even a replacement RewardController or different occurrence cap cannot unlock it.
        RC=H+0x20000;put(INFO+44*256+0x6c,17,4);assert 44 not in pool()
        put(INFO+44*256+0x6c,999,4)
    reset();assert pool()==initial
    # A different reward with max 999 is subject only to its real occurrence count.
    reg(19,INFO);reg(20,TEAM);put(TEAM+0x18,RC);put(RC+0x72,1,1);put(INFO+0x6c,999,4)
    reg(0,1);reg(8,2);go(0xba5460,0xba5468);assert x(9)==999
    print('PASS',hex(B),'full candidate loops, threshold, 4 routes, failure, retries, stale balls, new match')
    return initial

def check(d,raw):
    rows=[s.splitlines() for s in ZipFile(BytesIO(raw)).read('Streaming/Rewards.txt').decode().split('#')]
    expected=simulate(ZipFile(SRC).read(LIB),rows,0x7230000000,True)
    for base in (0x7331480000,0x70ad02c000):assert simulate(d,rows,base)==expected

if __name__=='__main__':
    from preset45 import PRESET
    check(build(ZipFile(SRC).read(LIB)),PRESET.read_bytes())
