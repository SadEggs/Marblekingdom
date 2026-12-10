# The Marble Kingdom 初始数据版（v9）

> 基于《The Marble Kingdom pt2》4.0.1 官方原版 APK 制作的**初始数据整合版**：
> 一安装即自带完整数据与设置，免重装后手动导入；同时保留原包全部魔改内容。

## 特性

- **开箱即用**：首次启动自动释放预置数据（兵种、名字组、设置等）到游戏目录，无需手动导入 `/data` 分区文件
- **设置已继承**：默认指向 Default Settings（`@PSa1`），抽奖、兵种等调整随数据固化生效
- **名字组精简**：已移除「2000+ 名字」与「不知道」两组随机名，保留 Default Names 与「国王」
- **原包零破坏**：`libil2cpp.so`、`data.unity3d`、全部资源与清单与原版**逐字节一致**（仅替换 `classes.dex`、新增 `assets/preset.zip`）
- **覆盖安装不丢档**：与原包同密钥签名，可直接覆盖安装；数据只释放一次，之后更新版本不影响玩家进度
- **战神榜导出正常**：导出写入 `Download/themarblekingdom` 已验证可用

## 下载

前往 [Releases](../../releases) 页面下载 `The Marble Kingdom pt2_4.0.1_preset_v9.apk`。

### 校验值（v9）

| 项目 | 值 |
|---|---|
| 大小 | 179,154,886 字节 |
| SHA256 | `01124e1ad6ffd4b69217b478fc49073bf239940d8177f2979ce2ed1d3338f320` |
| MD5 | `44afdbd5b609a043a2969aa08bd52f13` |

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

## 仓库结构

```
├── README.md                  # 本文件
├── apkmod/
│   ├── repack.py              # APK 重组脚本（原包为底，只换 dex + 注入 preset.zip）
│   ├── injection_notes.md     # smali 注入点说明 + v3~v9 踩坑记录
│   ├── signing.md             # 签名流程说明（密钥不含在内）
│   └── smali/com/mkpatch/DataInstaller.smali   # 预置数据释放器（核心补丁）
└── preset_data/Streaming/     # v9 预置数据（首启释放到游戏 files 目录）
```

## 版本历史

| 版本 | 说明 |
|---|---|
| v9 | **当前版本**。Rewards.txt 恢复原样，修复点"开始"无响应；兵种全量恢复；名字组删减保留；导出正常 |
| v8 | 兵种全量恢复（实验：定位崩溃原因） |
| v7 | targetSdk 恢复 35 + 所有文件访问权限（已回退） |
| v6/v6b | targetSdk 35→29 实验（输入不兼容，已回退） |
| v5 | 存档指向修正为 Default Settings（@PSa1） |
| v4 | 删减兵种/奖励/名字组（引入崩溃，已部分回退） |
| v3 | 数据固化到外部存储路径修正版 |
| v1/v2 | 首版数据注入实验 |

## 免责声明

本项目仅供个人学习与研究，游戏本体版权归原开发者所有。请支持正版。
