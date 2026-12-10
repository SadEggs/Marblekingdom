.class public Lcom/mkpatch/DataInstaller;
.super Ljava/lang/Object;

# 预置数据释放器 v2
# 目标路径修正：游戏实际读取 /storage/emulated/0/Android/data/<pkg>/files
#   （libil2cpp.so 中硬编码了该路径）
# 同时写入内部 files 作为兜底，两处互不影响。
# 标记文件 .preset_v9，存在则不再释放。

.method public constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public static safeInstall(Landroid/content/Context;)V
    .locals 1

    :try_start_0
    invoke-static {p0}, Lcom/mkpatch/DataInstaller;->installPreset(Landroid/content/Context;)V
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_0

    :catch_0
    move-exception v0

    :goto_0
    return-void
.end method

# 未授予"所有文件访问"时，跳转到系统授权开关页（仅 API30+ 存在该检查，低版本直接跳过）
.method private static openAllFilesSettings(Landroid/content/Context;)V
    .locals 5

    :try_start_0
    invoke-static {}, Landroid/os/Environment;->isExternalStorageManager()Z

    move-result v0

    if-eqz v0, :goto_open

    return-void

    :goto_open
    new-instance v1, Landroid/content/Intent;

    const-string v2, "android.settings.MANAGE_APP_ALL_FILES_ACCESS_PERMISSION"

    invoke-direct {v1, v2}, Landroid/content/Intent;-><init>(Ljava/lang/String;)V

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    const-string v2, "package:"

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Landroid/content/Context;->getPackageName()Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, Landroid/net/Uri;->parse(Ljava/lang/String;)Landroid/net/Uri;

    move-result-object v2

    invoke-virtual {v1, v2}, Landroid/content/Intent;->setData(Landroid/net/Uri;)Landroid/content/Intent;

    const/high16 v4, 0x10000000

    invoke-virtual {v1, v4}, Landroid/content/Intent;->addFlags(I)Landroid/content/Intent;

    invoke-virtual {p0, v1}, Landroid/content/Context;->startActivity(Landroid/content/Intent;)V
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :catch_1

    return-void

    :catch_1
    move-exception v0

    return-void
.end method

.method private static installPreset(Landroid/content/Context;)V
    .locals 4

    # --- 目标 1：外部存储（游戏真正读取的位置） ---
    const/4 v0, 0x0

    invoke-virtual {p0, v0}, Landroid/content/Context;->getExternalFilesDir(Ljava/lang/String;)Ljava/io/File;
    move-result-object v1

    if-eqz v1, :fallback

    goto :got_ext

    :fallback
    new-instance v1, Ljava/io/File;

    const-string v2, "/storage/emulated/0/Android/data/com.FeiyuGame.themarblekingdompt2/files"

    invoke-direct {v1, v2}, Ljava/io/File;-><init>(Ljava/lang/String;)V

    :got_ext
    const-string v2, ".preset_v9"

    invoke-static {p0, v1, v2}, Lcom/mkpatch/DataInstaller;->safeRelease(Landroid/content/Context;Ljava/io/File;Ljava/lang/String;)V

    # --- 目标 2：内部 files 兜底 ---
    invoke-virtual {p0}, Landroid/content/Context;->getFilesDir()Ljava/io/File;
    move-result-object v3

    invoke-static {p0, v3, v2}, Lcom/mkpatch/DataInstaller;->safeRelease(Landroid/content/Context;Ljava/io/File;Ljava/lang/String;)V

    return-void
.end method

.method private static safeRelease(Landroid/content/Context;Ljava/io/File;Ljava/lang/String;)V
    .locals 1

    :try_start_1
    invoke-static {p0, p1, p2}, Lcom/mkpatch/DataInstaller;->releaseTo(Landroid/content/Context;Ljava/io/File;Ljava/lang/String;)V
    :try_end_1
    .catch Ljava/lang/Throwable; {:try_start_1 .. :try_end_1} :catch_1

    goto :goto_1

    :catch_1
    move-exception v0

    :goto_1
    return-void
.end method

.method private static releaseTo(Landroid/content/Context;Ljava/io/File;Ljava/lang/String;)V
    .locals 10

    if-eqz p1, :done

    invoke-virtual {p1}, Ljava/io/File;->exists()Z
    move-result v0

    if-nez v0, :have_dir

    invoke-virtual {p1}, Ljava/io/File;->mkdirs()Z

    :have_dir
    new-instance v1, Ljava/io/File;

    invoke-direct {v1, p1, p2}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    invoke-virtual {v1}, Ljava/io/File;->exists()Z
    move-result v0

    if-nez v0, :done

    invoke-virtual {p0}, Landroid/content/Context;->getAssets()Landroid/content/res/AssetManager;
    move-result-object v0

    const-string v2, "preset.zip"

    invoke-virtual {v0, v2}, Landroid/content/res/AssetManager;->open(Ljava/lang/String;)Ljava/io/InputStream;
    move-result-object v0

    new-instance v2, Ljava/util/zip/ZipInputStream;

    invoke-direct {v2, v0}, Ljava/util/zip/ZipInputStream;-><init>(Ljava/io/InputStream;)V

    :loop
    invoke-virtual {v2}, Ljava/util/zip/ZipInputStream;->getNextEntry()Ljava/util/zip/ZipEntry;
    move-result-object v3

    if-eqz v3, :finish

    invoke-virtual {v3}, Ljava/util/zip/ZipEntry;->getName()Ljava/lang/String;
    move-result-object v4

    new-instance v5, Ljava/io/File;

    invoke-direct {v5, p1, v4}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    invoke-virtual {v3}, Ljava/util/zip/ZipEntry;->isDirectory()Z
    move-result v6

    if-eqz v6, :file_entry

    invoke-virtual {v5}, Ljava/io/File;->mkdirs()Z

    goto :skip

    :file_entry
    invoke-virtual {v5}, Ljava/io/File;->getParentFile()Ljava/io/File;
    move-result-object v6

    if-eqz v6, :after_mk

    invoke-virtual {v6}, Ljava/io/File;->mkdirs()Z

    :after_mk
    new-instance v6, Ljava/io/FileOutputStream;

    invoke-direct {v6, v5}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V

    const/16 v7, 0x2000

    new-array v7, v7, [B

    :read
    invoke-virtual {v2, v7}, Ljava/util/zip/ZipInputStream;->read([B)I
    move-result v8

    if-lez v8, :read_end

    const/4 v9, 0x0

    invoke-virtual {v6, v7, v9, v8}, Ljava/io/FileOutputStream;->write([BII)V

    goto :read

    :read_end
    invoke-virtual {v6}, Ljava/io/FileOutputStream;->close()V

    :skip
    invoke-virtual {v2}, Ljava/util/zip/ZipInputStream;->closeEntry()V

    goto :loop

    :finish
    invoke-virtual {v2}, Ljava/util/zip/ZipInputStream;->close()V

    invoke-virtual {v1}, Ljava/io/File;->createNewFile()Z

    :done
    return-void
.end method
