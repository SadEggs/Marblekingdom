"""Validate the checked-in runtime preset without installing or changing it.

The file under assets/preset.zip is the canonical, public live-resource set.
This validator checks its layout, gallery mapping, and key reward values.
"""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

PRESET = Path(__file__).resolve().parents[3] / "assets" / "preset.zip"
EXPECTED_SHA256 = "aceb94be499e35b9d66aa5db841bb0583f2ff4a663b9303ff518cba914192c7c"
ICON = "Sprites/@SIa3.png"


def validate(path: Path = PRESET) -> None:
    """Fail closed if the shipped settings or gallery resource drift."""
    raw = path.read_bytes()
    digest = sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA256, (digest, EXPECTED_SHA256)
    with ZipFile(path) as z:
        assert z.testzip() is None
        names = z.namelist()
        assert len(names) == 19 and len(set(names)) == 19
        assert ICON in names
        assert sha256(z.read(ICON)).hexdigest() == (
            "19f58da48cd24aeee5bfa2d7ff12ee16101d28ba4f3bdf8408a802bbf9f85bd4"
        )
        assert z.read("SpriteInfos.txt").decode("utf-8").count(
            "@SIa325个骷髅\t"
        ) == 1
        rewards = z.read("Streaming/Rewards.txt").decode("utf-8").split("#")
        assert len(rewards) == 104
        valhalla = rewards[44].splitlines()
        assert valhalla == [
            "@PRb45瓦尔哈拉", "@PIc291", "2", "3", "0", "0.5", "999", "65", "0"
        ]
        skeleton = rewards[49].splitlines()
        assert skeleton[1] == "@SIa3" and skeleton[4].split()[:2] == ["@PFb20", "25"]
    print("PASS: 19 resources, Valhalla #44, gallery #49 @SIa3, SHA-256", digest)


if __name__ == "__main__":
    validate()
