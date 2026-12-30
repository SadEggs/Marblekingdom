"""Repackage a v46 Activity dex while preserving the supplied game APK.

Inputs are intentionally supplied by the developer instead of embedded in this
repository: MK_BASE_APK (signed v45), MK_CLASSES_DEX (compiled v46 dex),
MK_SIGN_STORE, MK_SIGN_ALIAS, and MK_SIGN_PASS. The key/pass are never copied
into the APK source tree or printed by this script.

This utility drops the old report-only classes3.dex, swaps only classes.dex,
patches the app_name entry in resources.arsc without moving any string-pool
offsets, then runs zipalign and apksigner. It does not modify applicationId.
"""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import copy, os, subprocess

BASE = Path(os.environ["MK_BASE_APK"])
DEX = Path(os.environ["MK_CLASSES_DEX"])
STORE = os.environ["MK_SIGN_STORE"]
ALIAS = os.environ["MK_SIGN_ALIAS"]
PASS_ENV = "MK_SIGN_PASS"
OUT = Path(os.environ.get("MK_OUT_APK", "FYMK_MOD_404-v46.apk"))
LABEL_OLD = b"The Marble Kingdom pt2"
LABEL_NEW = b"FYMK_MOD_404"


def patch_label(resources: bytes) -> bytes:
    """Change one UTF-8 resource string in place, preserving all offsets.

    The old and new strings are encoded with the Android UTF-8 string-pool
    format: UTF-16 length, byte length, payload, NUL. The replacement occupies
    the same total byte range; the unused tail becomes padding. This avoids
    shifting resource chunk offsets or rebuilding unrelated assets.
    """
    if len(LABEL_OLD) != 22 or len(LABEL_NEW) != 12:
        raise AssertionError("unexpected label size")
    if resources.count(LABEL_OLD) != 1:
        raise ValueError("expected exactly one app_name string")
    start = resources.index(LABEL_OLD)
    prefix = start - 2
    if resources[prefix:prefix + 2] != b"\x16\x16" or resources[start + 22] != 0:
        raise ValueError("resources.arsc is not the expected UTF-8 string pool")
    replacement = b"\x0c\x0c" + LABEL_NEW + b"\0" + bytes(10)
    if len(replacement) != 25:
        raise AssertionError("replacement must keep the original byte range")
    return resources[:prefix] + replacement + resources[prefix + 25:]


def main() -> None:
    dex = DEX.read_bytes()
    if not dex.startswith(b"dex\n") or b"GameIntro" not in dex:
        raise ValueError("input is not the compiled GameIntro dex")
    temp = OUT.with_suffix(".unsigned.apk")
    with ZipFile(BASE) as src, ZipFile(temp, "w", allowZip64=True) as dst:
        if "classes3.dex" not in src.namelist():
            raise ValueError("base APK is not the expected report-only v45 package")
        for entry in src.infolist():
            name = entry.filename
            # Old v45 signature blocks are not valid after any content edit.
            if name.startswith("META-INF/") or name == "classes3.dex":
                continue
            data = dex if name == "classes.dex" else src.read(entry)
            if name == "resources.arsc":
                data = patch_label(data)
            info = copy.copy(entry)
            info.extra = b""
            dst.writestr(info, data, compress_type=entry.compress_type)
    aligned = OUT.with_suffix(".aligned.apk")
    subprocess.run(["zipalign", "-p", "4", str(temp), str(aligned)], check=True)
    # apksigner reads MK_SIGN_PASS from the process environment; never put the
    # secret directly into this command line or a tracked config file.
    subprocess.run([
        "apksigner", "sign", "--v4-signing-enabled", "false",
        "--ks", STORE, "--ks-key-alias", ALIAS,
        "--ks-pass", f"env:{PASS_ENV}", "--out", str(OUT), str(aligned)
    ], check=True, env=os.environ.copy())
    subprocess.run(["zipalign", "-c", "-p", "4", str(OUT)], check=True)
    print("built", OUT, "bytes", OUT.stat().st_size,
          "sha256", sha256(OUT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
