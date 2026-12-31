# Firmware sources and redistribution notes

The [pre-release](https://github.com/Brozark/CrossInk-Bangla-Edition/releases/tag/v2.1.0-bangla.1) offers the patched X3 application and the original offline patch kit. The kit still contains only the patch and supporting files. Its original packaging notes describe the earlier patch-only release. Obtain the unmodified app from [upstream](https://github.com/uxjulia/CrossInk/releases/tag/v2.1.0).

## Reproduction

The [source supplement](https://github.com/Brozark/CrossInk-Bangla-Edition/releases/download/v2.1.0-bangla.1/CrossInk-Bangla-2.1.0-Sources.zip) contains the [CrossInk baseline](https://github.com/uxjulia/CrossInk/tree/1a79aeb7d328e44574613245a56668b8608ec906), FreeInk SDK f588436f25c226d4d9e9de53ab042d1871a885ac, the Bangla patch and fonts, and the two PlatformIO packages below. For an upstream checkout use recursive submodules including [Tabler icons](https://github.com/tabler/tabler-icons/tree/8ac7d81b72ece11072ef25ea9fd92e80c6f3c9fc). See [release build configuration](https://github.com/uxjulia/CrossInk/blob/v2.1.0/.github/workflows/release.yml), [all dependency pins](https://github.com/uxjulia/CrossInk/blob/v2.1.0/platformio.ini) and [Bangla build instructions](https://github.com/Brozark/CrossInk-Bangla-Edition/blob/main/docs/ENGINEERING.md). The C/assembly patch build and offline transform each reproduced the released bytes from the official application.

## Licence scope

The MIT terms for the patch do not cover the whole image. The source supplement is a partial collection. A complete rebuild of the base, the full linked component list, the corresponding source and relinking requirements for every library, and the distribution terms for the linked ESP32 radio archives remain unverified. No commercial grant or exception is claimed. Review these points before further distribution.

- Arduino-wolfSSL 5.7.2 includes GPLv2 or later language in LICENSING and src/wolfssl/ssl.h. Its library.json says GPL-2.0-only. See COPYING in the archive. The GPLv3-only description in the original kit should not be relied upon.
- WebSockets 2.7.3 includes LGPL 2.1 and its WebSockets.cpp header permits later versions. See LICENSE in the archive. Users may modify and debug the library, including by reverse engineering for that purpose.
- CrossInk applies changes through scripts/patch_wolfssl.py and scripts/patch_websockets.py in the baseline. Both original archives are included with their notices.

## Notices and source locations

- CrossInk 2.1.0 (MIT), original copyright in ../licenses/LICENSE; https://github.com/uxjulia/CrossInk/tree/v2.1.0
- CrossPoint and HarfBuzz-derived shaping code: original notice ../licenses/borrowed-code.txt.
- Converted Noto font data (OFL-1.1): ../licenses/Noto-License.txt (Debian package notice) and ../licenses/fonts.txt (upstream font notices). Includes modified layout subsets and bitmap strikes under OFL, distributed free with software. AksharBengali is the derived family name. Font conversion used the v2.1.0 fontconvert_sdcard.py and shaping_blob.py with Noto Sans Bengali regular/bold and Noto Sans Latin fallback, sizes 12/14/16. Full build source for the patch is included.
- GPL dependency source reference: https://github.com/wolfSSL/Arduino-wolfSSL and https://github.com/wolfSSL/wolfssl/blob/master/LICENSING
- LGPL dependency source reference: https://github.com/Links2004/arduinoWebSockets
- SDK/framework pin and other declarations: https://github.com/uxjulia/CrossInk/blob/v2.1.0/platformio.ini
- eink-qemu and HarfBuzz host tools used for testing; their executables are not bundled.
- New project code is offered under MIT terms. This does not relicense fonts, upstream code, third-party assets or the complete linked firmware.

No stock firmware, credentials, personal books, user device dumps or private photographs are included.
