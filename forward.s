# x86-64 GNU assembler (AT&T). Full forward pass: 2 -> 3 (ReLU) -> 1 (sigmoid).
#   double forward(const double *x, const double *w1, const double *w2)
#     x  : 2 inputs
#     w1 : 3x2 weights, row-major
#     w2 : 3 output weights
# Uses SSE2 for arithmetic and calls libm's exp for the sigmoid.
# Link with -lm.

    .section .rodata
    .align 8
one:
    .double 1.0

    .text
    .globl forward
forward:
    pushq   %rbx
    pushq   %r12
    pushq   %r13
    pushq   %r14
    pushq   %r15
    subq    $16, %rsp               # keeps rsp 16-byte aligned for the call to exp

    movq    %rdi, %r13              # x
    movq    %rsi, %r14              # w1
    movq    %rdx, %r12              # w2

    xorpd   %xmm0, %xmm0
    movsd   %xmm0, (%rsp)           # z = 0

    xorq    %rbx, %rbx              # i = 0
.Lloop:
    movq    %rbx, %rax
    shlq    $4, %rax                # row offset = i * 2 * 8 bytes
    movsd   (%r14,%rax), %xmm0      # w1[i][0]
    mulsd   (%r13), %xmm0           # * x[0]
    movsd   8(%r14,%rax), %xmm1     # w1[i][1]
    mulsd   8(%r13), %xmm1          # * x[1]
    addsd   %xmm1, %xmm0            # h = pre-activation

    xorpd   %xmm1, %xmm1
    maxsd   %xmm1, %xmm0            # ReLU: h = max(h, 0)

    mulsd   (%r12,%rbx,8), %xmm0    # h * w2[i]
    addsd   (%rsp), %xmm0           # z += h * w2[i]
    movsd   %xmm0, (%rsp)

    incq    %rbx
    cmpq    $3, %rbx
    jl      .Lloop

    # sigmoid(z) = 1 / (1 + exp(-z))
    xorpd   %xmm1, %xmm1
    movsd   (%rsp), %xmm0
    subsd   %xmm0, %xmm1            # xmm1 = -z
    movapd  %xmm1, %xmm0
    call    exp@PLT
    addsd   one(%rip), %xmm0        # 1 + exp(-z)
    movsd   one(%rip), %xmm1
    divsd   %xmm0, %xmm1            # 1 / (1 + exp(-z))
    movapd  %xmm1, %xmm0            # return value in xmm0

    addq    $16, %rsp
    popq    %r15
    popq    %r14
    popq    %r13
    popq    %r12
    popq    %rbx
    ret

    .section .note.GNU-stack,"",@progbits
