# Changelog

## v2.1.0-bangla.1 (experimental)

- Embedded the two matching Bengali layout tables in the CrossInk 2.1.0 ESP32-C3 application via an exact binary-specific patch.
- Included Noto-derived AksharBengali regular/bold at 12, 14 and 16 pt.
- Reproduced the unshaped failure on a small data-partition emulator profile; verified the corrected pages, HarfBuzz checks and SD update/rollback.
- Author subsequently reported success on his physical X3.
- Public packaging adds an offline HTML generator, source, evidence, instructions, notices and checksums. Firmware bytes are unchanged from the tested private release.
- Added a direct download of the same tested firmware, an SD fonts ZIP and a source supplement. The original offline patch kit remains available.
