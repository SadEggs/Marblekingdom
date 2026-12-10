# 签名说明

为使 APK 可以**覆盖安装**官方原版而不丢档，使用与原包相同的密钥签名。

> ⚠️ 出于安全考虑，签名密钥（.p12）**不随本仓库分发**，请自备。

## 签名流程

1. 对齐（zipalign）：

```bash
zipalign -f 4 rebuilt.apk rebuilt-aligned.apk
```

2. 使用原密钥签名（v1+v2+v3 全签）：

```bash
apksigner sign \
  --ks <你的密钥>.p12 \
  --ks-key-alias <别名> \
  --ks-pass pass:<storepass> \
  --key-pass pass:<keypass> \
  rebuilt-aligned.apk
```

也可以使用 uber-apk-signer 一条命令完成对齐+签名：

```bash
java -jar uber-apk-signer.jar -a rebuilt.apk \
  --ks <你的密钥>.p12 \
  --ksAlias <别名> \
  --ksPass <storepass> \
  --ksKeyPass <keypass> \
  -o ./signed
```

## 校验证书指纹（应与原包一致）

```bash
keytool -list -v -keystore <你的密钥>.p12
# SHA256 应为: 78dadc47d9d7941c...e93ad90a
```

> 注意：本仓库打包的是个人魔改版本，密钥属于本地实验性签名
> （CN=MarbleKingdom Local Experimental Build），请勿用于商业用途。
