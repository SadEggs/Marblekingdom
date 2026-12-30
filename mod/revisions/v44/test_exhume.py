"""Exercise both #43 dispatches through native saved hero choice, roster and ally writes.
Unity APIs, runtime metadata, RNG return, list Remove and UI are test doubles.
"""
from native44 import *
from test_necromancer_gate import Uc, UC_ARCH_ARM64, UC_MODE_ARM, UC_HOOK_CODE, X, r, H, SP

def run(d,B,second,dead,heroes,expect=None,ally=False,roll=None,invalid=False):
    u=Uc(UC_ARCH_ARM64,UC_MODE_ARM)
    for _,f,o,v,s,ms in loads(d):
        lo=v&~4095;hi=(v+ms+4095)&~4095
        u.mem_map(B+lo,hi-lo,((f&4)>>2)|(f&2)|((f&1)<<2));u.mem_write(B+v,d[o:o+s])
    u.mem_map(H,0x100000,3)
    def put(a,v,n=8):u.mem_write(a,int(v).to_bytes(n,'little'))
    def get(a,n=8):return int.from_bytes(u.mem_read(a,n),'little')
    def x(i):return u.reg_read(X[i])
    def wr(i,v):u.reg_write(X[i],v)
    def color(a,k):u.mem_write(a,struct.pack('<4f',0.1*k,0.25,0.375,1))
    (ball,prize,rc,winner,fight,flist,farmy,boards,saved,items,prefab,go,army,roster,units)=[H+0x1000*i for i in range(1,16)]
    klass={}
    for j,key in enumerate((0x728,0x700,0x5c8,0xd30,0xb30,0x1e18,0x930,0x970,0x9e0,0xa10,0xa00,0x1e28,0x6f8)):
        va=0x181a000+key
        cell=B+struct.unpack_from('<Q',d,d.index(struct.pack('<QQ',va,1027))+16)[0]
        put(B+va,cell);cl=H+0x20000+j*4096;klass[key]=cl;put(cell,cl);put(cl+0xe0,1,4);put(cl+0xb8,cl+0x100)
    for off in (0xd9d,0xc09,0xc08):put(B+0x1909000+off,1,1)
    put(klass[0x728]+0x108,saved);put(klass[0x700]+0x100,rc)
    put(rc+0x28,prefab);put(prize+0x20,rc);put(prize+0x28,43,4)
    put(ball+0x58,winner);put(ball+0x38,fight);put(fight+0x20,flist);put(fight+0x45,1,1);put(farmy+0x30,winner)
    put(army+0xe8,roster);put(roster+16,units);put(units+24,4)
    board=lambda k:H+0x40000+k*4096
    team=lambda k:board(k)+512
    hero=lambda j:H+0x50000+j*4096
    put(boards+24,5)
    for k in range(5):
        put(boards+32+8*k,board(k));put(board(k)+32,team(k));put(board(k)+40,int(k not in dead),1)
        put(team(k)+0x118,board(k));put(team(k)+40,k,4);color(team(k)+44,k)
    put(winner+0xb8,team(0));put(saved+16,items);put(saved+24,len(heroes),4);put(items+24,0 if invalid else len(heroes))
    if ally:put(team(0)+0x120,board(4));put(team(4)+0x120,board(0))
    for j,(k,level,kind) in enumerate(heroes):
        put(items+32+j*8,hero(j));color(hero(j)+16,k);put(hero(j)+0x20,kind,4);put(hero(j)+0x30,level,4)
    removed=[];spawned=[];rng=[];finish=[]
    def step(u,pc,size,user):
        a=pc-B;ret=0
        if a in (0xb9c624,0xb9cb7c,0xb9c668):
            finish.append(a)
            if a!=0xb9c624:assert (x(0),x(1),x(2))==(rc,winner,43)
            u.emu_stop();return
        if 0xb9bd18<=a<0xb9cbcc or 0xb9d224<=a<0xb9dc80 or 0x20c2700<=a<0x20d0000:return
        if a==0x17435b0:u.mem_write(x(0),bytes(x(2)));ret=x(0)
        elif a==0xc0aebc:assert x(0)==klass[0xd30];ret=boards
        elif a==0x1533c98:
            assert x(0)==0 and x(2)==0 and roll is not None
            rng.append(x(1));ret=roll
            for i in range(1,18):wr(i,0xdead)
        elif a==0xf78f54:assert x(0)==flist and x(1)==0;ret=farmy
        elif a==0xf7a5d4:assert x(0)==saved;removed.append(x(1));ret=1
        elif a==0xba4be4:put(x(0),x(1),4)
        elif a==0x17435c0:u.mem_write(x(0),bytes(u.mem_read(x(1),x(2))));ret=x(0)
        elif a==0xc0b3b0:assert x(0)==prefab;spawned.append(go);ret=go
        elif a in (0x1538cf4,0x1535b0c):ret=x(0)
        elif a==0xbfd2ec:assert x(0)==go;ret=army if x(1)==klass[0x9e0] else go
        elif a==0x1538ba8:ret=int(bool(x(0)))
        elif a==0x1539630:ret=int(x(0)==x(1))
        elif a in (0xb5418c,0xb53e24):assert x(0)==army
        elif a in (0x1541878,0x1541918,0x1542aac,0x15429cc,0xa9d4d0,0x127fb3c,0xb81570):pass
        else:raise AssertionError((hex(a),hex(x(30)-B)))
        wr(0,ret);u.reg_write(r.UC_ARM64_REG_PC,x(30))
    u.hook_add(UC_HOOK_CODE,step);u.reg_write(r.UC_ARM64_REG_SP,SP)
    wr(20,ball);wr(21,prize);wr(8,43);wr(19,H+0x30000)
    u.emu_start(B+(0xb9c154 if second else 0xb9bf7c),B+0xb9cbcc,count=10000)
    assert u.reg_read(r.UC_ARM64_REG_SP)==SP and x(20)==(rc if second and expect is not None else ball)
    assert rng==([2] if roll is not None else []),rng
    if expect is None:
        assert finish==[0xb9c624] and not removed and not spawned and get(fight+0x45,1)==1,finish
    else:
        k,level,kind=heroes[expect]
        assert finish==[0xb9cb7c if second else 0xb9c668] and get(fight+0x45,1)==0,finish
        assert removed==[hero(expect)] and spawned==[go] and get(army+0xb8)==team(k)
        assert get(roster+24,4)==get(army+0xf0,4)==1 and get(units+32,4)==kind and get(units+32+0x30,4)==level
        assert get(team(0)+(0x128 if ally else 0x120))==board(k) and get(team(k)+0x120)==board(0)
        if ally:assert get(team(k)+0x128)==board(4) and get(team(4)+0x128)==board(k)

def check(d):
    pool=[(1,3,1),(1,20,8),(2,9,2),(4,55,8),(2,77,19)]
    for second in (False,True):
        B=0x73b4000000 if second else 0x7140ac0000
        def t(*args,**kw):run(d,B,second,*args,**kw)
        t([],pool);t([1],[]);t([3],pool);t([1],pool,invalid=True);t([2],[(2,9,19)])
        t([1],pool,1);t([1],pool,1,ally=True);t([1,2],pool,1,roll=0);t([1,2],pool,2,roll=1)
        t([1,2],[(2,9,3)],0);t([1,2],pool,2,ally=True,roll=1)
    print('PASS 22 #43 cases: both routes, bounce, strongest, skipped first, RNG, reciprocal allies')

if __name__=='__main__':check(build(ZipFile(SRC).read(LIB)))
