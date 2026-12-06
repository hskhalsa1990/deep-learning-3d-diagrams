# x86-64 GNU assembler (AT&T syntax). Building block of a forward pass:
# double dot2(const double *x, const double *w) returns x[0]*w[0] + x[1]*w[1]
.globl dot2
dot2:
    movsd   (%rdi), %xmm0
    mulsd   (%rsi), %xmm0
    movsd   8(%rdi), %xmm1
    mulsd   8(%rsi), %xmm1
    addsd   %xmm1, %xmm0
    ret
.section .note.GNU-stack,"",@progbits
