"""Only change the choice inside GrantRandomSavedSolider2 (#43, both collision paths)."""

def reward(p):
    # In the one-existing-ally path x8 is the revived team. Its first link
    # is the winner; the SECOND is the old ally missing a reciprocal link.
    # Never overwrite an unrelated existing link on the old ally.
    p.hook(0xb9dad4,'ldr x9,[x8,#0x120]','''
        ldr x9,[x8,#0x128]
        cbz x9,skip
        ldr x10,[x9,#0x20]
        cbz x10,skip
        ldr x11,[x10,#0x128]
        cbnz x11,skip
        b 0xb9dbbc
        skip: b 0xb9dbd4''')
    # x19=winner Army, x21=RewardController, x23=GCtrl metadata cell,
    # x0=FindObjectsOfType<Board>(). Original prologue owns x19..x29.
    # First count boards with at least one usable saved hero, then choose
    # one board, not one hero, so larger casualty pools get no extra weight.
    # Reuse stock Color.op_Equality tolerance and the real remove/spawn/link code.
    p.hook(0xb9d39c,'cbz x0,0xb9dc80','''
        cbz x0,no
        cbz x19,no
        mov x24,x0
        mov w26,#-1
        pass_start:
        ldr x1,[x19,#0xb8]
        cbz x1,no
        ldr x2,[x1,#0x118]
        cbz x2,no
        ldr x3,[x23]
        ldr x3,[x3,#0xb8]
        ldr x3,[x3,#8]
        cbz x3,no
        ldr x4,[x3,#0x10]
        cbz x4,no
        ldr w5,[x3,#0x18]
        cmp w5,#1
        b.lt no
        ldr x6,[x4,#0x18]
        cmp x5,x6
        b.hi no
        ldr x6,[x24,#0x18]
        cbz x6,no
        lsr x7,x6,#32
        cbnz x7,no
        adrp x7,#0x3ce000
        ldr s5,[x7,#0x92c]
        mov w27,wzr
        mov x7,xzr
        board:
        cmp x7,x6
        b.hs end_pass
        add x8,x24,x7,lsl #3
        add x7,x7,#1
        ldr x25,[x8,#0x20]
        cbz x25,board
        cmp x25,x2
        b.eq board
        ldrb w8,[x25,#0x28]
        cbnz w8,board
        ldr x8,[x25,#0x20]
        cbz x8,board
        cmp x8,x1
        b.eq board
        ldr x9,[x8,#0x118]
        cmp x9,x25
        b.ne board
        ldur q4,[x8,#0x2c]
        mov x9,xzr
        mov x20,xzr
        mov w12,#-1
        hero:
        cmp x9,x5
        b.hs end_hero
        add x10,x4,x9,lsl #3
        add x9,x9,#1
        ldr x10,[x10,#0x20]
        cbz x10,hero
        ldr w11,[x10,#0x20]
        cmp w11,#19
        b.eq hero
        tbnz w11,#31,hero
        ldr w11,[x10,#0x30]
        cmp w11,w12
        b.le hero
        ldr q0,[x10,#0x10]
        fsub v0.4s,v0.4s,v4.4s
        fmul v0.4s,v0.4s,v0.4s
        faddp v0.4s,v0.4s,v0.4s
        faddp s0,v0.2s
        fcmp s0,s5
        b.pl hero
        mov w12,w11
        mov x20,x10
        b hero
        end_hero:
        cbz x20,board
        cmp w27,w26
        b.eq selected
        add w27,w27,#1
        b board
        end_pass:
        cmn w26,#1
        b.ne no
        cbz w27,no
        mov w26,wzr
        cmp w27,#1
        b.eq pass_start
        mov w0,wzr
        mov w1,w27
        mov x2,xzr
        bl 0x1533c98
        cmp w0,w27
        b.hs no
        mov w26,w0
        b pass_start
        selected: b 0xb9d56c
        no: b 0xb9d8c8
    ''')
