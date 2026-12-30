.class Lcom/mkpatch/GameIntro$2;
.super Ljava/lang/Object;
.source "GameIntro.java"

# interfaces
.implements Landroid/content/DialogInterface$OnClickListener;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Lcom/mkpatch/GameIntro;->show()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:Lcom/mkpatch/GameIntro;


# direct methods
.method constructor <init>(Lcom/mkpatch/GameIntro;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x8010
        }
        names = {
            null
        }
    .end annotation

    .line 72
    iput-object p1, p0, Lcom/mkpatch/GameIntro$2;->this$0:Lcom/mkpatch/GameIntro;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 0

    .line 73
    iget-object p0, p0, Lcom/mkpatch/GameIntro$2;->this$0:Lcom/mkpatch/GameIntro;

    invoke-static {p0}, Lcom/mkpatch/GameIntro;->-$$Nest$mexport(Lcom/mkpatch/GameIntro;)V

    return-void
.end method
