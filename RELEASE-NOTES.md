# CrossInk 2.1.0 Bangla Edition (experimental)

Native Unicode Bengali EPUB rendering for Xteink X3 with corrected conjuncts and vowel positioning. Includes regular and bold AksharBengali fonts, test EPUB and local patch generator. The author reports successful installation and Bengali rendering on one physical X3. HarfBuzz matched 402/402 cases and the emulator passed full test-page rendering plus SD update and rollback.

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

Unofficial and experimental. No guarantee for other devices or configurations. See licenses, credits, testing and recovery docs. Thanks to all upstream projects and contributors.
