# CrossInk Bangla Edition | Native Bengali EPUB reading on Xteink X3

**Experimental CrossInk 2.1.0 patch for the ESP32-C3 • বাংলা বই • যুক্তাক্ষর • English menus**

Read ordinary Unicode Bengali EPUBs with correctly joined consonants, vowel signs, reph and mixed Bengali/English text. This AI-assisted community experiment uses the existing CrossInk shaping engine and adds a flash-backed layout source for the supplied Noto-based AksharBengali fonts.

![Original and patched firmware in the X3 emulator at 14 pt](evidence/Bangla-X3-comparison.png)

**Physical device status:** The project author, Supriyo Paul, reported that the previously delivered patched firmware works on his actual Xteink X3. This is one user-confirmed device result. The automated evidence below is from an X3 emulator.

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

## What changed

- Native Unicode Bengali EPUB rendering with GSUB/GPOS shaping.
- Regular and bold 12, 14 and 16 pt AksharBengali strikes on SD.
- Embedded layout tables for the two matching font faces. No PSRAM or partition-table change needed under the tested layout.
- Original English interface and application code retained except for the shaping-cache entry patch.
- Intended for the original ESP32-C3 X3. X4 shares an upstream target, but is not tested here. X4 Pro, X4 Classic and other devices are out of scope.

| Measurement | Result |
|---|---:|
| Original application | 6,202,304 bytes |
| Patched application | 6,268,192 bytes |
| Space remaining in modeled app slot | 285,408 bytes |
| Minimum observed free heap (no PSRAM) | 58,284 bytes |
| HarfBuzz glyph-level comparisons | 402/402 matched |
| Test EPUB pages | All matched healthy reference screenshots at 12, 14 and 16 pt |
| SD firmware update and rollback | Passed in eink-qemu 0.12.2 |

Read [engineering and reproduction notes](docs/ENGINEERING.md), [testing disclosures](docs/TESTING.md), the [source](source/), [checks](checks/) and [evidence](evidence/). The exact distributed patch uses compiled RISC-V C/assembly and a version-pinned image transform. An optional C++ source port is provided for upstream review; that port passed host checks but is not the production binary implementation.

## Project scope

This does not add a universal Indic shaping fix or Bengali menu translation. Other font families, legacy Bijoy encoding, scanned books, arbitrary firmware versions and every hardware revision are unverified. An official firmware upgrade replaces the patch.

## Credits

See [CREDITS.md](CREDITS.md). Thanks to uxjulia and CrossInk, CrossPoint Reader, ssafayet, Somnius/CrossInk-Indic, serialx/eink-qemu, Noto and HarfBuzz. This independent experiment was directed by Supriyo Paul and implemented with AI assistance. It is not endorsed by Xteink or those projects.

## License

The CrossInk MIT notice and applicable font and borrowed-code notices are in [licenses](licenses/). New patch/utility code is offered under the MIT terms in [LICENSE](LICENSE); Noto-derived font data stays under OFL-1.1. The upstream firmware has additional dependency obligations; see the audit before redistributing complete binaries.
