# 签名说明

为使 APK 可以**覆盖安装**官方原版而不丢档，必须使用与原包相同的密钥签名。

密钥已随仓库分发：[`keystore/mk.p12`](keystore/mk.p12)

> ⚠️ 这是社区实验密钥（CN=MarbleKingdom Local Experimental Build），
> 仅用于本魔改项目的版本间覆盖更新，**不是**游戏官方开发者的密钥。
> 请勿用它签名其他应用冒充本项目。

| 项目 | 值 |
|---|---|
| 文件 | `apkmod/keystore/mk.p12`（PKCS12） |
| alias | `marblekingdom-experimental` |
| storepass / keypass | `changeit` |
| 证书 SHA256 | `78:DADC47D9D7941C...`（完整值见下方指纹） |

完整 SHA256 指纹：

```
78:DA:DC:47:D9:D7:94:1C:F6:8A:A3:94:33:4D:7D:49:B2:0C:CE:C0:C2:86:05:98:25:76:14:67:E9:3A:D9:0A
```

## 签名流程

1. 对齐（zipalign）：

```bash
zipalign -f 4 rebuilt.apk rebuilt-aligned.apk
```

2. 使用上面的密钥签名（v1+v2+v3 全签）：

```bash
apksigner sign \
  --ks keystore/mk.p12 \
  --ks-key-alias marblekingdom-experimental \
  --ks-pass pass:changeit \
  --key-pass pass:changeit \
  rebuilt-aligned.apk
```

也可以使用 uber-apk-signer 一条命令完成对齐+签名：

```bash
java -jar uber-apk-signer.jar -a rebuilt.apk \
  --ks keystore/mk.p12 \
  --ksAlias marblekingdom-experimental \
  --ksPass changeit \
  --ksKeyPass changeit \
  -o ./signed
```

## 为什么必须用这把 key

Android 要求覆盖安装（增量更新）的 APK **签名必须一致**。用别的 key 签出来的
APK 无法覆盖安装本包或群友的包，只能卸载重装（进度丢失）。所以自己打包的群友
请直接用仓库里这把 key，保证大家互相覆盖更新。

