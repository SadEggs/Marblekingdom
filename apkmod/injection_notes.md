# 注入点说明

## 1. 新增类：`com.mkpatch.DataInstaller`

完整 smali 见 [`smali/com/mkpatch/DataInstaller.smali`](smali/com/mkpatch/DataInstaller.smali)。

职责：

- 检查外部存储目录 `getExternalFilesDir(null)`（即
  `/storage/emulated/0/Android/data/com.FeiyuGame.themarblekingdompt2/files`）
  下的版本标记文件（v9 为 `.preset_v9`）；
- 标记不存在时，把 `assets/preset.zip` 里的完整数据释放到上述目录，
  同时写一份到内部 `getFilesDir()` 兜底；
- 释放完成后写入标记文件，之后启动不再覆盖（保留玩家进度）；
- 所有步骤包在 try/catch 里，任何异常都不影响游戏启动。

## 2. 新增类：`com.mkpatch.BackupHelper`（v10）

完整 smali 见 [`smali/com/mkpatch/BackupHelper.smali`](smali/com/mkpatch/BackupHelper.smali)。

实现**整包一键备份/恢复**（绕过游戏内需要逐项勾选的导出/导入）：

- **导出**：每次游戏启动时，自动把整个数据目录
  （`Android/data/com.FeiyuGame.themarblekingdompt2/files/`）
  打包为标准 zip：`Download/themarblekingdom/MK_backup.zip`（覆盖旧备份）
- **导入**：把要恢复的包命名为 `MK_restore.zip` 放进
  `Download/themarblekingdom/`，下次启动游戏自动解压覆盖游戏目录
  （外部 + 内部两份），完成后自动改名为 `MK_restore.done` 防止重复恢复
- 恢复后强制写入 `.preset_v9` 标记，防止下次启动预置数据把恢复的配置冲掉
- zip 条目路径包含 `..` 时跳过（防路径穿越）
- 所有异常静默吞掉，不影响游戏启动

调用点与 DataInstaller 相邻：

```smali
invoke-static {p0}, Lcom/mkpatch/DataInstaller;->safeInstall(Landroid/content/Context;)V
invoke-static {p0}, Lcom/mkpatch/BackupHelper;->onLaunch(Landroid/content/Context;)V
```

## 3. 调用点：`com.unity3d.player.UnityPlayerActivity`

在 `onCreate` 中 `invoke-super` 之后、`new UnityPlayer` 之前插入一行：

```smali
invoke-super {p0, p1}, Landroid/app/Activity;->onCreate(Landroid/os/Bundle;)V

# ↓↓↓ 新增这一行 ↓↓↓
invoke-static {p0}, Lcom/mkpatch/DataInstaller;->safeInstall(Landroid/content/Context;)V

# ↓↓↓ 原有代码继续 ↓↓↓
invoke-virtual {p0}, Lcom/unity3d/player/UnityPlayerActivity;->getIntent()Landroid/content/Intent;
```

选这个时机是因为数据必须在 Unity 引擎初始化、开始读取
`files/Streaming/` 之前落盘。

## 4. 版本标记

`DataInstaller.smali` 中的 `.preset_v9` 是版本标记。**每次更换
preset.zip 内容必须同步更换标记**，否则覆盖安装后不会重新释放数据。

## 5. 已知坑（v3~v9 踩坑记录）

| 版本 | 问题 | 结论 |
|---|---|---|
| v1 | 数据写到内部 `getFilesDir()` | 游戏实际只读外部存储，必须双写 |
| v2 | 手动"修复" Settings.txt 换行导致解析失败 | 必须逐字节保持原始格式 |
| v4/v5 | 设置未继承 | `AutoSaveData.txt` 里 `@PSa1/@PSa2` 指向设置组，要指向玩家实际用的那组 |
| v4/v8 | 删减 `Rewards.txt` 段落后点"开始"无响应 | 游戏对奖励段数量/序号有硬性预期，**不要删奖励段**；抽奖显隐用游戏内开关（状态存在设置数据里） |
| v6/v6b | targetSdk 35→29 后按钮全部无响应 | 该游戏输入处理与低 targetSdk 不兼容，别动 |
| v7 | 二进制注入 MANAGE_EXTERNAL_STORAGE + 启动跳授权页 | 无必要，恢复原清单后导出正常 |
