ENTRY(mk_disband_wrapper)
SECTIONS {
  . = 0x20c0000;
  mk_anchor = .;
  .text : { *(.text*) *(.rodata*) }
  /DISCARD/ : { *(.data*) *(.bss*) *(.comment*) *(.note*) *(.eh_frame*) }
}
