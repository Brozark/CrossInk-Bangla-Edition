# Testing and limitations

## Physical X3

Supriyo Paul reported successful Bengali rendering after installing the previously produced firmware on his own Xteink X3. No new photograph, exact hardware revision, partition dump or memory trace was provided for this successful run. We therefore record one author-reported hardware pass, independent of the earlier automated test evidence.

## Earlier automated tests

See ../evidence/verification.txt, harfbuzz.log, glyphs.tsv, page dumps and ota.log. eink-qemu 0.12.2 ran the actual C3 application with PSRAM disabled. Both 1 MiB synthetic data-partition and standard CrossInk partition layouts were tested. SD update and rollback wrote verified app bytes in the virtual flash. All four matched pages across three font sizes; all 402 HarfBuzz glyph-level cases passed. Free heap reached a minimum of 58,284 bytes in the recorded 16 pt test. The full upstream PlatformIO build was blocked by dependency retrieval.

## Packaging checks, 31 December 2026

The recovered source-built patch and local HTML patch algorithm were compared to the original tested binary. The actual output matched exactly. Truncated input, one changed source byte and a corrupted patch payload all failed closed. The HTML core was tested with Node WebCrypto; the Windows browser UI was not manually tested in this packaging turn. The generated patch does not touch hardware.

## Still unverified

Other X3 revisions, X4, all other hardware, other fonts/scripts, battery/deep-sleep/network behavior, USB-locked recovery, signed images, long EPUB workloads and full feature regression. Only the exact original SHA is supported. The optional C++ port passed host checks; it was not linked into the published firmware.

The optional compiler-free Python fallback also produced identical firmware. A headless Chromium UI smoke test could not start because its browser runtime was missing. The core passed in Node WebCrypto; no browser interaction result is claimed.
