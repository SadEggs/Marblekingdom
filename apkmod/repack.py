#!/usr/bin/env python3
"""LEGACY v9 utility. It does not build the current v46 public package.

For current v46 packaging and its fixed-size application-label resource patch,
see mod/revisions/v46/build_public.py and docs/DEVELOPMENT.md. This old helper
is retained for historical v9 reproducibility only and must be signed locally.
"""
"""
The Marble Kingdom 初始数据版 APK 重组脚本（v9）

以官方原版 APK 为底包，仅替换 classes.dex 并注入 assets/preset.zip，
其余条目（libil2cpp.so、data.unity3d、资源、清单）逐字节保留，
保证不破坏原包已有的魔改内容。

用法:
    python3 repack.py <原版.apk> <classes.dex> <preset.zip> <输出.apk>
"""
import os
import sys
import zipfile


def repack(src_apk: str, dex_path: str, preset_path: str, dst_apk: str) -> None:
    dex = open(dex_path, "rb").read()
    preset = open(preset_path, "rb").read()

    with zipfile.ZipFile(src_apk) as zin, \
         zipfile.ZipFile(dst_apk, "w", allowZip64=True) as zout:
        for item in zin.infolist():
            # 去掉原签名，后续用原密钥重新签名
            if item.filename.startswith("META-INF/"):
                continue
            if item.filename == "classes.dex":
                zout.writestr(item, dex)
            else:
                # 其余条目（含 AndroidManifest.xml、so、unity 资源）原样复制
                zout.writestr(item, zin.read(item.filename))

        # 注入预置数据包
        zi = zipfile.ZipInfo("assets/preset.zip", date_time=(2026, 12, 6, 0, 0, 0))
        zi.compress_type = zipfile.ZIP_DEFLATED
        zout.writestr(zi, preset)

    print("REBUILT", dst_apk, os.path.getsize(dst_apk),
          "dex", len(dex), "preset", len(preset))


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(1)
    repack(*sys.argv[1:5])
