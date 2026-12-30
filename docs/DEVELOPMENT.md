# 开发者指南 / Developer Notes

本文件记录当前 v46 修改版的结构与行为约束。源码为 ARM64 Android Unity IL2CPP 补丁；没有 Unity 工程，因此这里说明的是对既有 APK 的增量修改，而不是从零重建游戏。

## 1. 版本与构建输入

- 基座：The Marble Kingdom PT2 4.0.1，applicationId `com.FeiyuGame.themarblekingdompt2`
- 公开包标签：`FYMK_MOD_404`（只是桌面显示名）
- ABI：当前 native 修补面向 `arm64-v8a`
- Native 代码以加载地址 VA 为定位基准。不要把文件偏移、静态 VA 和运行时基址混为一谈。
- 基座 APK 属第三方游戏发行物，不包含在源码仓库。开发者需要自行合法获取。
- Java/Android 编译需要 Android SDK 的 `android.jar`、apktool、zipalign、apksigner 和 JDK。
- 生成可安装 APK 还要签名。密钥由构建者自行保管；不要把 `.p12`、`.jks` 或密码提交到仓库。

由于旧版签名文件曾在公开仓库历史中出现，旧证书应视为已泄露。当前 v46 保留旧证书是为了同包覆盖升级兼容；安全敏感的后续版本应先规划密钥轮换和存档迁移。

## 2. 目录结构

```text
mod/revisions/v43/     每队 120 人上限与测试
mod/revisions/v44/     尸体去重、骷髅拒绝、Exhume 选择与测试
mod/revisions/v45/     瓦尔哈拉本局锁与场景模拟
mod/revisions/v46/     Java 介绍窗体、Android Activity smali 注入
assets/preset.zip      本次公开包用游戏配置（首装释放）
preset_data/           Streaming 配置的展开副本，便于逐文件审阅
```

不要把构建输出、用户日志、设备标识、签名私钥或本机绝对路径放入提交。

## 3. Native 版本链

Native 补丁按版本严格串接。每个脚本会校验输入 so 的 SHA-256，以避免把指令写到错误版本或错误构建上。

1. v43：在 7 个合并入口和驻军/生成相关路径比较双方人数，合计超过 120 才拒绝；上限本身允许。名单容量会参与保守检查，死灵法师生成前再次检查。
2. v44：普通 Body death 会创建战场 Corpse 与地图 Deadbody 两种表示。用 Unity 实例 ID 配对，并在任一收集路径先成功后消费记录，以避免双重生成。骷髅 Type=19 的 Corpse 在战斗和地图路径都拒绝。Exhume 搜索全部符合条件的淘汰队伍、选中有效候选后保持原英雄移除/盟友机制；找不到候选时回到原有弹出路径。
3. v45：独立本局字节只在瓦尔哈拉效果实际成功时置位；战后与定时候选生成器过滤 ID 44。工具栏直接调用不通过奖励入口，因此另在成功共用路径记录；失败不耗机会，GCtrl.Awake 新局清零。手动入口没有读取该字节，仍可再次使用。
4. v46：不改 Native。Java 在 Unity Activity 创建后弹介绍框，按钮「开始游戏」关闭窗口继续原 Unity 画面；「导出日志」只把已有诊断日志复制到外部 files 子目录 ZIP，不清空或改写源日志。

### 重要 native 约束

- 目标函数的 ABI、保存寄存器和 LR/栈行为必须先反汇编确认；不要用 `bl +4` 这种会把返回点留在 trampoline 的 wrapper。
- 文件中使用 Keystone / Capstone 地址是静态 ELF VA。测试 emulator 需映射 `PT_LOAD` 并采用非零加载基址。
- BSS / 新数据只写到校验过的可写段空余范围，并同步 PT_LOAD `p_memsz`。不能把对象指针永久留在 native 表中。
- 钩子改动应只替换明确预期的原指令；版本哈希或原指令断言失败时停止构建，不要强制覆盖。

## 4. Java 与介绍窗体

`mod/revisions/v46/GameIntro.java` 是可读 Java 参考实现；相邻 smali 是实际注入版本。

- 署名链接使用 `ClickableSpan`，直接调用系统 `ACTION_VIEW`，不内嵌网页，也不联网拉取内容。
- 对话框的正向按钮只关闭弹窗，Unity Activity 继续运行。
- 日志导出只读取 `getExternalFilesDir(null)` 下的固定三个文件：`MK_diag.log`、`MK_reward41.log`、`MK_probe.log`。文件不存在就跳过，每个文件有固定上限；导出失败不会删除源日志。
- Activity 的原 onCreate 代码仍先创建 UnityPlayer、设内容视图、请求焦点，再调用 `GameIntro.launch`。不要把弹窗放到 Unity 初始化之前。

## 5. 设置与首装数据

`assets/preset.zip` 是按用户明确要求公开的游戏配置资源，不是构建缓存。内容只包含运行用名称、普通设置、兵种/奖励相关文件、版本标记及图库资源；日志和 Analytics 不属于预设。

`DataInstaller` 用 `.preset_v25` 防止覆盖安装时重置用户数据。如果希望修改已安装设备的旧配置，应通过游戏本身的设置/编辑流程处理，不应删标记强行覆盖。

## 6. 测试方法与局限

- `test_army_limit43.py`、`test_necromancer_gate.py`、`test_necromancer_chain.py`：人数边界、名单、死亡调用链。
- `test_necro44.py`：地图/战斗收尸顺序、重复收尸、骷髅拒绝、技能/容量/距离。
- `test_exhume.py`：两个奖励碰撞入口、有效淘汰阵营、抽选顺序、盟友回链及无候选弹出。
- `test_valhalla.py`：v44 复现、手动与抽奖成功、失败后再试、新局 reset、战后和定时候选池。

历史开发环境报告：58 项死灵测试、22 项 Exhume 测试及瓦尔哈拉全链路 emulator 测试通过。Unicorn 使用 mock Unity/IL2CPP 方法；通过模拟不等于设备上每种地图、触摸、启动对话框或存档行为均完成验收。每次修改 native 后必须在 Android 真机做安装、战斗、覆盖安装与数据保留测试。

## 7. 复现 APK 的建议步骤

1. 从合法取得的 v45/v46 基座包抽取 `libil2cpp.so` 和 `classes.dex`，核对版本和 SHA-256。
2. 按 v43 → v44 → v45 依赖顺序运行补丁；或从对应 release 的 APK 作为已验证基础。
3. 在 apktool 工程中合入 v46 smali，并在 Unity Activity 的 `onCreate` 末尾调用 `GameIntro.launch(this)`。
4. 以 `assets/preset.zip` 替换工程预设。显示名称通过 Android 资源 `string/app_name` 设为 `FYMK_MOD_404`；**不要改 manifest 的 package/applicationId**。
5. zipalign；用开发者自行保管的签名密钥签名；校验签名、APK 对齐、applicationId、显示名称和资源 diff。
6. 对最终产物计算 SHA-256，并将 APK 放入 GitHub Release，不要把 170+ MB APK 或签名私钥直接塞进普通 Git 历史。

### 签名环境建议

构建脚本/CI 只能从安全环境读取：`MK_SIGN_STORE`、`MK_SIGN_ALIAS`、`MK_SIGN_PASS`。不要把密码作为命令参数写入公开 shell history；本仓库不会提供这些环境变量的值或私钥文件。

## 8. 开发变更清单

提交前至少检查：

- APK package/applicationId 仍是 `com.FeiyuGame.themarblekingdompt2`；label 是 `FYMK_MOD_404`。
- 游戏数据文件与预设没有意外 CRLF、编码或顺序变化。
- 私人/测试日志和 Analytics 未被打包进 `assets/preset.zip`。
- `git grep -iE 'BEGIN PRIVATE KEY|\.p12|\.jks|changeit|github_pat_|ghp_'` 无秘密命中（许可文档中的安全提醒例外）。
- APK 签名、ZIP alignment、资源表、启动窗体和目标设备实测完成。
