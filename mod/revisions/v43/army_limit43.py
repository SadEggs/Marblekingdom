"""Apply the 120-unit ceiling only to merges and necromancer revivals.
Build from the verified v42 diagnostic APK. All addresses are image RVAs.
"""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import struct,copy,subprocess,tempfile
from keystone import Ks,KS_ARCH_ARM64,KS_MODE_LITTLE_ENDIAN
SRC=Path('marblekingdom-pt2-4.0.1-v42-report-only.apk')
OUT=Path('marblekingdom-pt2-4.0.1-v43-army-limit-test.apk')
LIB='lib/arm64-v8a/libil2cpp.so'
PRESET='831c6a665dee521ddf99ffd98e885e48772e0257d4e0890bfd65ff530bf6114f'
NATIVE='28539683531cee75dd4fc03a39ba03fc50ec903b02437b248ecb2c6f788bd848'
CERT='78dadc47d9d7941cf68aa394334d7d49b20ccec0c286059825761467e93ad90a'
# Seven existing guards, each already saves x10-x13 and NZCV and handles self.
GUARDS=tuple(0x2010f50+0x70*i for i in range(7))

def loads(d):
    ph=struct.unpack_from('<Q',d,32)[0]; stride,count=struct.unpack_from('<HH',d,54)
    for i in range(count):
        h=ph+i*stride;kind,f,o,v,_,s,ms,_=struct.unpack_from('<II6Q',d,h)
        if kind==1:yield h,f,o,v,s,ms

def build(src):
    assert sha256(src).hexdigest()==NATIVE
    data=bytearray(src);ks=Ks(KS_ARCH_ARM64,KS_MODE_LITTLE_ENDIAN)
    h,fl,off,va,sz,ms=next(e for e in loads(src) if e[3]==0x2000000)
    assert sz==ms and off+sz==len(src) and fl==5
    def asm(pc,s):return bytes(ks.asm(s,addr=pc,as_bytes=True)[0])
    def add(site,expected,body):
        pos=off+site-va;assert va<=site<va+sz
        old=asm(site,expected);assert data[pos:pos+len(old)]==old,(hex(site),old.hex(),data[pos:pos+len(old)].hex())
        data.extend(bytes(-len(data)%16));entry=va+len(data)-off
        data.extend(asm(entry,body));assert 0<entry-site<2**27
        data[pos:pos+4]=asm(site,'b '+hex(entry))
    # SoliderNum and actual roster length may be temporarily out of sync.
    # Bound each before summing (including negative values as unsigned).
    def count(ptr,reg,tmp,fail):
        return f'''ldr {reg},[{ptr},#0xf0]
        cmp {reg},#120
        b.hi {fail}
        ldr {tmp},[{ptr},#0xe8]
        cbz {tmp},{fail}
        ldr {tmp.replace('x','w')},[{tmp},#0x18]
        cmp {reg},{tmp.replace('x','w')}
        csel {reg},{reg},{tmp.replace('x','w')},hs
        cmp {reg},#120
        b.hi {fail}
        '''
    for g in GUARDS:
        fail=hex(g+0x58);ok=hex(g+0x40)
        add(g+0x28,f'ldr w13,[x11,#0xf0];cmp w13,#120;b.hs {fail};ldr w13,[x12,#0xf0];cmp w13,#120;b.hs {fail}',
            count('x11','w13','x10',fail)+count('x12','w10','x12',fail)+f'add w13,w13,w10;cmp w13,#120;b.hi {fail};b {ok}')
    # Garrison entry after stock Unity validity checks. Preserve both arguments.
    add(0x2005d0c,'ldr w5,[x0,#0xf0];cmp x1,x0', '''cmp x1,x0
        b.eq 0x2005c38
        '''+count('x0','w5','x9','0x2005c38')+count('x1','w8','x9','0x2005c38')+'''
        add w8,w5,w8
        cmp w8,#120
        b.hi 0x2005c38
        b 0x2005cb4''')
    # Last stable point before spawning, not only the early settings-based cap.
    # x27 = validated current participant count; the hook already checked the
    # parent army and the same fight list. Leave body, list & corpse untouched.
    add(0x20012dc,'mov w8,#1;mov x0,x20;mov x1,x19', '''cmp x27,#120
        b.hs 0x20011b0
        ldr x8,[sp,#0x10]
        cbz x8,0x20011b0
        ldr x8,[x8,#0x30]
        cbz x8,0x20011b0
        ldr w9,[x8,#0xf0]
        cmp w9,#120
        b.hs 0x20011b0
        ldr x9,[x8,#0xe8]
        cbz x9,roster_ok
        ldr w9,[x9,#0x18]
        cmp w9,#120
        b.hs 0x20011b0
        roster_ok:
        mov w8,#1
        b 0x20012e0''')
    struct.pack_into('<QQ',data,h+32,len(data)-off,len(data)-off)
    return bytes(data)

def verify(path):
    with ZipFile(SRC) as old,ZipFile(path) as new:
        names=lambda z:[n for n in z.namelist() if not n.startswith('META-INF/')]
        assert sorted(names(old))==sorted(names(new)) and new.testzip() is None
        assert [n for n in names(old) if old.read(n)!=new.read(n)]==[LIB]
        assert new.read(LIB)==build(old.read(LIB))
        assert sha256(new.read('assets/preset.zip')).hexdigest()==PRESET
    for p in [SRC,path]:
        report=subprocess.check_output(['apksigner','verify','--print-certs',str(p)],text=True)
        assert [s.split(': ')[-1] for s in report.splitlines() if 'certificate SHA-256 digest:' in s]==[CERT]
    subprocess.run(['zipalign','-c','-p','4',str(path)],check=True)
    print('PASS only native changed, presets identical, certificate and alignment verified',path,sha256(path.read_bytes()).hexdigest())

def pack():
    assert not OUT.exists()
    with tempfile.TemporaryDirectory(prefix='mk-army-') as temp:
        t=Path(temp)
        with ZipFile(SRC) as src,ZipFile(t/'in.apk','x') as out:
            for entry in src.infolist():
                if entry.filename.startswith('META-INF/'):continue
                raw=src.read(entry);info=copy.copy(entry);info.extra=b''
                out.writestr(info,build(raw) if entry.filename==LIB else raw,compresslevel=5)
        subprocess.run(['zipalign','-p','4',t/'in.apk',t/'aligned.apk'],check=True)
        import os
        subprocess.run(['apksigner','sign','--v4-signing-enabled','false',
            '--ks',os.environ['MK_SIGN_STORE'],'--ks-key-alias',os.environ['MK_SIGN_ALIAS'],
            '--ks-pass','env:MK_SIGN_PASS','--out',t/'signed.apk',t/'aligned.apk'],check=True)
        verify(t/'signed.apk')
        with OUT.open('xb') as f:f.write((t/'signed.apk').read_bytes())
if __name__=='__main__':pack()
