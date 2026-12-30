.option norelax
.section .entry,"ax",@progbits
.global entry
entry:
 tail bangla
.section .text.original,"ax",@progbits
.global original
original:
 addi sp,sp,-192
 sw s2,176(sp)
 sw s3,172(sp)
 sw s6,160(sp)
 tail resume
