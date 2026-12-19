typedef unsigned long u64;
typedef unsigned int u32;
typedef int s32;
typedef unsigned long uptr;
typedef struct { float x; float y; } Vector2;

#define LINK_ADDR 0x20c0000UL
/* This is in the padding immediately after the existing .mk.data section;
   it is not part of the history ring at 0x1b30014. The repacker extends the
   writable PT_LOAD by 0x30 bytes and zeroes this location. */
#define OFF_STATE 0x1b31990UL

extern char mk_anchor[];
static inline uptr load_base(void) { uptr p; __asm__ volatile("adrp %0, mk_anchor\n\tadd %0, %0, :lo12:mk_anchor" : "=r"(p)); return p - LINK_ADDR; }

typedef void* (*fn_string_new)(const char*);
typedef void* (*fn_find_go)(void*, void*);
typedef void* (*fn_get_transform)(void*, void*);
typedef void* (*fn_get_parent)(void*, void*);
typedef void* (*fn_transform_find)(void*, void*, void*);
typedef void* (*fn_instantiate)(void*, void*, void*);
typedef void* (*fn_get_component)(void*, void*, void*);
typedef void* (*fn_get_component_name)(void*, void*, void*);
typedef void* (*fn_get_comp_cached)(void*, const char*);
typedef void* (*fn_get_component_transform)(void*, void*);
typedef void (*fn_set_name)(void*, void*, void*);
typedef void* (*fn_get_gameobject)(void*, void*);
typedef void (*fn_destroy)(void*, void*);
typedef int (*fn_op_eq)(void*, void*, void*);
typedef int (*fn_is_pressed)(void*, void*);
typedef int (*fn_set_text_child)(void*, const char*, const char*);
typedef u32 (*fn_gchandle_new)(void*, int);
typedef void (*fn_gchandle_free)(u32);
typedef void* (*fn_gchandle_get)(u32);
typedef Vector2 (*fn_get_anchored)(void*, void*);
typedef void (*fn_set_anchored)(void*, Vector2, void*);
typedef void (*fn_set_first)(void*, void*);
typedef void (*fn_wb)(void**, void*);
typedef int (*fn_clear_onclick)(void*);
typedef void (*fn_menu_update)(void*);
typedef void (*fn_body_die)(void*, void*);
typedef void (*fn_body_resur)(void*, void*, void*);
typedef void* (*fn_object_get_class)(void*);
typedef void* (*fn_class_get_type)(void*);
typedef void* (*fn_type_get_object)(void*);
typedef void* (*fn_get_name)(void*, void*);
typedef void* (*fn_find_objects_type)(void*, int, void*);
typedef void* (*fn_component_get_transform)(void*, void*);
typedef void* (*fn_transform_get_parent)(void*, void*);
typedef void* (*fn_text_get_text)(void*, void*);

#define OFF_STRING_NEW        0xa7aa38UL
#define OFF_BODY_RESUR_OLD    0x2000d04UL
#define OFF_BODY_DIE_OLD      0x2007efcUL
#define OFF_GET_COMPONENT     0x1535b84UL
#define OFF_GET_COMPONENT_NAME 0x1535d9cUL
#define OFF_GET_TRANSFORM     0x1538cf4UL
#define OFF_COMPONENT_GET_TRANSFORM 0x1535b0cUL
#define OFF_GET_PARENT        0x1541770UL
#define OFF_TRANSFORM_FIND    0x154253cUL
#define OFF_SET_FIRST         0x1542470UL
#define OFF_GET_NAME          0x153c178UL
#define OFF_FIND_OBJECTS_TYPE 0x153ce60UL
#define OFF_OBJECT_GET_CLASS  0xa7a9c8UL
#define OFF_CLASS_GET_TYPE    0xa7a1acUL
#define OFF_TYPE_GET_OBJECT   0xa7aaacUL
#define OFF_TEXT_GET_TEXT     0x1729d7cUL
#define OFF_FIND_GO           0x1539130UL
#define OFF_GET_GAMEOBJECT    0x1535b48UL
#define OFF_SET_NAME          0x153c228UL
#define OFF_INSTANTIATE       0x153ca64UL
#define OFF_DESTROY           0x153ccb4UL
#define OFF_OP_EQUALITY       0x1539630UL
#define OFF_IS_PRESSED        0x1725d80UL
#define OFF_GET_COMPONENT_TRANSFORM 0x1535b0cUL
#define OFF_GET_PARENT2       0x1541770UL
#define OFF_GET_ANCHORED      0x1540c14UL
#define OFF_SET_ANCHORED      0x1540ca4UL
#define OFF_MENU_UPDATE       0x200a2b8UL
#define OFF_GET_COMP_CACHED   0x20103fcUL
#define OFF_SET_TEXT_CHILD    0x20105a0UL
#define OFF_CLEAR_ONCLICK     0x20106d8UL
#define OFF_GCHANDLE_NEW      0xa7a868UL
#define OFF_GCHANDLE_FREE     0xa7a8f0UL
#define OFF_GCHANDLE_GET      0xa7a8a8UL
#define OFF_WB                0xa9d4d0UL
#define OFF_BOARD_UPGRADE     0xb5e16cUL

static inline volatile u32* state_ptr(uptr base) { return (volatile u32*)(base + OFF_STATE); }

static void clear_team(void* team, fn_wb wb) {
    if (!team) return;
    void** f1=(void**)((char*)team+0x120), **f2=(void**)((char*)team+0x128), **f3=(void**)((char*)team+0x130);
    if (*f1) { *f1=0; wb(f1,0); }
    if (*f2) { *f2=0; wb(f2,0); }
    if (*f3) { *f3=0; wb(f3,0); }
}

/* Il2Cpp List<T> stores an Il2CppArray* at List+0x10. The element data is
   array+0x20, not List+0x10. */
static void clear_army_list(void* list, fn_wb wb, fn_op_eq eq) {
    if (!list) return;
    void* array=*(void**)((char*)list+0x10); int n=*(int*)((char*)list+0x18);
    if (!array || n<=0 || n>20000) return;
    void** items=(void**)((char*)array+0x20);
    for (int i=0;i<n;i++) { void* army=items[i]; if (!army || eq(army,0,0)) continue; void* team=*(void**)((char*)army+0xb8); if (team && !eq(team,0,0)) clear_team(team,wb); }
}

static void disband_all(void* gctrl, uptr base) {
    if (!gctrl) return;
    fn_wb wb=(fn_wb)(base+OFF_WB); fn_op_eq eq=(fn_op_eq)(base+OFF_OP_EQUALITY);
    clear_army_list(*(void**)((char*)gctrl+0x48),wb,eq);
    clear_army_list(*(void**)((char*)gctrl+0x50),wb,eq);
}

static void place_button(uptr base, void* button_t, void* orig_t, void* parent) {
    fn_transform_find find=(fn_transform_find)(base+OFF_TRANSFORM_FIND); fn_get_anchored get=(fn_get_anchored)(base+OFF_GET_ANCHORED); fn_set_anchored set=(fn_set_anchored)(base+OFF_SET_ANCHORED); fn_string_new sn=(fn_string_new)(base+OFF_STRING_NEW);
    Vector2 po=get(orig_t,0); void* b12=find(parent,sn("Button (12)"),0); Vector2 np;
    if (b12) { Vector2 p12=get(b12,0); float pitch=po.y-p12.y; if (pitch<8.0f||pitch>100.0f) pitch=60.0f; np.x=p12.x; np.y=p12.y-pitch; } else { np.x=po.x; np.y=po.y-60.0f; }
    set(button_t,np,0);
}

static u32 create_button(uptr base) {
    fn_string_new sn=(fn_string_new)(base+OFF_STRING_NEW); fn_find_go find=(fn_find_go)(base+OFF_FIND_GO); fn_get_transform gt=(fn_get_transform)(base+OFF_GET_TRANSFORM); fn_get_parent gp=(fn_get_parent)(base+OFF_GET_PARENT); fn_instantiate inst=(fn_instantiate)(base+OFF_INSTANTIATE); fn_set_name setn=(fn_set_name)(base+OFF_SET_NAME); fn_get_component gc=(fn_get_component)(base+OFF_GET_COMPONENT); fn_destroy destroy=(fn_destroy)(base+OFF_DESTROY); fn_get_comp_cached cached=(fn_get_comp_cached)(base+OFF_GET_COMP_CACHED); fn_clear_onclick clear=(fn_clear_onclick)(base+OFF_CLEAR_ONCLICK); fn_set_text_child text=(fn_set_text_child)(base+OFF_SET_TEXT_CHILD); fn_gchandle_new gh=(fn_gchandle_new)(base+OFF_GCHANDLE_NEW);
    void* orig=find(sn("MKAllDestroy"),0); if(!orig)return 0; void* ot=gt(orig,0); if(!ot)return 0; void* parent=gp(ot,0); if(!parent)return 0;
    void* bt=cached((void*)(base+0x1b316e8UL),"Button"); if(!bt)return 0; void* button=0; void* button_t=0;
    void* existing=find(sn("MKDisbandAll"),0); if(existing){button_t=gt(existing,0);if(button_t)button=gc(button_t,bt,0);if(!button){destroy(existing,0);button_t=0;}}
    if(!button){void* clone=inst(orig,parent,0);if(!clone)return 0;button_t=gt(clone,0);if(!button_t){destroy(clone,0);return 0;}setn(clone,sn("MKDisbandAll"),0);button=gc(button_t,bt,0);if(!button){destroy(clone,0);return 0;}}
    if(!text(button_t,"Text","全体解散联盟")){void* go=((fn_get_gameobject)(base+OFF_GET_GAMEOBJECT))(button_t,0);if(go)destroy(go,0);return 0;}
    /* Never leave the cloned destructive callback attached. */
    if(!clear(button)) { void* go=((fn_get_gameobject)(base+OFF_GET_GAMEOBJECT))(button_t,0); if(go)destroy(go,0); return 0; }
    place_button(base,button_t,ot,parent); return (u32)gh(button,0);
}

static int refresh_button(uptr base,void* button) {
    fn_string_new sn=(fn_string_new)(base+OFF_STRING_NEW); fn_find_go find=(fn_find_go)(base+OFF_FIND_GO); fn_get_transform gt=(fn_get_transform)(base+OFF_GET_TRANSFORM); fn_get_parent gp=(fn_get_parent)(base+OFF_GET_PARENT); void* orig=find(sn("MKAllDestroy"),0);if(!orig)return 0;void* ot=gt(orig,0);if(!ot)return 0;void* parent=gp(ot,0);if(!parent)return 0;void* bt=((fn_get_component_transform)(base+OFF_GET_COMPONENT_TRANSFORM))(button,0);if(!bt)return 0;place_button(base,bt,ot,parent);return 1;
}

static int str_eq(void* s, const char* utf8) {
    if(!s||!utf8)return 0; /* compare only the short known label after UTF-8->UTF-16 conversion is avoided */
    int n=*(int*)((char*)s+0x10); int want=0; for(const unsigned char*p=(const unsigned char*)utf8;*p;p++){ if((*p&0x80)==0)want++; else if((*p&0xe0)==0xc0){want++;p++;} else if((*p&0xf0)==0xe0){want++;p+=2;} else if((*p&0xf8)==0xf0){want+=2;p+=3;} }
    if(n!=want)return 0; const unsigned char*p=(const unsigned char*)utf8; int i=0; while(*p){unsigned c;if((*p&0x80)==0)c=*p++;else if((*p&0xe0)==0xc0){c=(*p++&31)<<6;c|=*p++&63;}else if((*p&0xf0)==0xe0){c=(*p++&15)<<12;c|=(*p++&63)<<6;c|=*p++&63;}else{c=0x10000+((*p++&7)<<18);c|=(*p++&63)<<12;c|=(*p++&63)<<6;c|=*p++&63;} if(c<=0xffff){if(*(unsigned short*)((char*)s+0x14+i*2)!=c)return 0;i++;}else{return 0;}} return 1;
}

/* Find the live button by its localized Text and promote its Transform. This
   uses only non-generic Unity APIs and runs at most once per 30 frames. */
static void order_export_button(void* gctrl, uptr base) {
    fn_get_component_name gcn=(fn_get_component_name)(base+OFF_GET_COMPONENT_NAME); fn_get_transform gt=(fn_get_transform)(base+OFF_GET_TRANSFORM); fn_get_gameobject ggo=(fn_get_gameobject)(base+OFF_GET_GAMEOBJECT); fn_object_get_class cls=(fn_object_get_class)(base+OFF_OBJECT_GET_CLASS); fn_class_get_type ctype=(fn_class_get_type)(base+OFF_CLASS_GET_TYPE); fn_type_get_object tob=(fn_type_get_object)(base+OFF_TYPE_GET_OBJECT); fn_find_objects_type fo=(fn_find_objects_type)(base+OFF_FIND_OBJECTS_TYPE); fn_get_parent gp=(fn_get_parent)(base+OFF_GET_PARENT); fn_transform_find tf=(fn_transform_find)(base+OFF_TRANSFORM_FIND); fn_text_get_text tg=(fn_text_get_text)(base+OFF_TEXT_GET_TEXT); fn_set_first first=(fn_set_first)(base+OFF_SET_FIRST); fn_string_new sn=(fn_string_new)(base+OFF_STRING_NEW);
    void* canvas=*(void**)((char*)gctrl+0x78); if(!canvas)return; void* rootgo=ggo(canvas,0); if(!rootgo)return; void* type=tob(ctype(cls(rootgo))); if(!type)return; void* arr=fo(type,1,0); if(!arr)return; int n=*(int*)((char*)arr+0x18);if(n<=0||n>50000)return;void**items=(void**)((char*)arr+0x20);
    for(int i=0;i<n;i++){void* go=items[i];if(!go)continue;void* t=gt(go,0);if(!t)continue;void* child=tf(t,sn("Text"),0);if(!child)child=tf(t,sn("Text (Legacy)"),0);if(!child)continue;void* txt=gcn(child,sn("Text"),0);if(!txt)continue;void* val=tg(txt,0);if(str_eq(val,"导出战神榜")){first(t,0);return;}}
}

static void tick(void* gctrl) {
    uptr base=load_base(); volatile u32*st=state_ptr(base); fn_gchandle_get get=(fn_gchandle_get)(base+OFF_GCHANDLE_GET); fn_gchandle_free freeh=(fn_gchandle_free)(base+OFF_GCHANDLE_FREE); fn_op_eq eq=(fn_op_eq)(base+OFF_OP_EQUALITY); fn_is_pressed pressed=(fn_is_pressed)(base+OFF_IS_PRESSED); u32 h=st[0]; void*button=0;
    if(h){button=get(h);if(!button||eq(button,0,0)){freeh(h);st[0]=st[1]=0;button=0;h=0;}}
    if(!button){u32 nh=create_button(base);if(!nh)return;st[0]=nh;st[1]=0;h=nh;button=get(nh);if(!button)return;}
    int p=pressed(button,0)?1:0,prev=(int)st[1];st[1]=(u32)p;if(p&&!prev)disband_all(gctrl,base);
    if(++st[2]%30==0){if(!refresh_button(base,button)){void*go=((fn_get_gameobject)(base+OFF_GET_GAMEOBJECT))(button,0);if(go)((fn_destroy)(base+OFF_DESTROY))(go,0);freeh(h);st[0]=st[1]=0;}}
}

static void body_die_wrapper(void* self, void* method) {
    uptr base=load_base(); ((fn_body_die)(base+OFF_BODY_DIE_OLD))(self,method);
    if(!self)return; int type=*(int*)((char*)self+0x60); if(type!=20)return; void*dead=*(void**)((char*)self+0x20); if(!dead)return; void*dt=((fn_get_transform)(base+OFF_GET_TRANSFORM))(dead,0); void*c=dt?((fn_get_component_name)(base+OFF_GET_COMPONENT_NAME))(dt,((fn_string_new)(base+OFF_STRING_NEW))("Corpse"),0):0; if(c)*(unsigned char*)((char*)c+0x38)=0;
}
static void* corpse_body(uptr base, void* corpse) {
    if (!corpse) return 0;
    fn_get_component_name gc=(fn_get_component_name)(base+OFF_GET_COMPONENT_NAME);
    void* ct=((fn_get_transform)(base+OFF_GET_TRANSFORM))(corpse,0);
    void* b=ct?gc(ct,((fn_string_new)(base+OFF_STRING_NEW))("Body"),0):0;
    if (b) return b;
    /* Corpse.Body is a Rigidbody2D at CorpseComponent+0x30; the Body
       component is on the same GameObject, not necessarily the corpse root. */
    void* cc=ct?gc(ct,((fn_string_new)(base+OFF_STRING_NEW))("Corpse"),0):0;
    void* rb=cc?*(void**)((char*)cc+0x30):0;
    if (!rb) return 0;
    void* go=((fn_get_gameobject)(base+OFF_GET_GAMEOBJECT))(rb,0);
    void* bt=go?((fn_get_transform)(base+OFF_GET_TRANSFORM))(go,0):0;
    return bt ? gc(bt,((fn_string_new)(base+OFF_STRING_NEW))("Body"),0) : 0;
}
static void body_resur_wrapper(void* self, void* corpse, void* method) {
    uptr base=load_base(); if(corpse){void*ct=((fn_get_transform)(base+OFF_GET_TRANSFORM))(corpse,0);void*c=ct?((fn_get_component_name)(base+OFF_GET_COMPONENT_NAME))(ct,((fn_string_new)(base+OFF_STRING_NEW))("Corpse"),0):0;if(c&&*(unsigned char*)((char*)c+0x38)==0)return;void*b=corpse_body(base,corpse);if(b){*(int*)((char*)b+0x60)=20;*(unsigned char*)((char*)b+0xb7)=1;*(unsigned char*)((char*)b+0xb8)=1;}}
    ((fn_body_resur)(base+OFF_BODY_RESUR_OLD))(self,corpse,method);
}

void mk_disband_wrapper(void* gctrl) {
    uptr base=load_base(); ((fn_menu_update)(base+OFF_MENU_UPDATE))(gctrl); tick(gctrl); volatile u32*st=state_ptr(base); if(++st[3]>=30){st[3]=0;order_export_button(gctrl,base);} }
void mk_body_die_wrapper(void* self, void* method){body_die_wrapper(self,method);}
void mk_body_resur_wrapper(void* self, void* corpse, void* method){body_resur_wrapper(self,corpse,method);}
