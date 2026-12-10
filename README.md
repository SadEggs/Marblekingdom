# The Marble Kingdom 初始数据版（v9）

> 基于《The Marble Kingdom pt2》4.0.1 官方原版 APK 制作的**初始数据整合版**：
> 一安装即自带完整数据与设置，免重装后手动导入；同时保留原包全部魔改内容。

## 这个游戏是什么

《The Marble Kingdom pt2》（弹珠王国 第二部）是一款 **Unity 引擎的移动端策略/推演游戏**，玩家扮演一方王国的统治者，通过**组建军队、攻打据点与主城**逐步扩张版图。

从游戏数据文件（`Streaming/*.txt`）可以清楚看出它的核心系统：

| 系统 | 说明 | 对应数据文件 |
|---|---|---|
| **兵种 / 军队** | 共 56 个兵种（剑兵、骑士、狂战、国王、剑盾兵、将军、锤兵、弓箭手、法师、农民、蛮将、刺客……），每个兵种有血量、攻速、伤害、武器槽、技能/外观引用等属性 | `Fighters.txt`、`Weapons.txt`、`Colliders.txt` |
| **战斗与地图** | 军队按兵种组成，进攻据点/主城；据点无法撤退、主城可被毁灭等战场规则 | 地图/关卡资源打包在 `data.unity3d` 内，战场规则体现在 `Rewards.txt` 的增益条目中 |
| **抽奖（随机奖励）** | 核心随机系统：抽取「召唤一支军队」「升级国王」「全军满血」「加伤害」「回血加速」等 99 种奖励，部分奖励直接召唤某个兵种参战 | `Rewards.txt` |
| **随机名字** | 角色/军队名字从名字组里随机生成，支持自定义名字组（如「国王」专属组、群友自制的 2000+ 名字库） | `Names.txt` |
| **设置** | 音量、动画速度、伤害倍率等全局参数，可保存多套设置组切换使用 | `Settings.txt`、`AutoSaveData.txt` |
| **战神榜** | 战绩排行榜，支持导出到 `Download/themarblekingdom` | 游戏运行时生成 |

简单说：**组军队 → 抽奖拿增益/召唤 → 打据点推主城 → 上榜**，是一个重随机、重 Build 的策略推进游戏，数据全部以纯文本形式存放在游戏目录，因此非常适合做数据层面的魔改。

## 特性

- **开箱即用**：首次启动自动释放预置数据（兵种、名字组、设置等）到游戏目录，无需手动导入 `/data` 分区文件
- **设置已继承**：默认指向 Default Settings（`@PSa1`），抽奖、兵种等调整随数据固化生效
- **名字组精简**：已移除「2000+ 名字」与「不知道」两组随机名，保留 Default Names 与「国王」
- **原包零破坏**：`libil2cpp.so`、`data.unity3d`、全部资源与清单与原版**逐字节一致**（仅替换 `classes.dex`、新增 `assets/preset.zip`）
- **覆盖安装不丢档**：与原包同密钥签名，可直接覆盖安装；数据只释放一次，之后更新版本不影响玩家进度
- **战神榜导出正常**：导出写入 `Download/themarblekingdom` 已验证可用
- **整包一键备份/恢复（v10 新增）**：零点击导出、放一个文件即导入，见下文「整包备份与恢复」

## 下载

前往 [Releases](../../releases) 页面下载 `The Marble Kingdom pt2_4.0.1_preset_v9.apk`。

### 校验值（v9）

| 项目 | 值 |
|---|---|
| 大小 | 179,154,886 字节 |
| SHA256 | `01124e1ad6ffd4b69217b478fc49073bf239940d8177f2979ce2ed1d3338f320` |
| MD5 | `44afdbd5b609a043a2969aa08bd52f13` |

## 整包备份与恢复（v10）

告别游戏内逐项勾选的导出/导入。v10 在游戏外做了一套自动化的整包备份：

### 导出（零点击）

每次**启动游戏**时，自动把整个游戏数据目录打包成标准压缩包：

```
/storage/emulated/0/Download/themarblekingdom/MK_backup.zip
```

每次启动覆盖生成（即最新一次退出游戏时的完整状态），包含全部设置、兵种配置、存档、名字组等。直接把这个 zip 发群/发朋友即可分享配置。

### 导入（放一个文件）

1. 把要恢复的 zip（自己导出的 `MK_backup.zip` 或群友分享的包）改名为 **`MK_restore.zip`**
2. 放进 `/storage/emulated/0/Download/themarblekingdom/`（MT 管理器操作即可）
3. **启动游戏** —— 自动检测到恢复包，解压覆盖游戏数据，然后自动改名为 `MK_restore.done` 表示已完成

恢复完成后配置立即生效（游戏本次启动加载的就是恢复后的数据）。

### 注意事项

- 恢复是**整目录覆盖**，会替换当前全部配置（相当于回到备份那一刻的状态），介意的话先让游戏自动生成一份 `MK_backup.zip` 留底再恢复
- 恢复后自动写入版本标记，不会被预置数据覆盖，放心用
- zip 里路径带 `..` 的条目会被跳过（防恶意路径）
- 需要游戏拥有存储权限（与游戏自带导出功能权限要求一致）

## 安装说明

1. 直接安装 APK（可覆盖官方版/旧魔改版，签名一致，存档不丢）。
2. ⚠️ **从旧版本（v8 及以前）升级时**：版本标记已更换（`.preset_v9`），首次启动会重新释放初始数据，`files/Streaming/` 下的进度会被覆盖为初始状态。如需保留进度，请先备份
   `Android/data/com.FeiyuGame.themarblekingdompt2/files/`。
3. 战神榜导出的文件位于 `/storage/emulated/0/Download/themarblekingdom`。

## 数据文件说明（`preset_data/Streaming/`）

| 文件 | 状态 |
|---|---|
| `Fighters.txt` | 56 个兵种全量保留 |
| `Rewards.txt` | 原样保留（99 个奖励段，抽奖显隐由游戏内开关控制） |
| `Names.txt` | 删减后：仅 `@PNa1`、`@PNa2`（国王）两组 |
| `AutoSaveData.txt` | `@PGa1The-marble-kingdon @PSa1 @SNa2` |
| `Settings.txt` / `Weapons.txt` / `Colliders.txt` / `Themes.txt` / `SpriteInfos.txt` | 与玩家数据逐字节一致 |

> ⚠️ **重要教训**：不要删减 `Rewards.txt` 的段落——游戏对奖励段的数量/序号有硬性预期，删了会导致点"开始"无响应（v4/v8 已踩坑）。想控制某兵种是否出现在抽奖，用游戏内的激活开关即可，状态存在设置数据里。

## 从源码构建

```bash
# 1. 反编译原版 APK
java -jar apktool.jar d "The Marble Kingdom pt2_4.0.1.apk" -o dec

# 2. 拷入注入类与调用点补丁（见 apkmod/injection_notes.md）
cp apkmod/smali/com/mkpatch/DataInstaller.smali dec/smali/com/mkpatch/

# 3. 在 UnityPlayerActivity.onCreate 中插入调用（见 injection_notes.md 第 2 节）

# 4. 重新编译 dex
java -jar apktool.jar b dec -o out.apk
unzip -o out.apk classes.dex

# 5. 打包预置数据（preset_data/ 目录整体打成 preset.zip）
(cd preset_data && zip -r ../preset.zip . -x '.*')

# 6. 以原包为底重组（不破坏任何原有条目）
python3 apkmod/repack.py 原版.apk classes.dex preset.zip rebuilt.apk

# 7. 对齐并签名（见 apkmod/signing.md）
java -jar uber-apk-signer.jar -a rebuilt.apk --ks <密钥>.p12 ...
```

工具链：apktool 2.11.1、uber-apk-signer 1.3.0、Python 3、JDK 8+。

## 给群友：怎么自己做一版（含 AI 辅助开发方法）

这套流程**不需要会写 Java**，会复制命令 + 能给 AI 讲清楚现象就能做。整个 v9 就是「人出需求和数据 + AI 出代码和打包」协作出来的。

### 第一步：先把数据拿出来

游戏数据全在外部存储，**不需要 root，但普通文件管理器看不到** `Android/data`：

1. 手机装 **MT 管理器**，用 **Shizuku** 授权（免 root 访问 `Android/data`）。
2. 进 `Android/data/com.FeiyuGame.themarblekingdompt2/files/`，把整个 `Streaming/` 和根目录的 txt 复制出来。
3. 这些就是全部可魔改内容：兵种、奖励、名字、设置、武器、碰撞体——**纯文本，记事本都能改**。

> 只改数据的话，把改好的文件塞回这个目录就能生效，连打包都不用（但换手机/重装会丢，所以才有「固化进 APK」这个需求）。

### 第二步：想清楚要改什么，一次只改一个变量

这是本仓库最大的教训。**别一次改一堆，出了问题根本不知道是谁的锅**：

- 改兵种属性能不能进游戏？
- 改名字组能不能进游戏？
- 删奖励段呢？→ 崩了（v4/v8）

每次只改一项，进游戏点一遍「开始」，能进说明这项安全。我们就是靠这个笨办法定位到「删 Rewards 段会崩、降 targetSdk 会崩、删兵种本身不崩」的。

### 第三步：固化进 APK（本仓库的做法）

1. 用 `apktool d` 反编译原版 APK，只改 `classes.dex`（塞一个启动时释放数据的类）。
2. **回编译后不要用 apktool 打出来的整个包**——它会重建 `resources.arsc` 和资源混淆名，等于把原包魔改全毁了。正确做法是用 `apkmod/repack.py`：**以原包为底，只替换 `classes.dex`、追加 `assets/preset.zip`，其余条目原样复制**。
3. 用**原包同款密钥**签名，才能覆盖安装不丢档。

### 第四步：AI 辅助开发怎么用才有效

这套活 AI 能干 90%，但前提是**你给的信息要"可验证"**。实战经验：

| 做法 | 为什么有效 |
|---|---|
| **直接甩文件，别描述文件** | 把 `Fighters.txt`、`Rewards.txt` 原文件发给 AI，比说"里面有很多兵种"强一万倍。AI 能解析出段结构、引用关系 |
| **每个版本必须能回滚** | 我们每版都留存 APK + 校验值（SHA256/MD5），v9 就是从 v8 精确回退一个文件得来的 |
| **让 AI 做完就自检** | 让 AI 用「逐条目 MD5 比对」证明只改了什么，比"我觉得没动"可靠。这个项目每版都做了：变化条目 = `classes.dex` + 签名 + 新增 `preset.zip`，其余全等 |
| **现象要具体** | "点不动" → "点开始/退出没反应，但设置能进，按钮按下有变暗" ——后者直接锁定了是逻辑崩溃不是触摸失效 |
| **一次改一个变量** | 让 AI 改三个地方，崩了你没法判断；让它改一个，崩了立刻回退 |
| **拿不到日志就做 AB 对比** | 手机终端跑不了 logcat？那就做"恢复某个文件 → 打包 → 试"的对照实验，两次就能定位 |
| **版本标记要跟着数据走** | `DataInstaller` 里的 `.preset_vN` 是释放开关：换数据必须换标记，否则覆盖安装不会更新数据 |

**给 AI 的提示词模板**（实测好用）：

```
这是《The Marble Kingdom pt2》4.0.1 原版 APK 和从 /data 提取的数据文件（附件）。
需求：<一句话说清要什么效果>
约束：不得改动 libil2cpp.so / data.unity3d / 资源 / 清单；
      打包必须用原包为底，只替换 classes.dex 和新增 assets/preset.zip；
      完成后用逐条目 MD5 证明改动范围。
```

### 第五步：避坑清单（血泪版）

| 坑 | 后果 | 正确做法 |
|---|---|---|
| 删 `Rewards.txt` 段落 | 点「开始」无响应 | 奖励段一条都别删；抽奖显隐用游戏内开关 |
| 把 targetSdk 降到 29 | 所有按钮失灵 | 别动清单，导出问题不是权限导致的 |
| 手动"修正" txt 换行/编码 | 设置解析失败回退默认 | 数据文件必须逐字节保持原格式 |
| 用 apktool 全量回编译 | 资源/arsc 被重建，原魔改报废 | 原包为底 + 只换 dex |
| 数据只写内部 `getFilesDir()` | 游戏读不到 | 必须写 `getExternalFilesDir(null)` |
| 改完不换版本标记 | 覆盖安装后数据不更新 | `.preset_vN` 跟着数据一起换 |

## 仓库结构

```
├── README.md                  # 本文件
├── apkmod/
│   ├── repack.py              # APK 重组脚本（原包为底，只换 dex + 注入 preset.zip）
│   ├── injection_notes.md     # smali 注入点说明 + v3~v9 踩坑记录
│   ├── signing.md             # 签名流程说明
│   ├── keystore/mk.p12        # 社区签名密钥（alias: marblekingdom-experimental / pass: changeit）
│   └── smali/com/mkpatch/
│       ├── DataInstaller.smali   # 预置数据释放器（核心补丁）
│       └── BackupHelper.smali    # 整包一键备份/恢复（v10）
└── preset_data/Streaming/     # v9 预置数据（首启释放到游戏 files 目录）
```

## 版本历史

| 版本 | 说明 |
|---|---|
| v10 | **当前版本**。新增整包一键备份/恢复（`MK_backup.zip` 自动导出、`MK_restore.zip` 自动导入）；预置数据与 v9 一致，覆盖安装不重置进度 |
| v9 | Rewards.txt 恢复原样，修复点"开始"无响应；兵种全量恢复；名字组删减保留；导出正常 |
| v8 | 兵种全量恢复（实验：定位崩溃原因） |
| v7 | targetSdk 恢复 35 + 所有文件访问权限（已回退） |
| v6/v6b | targetSdk 35→29 实验（输入不兼容，已回退） |
| v5 | 存档指向修正为 Default Settings（@PSa1） |
| v4 | 删减兵种/奖励/名字组（引入崩溃，已部分回退） |
| v3 | 数据固化到外部存储路径修正版 |
| v1/v2 | 首版数据注入实验 |

## 免责声明

本项目仅供个人学习与研究，游戏本体版权归原开发者所有。请支持正版。
