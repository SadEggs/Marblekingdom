# Native gameplay patch (arm64-v8a)

This source targets the same IL2CPP build as the supplied 4.0.1 base APK. It
keeps the existing native gameplay patch, then adds:

- safe `ArmyList`/`CityList` alliance clearing (Il2CppArray data is at
  `List._items + 0x20`);
- a callback-safe `MKDisbandAll` button;
- periodic promotion of the localized `导出战神榜` button with
  `Transform.SetAsFirstSibling`;
- `exhume`/`ReGetReward` remains available, while a corpse with
  `Corpse.canrevive == false` is rejected;
- necromancer-resurrected bodies are marked as fighter type 20 (骷髅), and a
  dead type-20 body produces a non-revivable corpse.

The linker payload is placed at `0x20c0000`; `patch_native.py` updates the
three branch hooks and extends the final executable and writable PT_LOADs.
The script assumes `/tmp/mk-il2cpp/libil2cpp.so` is the matching base library.
Do not use these RVAs with another game build without regenerating metadata and
revalidating all offsets.
