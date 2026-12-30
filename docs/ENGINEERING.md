# CrossInk 2.1.0 Bangla Edition for the original Xteink X3

## Diagnosis

In IMG_9822.jpeg the letters are present. The title পরীক্ষা shows a visible hasanta and broken ক্ষ. The conjunct row and regular and bold examples show separated components and marks in words including শক্তি and বৃষ্টি. Some simple vowel signs already appear on the intended side. The photograph establishes the symptom. It cannot identify the installed partition table, exact font bytes or a device memory fault.

I checked the supplied X3/X4 application, its ESP image descriptor and embedded version identifiers against [CrossInk v2.1.0](https://github.com/uxjulia/CrossInk/tree/v2.1.0), short revision 1a79aeb. The original application is retained in the private recovered package. Obtain it from the official release for public reproduction. It has chip ID 5 (ESP32-C3). The additional code targets RV32IMC, ILP32 and requires no PSRAM. The X4 Pro and X4 Classic use other targets. No other device was tested.

- In lib/EpdFont/SdCardFont.cpp, loadShapingBlob tries to map the layout from flash and then checks the size allowed for a heap copy. lib/EpdFont/ComplexShaper.cpp caps a no-PSRAM layout source at 16 KiB, with a 64 KiB shaper budget, 20 KiB internal reserve and two live faces. Our regular and bold sources occupy 23,372 and 23,444 bytes. Neither fits that per-source limit.
- lib/HalFlashPartition/AssetFlashLayout.h subtracts 128 KiB of language storage. The aligned remainder must be at least four times the 384 KiB shaping reservation. The active writer must confirm the reservation and lib/EpdFont/FlashBlobCache.cpp also protects existing hyphenation data. A 1 MiB data area leaves only 896 KiB. The emulator reproduces the failure on that layout. See small.log for both explicit SDCF refusal messages. With the standard 0x360000 data area and free cache, the original binary shapes the same file successfully.
- [Somnius/CrossInk-Indic](https://github.com/Somnius/CrossInk-Indic/releases/tag/v1.6.0-indic.5) describes a 1 MiB factory case. Its older cache adapts the number of slots. Its BuiltinShaping.cpp and generated Bengali headers provide built-in glyphs and layout tables. Its cache ownership and font integration differ from 2.1.0. Reusing the older slot count could occupy space 2.1.0 uses for language and hyphenation data.
- The small profile in checks/small.csv is a controlled model. Only the spiffs length was changed from the v2.1.0 table in checks/partitions.csv. Both profiles use a 16 MiB flash image and two 0x640000-byte app slots. Neither is a dump of the photographed X3. Another reason the real reader might show the same symptom is a cache tail that cannot be reserved, or old cached page data.

## Shipped implementation

The binary is a compiled, version-specific patch integrated into the supplied application. A complete PlatformIO build could not fetch its toolchain dependencies. The supplied application keeps its original features, version display, English resources and normal update behavior. No feature was intentionally removed. This is an unofficial derivative, and the original version string does not identify the change. Use the hash to identify it.

The exact code is under source/build. make.py pins the input SHA-256, original instructions, segment addresses and font identities. The 8-byte branch at FlashBlobCache::acquire goes to 348 bytes of appended RISC-V code including a fallback that replays the displaced function prologue. Unrelated requests continue through the original function. The app grows from 6,202,304 to 6,268,192 bytes, leaving 285,408 bytes in each modeled 6,553,600-byte slot. The two Noto Sans Bengali OpenType layout subsets share an extra 64 KiB page inside a non-loadable ESP image segment. This preserves mapped address alignment. Each face is mapped read-only from the running app partition, checked against the content key and length, and tracked using the original handles for release. FNV-1a is the existing cache identifier. It is not an authenticity check. The normal ESP checksum and appended SHA-256 were recomputed. No vendor signature is supplied.

No new permanent RAM arrays or 46,816-byte heap copy are needed. Mapping handles, stack, MMU resources, glyph cache and normal shaping still cost memory. The three complete SD fonts total 1,442,920 bytes, exceeding the original slot headroom of 351,296 bytes. A compact script-only bitmap fallback would require separate font integration and further testing. The delivered build keeps bitmaps and metrics on SD. It applies to these two specific layout identities at all three sizes. An arbitrary Bengali font may not match. It does not add automatic UI fallback or other languages. Old caches may remain valid because the original font identity and version were kept. Clear reading cache before comparing.

## Evidence and limits

eink-qemu 0.12.2 ran the actual application on machine x3 with a virtual FAT SD card. The reader opened the packaged EPUB via Browse Files. The page captures in evidence/pages are complete 528 × 792 panel dumps. The comparison image uses the top of two 14 pt dumps. The user's photograph is excluded.

| Profile and file prefix | Outcome |
|---|---|
| Original, 1 MiB, small | Unshaped text at 14 pt |
| Original, 0x360000, ref12 / full / ref16 | Working reference pages at 12 / 14 / 16 pt |
| Bangla, 1 MiB, size12 / try2 / size16 | All four page PNGs identical to the corresponding originals with working cache, including page two at 16 pt |
| Bangla, 0x360000, big2 | Identical 14 pt page |
| SD update, 1 MiB, ota | Original to patched app1, reboot, opened test EPUB, same 14 pt output on open and reopen. Restored original app0 through SD updater and returned to Home. Compared the installed image bytes in both virtual slots with their source files. |

The emulator reported 249,128 bytes total heap and zero PSRAM. Logged minimum free heap on the three direct small-layout runs was 66,192 at 12 pt, 59,964 at 14 pt and 58,284 at 16 pt. The 16 pt reading sample reported 74,964 free with a 45,044-byte largest allocation. These are snapshots under this workload, not a guarantee for other books.

The separate host test compiled v2.1.0 lib/OtShaper. It read the exact two packaged layout blobs and compared all 67 distinct Bengali runs in the complete single-chapter EPUB at three scales in both weights against HarfBuzz 15.0.0. Each regenerated layout matched the embedded bytes. All 402 comparisons matched for glyph ID, x advance, x offset and y offset. See evidence/glyphs.tsv and harfbuzz.log. The host comparison precedes bitmap advance adjustments and final pixel rounding. The screenshot comparison uses the healthy CrossInk renderer as reference. HarfBuzz alone does not paginate or rasterize an EPUB.

The project author subsequently reported successful rendering on one physical X3. The automated tests did not use a physical reader. No factory flash dump, real USB lock, custom bootloader, signed/encrypted configuration, emergency recovery, SD wear, battery, deep sleep, Wi-Fi update, long book or full feature regression was tested. Do not assume an app-only rollback can fix a device that cannot start. Check the recovery options in START-HERE.md.

## Reproduction

Use a working copy of the repository root. Create a local rollback folder with the original app downloaded from the official release. Use the offline patcher to produce SD/firmware-Bangla.bin before verifying. Neither binary is checked into the public repository. Run these from its root on a development host. No hardware access is involved. The delivered patch used GNU RISC-V GCC 14.2.0 and binutils 2.44. Keep Python assertions enabled.

~~~sh
python3 checks/verify.py rollback/firmware-x3-x4-v2.1.0.bin SD/firmware-Bangla.bin
python3 source/build/make.py rollback/firmware-x3-x4-v2.1.0.bin SD/fonts/AksharBengali/AksharBengali_14.cpfont rebuilt.bin
cmp rebuilt.bin SD/firmware-Bangla.bin
~~~

For the host tests, set CI_SRC to an absolute clean v2.1.0 source path. Use Python with fontTools 4.61.1 and uharfbuzz 0.57.0. hb.py uses the upstream Python subsetting script with fontTools' own table packer to reproduce the SD font, then uses HarfBuzz for shaping. Install the Noto Sans Bengali regular and bold TTFs in /usr/share/fonts/truetype/noto as named in hb.py. Their SHA-256 values in this run were 9bb35b3547829ecc42041b6017e87fd4c5f1da1edcd00f59171777050f346018 and 22c9ff99baca4d31c531ce450a1369beed889467e1ad964f4b8a6f810aa46955 respectively.

~~~sh
bash source/test-port.sh "$CI_SRC"
cd source
g++ -O2 -std=c++20 -I"$CI_SRC/lib/OtShaper" -I"$CI_SRC/lib/Utf8" "$CI_SRC/test/ot_shaper/OtShapeCli.cpp" "$CI_SRC"/lib/OtShaper/*.cpp -o ot_shape_cli
python3 hb.py "$CI_SRC" ../SD/books/Bangla-Test.epub
cd ..
~~~

The optional source/CrossInk-v2.1.0.patch provides an upstream C++ alternative. To use it on a fresh development checkout, run the following once.

~~~sh
patch -d "$CI_SRC" -p1 < source/CrossInk-v2.1.0.patch
python3 source/generate.py "$CI_SRC"
~~~

This alternative links constant arrays into mapped read-only storage and relies on the existing release routine ignoring unregistered pointers. The host-only tests used a temporary checkout of the modified file. All five cache coexistence cases and 100 alternating lookups with size mismatch checks passed. This alternative has not been linked as a full device build. The exact distributed binary uses the C and assembly path above.

For panel reproduction, extract the Linux eink-qemu 0.12.2 bundle under checks/native/qemu and put its bin directory on PATH with its runtime libraries available. Use a fresh name for each test. Never install these CSV or flash images on a real reader.

~~~sh
cd checks
export PATH="$PWD/native/qemu/bin:$PATH"
eink-qemu sd new candidate.img
eink-qemu sd put candidate.img ../SD/books ../SD/fonts
eink-qemu sd put candidate.img crossink-settings.json --to /.crosspoint
eink-qemu flash --machine x3 --partitions small.csv ../SD/firmware-Bangla.bin candidate.bin
python3 sim.py candidate 15 @boot back 1 @home confirm 1 @files confirm 1 @book confirm 12 @page down 4 @second 1 quit
~~~

The script uses wall-clock waits. Increase them on slow hosts. Use a clean card and change fontSize to 12 or 16 to repeat. At 12 and 14 pt only the first page is needed. For controls use the original rollback image with partitions.csv or small.csv. The SD updater test also placed both .bin files in the virtual card root. The logs may include normal first-run misses for dictionary, stats or cached files. Look for the specific SDCF errors and the panel result.
