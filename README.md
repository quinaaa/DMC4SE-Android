# Devil May Cry 4 Special Edition — Android (experimental)

An experimental Android port of **Devil May Cry 4 Special Edition** (PS4, CUSA01708, v01.00), built on the
Android launcher and runtime of [**gow3_android**](https://github.com/zFitness/gow3_android) by
**zFitness**. All credit for the launcher, the runtime and the Android pipeline goes to that project;
this repository only adds the Devil May Cry 4 SE changes on top of it.

> **No game files are included.** You need your own legally obtained copy of the game, dumped from
> your own console. Do not ask for game files.

## Status

The game boots, plays and saves on Android (Adreno with Turnip, Mali with PanVK). See the release notes
for what changed in each version and for the known issues.

Tested on:
- Snapdragon 8 Gen 2 / Adreno 740 (Xiaomi Pad 6S Pro), Turnip v27.0.0-R3
- MediaTek Dimensity 7300 / Mali (PanVK, Mesa 27)

## What is here

| Path | What it does |
| --- | --- |
| `scripts/dmc_android_patch.py` | Base changes on gow3_android shared with the DmC port (runtime, launcher). |
| `scripts/dmc4_android_patch.py` | DMC4 SE: imports, Ngs2 host mixer (ATRAC9), GPU fixes, movie and cutscene sound, cheats, Android settings. |
| `scripts/*_android_patch.py` | Runtime work shared with the other ports on the same base (RE4, Tomb Raider, SDS, Sengoku Basara 4, KR, Dynasty Warriors 8 XL); the DMC4 SE build applies them in order. |
| `scripts/bsr_recomp_patch.py` | The bridge to B4S-Android's recompiler in the runtime (off unless a module made from your own game is present; no module is included). |
| `scripts/dmc4_launcher.py`, `scripts/bsr_launcher.py` | Build the DMC4 SE launcher from the gow3_android launcher (Load Folder / Load PKG, stats panel, cheats tab). |
| `scripts/*.kt`, `scripts/*.java`, `scripts/bsr_launcher_custom/` | Launcher sources copied in by the scripts above. |
| `scripts/dmc*_android_apk.sh`, `dmc_android_build.sh` | Build the runtime and the APK on Linux. |
| `scripts/dmc4_assets_release/` | Original, generated launcher art (no game artwork). |
| `scripts/bsr_bebas_neue.ttf` | Bebas Neue font, SIL Open Font License 1.1 (`bsr_bebas_neue_OFL.txt`). |

The launcher's optional resolution patches and the cheats contain a few short byte patterns and small
code hooks used to locate and change code in the game's executable, as is usual for emulator patch and
cheat files; no game code or data is included.

## Building

1. Clone gow3_android at the commit listed in `UPSTREAM.txt` into `scripts/dmc_android/`.
2. Clone [B4S-Android](https://github.com/PotatoRecomp/B4S-Android) (branch `static-recomp`) into
   `scripts/B4S-Android/` (its `.pkg` reader is used by Load PKG).
3. `cd scripts/dmc_android && python3 ../dmc_android_patch.py && cd ..`
4. `DMC4_VERSION=0.3.0 bash dmc4_android_apk.sh release`

## Credits

- gow3_android by zFitness (GPL-2.0-or-later): https://github.com/zFitness/gow3_android
- B4S-Android by PotatoRecomp / DeZer04 (GPL-2.0-or-later): the `.pkg` reader, the recompiler bridge,
  and the 480p/360p movie fix the DMC4 one is based on: https://github.com/PotatoRecomp/B4S-Android
- Cheat sites after Weysincha's GoldHEN Cheat Repository (CUSA01708)
- krixsan / Q8Despair, the bbport / SacredFire / CTR-NitroFueled-PC projects, worrycloud23's DW8XL PC
  Port, SanctuaryPort (Cadu Gimenes) and AnyPS5 NGS2, whose work the shared runtime builds on

## License

GPL-2.0-or-later, like gow3_android. See `LICENSE`. Devil May Cry is a trademark of Capcom; this
project is not affiliated with or endorsed by Capcom or Sony.

---

### Bahasa Indonesia

Port eksperimental DMC4 SE untuk Android, berbasis launcher dan runtime
[gow3_android](https://github.com/zFitness/gow3_android) oleh zFitness. Tidak berisi file game;
pakai dump milikmu sendiri. Lihat catatan rilis untuk perubahan dan bug yang diketahui.
