# Install CrossInk 2.1.0 Bangla Edition

**Experimental update for an original Xteink X3 already running CrossInk 2.1.0.** The author has confirmed Bengali rendering on his X3; compatibility with your device is not guaranteed. Do not proceed if you cannot establish a recovery route, particularly on USB-locked readers.

## Download for Xteink X3

Use **one** of these routes on an original X3 already running CrossInk 2.1.0. Both produce the same firmware and require the matching SD card fonts.

| Option | Downloads | What to do |
|---|---|---|
| **Ready to update** | [firmware-Bangla.bin](https://github.com/Brozark/CrossInk-Bangla-Edition/releases/download/v2.1.0-bangla.1/firmware-Bangla.bin) + [SD fonts and test book](https://github.com/Brozark/CrossInk-Bangla-Edition/releases/download/v2.1.0-bangla.1/AksharBengali-X3-SD.zip) | Extract the ZIP and put the downloaded `firmware-Bangla.bin` inside its `SD` folder. No patching needed. |
| **Patch your own copy** | [Offline patch kit](https://github.com/Brozark/CrossInk-Bangla-Edition/releases/download/v2.1.0-bangla.1/CrossInk-Bangla-Edition-v2.1.0-bangla.1-Patch-Kit.zip) + [official CrossInk 2.1.0](https://github.com/uxjulia/CrossInk/releases/tag/v2.1.0) | Extract the kit. Open `Patch-Firmware.html` in Chrome or Edge and select `firmware-x3-x4-v2.1.0.bin`. Save the generated file in the kit’s `SD` folder. Fonts are included. |

**Before updating**, back up the microSD card and keep the official CrossInk 2.1.0 app for rollback. Follow the [installation and recovery guide](https://github.com/Brozark/CrossInk-Bangla-Edition/blob/main/START-HERE.md). Copy the contents of `SD` to the card root. After updating, choose AksharBengali and clear the reading cache.

Expected SHA-256 for either firmware file (6,268,192 bytes)

`37620c84557b550c0ab76a6b6636f838878dce6674c3a996324c854619cf5ebe`

[Release assets](https://github.com/Brozark/CrossInk-Bangla-Edition/releases/tag/v2.1.0-bangla.1) · [Source and dependency archives](https://github.com/Brozark/CrossInk-Bangla-Edition/releases/download/v2.1.0-bangla.1/CrossInk-Bangla-2.1.0-Sources.zip) · [Notices and open licensing questions](https://github.com/Brozark/CrossInk-Bangla-Edition/blob/main/docs/REDISTRIBUTION.md)

## 1. Check the files

Keep the official X3/X4 file on your computer. Its SHA-256 is `77b2e517b656a8394d04cb44de70e3c4616b98e2cc3472da61776637199357bd`. On Windows, run `Get-FileHash .\firmware-Bangla.bin -Algorithm SHA256` in PowerShell in the folder containing the Bangla binary and compare it with the **Bangla** hash above. Stop if it differs. The offline patcher checks both files automatically.

## 2. Update the reader

Back up your complete microSD card, including hidden .crosspoint data. Fully charge the reader. Copy the *contents* of SD to the card, merging folders and keeping existing books. Back up old AksharBengali files first.

    /firmware-Bangla.bin
    /fonts/AksharBengali/AksharBengali_12.cpfont
    /fonts/AksharBengali/AksharBengali_14.cpfont
    /fonts/AksharBengali/AksharBengali_16.cpfont
    /books/Bangla-Test.epub

Safely eject the card and insert it into your X3. Open Settings > System > SD Card Firmware Update, select firmware-Bangla.bin, confirm and wait until the restart completes. Stop on any error. Never flash the developer partition CSV files. No repartitioning is part of the patch. Do not disconnect power or remove the card during the update. About may still say 2.1.0.

## 3. Choose the font

Settings > Reader > Font Options > Font Family > AksharBengali. Start at 14 pt. Then use Settings > System > Files & Cache > Clear Reading Cache. Reopen Bangla-Test.epub. Check পরীক্ষা, ক্ষতি, জ্ঞান and বৃষ্টি, regular and bold. Try ordinary Unicode Bengali EPUBs. If a book differs, check its font override and encoding. Do not delete .crosspoint to force cache regeneration.

## Rollback

Keep the downloaded official original on your PC. If the X3 boots, copy the original .bin to the card and use the same SD update menu to select it. Restart, switch to a built-in font and clear the reading cache again. This route was tested in the emulator. It restores original CrossInk, not factory Xteink firmware.

If the menu is inaccessible but CrossInk can still start, v2.1.0 source has an X3 recovery picker with Up held during power-on. That shortcut has not been tested here. If the device fails before CrossInk startup, an official supported recovery route may be required. Read [official installation instructions](https://crossink.dev/installation.html) and [Inky flash tools](https://inky.crossink.dev/#flash-tools) for the exact hardware and USB lock state. Do not erase or raw-flash at guessed addresses. Emergency recovery is not guaranteed.

## Emulator first

Use eink-qemu to test either binary without flashing real hardware. The separate Xteink X3 Firmware Emulator for Windows can import compatible X3 app images. For the factory-like test layout use the developer reproduction instructions; the Windows launcher uses the emulator's default layout.

If the browser patcher cannot run because WebCrypto is unavailable, the repository includes a compiler-free Python 3 fallback for users who already have Python installed. Run `python tools/apply-prebuilt.py ORIGINAL.bin firmware-Bangla.bin` from the extracted folder, replacing ORIGINAL.bin with the downloaded filename/path. It refuses to overwrite an existing output and verifies the same expected bytes. The browser route is simpler for most Windows users.
