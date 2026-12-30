# v43 单支军队 120 人边界测试版

基于 v42 report-only；不包含另一个 v42 版本附加的瓦尔哈拉清场修改。七个合并入口与驻军入口先比较合计人数；对每支队伍取人数计数与名单长度的较大值，合计 120 仍可进入原逻辑，超过则拒绝。死灵法师生成前复查战场名单、所属军队人数及可用的兵员名单，任一达到 120 即拒绝。不会删除已有超员士兵。战后计数同步时机仍需真机验证；此补丁不限制其他兵源。

没有修改抽奖、存档安装、预设、场景、同盟或断盟。尚未确认用户所说的 Exhume 对应哪个奖励，不凭名称修改。游戏同盟领取分支中的 4 指有兵的不同阵营数量，并非抽奖槽位数。

需要 Python 3、keystone-engine、unicorn、zipalign、apksigner。在包含输入 APK 的工作目录执行本目录下的脚本。先运行 python3 -B test_army_limit43.py；构建运行 python3 -B army_limit43.py（本机私下提供 MK_SIGN_STORE、MK_SIGN_ALIAS、MK_SIGN_PASS，勿提交任何签名凭据）；已有输出时只运行 python3 -B verify43.py。模拟替代了 Unity 外部调用，不代表已真机验收。

已测安装包 SHA-256：6aee41815ef806ed08844e0098807c89cd7577caf3361f1ec01a11b43d416c9d
