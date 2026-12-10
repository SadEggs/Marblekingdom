.class public Lcom/mkpatch/BackupHelper;
.super Ljava/lang/Object;

# 一键整包备份/恢复（v10 新增）
# 导出: 每次游戏启动时自动把整个游戏数据目录打包为
#       Download/themarblekingdom/MK_backup.zip（标准 zip，覆盖旧备份）
# 导入: 把要恢复的包命名为 MK_restore.zip 放进 Download/themarblekingdom/，
#       下次启动游戏自动恢复（覆盖游戏目录），完成后改名为 MK_restore.done

.method public constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public static onLaunch(Landroid/content/Context;)V
    .locals 5

    :try_start_0
    invoke-virtual {p0}, Landroid/content/Context;->getExternalFilesDir(Ljava/lang/String;)Ljava/io/File;
    move-result-object v0
    if-eqz v0, :goto_ret

    sget-object v1, Landroid/os/Environment;->DIRECTORY_DOWNLOADS:Ljava/lang/String;
    invoke-static {v1}, Landroid/os/Environment;->getExternalStoragePublicDirectory(Ljava/lang/String;)Ljava/io/File;
    move-result-object v1
    if-eqz v1, :goto_ret

    new-instance v2, Ljava/io/File;
    const-string v3, "themarblekingdom"
    invoke-direct {v2, v1, v3}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {v2}, Ljava/io/File;->mkdirs()Z

    # 优先检查是否有待恢复的包
    new-instance v1, Ljava/io/File;
    const-string v3, "MK_restore.zip"
    invoke-direct {v1, v2, v3}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {v1}, Ljava/io/File;->exists()Z
    move-result v3
    if-eqz v3, :cond_backup

    # --- 恢复：解压覆盖到外部数据目录 ---
    invoke-static {v1, v0}, Lcom/mkpatch/BackupHelper;->unzipTo(Ljava/io/File;Ljava/io/File;)V

    # 内部 files 目录同步恢复（兜底）
    invoke-virtual {p0}, Landroid/content/Context;->getFilesDir()Ljava/io/File;
    move-result-object v3
    if-eqz v3, :cond_mark
    invoke-static {v1, v3}, Lcom/mkpatch/BackupHelper;->unzipTo(Ljava/io/File;Ljava/io/File;)V

    # 确保版本标记存在，防止下次启动被预置数据覆盖
    :cond_mark
    invoke-static {v0}, Lcom/mkpatch/BackupHelper;->ensureMarker(Ljava/io/File;)V

    # 改名 .done，防止每次启动都恢复
    new-instance v3, Ljava/io/File;
    const-string v4, "MK_restore.done"
    invoke-direct {v3, v2, v4}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-virtual {v1, v3}, Ljava/io/File;->renameTo(Ljava/io/File;)Z
    goto :goto_ret

    # --- 备份：整目录打包 ---
    :cond_backup
    new-instance v1, Ljava/io/File;
    const-string v3, "MK_backup.zip"
    invoke-direct {v1, v2, v3}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V
    invoke-static {v0, v1}, Lcom/mkpatch/BackupHelper;->zipDir(Ljava/io/File;Ljava/io/File;)V

    :goto_ret
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :catch_0

    return-void

    :catch_0
    move-exception v0

    return-void
.end method

.method private static zipDir(Ljava/io/File;Ljava/io/File;)V
    .locals 4

    new-instance v0, Ljava/io/FileOutputStream;
    invoke-direct {v0, p1}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V

    new-instance v1, Ljava/util/zip/ZipOutputStream;
    invoke-direct {v1, v0}, Ljava/util/zip/ZipOutputStream;-><init>(Ljava/io/OutputStream;)V

    invoke-virtual {p0}, Ljava/io/File;->getPath()Ljava/lang/String;
    move-result-object v2

    const/4 v3, 0x0
    invoke-static {v1, p0, v2, v3}, Lcom/mkpatch/BackupHelper;->zipWalk(Ljava/util/zip/ZipOutputStream;Ljava/io/File;Ljava/lang/String;I)V

    invoke-virtual {v1}, Ljava/util/zip/ZipOutputStream;->close()V

    return-void
.end method

.method private static zipWalk(Ljava/util/zip/ZipOutputStream;Ljava/io/File;Ljava/lang/String;I)V
    .locals 8

    invoke-virtual {p1}, Ljava/io/File;->listFiles()[Ljava/io/File;
    move-result-object v0
    if-eqz v0, :goto_end

    array-length v1, v0
    const/4 v2, 0x0

    :goto_loop
    if-ge v2, v1, :goto_end
    aget-object v3, v0, v2

    invoke-virtual {v3}, Ljava/io/File;->isDirectory()Z
    move-result v4
    if-eqz v4, :cond_file

    # 目录：递归，深度限制 4 层
    const/4 v4, 0x4
    if-ge p3, v4, :goto_next

    invoke-virtual {v3}, Ljava/io/File;->getName()Ljava/lang/String;
    move-result-object v5

    invoke-virtual {p2}, Ljava/lang/String;->length()I
    move-result v4
    if-eqz v4, :cond_sub2

    new-instance v6, Ljava/lang/StringBuilder;
    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V
    invoke-virtual {v6, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    const-string v7, "/"
    invoke-virtual {v6, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v5

    :cond_sub2
    add-int/lit8 v4, p3, 0x1
    invoke-static {p0, v3, v5, v4}, Lcom/mkpatch/BackupHelper;->zipWalk(Ljava/util/zip/ZipOutputStream;Ljava/io/File;Ljava/lang/String;I)V
    goto :goto_next

    # 文件：写入 zip 条目
    :cond_file
    invoke-virtual {v3}, Ljava/io/File;->getName()Ljava/lang/String;
    move-result-object v5

    invoke-virtual {p2}, Ljava/lang/String;->length()I
    move-result v4
    if-eqz v4, :cond_write

    new-instance v6, Ljava/lang/StringBuilder;
    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V
    invoke-virtual {v6, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    const-string v7, "/"
    invoke-virtual {v6, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v5

    :cond_write
    invoke-virtual {v3}, Ljava/io/File;->toPath()Ljava/nio/file/Path;
    move-result-object v6
    invoke-static {v6}, Ljava/nio/file/Files;->readAllBytes(Ljava/nio/file/Path;)[B
    move-result-object v6

    new-instance v7, Ljava/util/zip/ZipEntry;
    invoke-direct {v7, v5}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V
    invoke-virtual {p0, v7}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V
    invoke-virtual {p0, v6}, Ljava/util/zip/ZipOutputStream;->write([B)V
    invoke-virtual {p0}, Ljava/util/zip/ZipOutputStream;->closeEntry()V

    :goto_next
    add-int/lit8 v2, v2, 0x1
    goto :goto_loop

    :goto_end
    return-void
.end method

.method private static unzipTo(Ljava/io/File;Ljava/io/File;)V
    .locals 8

    new-instance v0, Ljava/util/zip/ZipInputStream;
    new-instance v1, Ljava/io/FileInputStream;
    invoke-direct {v1, p0}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V
    invoke-direct {v0, v1}, Ljava/util/zip/ZipInputStream;-><init>(Ljava/io/InputStream;)V

    :goto_loop
    invoke-virtual {v0}, Ljava/util/zip/ZipInputStream;->getNextEntry()Ljava/util/zip/ZipEntry;
    move-result-object v2
    if-eqz v2, :goto_end

    invoke-virtual {v2}, Ljava/util/zip/ZipEntry;->getName()Ljava/lang/String;
    move-result-object v3

    # 路径安全检查：拒绝包含 ".." 的条目
    const-string v4, ".."
    invoke-virtual {v3, v4}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
    move-result v4
    if-nez v4, :goto_skip

    new-instance v4, Ljava/io/File;
    invoke-direct {v4, p1, v3}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    invoke-virtual {v4}, Ljava/io/File;->getParentFile()Ljava/io/File;
    move-result-object v5
    if-eqz v5, :cond_copy
    invoke-virtual {v5}, Ljava/io/File;->mkdirs()Z

    :cond_copy
    invoke-virtual {v4}, Ljava/io/File;->toPath()Ljava/nio/file/Path;
    move-result-object v5

    const/4 v4, 0x1
    new-array v4, v4, [Ljava/nio/file/CopyOption;
    const/4 v6, 0x0
    sget-object v7, Ljava/nio/file/StandardCopyOption;->REPLACE_EXISTING:Ljava/nio/file/StandardCopyOption;
    aput-object v7, v4, v6
    invoke-static {v0, v5, v4}, Ljava/nio/file/Files;->copy(Ljava/io/InputStream;Ljava/nio/file/Path;[Ljava/nio/file/CopyOption;)Ljava/nio/file/Path;

    :goto_skip
    invoke-virtual {v0}, Ljava/util/zip/ZipInputStream;->closeEntry()V
    goto :goto_loop

    :goto_end
    invoke-virtual {v0}, Ljava/util/zip/ZipInputStream;->close()V

    return-void
.end method

.method private static ensureMarker(Ljava/io/File;)V
    .locals 3

    new-instance v0, Ljava/io/File;
    const-string v1, ".preset_v9"
    invoke-direct {v0, p0, v1}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    new-instance v1, Ljava/io/FileOutputStream;
    invoke-direct {v1, v0}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V
    invoke-virtual {v1}, Ljava/io/FileOutputStream;->close()V

    return-void
.end method
