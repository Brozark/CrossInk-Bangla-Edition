ENTRY(entry)
SECTIONS {
 .entry 0x42081a1e : { *(.entry) }
 resume = 0x42081a26;
 .addon 0x423ca7d4 : { *(.text.bangla) *(.text.original) }
 /DISCARD/ : { *(.comment) *(.riscv.attributes) }
}
running = 0x422e7f3c;
map_data = 0x422e89ba;
unmap_data = 0x422e8afc;
backend = 0x3fc9723c;
mapped = 0x3fc971dc;
count = 0x3fca2400;
