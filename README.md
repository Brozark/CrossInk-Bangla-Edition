# CrossInk Bangla Edition | Native Bengali EPUB reading on Xteink X3

**Experimental CrossInk 2.1.0 patch for the ESP32-C3 • বাংলা বই • যুক্তাক্ষর • English menus**

Read ordinary Unicode Bengali EPUBs with correctly joined consonants, vowel signs, reph and mixed Bengali/English text. This AI-assisted community experiment uses the existing CrossInk shaping engine and adds a flash-backed layout source for the supplied Noto-based AksharBengali fonts.

![Original and patched firmware in the X3 emulator at 14 pt](evidence/Bangla-X3-comparison.png)

**Physical device status:** The project author, Supriyo Paul, reported that the previously delivered patched firmware works on his actual Xteink X3. This is one user-confirmed device result. The automated evidence below is from an X3 emulator.

## Get started

1. Open this repository's **Releases** and get the public patch kit.
2. Get the original X3/X4 application binary from [official CrossInk v2.1.0](https://github.com/uxjulia/CrossInk/releases/tag/v2.1.0). Keep it for rollback.
3. Extract the kit and open `Patch-Firmware.html` in Chrome or Edge. The tool works locally, checks the original SHA-256 and generates the exact tested `firmware-Bangla.bin`. No compiler or device connection is required.
4. Follow [installation and recovery](START-HERE.md) to copy the generated file and matching SD fonts, update an already-running CrossInk 2.1.0 X3, clear the reading cache and read the supplied test EPUB.

The complete original and modified firmware images are deliberately omitted from public release assets pending a full linked-dependency source/licensing review. The patch kit makes the same bytes locally. See [redistribution audit](docs/REDISTRIBUTION.md).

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
