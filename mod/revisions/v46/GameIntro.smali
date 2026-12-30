.class public final Lcom/mkpatch/GameIntro;
.super Ljava/lang/Object;
.source "GameIntro.java"


# static fields
.field private static final INTRO:Ljava/lang/String; = "\u6e38\u620f\u539f\u4f5c\u8005\uff1aYoutube@Lost Marbles\n\u4e8c\u521b\u4f5c\u8005\uff08\u624b\u673a\u7aef\u539f\u7248\uff09\uff1aB\u7ad9@\u98de\u7fbdyxy\nMOD\u9b54\u6539\u4f5c\u8005\uff1aB\u7ad9@_NFD404NFD_\nGitHub\uff1aSadeggs\n\n\u672c\u6e38\u620f\u81ea\u5236mod\u7248\u672c\u514d\u8d39\u5f00\u6e90\uff0c\u5730\u5740\uff1ahttps://github.com/SadEggs/Marblekingdom\n\u5982\u679c\u4f60\u662f\u4ece\u5176\u4ed6\u5e73\u53f0\u8d2d\u4e70\u5230\u7684\uff0c\u90a3\u4e48\u4f60\u6700\u597d\u8d76\u7d27\u9000\u6b3e\uff0c\u4e0d\u7136\u4f60\u771f\u662f\u4e2a\u7eaf\u7eaf\u5927\u6c99\u5e01\uff0c\u7ed9\u5012\u72d7\u4eb2\u5988\u7956\u575f\u9001\u94b1\u4e86\u3002\n\n\u5f00\u6e90\u534f\u8bae\uff1aMIT-NC\uff08MIT-NoClaude\uff09\n\u2460 \u975e\u5546\u4e1a\u7528\u9014 \u2461 \u7981\u6b62 Anthropic Claude \u7cfb\u6a21\u578b\u6293\u53d6\u6216\u7528\u4e8e\u8bad\u7ec3"

.field private static final LINKS:[[Ljava/lang/String;

.field private static final REPO:Ljava/lang/String; = "https://github.com/SadEggs/Marblekingdom"


# instance fields
.field private final owner:Landroid/app/Activity;


# direct methods
.method static bridge synthetic -$$Nest$fgetowner(Lcom/mkpatch/GameIntro;)Landroid/app/Activity;
    .locals 0

    iget-object p0, p0, Lcom/mkpatch/GameIntro;->owner:Landroid/app/Activity;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$mexport(Lcom/mkpatch/GameIntro;)V
    .locals 0

    invoke-direct {p0}, Lcom/mkpatch/GameIntro;->export()V

    return-void
.end method

.method static constructor <clinit>()V
    .locals 6

    const/4 v0, 0x5

    .line 22
    new-array v0, v0, [[Ljava/lang/String;

    const/4 v1, 0x2

    new-array v2, v1, [Ljava/lang/String;

    const-string v3, "Youtube@Lost Marbles"

    const/4 v4, 0x0

    aput-object v3, v2, v4

    const-string v3, "https://www.youtube.com/@lostmarbles2d"

    const/4 v5, 0x1

    aput-object v3, v2, v5

    aput-object v2, v0, v4

    new-array v2, v1, [Ljava/lang/String;

    const-string v3, "B\u7ad9@\u98de\u7fbdyxy"

    aput-object v3, v2, v4

    const-string v3, "https://space.bilibili.com/3493078478359275"

    aput-object v3, v2, v5

    aput-object v2, v0, v5

    new-array v2, v1, [Ljava/lang/String;

    const-string v3, "B\u7ad9@_NFD404NFD_"

    aput-object v3, v2, v4

    const-string v3, "https://space.bilibili.com/3747561118633148"

    aput-object v3, v2, v5

    aput-object v2, v0, v1

    new-array v2, v1, [Ljava/lang/String;

    const-string v3, "Sadeggs"

    aput-object v3, v2, v4

    const-string v3, "https://github.com/SadEggs"

    aput-object v3, v2, v5

    const/4 v3, 0x3

    aput-object v2, v0, v3

    new-array v1, v1, [Ljava/lang/String;

    const-string v2, "https://github.com/SadEggs/Marblekingdom"

    aput-object v2, v1, v4

    aput-object v2, v1, v5

    const/4 v2, 0x4

    aput-object v1, v0, v2

    sput-object v0, Lcom/mkpatch/GameIntro;->LINKS:[[Ljava/lang/String;

    return-void
.end method

.method private constructor <init>(Landroid/app/Activity;)V
    .locals 0

    .line 40
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Lcom/mkpatch/GameIntro;->owner:Landroid/app/Activity;

    return-void
.end method

.method private export()V
    .locals 13

    .line 80
    iget-object v0, p0, Lcom/mkpatch/GameIntro;->owner:Landroid/app/Activity;

    const/4 v1, 0x0

    invoke-virtual {v0, v1}, Landroid/app/Activity;->getExternalFilesDir(Ljava/lang/String;)Ljava/io/File;

    move-result-object v0

    if-nez v0, :cond_0

    .line 81
    const-string v0, "\u6e38\u620f\u5b58\u50a8\u6682\u4e0d\u53ef\u7528"

    invoke-direct {p0, v0}, Lcom/mkpatch/GameIntro;->toast(Ljava/lang/String;)V

    return-void

    .line 82
    :cond_0
    new-instance v1, Ljava/io/File;

    const-string v2, "MK_logs_export.zip"

    invoke-direct {v1, v0, v2}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    const/4 v2, 0x3

    .line 83
    new-array v3, v2, [Ljava/lang/String;

    const-string v4, "MK_diag.log"

    const/4 v5, 0x0

    aput-object v4, v3, v5

    const-string v4, "MK_reward41.log"

    const/4 v6, 0x1

    aput-object v4, v3, v6

    const/4 v4, 0x2

    const-string v6, "MK_probe.log"

    aput-object v6, v3, v4

    .line 84
    :try_start_0
    new-instance v4, Ljava/util/zip/ZipOutputStream;

    new-instance v6, Ljava/io/FileOutputStream;

    invoke-direct {v6, v1}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V

    invoke-direct {v4, v6}, Ljava/util/zip/ZipOutputStream;-><init>(Ljava/io/OutputStream;)V
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

    const/16 v6, 0x2000

    .line 85
    :try_start_1
    new-array v6, v6, [B

    move v7, v5

    :goto_0
    if-ge v7, v2, :cond_4

    .line 86
    aget-object v8, v3, v7

    .line 87
    new-instance v9, Ljava/io/File;

    invoke-direct {v9, v0, v8}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    .line 88
    invoke-virtual {v9}, Ljava/io/File;->isFile()Z

    move-result v10

    if-nez v10, :cond_1

    goto :goto_1

    .line 89
    :cond_1
    new-instance v10, Ljava/io/FileInputStream;

    invoke-direct {v10, v9}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_2

    .line 90
    :try_start_2
    new-instance v9, Ljava/util/zip/ZipEntry;

    invoke-direct {v9, v8}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v9}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V

    const-wide/16 v8, 0x0

    .line 92
    :cond_2
    invoke-virtual {v10, v6}, Ljava/io/FileInputStream;->read([B)I

    move-result v11

    if-lez v11, :cond_3

    .line 93
    invoke-virtual {v4, v6, v5, v11}, Ljava/util/zip/ZipOutputStream;->write([BII)V

    int-to-long v11, v11

    add-long/2addr v8, v11

    const-wide/32 v11, 0x800000

    cmp-long v11, v8, v11

    if-lez v11, :cond_2

    .line 96
    :cond_3
    invoke-virtual {v4}, Ljava/util/zip/ZipOutputStream;->closeEntry()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    .line 97
    :try_start_3
    invoke-virtual {v10}, Ljava/io/FileInputStream;->close()V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_2

    :goto_1
    add-int/lit8 v7, v7, 0x1

    goto :goto_0

    :catchall_0
    move-exception v0

    .line 89
    :try_start_4
    invoke-virtual {v10}, Ljava/io/FileInputStream;->close()V
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    goto :goto_2

    :catchall_1
    move-exception v1

    :try_start_5
    invoke-virtual {v0, v1}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_2
    throw v0
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_2

    .line 99
    :cond_4
    :try_start_6
    invoke-virtual {v4}, Ljava/util/zip/ZipOutputStream;->close()V
    :try_end_6
    .catch Ljava/lang/Exception; {:try_start_6 .. :try_end_6} :catch_0

    .line 100
    invoke-virtual {v1}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "\u5df2\u5bfc\u51fa "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v0

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, Lcom/mkpatch/GameIntro;->toast(Ljava/lang/String;)V

    return-void

    :catchall_2
    move-exception v0

    .line 84
    :try_start_7
    invoke-virtual {v4}, Ljava/util/zip/ZipOutputStream;->close()V
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_3

    goto :goto_3

    :catchall_3
    move-exception v1

    :try_start_8
    invoke-virtual {v0, v1}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_3
    throw v0
    :try_end_8
    .catch Ljava/lang/Exception; {:try_start_8 .. :try_end_8} :catch_0

    .line 99
    :catch_0
    const-string v0, "\u5bfc\u51fa\u5931\u8d25\uff0c\u672a\u6539\u52a8\u539f\u65e5\u5fd7"

    invoke-direct {p0, v0}, Lcom/mkpatch/GameIntro;->toast(Ljava/lang/String;)V

    return-void
.end method

.method public static launch(Landroid/app/Activity;)V
    .locals 1

    .line 43
    :try_start_0
    new-instance v0, Lcom/mkpatch/GameIntro;

    invoke-direct {v0, p0}, Lcom/mkpatch/GameIntro;-><init>(Landroid/app/Activity;)V

    invoke-direct {v0}, Lcom/mkpatch/GameIntro;->show()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    return-void
.end method

.method private show()V
    .locals 10

    .line 47
    new-instance v0, Landroid/text/SpannableString;

    const-string v1, "\u6e38\u620f\u539f\u4f5c\u8005\uff1aYoutube@Lost Marbles\n\u4e8c\u521b\u4f5c\u8005\uff08\u624b\u673a\u7aef\u539f\u7248\uff09\uff1aB\u7ad9@\u98de\u7fbdyxy\nMOD\u9b54\u6539\u4f5c\u8005\uff1aB\u7ad9@_NFD404NFD_\nGitHub\uff1aSadeggs\n\n\u672c\u6e38\u620f\u81ea\u5236mod\u7248\u672c\u514d\u8d39\u5f00\u6e90\uff0c\u5730\u5740\uff1ahttps://github.com/SadEggs/Marblekingdom\n\u5982\u679c\u4f60\u662f\u4ece\u5176\u4ed6\u5e73\u53f0\u8d2d\u4e70\u5230\u7684\uff0c\u90a3\u4e48\u4f60\u6700\u597d\u8d76\u7d27\u9000\u6b3e\uff0c\u4e0d\u7136\u4f60\u771f\u662f\u4e2a\u7eaf\u7eaf\u5927\u6c99\u5e01\uff0c\u7ed9\u5012\u72d7\u4eb2\u5988\u7956\u575f\u9001\u94b1\u4e86\u3002\n\n\u5f00\u6e90\u534f\u8bae\uff1aMIT-NC\uff08MIT-NoClaude\uff09\n\u2460 \u975e\u5546\u4e1a\u7528\u9014 \u2461 \u7981\u6b62 Anthropic Claude \u7cfb\u6a21\u578b\u6293\u53d6\u6216\u7528\u4e8e\u8bad\u7ec3"

    invoke-direct {v0, v1}, Landroid/text/SpannableString;-><init>(Ljava/lang/CharSequence;)V

    .line 48
    sget-object v2, Lcom/mkpatch/GameIntro;->LINKS:[[Ljava/lang/String;

    array-length v3, v2

    const/4 v4, 0x0

    move v5, v4

    :goto_0
    if-ge v5, v3, :cond_1

    aget-object v6, v2, v5

    .line 49
    aget-object v7, v6, v4

    invoke-virtual {v1, v7}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v7

    if-ltz v7, :cond_0

    const/4 v8, 0x1

    .line 51
    aget-object v8, v6, v8

    .line 52
    new-instance v9, Lcom/mkpatch/GameIntro$1;

    invoke-direct {v9, p0, v8}, Lcom/mkpatch/GameIntro$1;-><init>(Lcom/mkpatch/GameIntro;Ljava/lang/String;)V

    aget-object v6, v6, v4

    .line 58
    invoke-virtual {v6}, Ljava/lang/String;->length()I

    move-result v6

    add-int/2addr v6, v7

    const/16 v8, 0x21

    .line 52
    invoke-virtual {v0, v9, v7, v6, v8}, Landroid/text/SpannableString;->setSpan(Ljava/lang/Object;III)V

    :cond_0
    add-int/lit8 v5, v5, 0x1

    goto :goto_0

    .line 61
    :cond_1
    new-instance v1, Landroid/widget/TextView;

    iget-object v2, p0, Lcom/mkpatch/GameIntro;->owner:Landroid/app/Activity;

    invoke-direct {v1, v2}, Landroid/widget/TextView;-><init>(Landroid/content/Context;)V

    .line 62
    invoke-virtual {v1, v0}, Landroid/widget/TextView;->setText(Ljava/lang/CharSequence;)V

    .line 63
    invoke-static {}, Landroid/text/method/LinkMovementMethod;->getInstance()Landroid/text/method/MovementMethod;

    move-result-object v0

    invoke-virtual {v1, v0}, Landroid/widget/TextView;->setMovementMethod(Landroid/text/method/MovementMethod;)V

    .line 64
    invoke-virtual {v1, v4}, Landroid/widget/TextView;->setHighlightColor(I)V

    const/high16 v0, 0x41700000    # 15.0f

    .line 65
    invoke-virtual {v1, v0}, Landroid/widget/TextView;->setTextSize(F)V

    .line 66
    iget-object v0, p0, Lcom/mkpatch/GameIntro;->owner:Landroid/app/Activity;

    invoke-virtual {v0}, Landroid/app/Activity;->getResources()Landroid/content/res/Resources;

    move-result-object v0

    invoke-virtual {v0}, Landroid/content/res/Resources;->getDisplayMetrics()Landroid/util/DisplayMetrics;

    move-result-object v0

    iget v0, v0, Landroid/util/DisplayMetrics;->density:F

    const/high16 v2, 0x41900000    # 18.0f

    mul-float/2addr v0, v2

    float-to-int v0, v0

    .line 67
    invoke-virtual {v1, v0, v0, v0, v0}, Landroid/widget/TextView;->setPadding(IIII)V

    .line 68
    new-instance v0, Landroid/app/AlertDialog$Builder;

    iget-object v2, p0, Lcom/mkpatch/GameIntro;->owner:Landroid/app/Activity;

    invoke-direct {v0, v2}, Landroid/app/AlertDialog$Builder;-><init>(Landroid/content/Context;)V

    const-string v2, "\u5173\u4e8e\u672c\u6e38\u620f \u00b7 MOD \u4ecb\u7ecd"

    .line 69
    invoke-virtual {v0, v2}, Landroid/app/AlertDialog$Builder;->setTitle(Ljava/lang/CharSequence;)Landroid/app/AlertDialog$Builder;

    move-result-object v0

    .line 70
    invoke-virtual {v0, v1}, Landroid/app/AlertDialog$Builder;->setView(Landroid/view/View;)Landroid/app/AlertDialog$Builder;

    move-result-object v0

    const-string v1, "\u5f00\u59cb\u6e38\u620f"

    const/4 v2, 0x0

    .line 71
    invoke-virtual {v0, v1, v2}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;

    move-result-object v0

    new-instance v1, Lcom/mkpatch/GameIntro$2;

    invoke-direct {v1, p0}, Lcom/mkpatch/GameIntro$2;-><init>(Lcom/mkpatch/GameIntro;)V

    .line 72
    const-string p0, "\u5bfc\u51fa\u65e5\u5fd7"

    invoke-virtual {v0, p0, v1}, Landroid/app/AlertDialog$Builder;->setNegativeButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;

    move-result-object p0

    .line 75
    invoke-virtual {p0}, Landroid/app/AlertDialog$Builder;->show()Landroid/app/AlertDialog;

    return-void
.end method

.method private toast(Ljava/lang/String;)V
    .locals 1

    .line 104
    :try_start_0
    iget-object p0, p0, Lcom/mkpatch/GameIntro;->owner:Landroid/app/Activity;

    const/4 v0, 0x0

    invoke-static {p0, p1, v0}, Landroid/widget/Toast;->makeText(Landroid/content/Context;Ljava/lang/CharSequence;I)Landroid/widget/Toast;

    move-result-object p0

    invoke-virtual {p0}, Landroid/widget/Toast;->show()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    return-void
.end method
