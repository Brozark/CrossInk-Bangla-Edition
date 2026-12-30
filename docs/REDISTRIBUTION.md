# Redistribution audit and public release boundaries

This is a practical packaging review, not a legal certification. The base CrossInk project has an MIT license (included), but that does not establish the licensing of every linked component in its ESP32 application binary. v2.1.0 platformio.ini declares Arduino-wolfSSL 5.7.2 and WebSockets 2.7.3, among other dependencies. Arduino-wolfSSL is published under GPL-3.0 and may have alternative licensing. WebSockets has LGPL terms; exact linked-version obligations and any exceptions need review. A clean upstream build with all pinned submodules and complete corresponding source was not recovered. The precise build and distribution permissions are not established for the full binary.

**Public release decision:** distribute the project's actual C/assembly patch, source-level alternative, small compiled patch payload, local input-hash-locked transformation, original test EPUB, converted SD fonts, screenshots, and technical evidence. Do not attach the original or patched complete firmware binary to a public release as part of these packages. Users download the official original themselves and construct the tested output locally. This avoids re-hosting the full linked executable while the dependency audit remains incomplete. The small patch includes a short displaced-prologue trampoline from MIT CrossInk. This decision does not constitute a definitive legal opinion.

Before considering full .bin redistribution, establish the exact linked dependency versions and licenses, applicable commercial grants or exceptions, complete corresponding source/build scripts/configurations and any required relinking, installation information or notices. Obtain clarification from upstream maintainers where needed.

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
