# FYMK_MOD_404 · The Marble Kingdom PT2 社区修改版

> 当前公开构建：**v46** · 显示名称 `FYMK_MOD_404` · Android applicationId 保持 `com.FeiyuGame.themarblekingdompt2`。这里的 FYMK_MOD_404 是桌面 / 应用列表显示名，不是 Android 包标识，因此同签名旧版可以覆盖安装，游戏原来的应用数据路径也不变。

## 获取当前版本

- GitHub Releases：[`v46-fymk-mod-404`](https://github.com/SadEggs/Marblekingdom/releases/tag/v46-fymk-mod-404)
- APK 文件：`FYMK_MOD_404-v46.apk`
- 校验：以该 release 页面所列 SHA-256 为准；安装包保留 4.0.1 主包结构并使用与既有版本相同的签名证书。

## 作者与致谢

- 游戏原作者：[Lost Marbles（YouTube）](https://www.youtube.com/@lostmarbles2d)
- 手机端原版二创：[飞羽yxy（哔哩哔哩）](https://space.bilibili.com/3493078478359275)
- 本 MOD 作者：[_NFD404NFD_（哔哩哔哩）](https://space.bilibili.com/3747561118633148)
- GitHub：[SadEggs](https://github.com/SadEggs)

本仓库源码、MOD 配置和本项目原创改动免费公开。**游戏原作的代码、美术、音频、名称、素材及 APK 中其余第三方内容不因本仓库发布而转让或重新许可**；各自仍归原权利人所有。请勿付费倒卖本免费修改版；若从第三方购买，请联系平台申请退款。

## 本项目添加的改动

| 版本 | 变更 | 实现位置 |
|---|---|---|
| v43 | 部队合并与死灵法师复活均不允许超过 120 人 | `mod/revisions/v43/army_limit43.py` |
| v44 | 普通尸体至多生成一只骷髅；骷髅尸体不复活；Exhume 在有效淘汰阵营中选择并保留无候选时原弹出行为 | `mod/revisions/v44/native44.py`、`exhume.py` |
| v45 | 手动瓦尔哈拉不限；手动或抽奖任一方式成功后，本局后续抽奖不再出现瓦尔哈拉；新局重置 | `mod/revisions/v45/native45.py` |
| v46 | 启动介绍弹窗、作者链接、开始按钮和本地日志导出 | `mod/revisions/v46/GameIntro.java`、smali |
| v46（显示名） | 应用列表显示 `FYMK_MOD_404`，包名及存档位置不变 | v46 release APK 的 `resources.arsc` |

已回归的本机模拟：死灵法师 58 项、Exhume 22 项、瓦尔哈拉候选与本局状态机测试。测试替代了部分 Unity / IL2CPP 调用；不是 Android 真机的完整验收报告。请在真机确认战斗、设置载入、日志导出和覆盖安装。

## 配置与数据保护

公开资源在 `assets/preset.zip`，仅打包游戏配置与图库资源（名字、游戏设置、兵种、抽奖等），不包含日志、缓存或签名私钥。APK 内也嵌入相同配置。

预设采用首装一次释放标记 `.preset_v25`。**覆盖安装不会强制覆盖已有游戏设置或存档**，因此已安装旧版用户会保留设备上的当前数据；新装会释放仓库预设。若准备卸载或清除数据，请先自行备份游戏存档目录。

## 从源码开始

详细模块说明、方法约束、测试及重建提示见 [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md)。

- Native 补丁：`mod/revisions/v43` 到 `mod/revisions/v45`
- Android 启动介绍：`mod/revisions/v46`
- 配置资源：`assets/preset.zip` 与 `preset_data/`
- 公开许可证：[`LICENSE`](LICENSE)

构建需要用户自己提供 4.0.1 基座 APK、Android 工具链，以及**自有**签名密钥。仓库不随附私钥、密码或原游戏 APK。签名资料只通过环境变量传入，禁止写入 Git。已经暴露的旧签名文件不能从已公开的 Git 历史和已传播副本中保证抹除；维护者应将其视为泄露，并在不要求兼容旧签名升级的未来版本轮换。

## 许可范围（请务必阅读）

本项目的原创代码、补丁、文档、配置组织和本项目原创素材采用 [`MIT-NC / MIT-NoClaude 项目附加许可`](LICENSE)。这是**自定义 source-available 许可**，不是 OSI 批准的标准 MIT，也不应将其简称成无条件 MIT：

1. 允许个人非商业使用、复制、学习、修改和再分发，并保留版权与许可声明；
2. 未获单独书面授权，不允许商业使用或付费提供本项目内容；
3. 不向 Anthropic、其关联方，或为其利益运作的 Claude 系模型、训练/评估管线、爬虫或服务授予许可；
4. 第三方和游戏原作内容各受原许可控制，不包含在本项目许可授权中。

许可证意在表达作者的授权条件与对机器抓取的保留声明；具体法律效力会因司法辖区和内容权利而异。使用者须自行确认。
