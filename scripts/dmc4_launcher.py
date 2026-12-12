#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Devil May Cry 4 Special Edition launcher for Android (dmc4-android-bsrui): a copy of dmc_android's
launcher (android-launcher, as dmc_android_patch.py left it) in android-launcher-dmc4, with
  - app id com.lxnis.dmc4 (installs next to the other ports, over the older DMC4 launcher), name
    "Devil May Cry 4 Special Edition"; CUSA01708 accepted as a game folder (v01.00);
  - Sengoku Basara's launcher work (bsr_launcher.py), as for Dynasty Warriors 8 XL: Load Folder / Load PKG
    (B4S-Android's .pkg reader: the game played straight from the .pkg), the redesigned Home / Settings /
    About, the stats panel, the violet theme, the in-game menu as a centred box, and a personal APK's own
    recomp module (dmc4_android_apk.sh: debug builds only, never shared);
  - the 720p / 540p resolution patches chosen on Home (dmc4-android-reso);
  - icon, adaptive icon, wallpaper and profile picture from dmc4_assets_violet/ (the launcher's own art,
    no game images) or dmc4_assets_release/.
The DmC launcher is not touched. Every run copies it again and redoes all of this.
Based on gow3_android by zFitness (https://github.com/zFitness/gow3_android), GPL-2.0-or-later.
    python3 dmc4_launcher.py /path/to/dmc_android /path/to/dmc4_assets_violet
"""
import os
import re
import shutil
import time
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bsr_launcher as B  # dmc4-android-bsrui: Sengoku Basara's launcher work (Load PKG, the redesign, About)

APP_ID = 'com.lxnis.dmc4'
APP_NAME = 'Devil May Cry 4 Special Edition'
LABEL = 'DMC 4 SE'  # dmc4-android-label: the name under the icon (user, 2026-12-12)
SHORT = 'Devil May Cry 4'
FILE_TAG = 'DMC4SE'
SERIAL = 'CUSA01708'
SKIP = shutil.ignore_patterns('build', '.gradle', '.kotlin', '.cxx', 'local.properties')
PATCH_XML = f'''<?xml version='1.0' encoding='utf-8'?>
<Patch>
    <TitleID>
        <ID>{SERIAL}</ID>
    </TitleID>
    <!-- dmc4-android: Devil May Cry 4 Special Edition. dmc4-android-reso: 720p/540p (dmc4-android-reso3: also 480p, 360p) patch the
         immediates of the back-buffer size choice in the eboot's device setup (all four branches). -->
    <Metadata Title="Devil May Cry 4 Special Edition" Name="Resolution Patch - 720p" Note="Sets the back-buffer size the engine picks at device setup (1920x1080, 1600x900 or 1280x720 by video mode) and the device's 1920x1080 screen size (dmc4-android-reso2: the movie and other full-screen passes) to 1280x720. Experimental; the whole frame, UI included, renders at 1280x720 and is scaled to the screen." Author="dmc4-android-reso" PatchVer="1.0" AppVer="01.00" AppElf="eboot.bin" isEnabled="false" Validation="dmc4-device-resolution">
        <PatchList>
            <Line Type="bytes" Address="0xa17f22" Value="00050000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x1d" />
            <Line Type="bytes" Address="0xa17f2d" Value="d0020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x28" />
            <Line Type="bytes" Address="0xa17f3f" Value="00050000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x3a" />
            <Line Type="bytes" Address="0xa17f4a" Value="d0020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x45" />
            <Line Type="bytes" Address="0xa17f56" Value="00050000d0020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x51" />
            <Line Type="bytes" Address="0xa17f62" Value="00050000d0020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x5d" />
            <Line Type="bytes" Address="0xa18c5d" Value="00050000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0xd" />
            <Line Type="bytes" Address="0xa18c67" Value="d0020000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0x17" />
            <Line Type="bytes" Address="0xa18cd1" Value="00050000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x14" />
            <Line Type="bytes" Address="0xa18cdb" Value="d0020000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x1e" />
        </PatchList>
    </Metadata>
    <Metadata Title="Devil May Cry 4 Special Edition" Name="Resolution Patch - 540p" Note="Sets the back-buffer size the engine picks at device setup (1920x1080, 1600x900 or 1280x720 by video mode) and the device's 1920x1080 screen size (dmc4-android-reso2: the movie and other full-screen passes) to 960x540. Experimental; the whole frame, UI included, renders at 960x540 and is scaled to the screen." Author="dmc4-android-reso" PatchVer="1.0" AppVer="01.00" AppElf="eboot.bin" isEnabled="false" Validation="dmc4-device-resolution">
        <PatchList>
            <Line Type="bytes" Address="0xa17f22" Value="c0030000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x1d" />
            <Line Type="bytes" Address="0xa17f2d" Value="1c020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x28" />
            <Line Type="bytes" Address="0xa17f3f" Value="c0030000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x3a" />
            <Line Type="bytes" Address="0xa17f4a" Value="1c020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x45" />
            <Line Type="bytes" Address="0xa17f56" Value="c00300001c020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x51" />
            <Line Type="bytes" Address="0xa17f62" Value="c00300001c020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x5d" />
            <Line Type="bytes" Address="0xa18c5d" Value="c0030000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0xd" />
            <Line Type="bytes" Address="0xa18c67" Value="1c020000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0x17" />
            <Line Type="bytes" Address="0xa18cd1" Value="c0030000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x14" />
            <Line Type="bytes" Address="0xa18cdb" Value="1c020000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x1e" />
        </PatchList>
    </Metadata>
    <Metadata Title="Devil May Cry 4 Special Edition" Name="Resolution Patch - 480p" Note="Sets the back-buffer size the engine picks at device setup (1920x1080, 1600x900 or 1280x720 by video mode) and the device's 1920x1080 screen size (dmc4-android-reso2: the movie and other full-screen passes) to 854x480. Experimental; the whole frame, UI included, renders at 854x480 and is scaled to the screen; the intro movie keeps its render target (dmc4-android-moviefix)." Author="dmc4-android-reso" PatchVer="1.0" AppVer="01.00" AppElf="eboot.bin" isEnabled="false" Validation="dmc4-device-resolution">
        <PatchList>
            <Line Type="bytes" Address="0xa17f22" Value="56030000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x1d" />
            <Line Type="bytes" Address="0xa17f2d" Value="e0010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x28" />
            <Line Type="bytes" Address="0xa17f3f" Value="56030000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x3a" />
            <Line Type="bytes" Address="0xa17f4a" Value="e0010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x45" />
            <Line Type="bytes" Address="0xa17f56" Value="56030000e0010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x51" />
            <Line Type="bytes" Address="0xa17f62" Value="56030000e0010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x5d" />
            <Line Type="bytes" Address="0xa18c5d" Value="56030000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0xd" />
            <Line Type="bytes" Address="0xa18c67" Value="e0010000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0x17" />
            <Line Type="bytes" Address="0xa18cd1" Value="56030000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x14" />
            <Line Type="bytes" Address="0xa18cdb" Value="e0010000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x1e" />
            <!-- dmc4-android-moviefix (bsr-android-moviefix, from B4S-Android's 480p/360p patches, GPL-2.0-or-later; the same MT Framework code in DMC4 SE): the size-fitting loop of a new render target skips targets whose flag byte has none of 0x3e, so the intro movie's target keeps its size below 540p instead of coming out empty (black) -->
            <Line Type="bytes" Address="0x9c3176" Value="f645d83e745590909090" Pattern="49 b9 00 00 00 00 c0 ff 03 00 48 bf 00 00 00 00 00 00 f8 7f eb 3f 66 2e 0f 1f 84 00 00 00 00 00" At="0x16" />
            <Line Type="bytes" Address="0x9c31c4" Value="77b0" Pattern="dc 4c 89 45 d4 4c 89 c3 48 c1 eb 26 81 e3 ff 1f 00 00 39 cb 77 ba" At="0x14" />
            <Line Type="bytes" Address="0x9c31cf" Value="77a5" Pattern="4c 89 c3 48 c1 eb 33 39 d3 77 af 44 89 c6 c1 ee 1c 4c" At="0x9" />
        </PatchList>
    </Metadata>
    <Metadata Title="Devil May Cry 4 Special Edition" Name="Resolution Patch - 360p" Note="Sets the back-buffer size the engine picks at device setup (1920x1080, 1600x900 or 1280x720 by video mode) and the device's 1920x1080 screen size (dmc4-android-reso2: the movie and other full-screen passes) to 640x360. Experimental; the whole frame, UI included, renders at 640x360 and is scaled to the screen; the intro movie keeps its render target (dmc4-android-moviefix)." Author="dmc4-android-reso" PatchVer="1.0" AppVer="01.00" AppElf="eboot.bin" isEnabled="false" Validation="dmc4-device-resolution">
        <PatchList>
            <Line Type="bytes" Address="0xa17f22" Value="80020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x1d" />
            <Line Type="bytes" Address="0xa17f2d" Value="68010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x28" />
            <Line Type="bytes" Address="0xa17f3f" Value="80020000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x3a" />
            <Line Type="bytes" Address="0xa17f4a" Value="68010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x45" />
            <Line Type="bytes" Address="0xa17f56" Value="8002000068010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x51" />
            <Line Type="bytes" Address="0xa17f62" Value="8002000068010000" Pattern="41 c7 45 2c 0b 00 00 00 41 8b 45 24 66 a9 06 04 74 65 a8 04 74 18 41 c7 85 b8 00 00 00 80 07 00 00 41 c7 85 bc 00 00 00 38 04 00 00 eb 3e f6 c4 04 74 18 41 c7 85 b8 00 00 00 40 06 00 00 41 c7 85 bc 00 00 00 84 03 00 00 eb 21 a8 02 74 0c 48 b8 00 05 00 00 d0 02 00 00 eb 0a 48 b8 80 07 00 00 38 04 00 00 49 89 85 b8 00 00 00" At="0x5d" />
            <Line Type="bytes" Address="0xa18c5d" Value="80020000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0xd" />
            <Line Type="bytes" Address="0xa18c67" Value="68010000" Pattern="c7 43 48 00 00 00 00 c7 83 c0 00 00 00 80 07 00 00 c7 83 c4 00 00 00 38 04 00 00 c7 83 f4 00 00 00 00 00 00 00" At="0x17" />
            <Line Type="bytes" Address="0xa18cd1" Value="80020000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x14" />
            <Line Type="bytes" Address="0xa18cdb" Value="68010000" Pattern="44 89 73 24 c7 83 90 78 0c 01 00 00 70 42 c7 83 b8 00 00 00 80 07 00 00 c7 83 bc 00 00 00 38 04 00 00 c7 83 8c 78 0c 01 00 00 00 00" At="0x1e" />
            <!-- dmc4-android-moviefix (bsr-android-moviefix, from B4S-Android's 480p/360p patches, GPL-2.0-or-later; the same MT Framework code in DMC4 SE): the size-fitting loop of a new render target skips targets whose flag byte has none of 0x3e, so the intro movie's target keeps its size below 540p instead of coming out empty (black) -->
            <Line Type="bytes" Address="0x9c3176" Value="f645d83e745590909090" Pattern="49 b9 00 00 00 00 c0 ff 03 00 48 bf 00 00 00 00 00 00 f8 7f eb 3f 66 2e 0f 1f 84 00 00 00 00 00" At="0x16" />
            <Line Type="bytes" Address="0x9c31c4" Value="77b0" Pattern="dc 4c 89 45 d4 4c 89 c3 48 c1 eb 26 81 e3 ff 1f 00 00 39 cb 77 ba" At="0x14" />
            <Line Type="bytes" Address="0x9c31cf" Value="77a5" Pattern="4c 89 c3 48 c1 eb 33 39 d3 77 af 44 89 c6 c1 ee 1c 4c" At="0x9" />
        </PatchList>
    </Metadata>
</Patch>
'''
ADAPTIVE = '''<?xml version="1.0" encoding="utf-8"?>
<!-- dmc4-android-violet: original icon (dmc4_assets_violet) -->
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_dmc4_background" />
    <foreground android:drawable="@drawable/ic_dmc4_foreground" />
</adaptive-icon>
'''
AVATAR_OLD = re.compile(r'            Text\("[A-Z]", color = LauncherColors\.textPrimary, fontSize = 16\.sp, fontWeight = FontWeight\.Bold\)\n')
# gow3_android's own files (git HEAD) for the launcher layout and settings the DmC patch changed.
RESTORE = ['feature/home/HomeScreen.kt', 'ui/LauncherScreen.kt', 'ui/components/LauncherComponents.kt',
           'feature/firstrun/FirstRunScreen.kt', 'data/model/LaunchParams.kt', 'game/TouchControllerOverlay.java']
# GoW3's gold and parchment -> the DmC launcher's red and black (same map as dmc_android_patch.py).
THEME_HEX = {'c6ad76': 'e0463c', 'b8172b': 'a8141a', '8c0d1a': '7a0c10', 'e8dfc9': 'f1eeea', '8e9097': '8f8d96',
             '29120f': '1c0a0b', '0d0a07': '09080a', '12100d': '121116', '171411': '17161b'}
# dmc4-android-theme: Basara's violet over the whole launcher (after the red map above); every
# colour literal (0xAARRGGBB, #RRGGBB, #AARRGGBB) in the copied launcher's code and resources.
VERGIL_HEX = {'e0463c': 'c4a1ff', 'c6ad76': 'c4a1ff', 'e8b34c': 'c4a1ff', 'a8141a': '8b3dff', '6e0e1a': '3a1f7a', '7a0c10': '5b2bb5', 'e38288': 'c9b4ff', 'f1eeea': 'f3effb', '8f8d96': '9d93b5', '8e9097': '9d93b5', 'bdb2a8': 'c8bfdc', '8a8078': '857b9e', '1c0a0b': '140b26', '29120f': '140b26', '14100e': '0e0820', '09080a': '08050f', '0d0a07': '08050f', '121116': '1a1033', '12100d': '1a1033', '17161b': '221545', '171411': '221545'}  # dmc4-android-violet: the Basara violet
VERGIL_RE = re.compile(r'(0x[0-9A-Fa-f]{2}|#[0-9A-Fa-f]{2}(?=[0-9A-Fa-f]{6}\b)|#)([0-9A-Fa-f]{6})\b')


def vergil(text):
    def sub(m):
        new = VERGIL_HEX.get(m.group(2).lower())
        if not new:
            return m.group(0)
        return m.group(1) + (new.upper() if m.group(2).isupper() else new)
    return VERGIL_RE.sub(sub, text)


AVATAR_NEW = ('            Image( // dmc4-android: the launcher emblem\n'
              '                painter = painterResource(R.drawable.ic_profile_dmc4),\n'
              '                contentDescription = null,\n'
              '                contentScale = ContentScale.Crop,\n'
              '                modifier = Modifier.fillMaxSize().clip(RoundedCornerShape(20.dp)),\n'
              '            )\n')
AVATAR_IMPORTS = ['import androidx.compose.foundation.Image', 'import androidx.compose.ui.res.painterResource',
                  'import androidx.compose.ui.layout.ContentScale']


def edit(path, fn):
    raw = path.read_bytes()
    text = raw.decode('utf-8')
    crlf = '\r\n' in text
    new = fn(text.replace('\r\n', '\n'))
    if crlf:
        new = new.replace('\n', '\r\n')
    if new.encode('utf-8') != raw:
        path.write_bytes(new.encode('utf-8'))


def once(text, old, new, what):
    if text.count(old) != 1:
        sys.exit(f'STOP: {what}: found {text.count(old)}x (expected 1). Launcher changed? Run dmc_android_patch.py first.')
    return text.replace(old, new)


def rename(text, serial=False):
    """Every visible DmC / God of War name -> Devil May Cry 4 Special Edition. The code keeps
    CUSA01022 (DmC-only behaviour is keyed on it); texts name CUSA01708 as the example folder."""
    for old in ('DmC Devil May Cry: Definitive Edition', 'DmC Definitive Edition', 'God of War III Remastered',
                'God of War III', '战神 III'):
        text = text.replace(old, APP_NAME if 'Definitive' in old or 'Remastered' in old else SHORT)
    text = text.replace('"DmC-', f'"{FILE_TAG}-')   # file and thread names: no spaces
    text = text.replace('DmC', SHORT)
    return text.replace('CUSA01022', SERIAL) if serial else text.replace('e.g. CUSA01022', f'e.g. {SERIAL}')


def strings(zh):
    def fn(text):
        text, n = re.subn(r'<string name="app_name">[^<]*</string>(<!--[^>]*-->)?',
                          f'<string name="app_name">{LABEL}</string><!-- dmc4-android -->', text)
        if n != 1:
            sys.exit('STOP: app_name not found once in strings.xml')
        text = re.sub(r'<string name="title_god_of_war_iii">[^<]*</string>',
                      '<string name="title_god_of_war_iii">DEVIL MAY CRY 4</string>', text)
        text = re.sub(r'<string name="title_remastered">[^<]*</string>',
                      '<string name="title_remastered">' + ('特别版' if zh else 'SPECIAL EDITION') + '</string>', text)
        text = re.sub(r'<string name="param_option_native">[^<]*</string>',  # the game's own size
                      '<string name="param_option_native">1080p</string>', text)
        text = re.sub(r'<string name="user_zone_default_name">[^<]*</string>',
                      '<string name="user_zone_default_name">Nero</string>', text)
        # dmc4-android-layout: Basara's Home (resolution row, Edit layout).
        text = re.sub(r'<string name="mobile_preset_title">[^<]*</string>',
                      '<string name="mobile_preset_title">' + ('分辨率' if zh else 'RESOLUTION') + '</string>', text)
        if 'name="param_option_360p"' not in text:
            text = text.replace('</resources>', '    <string name="param_option_360p">640×360</string><!-- dmc4-android-layout -->\n</resources>', 1)
        return rename(text, serial=True)
    return fn




def dmc4_mods(t):
    """dmc4-android-bsrui: the Patch page without the resolution group (resolution is chosen on Home)."""
    if 'bsr-android-ui3' in t:
        return t
    return once(t, '                for (group in PatchGroup.entries) {\n',
                '                BsrShadowCard() // dmc4-android-shadows: Shadows ON/OFF (dmc.ini dmc_shadows)\n'
                '                // bsr-android-ui3: resolution is chosen on Home.\n'
                '                for (group in PatchGroup.entries.filter { it != PatchGroup.RESOLUTION }) {\n',
                'Patches groups')


DMC4_GAME = {
    'tag': 'DMC4SE launcher',
    'name': 'Devil May Cry 4 Special Edition',
    'region': 'PS4',
    'title_id': SERIAL,
    'app_ver': '01.00',
    'update_required': False,
    'small': ['eboot.bin', 'sce_module', 'sce_sys'],  # read by path: copied out of the .pkg
    'dlc': False,
    'widescreen': False,
    'profile': 'ic_profile_dmc4',
    'mods': dmc4_mods,
    'credits': [
        'gow3_android by zFitness, the base of this launcher and runtime (GPL-2.0-or-later): https://github.com/zFitness/gow3_android',
        'B4S-Android by PotatoRecomp / DeZer04 (GPL-2.0-or-later): the .pkg reader and the recompiler bridge',
        'shadPS4 (GPL-2.0-or-later), FEX-Emu (MIT), LibAtrac9 (MIT), Mesa Turnip and PanVK (MIT)',
        'Bebas Neue font by Dharma Type (SIL Open Font License)',
        'Weysincha (GoldHEN Cheat Repository): the cheat sites for CUSA01708 v01.00 (dmc4-android-cheats)',
    ],
}


def drawer_center(t):
    """bsr-android-drawercenter (as Sengoku Basara): the in-game menu as a centred box, fading in and out."""
    if 'bsr-android-drawercenter' in t:
        return t
    t = once(t, '        drawer.setTranslationX(-dp(DRAWER_WIDTH_DP));\n'
                '        drawer.setVisibility(View.VISIBLE);\n'
                '        drawer.animate().translationX(0).setDuration(220).start();\n',
             '        centerPanel(); // bsr-android-drawercenter\n'
             '        drawer.setTranslationX(0);\n'
             '        drawer.setAlpha(0); drawer.setScaleX(0.96f); drawer.setScaleY(0.96f);\n'
             '        drawer.setVisibility(View.VISIBLE);\n'
             '        drawer.animate().alpha(1).scaleX(1).scaleY(1).setDuration(200).start();\n',
             'GameDrawer open (centre)')
    t = once(t, '        drawer.animate().translationX(-dp(DRAWER_WIDTH_DP)).setDuration(200)\n',
             '        drawer.animate().alpha(0).scaleX(0.96f).scaleY(0.96f).setDuration(180) // bsr-android-drawercenter\n',
             'GameDrawer close (centre)')
    return once(t, '    private int dp(float n) {',
                '    /** bsr-android-drawercenter: a box in the middle of the screen: 560 dp wide and 440 dp high at most. */\n'
                '    private void centerPanel() {\n'
                '        android.view.ViewGroup.LayoutParams lp = drawer.getLayoutParams();\n'
                '        if (!(lp instanceof android.widget.FrameLayout.LayoutParams)) return;\n'
                '        android.util.DisplayMetrics m = ctx.getResources().getDisplayMetrics();\n'
                '        android.widget.FrameLayout.LayoutParams f = (android.widget.FrameLayout.LayoutParams) lp;\n'
                '        f.gravity = android.view.Gravity.CENTER;\n'
                '        f.width = Math.min(dp(560), Math.round(m.widthPixels * 0.92f));\n'
                '        f.height = Math.min(dp(440), Math.round(m.heightPixels * 0.8f)); // a box, not the full height\n'
                '        f.leftMargin = 0; f.topMargin = 0; f.rightMargin = 0; f.bottomMargin = 0;\n'
                '        drawer.setLayoutParams(f);\n'
                '        if (drawer.getBackground() instanceof android.graphics.drawable.GradientDrawable)\n'
                '            ((android.graphics.drawable.GradientDrawable) drawer.getBackground().mutate()).setCornerRadius(dp(18));\n'
                '        drawer.setClipToOutline(true);\n'
                '    }\n\n'
                '    private int dp(float n) {', 'GameDrawer centerPanel')

def main():
    repo, assets = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    src, dst = repo / 'android-launcher', repo / 'android-launcher-dmc4'
    if 'com.lxnis.dmc' not in (src / 'app/build.gradle.kts').read_text(encoding='utf-8'):
        sys.exit('STOP: android-launcher is not the DmC launcher (run dmc_android_patch.py first)')
    needed = ['bg_wallpaper.jpeg', 'icon.webp', 'ic_dmc4_background.webp', 'ic_dmc4_foreground.webp',
              'ic_profile_dmc4.webp'] + \
             [f'ic_launcher{r}-{d}.webp' for r in ('', '_round') for d in ('mdpi', 'hdpi', 'xhdpi', 'xxhdpi', 'xxxhdpi')]
    missing = [n for n in needed if not (assets / n).is_file()]
    if missing:
        sys.exit(f'STOP: missing in {assets}: {", ".join(missing)}')

    # Fresh copy of the sources (Gradle caches in android-launcher-dmc4 are kept).
    shutil.copytree(src, dst, ignore=SKIP, dirs_exist_ok=True)
    keep = {'build', '.gradle', '.kotlin', '.cxx', 'local.properties'}
    for path in sorted(dst.rglob('*'), reverse=True):
        rel = path.relative_to(dst)
        if keep & set(rel.parts) or 'dmc4' in path.name:
            continue
        if not (src / rel).exists():
            shutil.rmtree(path) if path.is_dir() else path.unlink()

    app = dst / 'app'
    main_ = app / 'src/main'
    java = main_ / 'java/com/gow3/android'
    edit(app / 'build.gradle.kts', lambda t: re.sub(r'versionName = "[^"]*"',  # dmc4-android-version: DMC4_VERSION names a release build, else the build time
                                                  'versionName = "' + (os.environ.get('DMC4_VERSION') or '1.0-dmc4se-' + time.strftime('%Y%m%d.%H%M')) + '"',
         once(t, 'applicationId = "com.lxnis.dmc"', f'applicationId = "{APP_ID}"', 'applicationId')))
    # dmc4-android-quina: DMC4_ID_SUFFIX (dmc4_android_apk.sh): .quina for the personal APK, none for a release.
    edit(app / 'build.gradle.kts', lambda t: re.sub(r'applicationIdSuffix = "[^"]*"',
         'applicationIdSuffix = "' + os.environ.get('DMC4_ID_SUFFIX', '.debug') + '"', t))
    edit(main_ / 'res/values/strings.xml', strings(False))
    edit(main_ / 'res/values-zh-rCN/strings.xml', strings(True))
    edit(app / 'src/debug/res/values/strings.xml', strings(False))
    edit(java / 'game/GameActivity.java', lambda t: once(t,
         '"CUSA01022"}; // dmc-android', f'"CUSA01022","{SERIAL}"}}; // dmc-android dmc4-android', 'GameActivity serials'))
    edit(java / 'data/session/GameFolderManager.kt', lambda t: once(t,
         '"CUSA01022") // dmc-android', f'"CUSA01022", "{SERIAL}") // dmc-android dmc4-android', 'folder serials'))
    edit(java / 'data/PatchCatalog.kt', lambda t: once(t,
         '            "CUSA01022" to setOf("01.00", "01.03"),',
         f'            "{SERIAL}" to setOf("01.00"), // dmc4-android: Devil May Cry 4 Special Edition\n'
         '            "CUSA01022" to setOf("01.00", "01.03"),',
         'catalog versions'))
    catalog = repo / f'patches/God_of_War_III_Remastered_{SERIAL}.xml'
    if not catalog.is_file() or catalog.read_text(encoding='utf-8') != PATCH_XML:
        catalog.write_text(PATCH_XML, encoding='utf-8')
    # The shared runtime payload (out/bionic) carries DmC's app id in its manifest: accept it here.
    edit(java / 'game/RuntimeInstaller.java', lambda t: once(t,
         '!text.contains("\\"application_id\\": \\"" + manifestId + "\\"") ||',
         '!(text.contains("\\"application_id\\": \\"" + manifestId + "\\"") || // dmc4-android: or the shared\n'
         '                  text.contains("\\"application_id\\": \\"com.lxnis.dmc\\"")) ||   // DmC payload',
         'runtime manifest identity'))

    # Layout and settings back to gow3_android's (git HEAD), in the red theme (themed below).
    pattern = re.compile('|'.join(THEME_HEX), re.IGNORECASE)
    for rel in RESTORE:
        source = subprocess.run(['git', '-C', str(repo), 'show', f'HEAD:android-launcher/app/src/main/java/com/gow3/android/{rel}'],
                                capture_output=True, text=True)
        if source.returncode != 0:
            sys.exit(f'STOP: git show HEAD:{rel} failed: {source.stderr.strip()}')
        text = pattern.sub(lambda m: THEME_HEX[m.group(0).lower()] if m.group(0).islower()
                           else THEME_HEX[m.group(0).lower()].upper(), source.stdout)
        (java / rel).write_text(text, encoding='utf-8')

    # dmc4-android-reso2: 360p as a render_resolution option (shown because the catalog has "Resolution Patch - 360p";
    # 480p is gow3_android's own).
    edit(java / 'data/model/LaunchParams.kt', lambda t: t if '"360p"' in t else once(t,
         '                LaunchOption("480p", R.string.param_option_480p),\n',
         '                LaunchOption("360p", R.string.param_option_360p), // dmc4-android-reso2\n'
         '                LaunchOption("480p", R.string.param_option_480p),\n',
         'LaunchParams 360p option'))

    # dmc4-android-port: Load Folder / Load PKG on the first-run page, the game read straight from the .pkg
    # files (Sengoku Basara's apply_pkg), and the status bar fix.
    # dmc4-android-shadows: Basara's toggle cards (BsrToggleCard, BsrShadowCard) on the patch page; only Shadows is shown.
    (java / 'feature/mods/DlcCard_bsr.kt').write_text(B.DLC_CARD_KT.replace(
        'shadows of characters, soldiers and the scenery', 'shadows of Nero, the enemies and the scenery'), encoding='utf-8')
    B.apply_pkg(main_, java, DMC4_GAME)
    # dmc4-android-loadtitle: a line over Load Folder / Load PKG on the first-run page (user, 2026-12-12).
    edit(java / 'feature/firstrun/FirstRunScreen.kt', lambda t: t if 'dmc4-android-loadtitle' in t else once(t,
         '            SourceSwitch(pkgMode) { pkg -> // bsr-android-pkg: Load Folder / Load PKG\n',
         '            Text( // dmc4-android-loadtitle\n'
         '                "Devil May Cry 4 Special Edition",\n'
         '                color = LauncherColors.gold, fontSize = 15.sp, fontWeight = FontWeight.Bold, letterSpacing = 0.4.sp,\n'
         '            )\n'
         '            SourceSwitch(pkgMode) { pkg -> // bsr-android-pkg: Load Folder / Load PKG\n',
         'FirstRunScreen load title'))
    B.apply_hud(main_, java) # dmc4-android-port: the stats panel and its frame-time graph (bsr_hud3.java)
    B.apply_quina(java) # dmc4-android-recomp: a personal APK's own recomp module (dmc4_android_apk.sh)
    edit(java / 'game/drawer/GameDrawer.java', drawer_center) # dmc4-android: the in-game menu in the middle

    # dmc4-android-cheats: the Cheat tab in the launcher (CheatScreen_dmc4.kt from dmc4_cheats_tab.kt), in the in-game
    # menu (CheatPane_dmc4.java from dmc4_cheats_pane.java) and the badge over the game (CheatBadgeOverlay_dmc4.java),
    # as Sengoku Basara's (bsr_launcher.py); the runtime side is dmc4_android_patch.py's dmc4-android-cheats.
    here = Path(__file__).resolve().parent
    for src_name, dst_rel in (('dmc4_cheats_tab.kt', 'feature/mods/CheatScreen_dmc4.kt'),
                              ('dmc4_cheats_pane.java', 'game/drawer/CheatPane_dmc4.java'),
                              ('dmc4_cheats_badge.java', 'game/CheatBadgeOverlay_dmc4.java')):
        if not (here / src_name).is_file():
            sys.exit(f'STOP: missing {here / src_name}')
        shutil.copyfile(here / src_name, java / dst_rel)
    def cheat_tab(t):
        if 'LauncherTab.CHEAT' in t:
            return t
        t = once(t, 'private enum class LauncherTab { HOME, SETTINGS, MODS, ABOUT }',
                 'private enum class LauncherTab { HOME, SETTINGS, MODS, CHEAT, ABOUT } // dmc4-android-cheats', 'LauncherTab')
        t = once(t, 'import com.gow3.android.feature.mods.ModsScreen\n',
                 'import com.gow3.android.feature.mods.ModsScreen\nimport com.gow3.android.feature.mods.CheatScreen\n',
                 'LauncherScreen import')
        t = once(t, '        LauncherTab.MODS -> ModsScreen()\n',
                 '        LauncherTab.MODS -> ModsScreen()\n        LauncherTab.CHEAT -> CheatScreen() // dmc4-android-cheats\n',
                 'LauncherScreen tab content')
        t = once(t, '            NavItem(LauncherTab.MODS, selectedTab == LauncherTab.MODS, stringResource(R.string.nav_mods), "☰", onTabSelected)\n',
                 '            NavItem(LauncherTab.MODS, selectedTab == LauncherTab.MODS, stringResource(R.string.nav_mods), "☰", onTabSelected)\n'
                 '            NavItem(LauncherTab.CHEAT, selectedTab == LauncherTab.CHEAT, "Cheat", "⚔", onTabSelected)\n',
                 'LauncherScreen bottom item')
        t = once(t, '        RailItem(LauncherTab.MODS, selectedTab == LauncherTab.MODS, stringResource(R.string.nav_mods), "☰", onTabSelected)\n',
                 '        RailItem(LauncherTab.MODS, selectedTab == LauncherTab.MODS, stringResource(R.string.nav_mods), "☰", onTabSelected)\n'
                 '        Spacer(Modifier.height(10.dp))\n'
                 '        RailItem(LauncherTab.CHEAT, selectedTab == LauncherTab.CHEAT, "Cheat", "⚔", onTabSelected)\n',
                 'LauncherScreen rail item')
        return t
    edit(java / 'ui/LauncherScreen.kt', cheat_tab)
    edit(java / 'game/drawer/DrawerTab.java', lambda t: t if 'CHEAT' in t else once(t,
         '    GRAPHICS,\n    CONTROLS\n', '    GRAPHICS,\n    CONTROLS,\n    CHEAT // dmc4-android-cheats\n', 'DrawerTab'))
    edit(java / 'game/drawer/DrawerTabSpec.java', lambda t: t if 'case CHEAT' in t else once(t,
         '            case CONTROLS: return new DrawerTabSpec(R.string.drawer_tab_controls, R.drawable.ic_gamepad);\n',
         '            case CONTROLS: return new DrawerTabSpec(R.string.drawer_tab_controls, R.drawable.ic_gamepad);\n'
         '            case CHEAT: return new DrawerTabSpec(R.string.dmc4_drawer_tab_cheat, R.drawable.ic_cheats); // dmc4-android-cheats\n',
         'DrawerTabSpec'))
    def cheat_drawer(t):
        if 'CheatPane' in t:
            return t
        t = once(t, '        registerPane(new ControlsPane(ctx, callbacks));\n',
                 '        registerPane(new ControlsPane(ctx, callbacks));\n        registerPane(new CheatPane(ctx)); // dmc4-android-cheats\n',
                 'GameDrawer pane')
        return once(t, '        if (pane instanceof ControlsPane) return DrawerTab.CONTROLS;\n',
                    '        if (pane instanceof ControlsPane) return DrawerTab.CONTROLS;\n'
                    '        if (pane instanceof CheatPane) return DrawerTab.CHEAT; // dmc4-android-cheats\n', 'GameDrawer tabOf')
    edit(java / 'game/drawer/GameDrawer.java', cheat_drawer)
    edit(java / 'game/GameActivity.java', lambda t: t if 'CheatBadgeOverlay' in t else once(t,
         '        screen.addView(perfHud,frame(-1,-1,Gravity.CENTER));\n',
         '        screen.addView(perfHud,frame(-1,-1,Gravity.CENTER));\n'
         '        screen.addView(new CheatBadgeOverlay(this),frame(-1,-1,Gravity.CENTER)); // dmc4-android-cheats\n',
         'GameActivity cheat badge'))
    edit(main_ / 'res/values/strings.xml', lambda t: t if 'dmc4_drawer_tab_cheat' in t else once(t, '</resources>',
         '    <!-- dmc4-android-cheats -->\n'
         '    <string name="dmc4_drawer_tab_cheat">Cheat</string>\n'
         '    <string name="dmc4_cheat_godmode">Infinite Health</string>\n'
         '    <string name="dmc4_cheat_onehit">1 Hit Kill</string>\n'
         '    <string name="dmc4_cheat_orbs">Infinite Red Orbs</string>\n'
         '    <string name="dmc4_cheat_souls">Infinite Proud Souls</string>\n'
         '    <string name="dmc4_cheat_dt">Infinite Devil Trigger</string>\n'
         '    <string name="dmc4_cheat_royal">Infinite Royal Guard</string>\n</resources>', 'strings.xml cheats'))

    # Profile picture: the launcher's emblem instead of the initial.
    def avatar(t):
        if len(AVATAR_OLD.findall(t)) != 1:
            sys.exit('STOP: profile initial (HomeScreen.kt) not found once')
        t = AVATAR_OLD.sub(lambda m: AVATAR_NEW, t)
        missing_imports = [i for i in AVATAR_IMPORTS if i + '\n' not in t]
        first = t.index('\nimport ') + 1
        return t[:first] + ''.join(i + '\n' for i in missing_imports) + t[first:]
    edit(java / 'feature/home/HomeScreen.kt', avatar)

    # Every visible name in the launcher's code (dialogs, status lines, export file names).
    renamed = 0
    for path in list((main_ / 'java').rglob('*.kt')) + list((main_ / 'java').rglob('*.java')):
        before = path.read_bytes()
        edit(path, rename)
        renamed += path.read_bytes() != before

    # Images.
    res = main_ / 'res'
    (res / 'drawable-nodpi').mkdir(exist_ok=True)
    copies = [('bg_wallpaper.jpeg', 'drawable/bg_wallpaper.jpeg'), ('icon.webp', 'drawable/icon.webp'),
              ('ic_profile_dmc4.webp', 'drawable-nodpi/ic_profile_dmc4.webp'),
              ('ic_dmc4_background.webp', 'drawable-nodpi/ic_dmc4_background.webp'),
              ('ic_dmc4_foreground.webp', 'drawable-nodpi/ic_dmc4_foreground.webp')]
    for d in ('mdpi', 'hdpi', 'xhdpi', 'xxhdpi', 'xxxhdpi'):
        copies += [(f'ic_launcher-{d}.webp', f'mipmap-{d}/ic_launcher.webp'),
                   (f'ic_launcher_round-{d}.webp', f'mipmap-{d}/ic_launcher_round.webp')]
    for name, target in copies:
        shutil.copyfile(assets / name, res / target)
    for name in ('ic_launcher.xml', 'ic_launcher_round.xml'):
        (res / 'mipmap-anydpi' / name).write_text(ADAPTIVE, encoding='utf-8')

    # dmc4-android-layout: the same Home as Basara (bsr_launcher_custom): a one-tap resolution row and
    # Edit layout (hold a part to move it, hide it, gaps); Download/dmc4_home_layout.json.
    custom = Path(__file__).resolve().parent / 'bsr_launcher_custom/app/src/main/java/com/gow3/android'
    for rel, fix in (('feature/home/HomeScreen.kt', lambda t: t.replace('R.drawable.ic_profile_bsr', 'R.drawable.ic_profile_dmc4')
                      .replace('bsr_home_layout.json', 'dmc4_home_layout.json')
                      .replace('0xFFD81E2A', '0xFF8B3DFF').replace('0xFF23408F', '0xFF5B2BB5').replace('0xFF1C2F6E', '0xFF3A1F7A')),
                     ('data/model/MobilePresets.kt', lambda t: t),
                     ('game/PerfHudOverlay.java', B.hud_race)):  # bsr-android-hud2: temps, battery, top-left; bsr-android-hudrace
        if (custom / rel).is_file():
            (main_ / 'java/com/gow3/android' / rel).write_text(fix((custom / rel).read_text(encoding='utf-8')), encoding='utf-8')
            print(f'DMC4SE launcher: {rel} from Basara (layout)')

    # mtk-android-drivers: the driver download list with PanVK for Mali (faux123, JimVulkan Mesa 27)
    # next to the Turnip builds: Basara's list (bsr_launcher_custom) when it is there.
    sources = Path(__file__).resolve().parent / 'bsr_launcher_custom/app/src/main/assets/driver_sources.json'
    if sources.is_file():
        shutil.copyfile(sources, main_ / 'assets' / 'driver_sources.json')
        print('DMC4SE launcher: driver downloads with PanVK (Mali) and Turnip (Adreno)')

    # Violet over every colour in the launcher.
    themed = 0
    for path in [p for p in main_.rglob('*') if p.is_file() and p.suffix in ('.xml', '.kt', '.java')]:
        text = path.read_text(encoding='utf-8')
        new = vergil(text)
        if new != text:
            path.write_text(new, encoding='utf-8')
            themed += 1
    print(f'DMC4SE launcher: theme in {themed} files')

    # dmc4-android-port: Sengoku Basara's redesign: Home (resolution, FPS limit, driver, Lossless.dll, support row,
    # LAUNCH), Settings (General with LOAD PKG, Performance, Controls, Driver), About with credits, violet.
    edit(main_ / 'res/values/strings.xml', lambda t: re.sub(r'<string name="settings_subtitle">[^<]*</string>',
         '<string name="settings_subtitle">Game folders, GPU driver, performance and controls.</string>', t))
    B.apply_ui(dst, main_, java, DMC4_GAME)

    left = [str(p.relative_to(dst)) for p in main_.rglob('*') if p.is_file() and p.suffix in ('.xml', '.kt', '.java')
            and re.search(r'DmC|God of War|战神', p.read_text(encoding='utf-8', errors='replace'))]
    print(f'DMC4SE launcher: {dst} (app id {APP_ID}, "{APP_NAME}", gow3_android layout, {renamed} code files renamed, '
          f'{len(copies)} images)')
    if left:
        print('  still mentioning DmC/God of War: ' + ', '.join(left))


if __name__ == '__main__':
    main()

