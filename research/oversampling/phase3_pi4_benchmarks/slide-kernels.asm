
interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002fa70 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_>:
   2fa70:	d101c3ff 	sub	sp, sp, #0x70
   2fa74:	a9027bfd 	stp	x29, x30, [sp, #32]
   2fa78:	f9001bf9 	str	x25, [sp, #48]
   2fa7c:	a9045ff8 	stp	x24, x23, [sp, #64]
   2fa80:	a90557f6 	stp	x22, x21, [sp, #80]
   2fa84:	a9064ff4 	stp	x20, x19, [sp, #96]
   2fa88:	910083fd 	add	x29, sp, #0x20
   2fa8c:	d341fc8b 	lsr	x11, x4, #1
   2fa90:	f100109f 	cmp	x4, #0x4
   2fa94:	54000e23 	b.cc	2fc58 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x1e8>  // b.lo, b.ul, b.last
   2fa98:	f9401c0c 	ldr	x12, [x0, #56]
   2fa9c:	37080dec 	tbnz	w12, #1, 2fc58 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x1e8>
   2faa0:	aa1f03ed 	mov	x13, xzr
   2faa4:	aa1f03ee 	mov	x14, xzr
   2faa8:	d341fd8f 	lsr	x15, x12, #1
   2faac:	d342fd90 	lsr	x16, x12, #2
   2fab0:	f9401008 	ldr	x8, [x0, #32]
   2fab4:	91000c89 	add	x9, x4, #0x3
   2fab8:	d342fd31 	lsr	x17, x9, #2
   2fabc:	91000889 	add	x9, x4, #0x2
   2fac0:	d342fd32 	lsr	x18, x9, #2
   2fac4:	91000489 	add	x9, x4, #0x1
   2fac8:	d342fd25 	lsr	x5, x9, #2
   2facc:	d342fc86 	lsr	x6, x4, #2
   2fad0:	8b0c1027 	add	x7, x1, x12, lsl #4
   2fad4:	d37ffa13 	lsl	x19, x16, #1
   2fad8:	91002114 	add	x20, x8, #0x8
   2fadc:	5280004a 	mov	w10, #0x2                   	// #2
   2fae0:	aa0103f5 	mov	x21, x1
   2fae4:	aa0a03e8 	mov	x8, x10
   2fae8:	b40004f0 	cbz	x16, 2fb84 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x114>
   2faec:	aa1f03e9 	mov	x9, xzr
   2faf0:	d37be9ca 	lsl	x10, x14, #5
   2faf4:	8b0a00f8 	add	x24, x7, x10
   2faf8:	3dc00702 	ldr	q2, [x24, #16]
   2fafc:	8b0a002a 	add	x10, x1, x10
   2fb00:	3dc00543 	ldr	q3, [x10, #16]
   2fb04:	8b0c01aa 	add	x10, x13, x12
   2fb08:	6f00e400 	movi	v0.2d, #0x0
   2fb0c:	d1000596 	sub	x22, x12, #0x1
   2fb10:	aa1403f7 	mov	x23, x20
   2fb14:	6f00e401 	movi	v1.2d, #0x0
   2fb18:	d503201f 	nop
   2fb1c:	d503201f 	nop
   2fb20:	8b0912b9 	add	x25, x21, x9, lsl #4
   2fb24:	3dc00304 	ldr	q4, [x24]
   2fb28:	4e64d465 	fadd	v5.2d, v3.2d, v4.2d
   2fb2c:	ad410f26 	ldp	q6, q3, [x25, #32]
   2fb30:	4e62d4c7 	fadd	v7.2d, v6.2d, v2.2d
   2fb34:	3cf67aa2 	ldr	q2, [x21, x22, lsl #4]
   2fb38:	6d7fc6f0 	ldp	d16, d17, [x23, #-8]
   2fb3c:	4fd010a1 	fmla	v1.2d, v5.2d, v16.d[0]
   2fb40:	4e62d4c5 	fadd	v5.2d, v6.2d, v2.2d
   2fb44:	4fd010e0 	fmla	v0.2d, v7.2d, v16.d[0]
   2fb48:	4e64d464 	fadd	v4.2d, v3.2d, v4.2d
   2fb4c:	4fd110a1 	fmla	v1.2d, v5.2d, v17.d[0]
   2fb50:	4fd11080 	fmla	v0.2d, v4.2d, v17.d[0]
   2fb54:	d27fe938 	eor	x24, x9, #0xffffffffffffffe
   2fb58:	8b180158 	add	x24, x10, x24
   2fb5c:	8b181038 	add	x24, x1, x24, lsl #4
   2fb60:	91000929 	add	x9, x9, #0x2
   2fb64:	910042f7 	add	x23, x23, #0x10
   2fb68:	d1000ad6 	sub	x22, x22, #0x2
   2fb6c:	eb09027f 	cmp	x19, x9
   2fb70:	54fffd81 	b.ne	2fb20 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0xb0>  // b.any
   2fb74:	8b0f01a9 	add	x9, x13, x15
   2fb78:	eb02013f 	cmp	x9, x2
   2fb7c:	540000e3 	b.cc	2fb98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x128>  // b.lo, b.ul, b.last
   2fb80:	14000055 	b	2fcd4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x264>
   2fb84:	6f00e400 	movi	v0.2d, #0x0
   2fb88:	6f00e401 	movi	v1.2d, #0x0
   2fb8c:	8b0f01a9 	add	x9, x13, x15
   2fb90:	eb02013f 	cmp	x9, x2
   2fb94:	54000a02 	b.cs	2fcd4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x264>  // b.hs, b.nlast
   2fb98:	d37ff9aa 	lsl	x10, x13, #1
   2fb9c:	eb1101df 	cmp	x14, x17
   2fba0:	54000860 	b.eq	2fcac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x23c>  // b.none
   2fba4:	3ce97822 	ldr	q2, [x1, x9, lsl #4]
   2fba8:	3caa7862 	str	q2, [x3, x10, lsl #4]
   2fbac:	b2400149 	orr	x9, x10, #0x1
   2fbb0:	eb1201df 	cmp	x14, x18
   2fbb4:	54000860 	b.eq	2fcc0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x250>  // b.none
   2fbb8:	3ca97861 	str	q1, [x3, x9, lsl #4]
   2fbbc:	b24001aa 	orr	x10, x13, #0x1
   2fbc0:	8b0f0149 	add	x9, x10, x15
   2fbc4:	eb02013f 	cmp	x9, x2
   2fbc8:	54000862 	b.cs	2fcd4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x264>  // b.hs, b.nlast
   2fbcc:	d37ff94a 	lsl	x10, x10, #1
   2fbd0:	eb0501df 	cmp	x14, x5
   2fbd4:	540006c0 	b.eq	2fcac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x23c>  // b.none
   2fbd8:	3ce97821 	ldr	q1, [x1, x9, lsl #4]
   2fbdc:	3caa7861 	str	q1, [x3, x10, lsl #4]
   2fbe0:	b2400149 	orr	x9, x10, #0x1
   2fbe4:	eb0601df 	cmp	x14, x6
   2fbe8:	540006c0 	b.eq	2fcc0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x250>  // b.none
   2fbec:	9100090a 	add	x10, x8, #0x2
   2fbf0:	910005ce 	add	x14, x14, #0x1
   2fbf4:	3ca97860 	str	q0, [x3, x9, lsl #4]
   2fbf8:	910082b5 	add	x21, x21, #0x20
   2fbfc:	910009ad 	add	x13, x13, #0x2
   2fc00:	eb0b015f 	cmp	x10, x11
   2fc04:	54fff709 	b.ls	2fae4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x74>  // b.plast
   2fc08:	eb0b011f 	cmp	x8, x11
   2fc0c:	540002c2 	b.cs	2fc64 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x1f4>  // b.hs, b.nlast
   2fc10:	eb080049 	subs	x9, x2, x8
   2fc14:	54000363 	b.cc	2fc80 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x210>  // b.lo, b.ul, b.last
   2fc18:	d37ff90a 	lsl	x10, x8, #1
   2fc1c:	eb0a0086 	subs	x6, x4, x10
   2fc20:	540003a3 	b.cc	2fc94 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x224>  // b.lo, b.ul, b.last
   2fc24:	8b081028 	add	x8, x1, x8, lsl #4
   2fc28:	8b0a1065 	add	x5, x3, x10, lsl #4
   2fc2c:	d503201f 	nop
   2fc30:	30ee5aa1 	adr	x1, c785 <GCC_except_table0+0x1895>
   2fc34:	5280004a 	mov	w10, #0x2                   	// #2
   2fc38:	a900abff 	stp	xzr, x10, [sp, #8]
   2fc3c:	f90003ea 	str	x10, [sp]
   2fc40:	528000c2 	mov	w2, #0x6                   	// #6
   2fc44:	aa0803e3 	mov	x3, x8
   2fc48:	aa0903e4 	mov	x4, x9
   2fc4c:	aa1f03e7 	mov	x7, xzr
   2fc50:	94005734 	bl	45920 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   2fc54:	14000004 	b	2fc64 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x1f4>
   2fc58:	aa1f03e8 	mov	x8, xzr
   2fc5c:	eb0b03ff 	cmp	xzr, x11
   2fc60:	54fffd83 	b.cc	2fc10 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb0_EB5_+0x1a0>  // b.lo, b.ul, b.last
   2fc64:	a9464ff4 	ldp	x20, x19, [sp, #96]
   2fc68:	a94557f6 	ldp	x22, x21, [sp, #80]
   2fc6c:	a9445ff8 	ldp	x24, x23, [sp, #64]
   2fc70:	f9401bf9 	ldr	x25, [sp, #48]
   2fc74:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2fc78:	9101c3ff 	add	sp, sp, #0x70
   2fc7c:	d65f03c0 	ret
   2fc80:	d503201f 	nop
   2fc84:	10390e63 	adr	x3, a1e50 <__frame_dummy_init_array_entry+0x68>
   2fc88:	aa0803e0 	mov	x0, x8
   2fc8c:	aa0203e1 	mov	x1, x2
   2fc90:	94016dcb 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2fc94:	d503201f 	nop
   2fc98:	10390d03 	adr	x3, a1e38 <__frame_dummy_init_array_entry+0x50>
   2fc9c:	aa0a03e0 	mov	x0, x10
   2fca0:	aa0403e1 	mov	x1, x4
   2fca4:	aa0403e2 	mov	x2, x4
   2fca8:	94016dc5 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2fcac:	d503201f 	nop
   2fcb0:	10390ac2 	adr	x2, a1e08 <__frame_dummy_init_array_entry+0x20>
   2fcb4:	aa0a03e0 	mov	x0, x10
   2fcb8:	aa0403e1 	mov	x1, x4
   2fcbc:	94016a50 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fcc0:	d503201f 	nop
   2fcc4:	10390ae2 	adr	x2, a1e20 <__frame_dummy_init_array_entry+0x38>
   2fcc8:	aa0903e0 	mov	x0, x9
   2fccc:	aa0403e1 	mov	x1, x4
   2fcd0:	94016a4b 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fcd4:	d503201f 	nop
   2fcd8:	103908c8 	adr	x8, a1df0 <__frame_dummy_init_array_entry+0x8>
   2fcdc:	aa0903e0 	mov	x0, x9
   2fce0:	aa0203e1 	mov	x1, x2
   2fce4:	aa0803e2 	mov	x2, x8
   2fce8:	94016a45 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002fcf0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_>:
   2fcf0:	d10203ff 	sub	sp, sp, #0x80
   2fcf4:	a9027bfd 	stp	x29, x30, [sp, #32]
   2fcf8:	f9001bfb 	str	x27, [sp, #48]
   2fcfc:	a90467fa 	stp	x26, x25, [sp, #64]
   2fd00:	a9055ff8 	stp	x24, x23, [sp, #80]
   2fd04:	a90657f6 	stp	x22, x21, [sp, #96]
   2fd08:	a9074ff4 	stp	x20, x19, [sp, #112]
   2fd0c:	910083fd 	add	x29, sp, #0x20
   2fd10:	d342fc8b 	lsr	x11, x4, #2
   2fd14:	f100209f 	cmp	x4, #0x8
   2fd18:	540013a3 	b.cc	2ff8c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x29c>  // b.lo, b.ul, b.last
   2fd1c:	f9401c0c 	ldr	x12, [x0, #56]
   2fd20:	3708136c 	tbnz	w12, #1, 2ff8c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x29c>
   2fd24:	aa1f03ed 	mov	x13, xzr
   2fd28:	aa1f03ee 	mov	x14, xzr
   2fd2c:	d341fd8f 	lsr	x15, x12, #1
   2fd30:	d342fd90 	lsr	x16, x12, #2
   2fd34:	f9401008 	ldr	x8, [x0, #32]
   2fd38:	91001c89 	add	x9, x4, #0x7
   2fd3c:	d343fd31 	lsr	x17, x9, #3
   2fd40:	91001489 	add	x9, x4, #0x5
   2fd44:	d343fd32 	lsr	x18, x9, #3
   2fd48:	91001089 	add	x9, x4, #0x4
   2fd4c:	d343fd25 	lsr	x5, x9, #3
   2fd50:	91000c89 	add	x9, x4, #0x3
   2fd54:	d343fd26 	lsr	x6, x9, #3
   2fd58:	91000489 	add	x9, x4, #0x1
   2fd5c:	d343fd27 	lsr	x7, x9, #3
   2fd60:	d343fc93 	lsr	x19, x4, #3
   2fd64:	8b0c1034 	add	x20, x1, x12, lsl #4
   2fd68:	d37ffa15 	lsl	x21, x16, #1
   2fd6c:	91006116 	add	x22, x8, #0x18
   2fd70:	5280004a 	mov	w10, #0x2                   	// #2
   2fd74:	aa0103f7 	mov	x23, x1
   2fd78:	d503201f 	nop
   2fd7c:	d503201f 	nop
   2fd80:	aa0a03e8 	mov	x8, x10
   2fd84:	b4000790 	cbz	x16, 2fe74 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x184>
   2fd88:	aa1f03e9 	mov	x9, xzr
   2fd8c:	d37be9ca 	lsl	x10, x14, #5
   2fd90:	8b0a029a 	add	x26, x20, x10
   2fd94:	3dc00746 	ldr	q6, [x26, #16]
   2fd98:	8b0a002a 	add	x10, x1, x10
   2fd9c:	3dc00547 	ldr	q7, [x10, #16]
   2fda0:	8b0c01aa 	add	x10, x13, x12
   2fda4:	6f00e400 	movi	v0.2d, #0x0
   2fda8:	d1000598 	sub	x24, x12, #0x1
   2fdac:	aa1603f9 	mov	x25, x22
   2fdb0:	6f00e403 	movi	v3.2d, #0x0
   2fdb4:	6f00e402 	movi	v2.2d, #0x0
   2fdb8:	6f00e405 	movi	v5.2d, #0x0
   2fdbc:	6f00e401 	movi	v1.2d, #0x0
   2fdc0:	6f00e404 	movi	v4.2d, #0x0
   2fdc4:	8b0912fb 	add	x27, x23, x9, lsl #4
   2fdc8:	3dc00350 	ldr	q16, [x26]
   2fdcc:	3cde8331 	ldur	q17, [x25, #-24]
   2fdd0:	fc5f8332 	ldur	d18, [x25, #-8]
   2fdd4:	4fd110e4 	fmla	v4.2d, v7.2d, v17.d[0]
   2fdd8:	4fd21204 	fmla	v4.2d, v16.2d, v18.d[0]
   2fddc:	4fd210e3 	fmla	v3.2d, v7.2d, v18.d[0]
   2fde0:	4e70d4e7 	fadd	v7.2d, v7.2d, v16.2d
   2fde4:	4fd11203 	fmla	v3.2d, v16.2d, v17.d[0]
   2fde8:	4fd118e5 	fmla	v5.2d, v7.2d, v17.d[1]
   2fdec:	ad411f73 	ldp	q19, q7, [x27, #32]
   2fdf0:	4fd11261 	fmla	v1.2d, v19.2d, v17.d[0]
   2fdf4:	4fd210c1 	fmla	v1.2d, v6.2d, v18.d[0]
   2fdf8:	4fd21260 	fmla	v0.2d, v19.2d, v18.d[0]
   2fdfc:	4e66d672 	fadd	v18.2d, v19.2d, v6.2d
   2fe00:	4fd110c0 	fmla	v0.2d, v6.2d, v17.d[0]
   2fe04:	3cf87ae6 	ldr	q6, [x23, x24, lsl #4]
   2fe08:	4fd11a42 	fmla	v2.2d, v18.2d, v17.d[1]
   2fe0c:	3dc00331 	ldr	q17, [x25]
   2fe10:	fd400b32 	ldr	d18, [x25, #16]
   2fe14:	4fd11264 	fmla	v4.2d, v19.2d, v17.d[0]
   2fe18:	4fd210c4 	fmla	v4.2d, v6.2d, v18.d[0]
   2fe1c:	4fd21263 	fmla	v3.2d, v19.2d, v18.d[0]
   2fe20:	4fd110c3 	fmla	v3.2d, v6.2d, v17.d[0]
   2fe24:	4e66d673 	fadd	v19.2d, v19.2d, v6.2d
   2fe28:	4fd11a65 	fmla	v5.2d, v19.2d, v17.d[1]
   2fe2c:	4fd110e1 	fmla	v1.2d, v7.2d, v17.d[0]
   2fe30:	4fd21201 	fmla	v1.2d, v16.2d, v18.d[0]
   2fe34:	4fd210e0 	fmla	v0.2d, v7.2d, v18.d[0]
   2fe38:	4e70d4f2 	fadd	v18.2d, v7.2d, v16.2d
   2fe3c:	4fd11200 	fmla	v0.2d, v16.2d, v17.d[0]
   2fe40:	d27fe93a 	eor	x26, x9, #0xffffffffffffffe
   2fe44:	8b1a015a 	add	x26, x10, x26
   2fe48:	8b1a103a 	add	x26, x1, x26, lsl #4
   2fe4c:	91000929 	add	x9, x9, #0x2
   2fe50:	9100c339 	add	x25, x25, #0x30
   2fe54:	d1000b18 	sub	x24, x24, #0x2
   2fe58:	eb0902bf 	cmp	x21, x9
   2fe5c:	4fd11a42 	fmla	v2.2d, v18.2d, v17.d[1]
   2fe60:	54fffb21 	b.ne	2fdc4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0xd4>  // b.any
   2fe64:	8b0f01aa 	add	x10, x13, x15
   2fe68:	eb02015f 	cmp	x10, x2
   2fe6c:	54000163 	b.cc	2fe98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x1a8>  // b.lo, b.ul, b.last
   2fe70:	1400006c 	b	30020 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x330>
   2fe74:	6f00e400 	movi	v0.2d, #0x0
   2fe78:	6f00e403 	movi	v3.2d, #0x0
   2fe7c:	6f00e402 	movi	v2.2d, #0x0
   2fe80:	6f00e405 	movi	v5.2d, #0x0
   2fe84:	6f00e401 	movi	v1.2d, #0x0
   2fe88:	6f00e404 	movi	v4.2d, #0x0
   2fe8c:	8b0f01aa 	add	x10, x13, x15
   2fe90:	eb02015f 	cmp	x10, x2
   2fe94:	54000c62 	b.cs	30020 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x330>  // b.hs, b.nlast
   2fe98:	d37ef5a9 	lsl	x9, x13, #2
   2fe9c:	eb1101df 	cmp	x14, x17
   2fea0:	54000a20 	b.eq	2ffe4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x2f4>  // b.none
   2fea4:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   2fea8:	8b091078 	add	x24, x3, x9, lsl #4
   2feac:	3d800306 	str	q6, [x24]
   2feb0:	b27f012a 	orr	x10, x9, #0x2
   2feb4:	eb1201df 	cmp	x14, x18
   2feb8:	54000a00 	b.eq	2fff8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x308>  // b.none
   2febc:	3caa7865 	str	q5, [x3, x10, lsl #4]
   2fec0:	b2400529 	orr	x9, x9, #0x3
   2fec4:	eb0501df 	cmp	x14, x5
   2fec8:	3d800704 	str	q4, [x24, #16]
   2fecc:	54000a00 	b.eq	3000c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x31c>  // b.none
   2fed0:	3ca97863 	str	q3, [x3, x9, lsl #4]
   2fed4:	b24001a9 	orr	x9, x13, #0x1
   2fed8:	8b0f012a 	add	x10, x9, x15
   2fedc:	eb02015f 	cmp	x10, x2
   2fee0:	54000a02 	b.cs	30020 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x330>  // b.hs, b.nlast
   2fee4:	d37ef529 	lsl	x9, x9, #2
   2fee8:	eb0601df 	cmp	x14, x6
   2feec:	540007c0 	b.eq	2ffe4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x2f4>  // b.none
   2fef0:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   2fef4:	8b091078 	add	x24, x3, x9, lsl #4
   2fef8:	3d800303 	str	q3, [x24]
   2fefc:	b27f012a 	orr	x10, x9, #0x2
   2ff00:	eb0701df 	cmp	x14, x7
   2ff04:	540007a0 	b.eq	2fff8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x308>  // b.none
   2ff08:	3caa7862 	str	q2, [x3, x10, lsl #4]
   2ff0c:	b2400529 	orr	x9, x9, #0x3
   2ff10:	eb1301df 	cmp	x14, x19
   2ff14:	3d800701 	str	q1, [x24, #16]
   2ff18:	540007a0 	b.eq	3000c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x31c>  // b.none
   2ff1c:	9100090a 	add	x10, x8, #0x2
   2ff20:	910005ce 	add	x14, x14, #0x1
   2ff24:	3ca97860 	str	q0, [x3, x9, lsl #4]
   2ff28:	910082f7 	add	x23, x23, #0x20
   2ff2c:	910009ad 	add	x13, x13, #0x2
   2ff30:	eb0b015f 	cmp	x10, x11
   2ff34:	54fff269 	b.ls	2fd80 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x90>  // b.plast
   2ff38:	eb0b011f 	cmp	x8, x11
   2ff3c:	540002e2 	b.cs	2ff98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x2a8>  // b.hs, b.nlast
   2ff40:	eb080049 	subs	x9, x2, x8
   2ff44:	540003a3 	b.cc	2ffb8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x2c8>  // b.lo, b.ul, b.last
   2ff48:	d37ef50a 	lsl	x10, x8, #2
   2ff4c:	eb0a0086 	subs	x6, x4, x10
   2ff50:	540003e3 	b.cc	2ffcc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x2dc>  // b.lo, b.ul, b.last
   2ff54:	8b081028 	add	x8, x1, x8, lsl #4
   2ff58:	8b0a1065 	add	x5, x3, x10, lsl #4
   2ff5c:	5280004a 	mov	w10, #0x2                   	// #2
   2ff60:	d503201f 	nop
   2ff64:	30ee4101 	adr	x1, c785 <GCC_except_table0+0x1895>
   2ff68:	5280008b 	mov	w11, #0x4                   	// #4
   2ff6c:	a900abff 	stp	xzr, x10, [sp, #8]
   2ff70:	f90003eb 	str	x11, [sp]
   2ff74:	528000c2 	mov	w2, #0x6                   	// #6
   2ff78:	aa0803e3 	mov	x3, x8
   2ff7c:	aa0903e4 	mov	x4, x9
   2ff80:	aa1f03e7 	mov	x7, xzr
   2ff84:	94005667 	bl	45920 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   2ff88:	14000004 	b	2ff98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x2a8>
   2ff8c:	aa1f03e8 	mov	x8, xzr
   2ff90:	eb0b03ff 	cmp	xzr, x11
   2ff94:	54fffd63 	b.cc	2ff40 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj2_Kb1_EB5_+0x250>  // b.lo, b.ul, b.last
   2ff98:	a9474ff4 	ldp	x20, x19, [sp, #112]
   2ff9c:	a94657f6 	ldp	x22, x21, [sp, #96]
   2ffa0:	a9455ff8 	ldp	x24, x23, [sp, #80]
   2ffa4:	a94467fa 	ldp	x26, x25, [sp, #64]
   2ffa8:	f9401bfb 	ldr	x27, [sp, #48]
   2ffac:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2ffb0:	910203ff 	add	sp, sp, #0x80
   2ffb4:	d65f03c0 	ret
   2ffb8:	d503201f 	nop
   2ffbc:	1038f4a3 	adr	x3, a1e50 <__frame_dummy_init_array_entry+0x68>
   2ffc0:	aa0803e0 	mov	x0, x8
   2ffc4:	aa0203e1 	mov	x1, x2
   2ffc8:	94016cfd 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2ffcc:	d503201f 	nop
   2ffd0:	1038f343 	adr	x3, a1e38 <__frame_dummy_init_array_entry+0x50>
   2ffd4:	aa0a03e0 	mov	x0, x10
   2ffd8:	aa0403e1 	mov	x1, x4
   2ffdc:	aa0403e2 	mov	x2, x4
   2ffe0:	94016cf7 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2ffe4:	d503201f 	nop
   2ffe8:	1038f102 	adr	x2, a1e08 <__frame_dummy_init_array_entry+0x20>
   2ffec:	aa0903e0 	mov	x0, x9
   2fff0:	aa0403e1 	mov	x1, x4
   2fff4:	94016982 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fff8:	d503201f 	nop
   2fffc:	1038f122 	adr	x2, a1e20 <__frame_dummy_init_array_entry+0x38>
   30000:	aa0a03e0 	mov	x0, x10
   30004:	aa0403e1 	mov	x1, x4
   30008:	9401697d 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3000c:	d503201f 	nop
   30010:	1038f2c2 	adr	x2, a1e68 <__frame_dummy_init_array_entry+0x80>
   30014:	aa0903e0 	mov	x0, x9
   30018:	aa0403e1 	mov	x1, x4
   3001c:	94016978 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30020:	d503201f 	nop
   30024:	1038ee68 	adr	x8, a1df0 <__frame_dummy_init_array_entry+0x8>
   30028:	aa0a03e0 	mov	x0, x10
   3002c:	aa0203e1 	mov	x1, x2
   30030:	aa0803e2 	mov	x2, x8
   30034:	94016972 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000030040 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_>:
   30040:	d10203ff 	sub	sp, sp, #0x80
   30044:	a9027bfd 	stp	x29, x30, [sp, #32]
   30048:	a9036ffc 	stp	x28, x27, [sp, #48]
   3004c:	a90467fa 	stp	x26, x25, [sp, #64]
   30050:	a9055ff8 	stp	x24, x23, [sp, #80]
   30054:	a90657f6 	stp	x22, x21, [sp, #96]
   30058:	a9074ff4 	stp	x20, x19, [sp, #112]
   3005c:	910083fd 	add	x29, sp, #0x20
   30060:	d341fc8b 	lsr	x11, x4, #1
   30064:	f100209f 	cmp	x4, #0x8
   30068:	54000083 	b.cc	30078 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x38>  // b.lo, b.ul, b.last
   3006c:	f9401c0c 	ldr	x12, [x0, #56]
   30070:	f27f059f 	tst	x12, #0x6
   30074:	540003c0 	b.eq	300ec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0xac>  // b.none
   30078:	aa1f03e8 	mov	x8, xzr
   3007c:	eb0b011f 	cmp	x8, x11
   30080:	54000262 	b.cs	300cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x8c>  // b.hs, b.nlast
   30084:	eb080049 	subs	x9, x2, x8
   30088:	54001783 	b.cc	30378 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x338>  // b.lo, b.ul, b.last
   3008c:	d37ff90a 	lsl	x10, x8, #1
   30090:	eb0a0086 	subs	x6, x4, x10
   30094:	540017c3 	b.cc	3038c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x34c>  // b.lo, b.ul, b.last
   30098:	8b081028 	add	x8, x1, x8, lsl #4
   3009c:	8b0a1065 	add	x5, x3, x10, lsl #4
   300a0:	d503201f 	nop
   300a4:	30ee3701 	adr	x1, c785 <GCC_except_table0+0x1895>
   300a8:	5280004a 	mov	w10, #0x2                   	// #2
   300ac:	a900abff 	stp	xzr, x10, [sp, #8]
   300b0:	f90003ea 	str	x10, [sp]
   300b4:	528000c2 	mov	w2, #0x6                   	// #6
   300b8:	aa0803e3 	mov	x3, x8
   300bc:	aa0903e4 	mov	x4, x9
   300c0:	aa1f03e7 	mov	x7, xzr
   300c4:	94005617 	bl	45920 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   300c8:	14000001 	b	300cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x8c>
   300cc:	a9474ff4 	ldp	x20, x19, [sp, #112]
   300d0:	a94657f6 	ldp	x22, x21, [sp, #96]
   300d4:	a9455ff8 	ldp	x24, x23, [sp, #80]
   300d8:	a94467fa 	ldp	x26, x25, [sp, #64]
   300dc:	a9436ffc 	ldp	x28, x27, [sp, #48]
   300e0:	a9427bfd 	ldp	x29, x30, [sp, #32]
   300e4:	910203ff 	add	sp, sp, #0x80
   300e8:	d65f03c0 	ret
   300ec:	aa1f03ed 	mov	x13, xzr
   300f0:	aa1f03ee 	mov	x14, xzr
   300f4:	d341fd8f 	lsr	x15, x12, #1
   300f8:	d343fd90 	lsr	x16, x12, #3
   300fc:	f9401008 	ldr	x8, [x0, #32]
   30100:	91001c89 	add	x9, x4, #0x7
   30104:	d343fd31 	lsr	x17, x9, #3
   30108:	91001889 	add	x9, x4, #0x6
   3010c:	d343fd32 	lsr	x18, x9, #3
   30110:	91001489 	add	x9, x4, #0x5
   30114:	d343fd25 	lsr	x5, x9, #3
   30118:	91001089 	add	x9, x4, #0x4
   3011c:	d343fd26 	lsr	x6, x9, #3
   30120:	91000c89 	add	x9, x4, #0x3
   30124:	d343fd27 	lsr	x7, x9, #3
   30128:	91000889 	add	x9, x4, #0x2
   3012c:	d343fd33 	lsr	x19, x9, #3
   30130:	91000489 	add	x9, x4, #0x1
   30134:	d343fd34 	lsr	x20, x9, #3
   30138:	d343fc95 	lsr	x21, x4, #3
   3013c:	8b0c1036 	add	x22, x1, x12, lsl #4
   30140:	d37ef617 	lsl	x23, x16, #2
   30144:	91004118 	add	x24, x8, #0x10
   30148:	5280008a 	mov	w10, #0x4                   	// #4
   3014c:	aa0103f9 	mov	x25, x1
   30150:	aa0a03e8 	mov	x8, x10
   30154:	b4000970 	cbz	x16, 30280 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x240>
   30158:	aa1f03e9 	mov	x9, xzr
   3015c:	d37ae5ca 	lsl	x10, x14, #6
   30160:	8b0a02dc 	add	x28, x22, x10
   30164:	ad411390 	ldp	q16, q4, [x28, #32]
   30168:	8b0a002a 	add	x10, x1, x10
   3016c:	ad411551 	ldp	q17, q5, [x10, #32]
   30170:	3dc00547 	ldr	q7, [x10, #16]
   30174:	8b0c01aa 	add	x10, x13, x12
   30178:	6f00e400 	movi	v0.2d, #0x0
   3017c:	aa1803fa 	mov	x26, x24
   30180:	d100059b 	sub	x27, x12, #0x1
   30184:	6f00e401 	movi	v1.2d, #0x0
   30188:	6f00e402 	movi	v2.2d, #0x0
   3018c:	6f00e403 	movi	v3.2d, #0x0
   30190:	3dc00786 	ldr	q6, [x28, #16]
   30194:	3dc00392 	ldr	q18, [x28]
   30198:	4e72d4e7 	fadd	v7.2d, v7.2d, v18.2d
   3019c:	8b09133c 	add	x28, x25, x9, lsl #4
   301a0:	6d7f5353 	ldp	d19, d20, [x26, #-16]
   301a4:	4fd310e3 	fmla	v3.2d, v7.2d, v19.d[0]
   301a8:	4e66d635 	fadd	v21.2d, v17.2d, v6.2d
   301ac:	4e70d4b6 	fadd	v22.2d, v5.2d, v16.2d
   301b0:	ad421f97 	ldp	q23, q7, [x28, #64]
   301b4:	4e64d6f8 	fadd	v24.2d, v23.2d, v4.2d
   301b8:	4fd312a2 	fmla	v2.2d, v21.2d, v19.d[0]
   301bc:	3cfb7b24 	ldr	q4, [x25, x27, lsl #4]
   301c0:	4fd312c1 	fmla	v1.2d, v22.2d, v19.d[0]
   301c4:	4e64d631 	fadd	v17.2d, v17.2d, v4.2d
   301c8:	4fd31300 	fmla	v0.2d, v24.2d, v19.d[0]
   301cc:	4e72d4b3 	fadd	v19.2d, v5.2d, v18.2d
   301d0:	4fd41223 	fmla	v3.2d, v17.2d, v20.d[0]
   301d4:	4e66d6f1 	fadd	v17.2d, v23.2d, v6.2d
   301d8:	4fd41262 	fmla	v2.2d, v19.2d, v20.d[0]
   301dc:	4e70d4f3 	fadd	v19.2d, v7.2d, v16.2d
   301e0:	4fd41221 	fmla	v1.2d, v17.2d, v20.d[0]
   301e4:	d27fe93e 	eor	x30, x9, #0xffffffffffffffe
   301e8:	8b1e015e 	add	x30, x10, x30
   301ec:	3cfe7830 	ldr	q16, [x1, x30, lsl #4]
   301f0:	aa1a03fe 	mov	x30, x26
   301f4:	4ddfcfd5 	ld1r	{v21.2d}, [x30], #8
   301f8:	4fd41260 	fmla	v0.2d, v19.2d, v20.d[0]
   301fc:	4e70d4a5 	fadd	v5.2d, v5.2d, v16.2d
   30200:	4e65cea3 	fmla	v3.2d, v21.2d, v5.2d
   30204:	4e64d6e5 	fadd	v5.2d, v23.2d, v4.2d
   30208:	4e65cea2 	fmla	v2.2d, v21.2d, v5.2d
   3020c:	4e72d4e5 	fadd	v5.2d, v7.2d, v18.2d
   30210:	4e65cea1 	fmla	v1.2d, v21.2d, v5.2d
   30214:	ad431791 	ldp	q17, q5, [x28, #96]
   30218:	4e66d633 	fadd	v19.2d, v17.2d, v6.2d
   3021c:	d27ef93c 	eor	x28, x9, #0xfffffffffffffffd
   30220:	8b1c015c 	add	x28, x10, x28
   30224:	3cfc7826 	ldr	q6, [x1, x28, lsl #4]
   30228:	4e73cea0 	fmla	v0.2d, v21.2d, v19.2d
   3022c:	4e66d6f3 	fadd	v19.2d, v23.2d, v6.2d
   30230:	fd4003d4 	ldr	d20, [x30]
   30234:	4e70d4f5 	fadd	v21.2d, v7.2d, v16.2d
   30238:	4fd41263 	fmla	v3.2d, v19.2d, v20.d[0]
   3023c:	4e64d633 	fadd	v19.2d, v17.2d, v4.2d
   30240:	4fd412a2 	fmla	v2.2d, v21.2d, v20.d[0]
   30244:	d27ee53c 	eor	x28, x9, #0xffffffffffffffc
   30248:	4fd41261 	fmla	v1.2d, v19.2d, v20.d[0]
   3024c:	8b1c015c 	add	x28, x10, x28
   30250:	8b1c103c 	add	x28, x1, x28, lsl #4
   30254:	91001129 	add	x9, x9, #0x4
   30258:	4e72d4b2 	fadd	v18.2d, v5.2d, v18.2d
   3025c:	d100137b 	sub	x27, x27, #0x4
   30260:	9100835a 	add	x26, x26, #0x20
   30264:	eb0902ff 	cmp	x23, x9
   30268:	4fd41240 	fmla	v0.2d, v18.2d, v20.d[0]
   3026c:	54fff941 	b.ne	30194 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x154>  // b.any
   30270:	8b0f01a9 	add	x9, x13, x15
   30274:	eb02013f 	cmp	x9, x2
   30278:	54000123 	b.cc	3029c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x25c>  // b.lo, b.ul, b.last
   3027c:	14000054 	b	303cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x38c>
   30280:	6f00e400 	movi	v0.2d, #0x0
   30284:	6f00e401 	movi	v1.2d, #0x0
   30288:	6f00e402 	movi	v2.2d, #0x0
   3028c:	6f00e403 	movi	v3.2d, #0x0
   30290:	8b0f01a9 	add	x9, x13, x15
   30294:	eb02013f 	cmp	x9, x2
   30298:	540009a2 	b.cs	303cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x38c>  // b.hs, b.nlast
   3029c:	d37ff9aa 	lsl	x10, x13, #1
   302a0:	eb1101df 	cmp	x14, x17
   302a4:	54000800 	b.eq	303a4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x364>  // b.none
   302a8:	3ce97824 	ldr	q4, [x1, x9, lsl #4]
   302ac:	3caa7864 	str	q4, [x3, x10, lsl #4]
   302b0:	b2400149 	orr	x9, x10, #0x1
   302b4:	eb1201df 	cmp	x14, x18
   302b8:	54000800 	b.eq	303b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x378>  // b.none
   302bc:	3ca97863 	str	q3, [x3, x9, lsl #4]
   302c0:	b24001aa 	orr	x10, x13, #0x1
   302c4:	8b0f0149 	add	x9, x10, x15
   302c8:	eb02013f 	cmp	x9, x2
   302cc:	54000802 	b.cs	303cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x38c>  // b.hs, b.nlast
   302d0:	d37ff94a 	lsl	x10, x10, #1
   302d4:	eb0501df 	cmp	x14, x5
   302d8:	54000660 	b.eq	303a4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x364>  // b.none
   302dc:	3ce97823 	ldr	q3, [x1, x9, lsl #4]
   302e0:	3caa7863 	str	q3, [x3, x10, lsl #4]
   302e4:	b2400149 	orr	x9, x10, #0x1
   302e8:	eb0601df 	cmp	x14, x6
   302ec:	54000660 	b.eq	303b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x378>  // b.none
   302f0:	3ca97862 	str	q2, [x3, x9, lsl #4]
   302f4:	b27f01aa 	orr	x10, x13, #0x2
   302f8:	8b0f0149 	add	x9, x10, x15
   302fc:	eb02013f 	cmp	x9, x2
   30300:	54000662 	b.cs	303cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x38c>  // b.hs, b.nlast
   30304:	d37ff94a 	lsl	x10, x10, #1
   30308:	eb0701df 	cmp	x14, x7
   3030c:	540004c0 	b.eq	303a4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x364>  // b.none
   30310:	3ce97822 	ldr	q2, [x1, x9, lsl #4]
   30314:	3caa7862 	str	q2, [x3, x10, lsl #4]
   30318:	b2400149 	orr	x9, x10, #0x1
   3031c:	eb1301df 	cmp	x14, x19
   30320:	540004c0 	b.eq	303b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x378>  // b.none
   30324:	3ca97861 	str	q1, [x3, x9, lsl #4]
   30328:	b24005aa 	orr	x10, x13, #0x3
   3032c:	8b0f0149 	add	x9, x10, x15
   30330:	eb02013f 	cmp	x9, x2
   30334:	540004c2 	b.cs	303cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x38c>  // b.hs, b.nlast
   30338:	d37ff94a 	lsl	x10, x10, #1
   3033c:	eb1401df 	cmp	x14, x20
   30340:	54000320 	b.eq	303a4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x364>  // b.none
   30344:	3ce97821 	ldr	q1, [x1, x9, lsl #4]
   30348:	3caa7861 	str	q1, [x3, x10, lsl #4]
   3034c:	b2400149 	orr	x9, x10, #0x1
   30350:	eb1501df 	cmp	x14, x21
   30354:	54000320 	b.eq	303b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x378>  // b.none
   30358:	9100110a 	add	x10, x8, #0x4
   3035c:	910005ce 	add	x14, x14, #0x1
   30360:	3ca97860 	str	q0, [x3, x9, lsl #4]
   30364:	91010339 	add	x25, x25, #0x40
   30368:	910011ad 	add	x13, x13, #0x4
   3036c:	eb0b015f 	cmp	x10, x11
   30370:	54ffef09 	b.ls	30150 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x110>  // b.plast
   30374:	17ffff42 	b	3007c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb0_EB5_+0x3c>
   30378:	d503201f 	nop
   3037c:	1038d6a3 	adr	x3, a1e50 <__frame_dummy_init_array_entry+0x68>
   30380:	aa0803e0 	mov	x0, x8
   30384:	aa0203e1 	mov	x1, x2
   30388:	94016c0d 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   3038c:	d503201f 	nop
   30390:	1038d543 	adr	x3, a1e38 <__frame_dummy_init_array_entry+0x50>
   30394:	aa0a03e0 	mov	x0, x10
   30398:	aa0403e1 	mov	x1, x4
   3039c:	aa0403e2 	mov	x2, x4
   303a0:	94016c07 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   303a4:	d503201f 	nop
   303a8:	1038d302 	adr	x2, a1e08 <__frame_dummy_init_array_entry+0x20>
   303ac:	aa0a03e0 	mov	x0, x10
   303b0:	aa0403e1 	mov	x1, x4
   303b4:	94016892 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   303b8:	d503201f 	nop
   303bc:	1038d322 	adr	x2, a1e20 <__frame_dummy_init_array_entry+0x38>
   303c0:	aa0903e0 	mov	x0, x9
   303c4:	aa0403e1 	mov	x1, x4
   303c8:	9401688d 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   303cc:	d503201f 	nop
   303d0:	1038d108 	adr	x8, a1df0 <__frame_dummy_init_array_entry+0x8>
   303d4:	aa0903e0 	mov	x0, x9
   303d8:	aa0203e1 	mov	x1, x2
   303dc:	aa0803e2 	mov	x2, x8
   303e0:	94016887 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

00000000000303f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_>:
   303f0:	d10283ff 	sub	sp, sp, #0xa0
   303f4:	fd001be8 	str	d8, [sp, #48]
   303f8:	a9047bfd 	stp	x29, x30, [sp, #64]
   303fc:	a9056ffc 	stp	x28, x27, [sp, #80]
   30400:	a90667fa 	stp	x26, x25, [sp, #96]
   30404:	a9075ff8 	stp	x24, x23, [sp, #112]
   30408:	a90857f6 	stp	x22, x21, [sp, #128]
   3040c:	a9094ff4 	stp	x20, x19, [sp, #144]
   30410:	910103fd 	add	x29, sp, #0x40
   30414:	d342fc8b 	lsr	x11, x4, #2
   30418:	f100409f 	cmp	x4, #0x10
   3041c:	f81e83a4 	stur	x4, [x29, #-24]
   30420:	f90013e0 	str	x0, [sp, #32]
   30424:	54000083 	b.cc	30434 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x44>  // b.lo, b.ul, b.last
   30428:	f9401c0c 	ldr	x12, [x0, #56]
   3042c:	f27f059f 	tst	x12, #0x6
   30430:	54000440 	b.eq	304b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0xc8>  // b.none
   30434:	aa1f03e8 	mov	x8, xzr
   30438:	eb0b011f 	cmp	x8, x11
   3043c:	540002c2 	b.cs	30494 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0xa4>  // b.hs, b.nlast
   30440:	eb080049 	subs	x9, x2, x8
   30444:	54002723 	b.cc	30928 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x538>  // b.lo, b.ul, b.last
   30448:	d37ef50a 	lsl	x10, x8, #2
   3044c:	f85e83a2 	ldur	x2, [x29, #-24]
   30450:	eb0a0046 	subs	x6, x2, x10
   30454:	54002743 	b.cc	3093c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x54c>  // b.lo, b.ul, b.last
   30458:	8b081028 	add	x8, x1, x8, lsl #4
   3045c:	8b0a1065 	add	x5, x3, x10, lsl #4
   30460:	5280004a 	mov	w10, #0x2                   	// #2
   30464:	d503201f 	nop
   30468:	30ee18e1 	adr	x1, c785 <GCC_except_table0+0x1895>
   3046c:	5280008b 	mov	w11, #0x4                   	// #4
   30470:	a900abff 	stp	xzr, x10, [sp, #8]
   30474:	f90003eb 	str	x11, [sp]
   30478:	f94013e0 	ldr	x0, [sp, #32]
   3047c:	528000c2 	mov	w2, #0x6                   	// #6
   30480:	aa0803e3 	mov	x3, x8
   30484:	aa0903e4 	mov	x4, x9
   30488:	aa1f03e7 	mov	x7, xzr
   3048c:	94005525 	bl	45920 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   30490:	14000001 	b	30494 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0xa4>
   30494:	a9494ff4 	ldp	x20, x19, [sp, #144]
   30498:	a94857f6 	ldp	x22, x21, [sp, #128]
   3049c:	a9475ff8 	ldp	x24, x23, [sp, #112]
   304a0:	a94667fa 	ldp	x26, x25, [sp, #96]
   304a4:	a9456ffc 	ldp	x28, x27, [sp, #80]
   304a8:	a9447bfd 	ldp	x29, x30, [sp, #64]
   304ac:	fd401be8 	ldr	d8, [sp, #48]
   304b0:	910283ff 	add	sp, sp, #0xa0
   304b4:	d65f03c0 	ret
   304b8:	aa1f03ed 	mov	x13, xzr
   304bc:	aa1f03ee 	mov	x14, xzr
   304c0:	d341fd8f 	lsr	x15, x12, #1
   304c4:	d343fd90 	lsr	x16, x12, #3
   304c8:	f9401008 	ldr	x8, [x0, #32]
   304cc:	91003c89 	add	x9, x4, #0xf
   304d0:	d344fd2a 	lsr	x10, x9, #4
   304d4:	91003489 	add	x9, x4, #0xd
   304d8:	d344fd32 	lsr	x18, x9, #4
   304dc:	91003089 	add	x9, x4, #0xc
   304e0:	d344fd25 	lsr	x5, x9, #4
   304e4:	91002c89 	add	x9, x4, #0xb
   304e8:	d344fd26 	lsr	x6, x9, #4
   304ec:	91002489 	add	x9, x4, #0x9
   304f0:	d344fd27 	lsr	x7, x9, #4
   304f4:	91002089 	add	x9, x4, #0x8
   304f8:	d344fd33 	lsr	x19, x9, #4
   304fc:	91001c89 	add	x9, x4, #0x7
   30500:	d344fd34 	lsr	x20, x9, #4
   30504:	91001489 	add	x9, x4, #0x5
   30508:	d344fd35 	lsr	x21, x9, #4
   3050c:	91001089 	add	x9, x4, #0x4
   30510:	d344fd36 	lsr	x22, x9, #4
   30514:	91000c89 	add	x9, x4, #0x3
   30518:	d344fd37 	lsr	x23, x9, #4
   3051c:	91000489 	add	x9, x4, #0x1
   30520:	d344fd38 	lsr	x24, x9, #4
   30524:	d344fc99 	lsr	x25, x4, #4
   30528:	aa0a03e4 	mov	x4, x10
   3052c:	d37ef61b 	lsl	x27, x16, #2
   30530:	9100c108 	add	x8, x8, #0x30
   30534:	f81f83a8 	stur	x8, [x29, #-8]
   30538:	5280008a 	mov	w10, #0x4                   	// #4
   3053c:	aa0103fe 	mov	x30, x1
   30540:	aa0a03e8 	mov	x8, x10
   30544:	b4001370 	cbz	x16, 307b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x3c0>
   30548:	aa1f03e9 	mov	x9, xzr
   3054c:	d37ae5c0 	lsl	x0, x14, #6
   30550:	8b0c01aa 	add	x10, x13, x12
   30554:	6f00e400 	movi	v0.2d, #0x0
   30558:	8b0c1031 	add	x17, x1, x12, lsl #4
   3055c:	8b000231 	add	x17, x17, x0
   30560:	8b000020 	add	x0, x1, x0
   30564:	ad415235 	ldp	q21, q20, [x17, #32]
   30568:	3dc00636 	ldr	q22, [x17, #16]
   3056c:	6f00e403 	movi	v3.2d, #0x0
   30570:	ad415c19 	ldp	q25, q23, [x0, #32]
   30574:	6f00e406 	movi	v6.2d, #0x0
   30578:	6f00e411 	movi	v17.2d, #0x0
   3057c:	6f00e401 	movi	v1.2d, #0x0
   30580:	6f00e404 	movi	v4.2d, #0x0
   30584:	3dc00418 	ldr	q24, [x0, #16]
   30588:	d100059a 	sub	x26, x12, #0x1
   3058c:	f85f83bc 	ldur	x28, [x29, #-8]
   30590:	6f00e407 	movi	v7.2d, #0x0
   30594:	6f00e412 	movi	v18.2d, #0x0
   30598:	6f00e402 	movi	v2.2d, #0x0
   3059c:	6f00e405 	movi	v5.2d, #0x0
   305a0:	6f00e410 	movi	v16.2d, #0x0
   305a4:	6f00e413 	movi	v19.2d, #0x0
   305a8:	d503201f 	nop
   305ac:	d503201f 	nop
   305b0:	3cdd039c 	ldur	q28, [x28, #-48]
   305b4:	4fdc1313 	fmla	v19.2d, v24.2d, v28.d[0]
   305b8:	8b0913c0 	add	x0, x30, x9, lsl #4
   305bc:	fc5e039d 	ldur	d29, [x28, #-32]
   305c0:	4fdd1311 	fmla	v17.2d, v24.2d, v29.d[0]
   305c4:	3dc0023a 	ldr	q26, [x17]
   305c8:	4e7ad71e 	fadd	v30.2d, v24.2d, v26.2d
   305cc:	4fdc1330 	fmla	v16.2d, v25.2d, v28.d[0]
   305d0:	4fdd1326 	fmla	v6.2d, v25.2d, v29.d[0]
   305d4:	4fdd1353 	fmla	v19.2d, v26.2d, v29.d[0]
   305d8:	4e76d738 	fadd	v24.2d, v25.2d, v22.2d
   305dc:	4fdc1351 	fmla	v17.2d, v26.2d, v28.d[0]
   305e0:	4fdc1b07 	fmla	v7.2d, v24.2d, v28.d[1]
   305e4:	4fdc12e5 	fmla	v5.2d, v23.2d, v28.d[0]
   305e8:	4fdd12d0 	fmla	v16.2d, v22.2d, v29.d[0]
   305ec:	4e75d6f8 	fadd	v24.2d, v23.2d, v21.2d
   305f0:	4fdc12c6 	fmla	v6.2d, v22.2d, v28.d[0]
   305f4:	4fdd12e3 	fmla	v3.2d, v23.2d, v29.d[0]
   305f8:	4fdc1b04 	fmla	v4.2d, v24.2d, v28.d[1]
   305fc:	4fdd12a5 	fmla	v5.2d, v21.2d, v29.d[0]
   30600:	ad42601b 	ldp	q27, q24, [x0, #64]
   30604:	4fdc12a3 	fmla	v3.2d, v21.2d, v28.d[0]
   30608:	4fdc1362 	fmla	v2.2d, v27.2d, v28.d[0]
   3060c:	4fdd1360 	fmla	v0.2d, v27.2d, v29.d[0]
   30610:	4fdc1bd2 	fmla	v18.2d, v30.2d, v28.d[1]
   30614:	4e74d77e 	fadd	v30.2d, v27.2d, v20.2d
   30618:	4fdd1282 	fmla	v2.2d, v20.2d, v29.d[0]
   3061c:	4fdc1280 	fmla	v0.2d, v20.2d, v28.d[0]
   30620:	3cfa7bd4 	ldr	q20, [x30, x26, lsl #4]
   30624:	3cde839d 	ldur	q29, [x28, #-24]
   30628:	fc5f839f 	ldur	d31, [x28, #-8]
   3062c:	4fdc1bc1 	fmla	v1.2d, v30.2d, v28.d[1]
   30630:	4fdd1333 	fmla	v19.2d, v25.2d, v29.d[0]
   30634:	4fdf1331 	fmla	v17.2d, v25.2d, v31.d[0]
   30638:	4fdd12f0 	fmla	v16.2d, v23.2d, v29.d[0]
   3063c:	4e7ad6fc 	fadd	v28.2d, v23.2d, v26.2d
   30640:	4fdf12e6 	fmla	v6.2d, v23.2d, v31.d[0]
   30644:	4fdd1b87 	fmla	v7.2d, v28.2d, v29.d[1]
   30648:	4fdd1365 	fmla	v5.2d, v27.2d, v29.d[0]
   3064c:	4fdf1293 	fmla	v19.2d, v20.2d, v31.d[0]
   30650:	4e76d77c 	fadd	v28.2d, v27.2d, v22.2d
   30654:	4fdd1291 	fmla	v17.2d, v20.2d, v29.d[0]
   30658:	4fdf1363 	fmla	v3.2d, v27.2d, v31.d[0]
   3065c:	4e74d739 	fadd	v25.2d, v25.2d, v20.2d
   30660:	4fdd1b84 	fmla	v4.2d, v28.2d, v29.d[1]
   30664:	4fdd1302 	fmla	v2.2d, v24.2d, v29.d[0]
   30668:	4fdf1350 	fmla	v16.2d, v26.2d, v31.d[0]
   3066c:	4e75d71c 	fadd	v28.2d, v24.2d, v21.2d
   30670:	4fdd1346 	fmla	v6.2d, v26.2d, v29.d[0]
   30674:	4fdf1300 	fmla	v0.2d, v24.2d, v31.d[0]
   30678:	4fdd1b81 	fmla	v1.2d, v28.2d, v29.d[1]
   3067c:	4fdf12a2 	fmla	v2.2d, v21.2d, v31.d[0]
   30680:	d27fe931 	eor	x17, x9, #0xffffffffffffffe
   30684:	8b110151 	add	x17, x10, x17
   30688:	4fdd12a0 	fmla	v0.2d, v21.2d, v29.d[0]
   3068c:	3cf17835 	ldr	q21, [x1, x17, lsl #4]
   30690:	4fdf12c5 	fmla	v5.2d, v22.2d, v31.d[0]
   30694:	3dc0039c 	ldr	q28, [x28]
   30698:	fd400b9e 	ldr	d30, [x28, #16]
   3069c:	4fdd12c3 	fmla	v3.2d, v22.2d, v29.d[0]
   306a0:	4fdc12f3 	fmla	v19.2d, v23.2d, v28.d[0]
   306a4:	4fde12f1 	fmla	v17.2d, v23.2d, v30.d[0]
   306a8:	4fdd1b32 	fmla	v18.2d, v25.2d, v29.d[1]
   306ac:	4fdc1370 	fmla	v16.2d, v27.2d, v28.d[0]
   306b0:	4fde1366 	fmla	v6.2d, v27.2d, v30.d[0]
   306b4:	4fde12b3 	fmla	v19.2d, v21.2d, v30.d[0]
   306b8:	4e74d779 	fadd	v25.2d, v27.2d, v20.2d
   306bc:	4fdc12b1 	fmla	v17.2d, v21.2d, v28.d[0]
   306c0:	4fdc1b27 	fmla	v7.2d, v25.2d, v28.d[1]
   306c4:	4e75d6ff 	fadd	v31.2d, v23.2d, v21.2d
   306c8:	4fdc1305 	fmla	v5.2d, v24.2d, v28.d[0]
   306cc:	4fde1303 	fmla	v3.2d, v24.2d, v30.d[0]
   306d0:	4fde1290 	fmla	v16.2d, v20.2d, v30.d[0]
   306d4:	4e7ad717 	fadd	v23.2d, v24.2d, v26.2d
   306d8:	4fdc1286 	fmla	v6.2d, v20.2d, v28.d[0]
   306dc:	4fdc1ae4 	fmla	v4.2d, v23.2d, v28.d[1]
   306e0:	ad435c19 	ldp	q25, q23, [x0, #96]
   306e4:	4fdc1322 	fmla	v2.2d, v25.2d, v28.d[0]
   306e8:	4fde1320 	fmla	v0.2d, v25.2d, v30.d[0]
   306ec:	4fde1345 	fmla	v5.2d, v26.2d, v30.d[0]
   306f0:	4e76d728 	fadd	v8.2d, v25.2d, v22.2d
   306f4:	4fde12c2 	fmla	v2.2d, v22.2d, v30.d[0]
   306f8:	d27ef931 	eor	x17, x9, #0xfffffffffffffffd
   306fc:	8b110151 	add	x17, x10, x17
   30700:	4fdc12c0 	fmla	v0.2d, v22.2d, v28.d[0]
   30704:	3cf17836 	ldr	q22, [x1, x17, lsl #4]
   30708:	4fdc1343 	fmla	v3.2d, v26.2d, v28.d[0]
   3070c:	3cc1839d 	ldur	q29, [x28, #24]
   30710:	fd40179e 	ldr	d30, [x28, #40]
   30714:	4fdd1373 	fmla	v19.2d, v27.2d, v29.d[0]
   30718:	4fde1371 	fmla	v17.2d, v27.2d, v30.d[0]
   3071c:	4fdd1310 	fmla	v16.2d, v24.2d, v29.d[0]
   30720:	4fdc1bf2 	fmla	v18.2d, v31.2d, v28.d[1]
   30724:	4e75d71f 	fadd	v31.2d, v24.2d, v21.2d
   30728:	4fdc1901 	fmla	v1.2d, v8.2d, v28.d[1]
   3072c:	4fde1306 	fmla	v6.2d, v24.2d, v30.d[0]
   30730:	4fdd1be7 	fmla	v7.2d, v31.2d, v29.d[1]
   30734:	4fde12b0 	fmla	v16.2d, v21.2d, v30.d[0]
   30738:	4fdd1325 	fmla	v5.2d, v25.2d, v29.d[0]
   3073c:	4fde1323 	fmla	v3.2d, v25.2d, v30.d[0]
   30740:	4fdd12a6 	fmla	v6.2d, v21.2d, v29.d[0]
   30744:	4e74d73c 	fadd	v28.2d, v25.2d, v20.2d
   30748:	4fde1285 	fmla	v5.2d, v20.2d, v30.d[0]
   3074c:	4fdd1283 	fmla	v3.2d, v20.2d, v29.d[0]
   30750:	4fdd1b84 	fmla	v4.2d, v28.2d, v29.d[1]
   30754:	4fde12d3 	fmla	v19.2d, v22.2d, v30.d[0]
   30758:	4fdd12e2 	fmla	v2.2d, v23.2d, v29.d[0]
   3075c:	4e76d77b 	fadd	v27.2d, v27.2d, v22.2d
   30760:	4e7ad6fc 	fadd	v28.2d, v23.2d, v26.2d
   30764:	4fdd12d1 	fmla	v17.2d, v22.2d, v29.d[0]
   30768:	4fde12e0 	fmla	v0.2d, v23.2d, v30.d[0]
   3076c:	d27ee531 	eor	x17, x9, #0xffffffffffffffc
   30770:	4fde1342 	fmla	v2.2d, v26.2d, v30.d[0]
   30774:	8b110151 	add	x17, x10, x17
   30778:	8b111031 	add	x17, x1, x17, lsl #4
   3077c:	4fdd1340 	fmla	v0.2d, v26.2d, v29.d[0]
   30780:	91001129 	add	x9, x9, #0x4
   30784:	9101839c 	add	x28, x28, #0x60
   30788:	4fdd1b72 	fmla	v18.2d, v27.2d, v29.d[1]
   3078c:	eb09037f 	cmp	x27, x9
   30790:	4fdd1b81 	fmla	v1.2d, v28.2d, v29.d[1]
   30794:	d100135a 	sub	x26, x26, #0x4
   30798:	54fff0c1 	b.ne	305b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x1c0>  // b.any
   3079c:	8b0f01aa 	add	x10, x13, x15
   307a0:	eb02015f 	cmp	x10, x2
   307a4:	54000243 	b.cc	307ec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x3fc>  // b.lo, b.ul, b.last
   307a8:	14000079 	b	3098c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x59c>
   307ac:	d503201f 	nop
   307b0:	6f00e400 	movi	v0.2d, #0x0
   307b4:	6f00e403 	movi	v3.2d, #0x0
   307b8:	6f00e406 	movi	v6.2d, #0x0
   307bc:	6f00e411 	movi	v17.2d, #0x0
   307c0:	6f00e401 	movi	v1.2d, #0x0
   307c4:	6f00e404 	movi	v4.2d, #0x0
   307c8:	6f00e407 	movi	v7.2d, #0x0
   307cc:	6f00e412 	movi	v18.2d, #0x0
   307d0:	6f00e402 	movi	v2.2d, #0x0
   307d4:	6f00e405 	movi	v5.2d, #0x0
   307d8:	6f00e410 	movi	v16.2d, #0x0
   307dc:	6f00e413 	movi	v19.2d, #0x0
   307e0:	8b0f01aa 	add	x10, x13, x15
   307e4:	eb02015f 	cmp	x10, x2
   307e8:	54000d22 	b.cs	3098c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x59c>  // b.hs, b.nlast
   307ec:	d37ef5a9 	lsl	x9, x13, #2
   307f0:	eb0401df 	cmp	x14, x4
   307f4:	54000ae0 	b.eq	30950 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x560>  // b.none
   307f8:	3cea7834 	ldr	q20, [x1, x10, lsl #4]
   307fc:	8b091071 	add	x17, x3, x9, lsl #4
   30800:	3d800234 	str	q20, [x17]
   30804:	b27f012a 	orr	x10, x9, #0x2
   30808:	eb1201df 	cmp	x14, x18
   3080c:	54000ac0 	b.eq	30964 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x574>  // b.none
   30810:	3caa7872 	str	q18, [x3, x10, lsl #4]
   30814:	b2400529 	orr	x9, x9, #0x3
   30818:	eb0501df 	cmp	x14, x5
   3081c:	3d800633 	str	q19, [x17, #16]
   30820:	54000ac0 	b.eq	30978 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x588>  // b.none
   30824:	3ca97871 	str	q17, [x3, x9, lsl #4]
   30828:	b24001a9 	orr	x9, x13, #0x1
   3082c:	8b0f012a 	add	x10, x9, x15
   30830:	eb02015f 	cmp	x10, x2
   30834:	54000ac2 	b.cs	3098c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x59c>  // b.hs, b.nlast
   30838:	d37ef529 	lsl	x9, x9, #2
   3083c:	eb0601df 	cmp	x14, x6
   30840:	54000880 	b.eq	30950 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x560>  // b.none
   30844:	3cea7831 	ldr	q17, [x1, x10, lsl #4]
   30848:	8b091071 	add	x17, x3, x9, lsl #4
   3084c:	3d800231 	str	q17, [x17]
   30850:	b27f012a 	orr	x10, x9, #0x2
   30854:	eb0701df 	cmp	x14, x7
   30858:	54000860 	b.eq	30964 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x574>  // b.none
   3085c:	3caa7867 	str	q7, [x3, x10, lsl #4]
   30860:	b2400529 	orr	x9, x9, #0x3
   30864:	eb1301df 	cmp	x14, x19
   30868:	3d800630 	str	q16, [x17, #16]
   3086c:	54000860 	b.eq	30978 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x588>  // b.none
   30870:	3ca97866 	str	q6, [x3, x9, lsl #4]
   30874:	b27f01a9 	orr	x9, x13, #0x2
   30878:	8b0f012a 	add	x10, x9, x15
   3087c:	eb02015f 	cmp	x10, x2
   30880:	54000862 	b.cs	3098c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x59c>  // b.hs, b.nlast
   30884:	d37ef529 	lsl	x9, x9, #2
   30888:	eb1401df 	cmp	x14, x20
   3088c:	54000620 	b.eq	30950 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x560>  // b.none
   30890:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   30894:	8b091071 	add	x17, x3, x9, lsl #4
   30898:	3d800226 	str	q6, [x17]
   3089c:	b27f012a 	orr	x10, x9, #0x2
   308a0:	eb1501df 	cmp	x14, x21
   308a4:	54000600 	b.eq	30964 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x574>  // b.none
   308a8:	3caa7864 	str	q4, [x3, x10, lsl #4]
   308ac:	b2400529 	orr	x9, x9, #0x3
   308b0:	eb1601df 	cmp	x14, x22
   308b4:	3d800625 	str	q5, [x17, #16]
   308b8:	54000600 	b.eq	30978 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x588>  // b.none
   308bc:	3ca97863 	str	q3, [x3, x9, lsl #4]
   308c0:	b24005a9 	orr	x9, x13, #0x3
   308c4:	8b0f012a 	add	x10, x9, x15
   308c8:	eb02015f 	cmp	x10, x2
   308cc:	54000602 	b.cs	3098c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x59c>  // b.hs, b.nlast
   308d0:	d37ef529 	lsl	x9, x9, #2
   308d4:	eb1701df 	cmp	x14, x23
   308d8:	540003c0 	b.eq	30950 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x560>  // b.none
   308dc:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   308e0:	8b091071 	add	x17, x3, x9, lsl #4
   308e4:	3d800223 	str	q3, [x17]
   308e8:	b27f012a 	orr	x10, x9, #0x2
   308ec:	eb1801df 	cmp	x14, x24
   308f0:	540003a0 	b.eq	30964 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x574>  // b.none
   308f4:	3caa7861 	str	q1, [x3, x10, lsl #4]
   308f8:	b2400529 	orr	x9, x9, #0x3
   308fc:	eb1901df 	cmp	x14, x25
   30900:	3d800622 	str	q2, [x17, #16]
   30904:	540003a0 	b.eq	30978 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x588>  // b.none
   30908:	9100110a 	add	x10, x8, #0x4
   3090c:	910005ce 	add	x14, x14, #0x1
   30910:	3ca97860 	str	q0, [x3, x9, lsl #4]
   30914:	910103de 	add	x30, x30, #0x40
   30918:	910011ad 	add	x13, x13, #0x4
   3091c:	eb0b015f 	cmp	x10, x11
   30920:	54ffe109 	b.ls	30540 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x150>  // b.plast
   30924:	17fffec5 	b	30438 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj4_Kb1_EB5_+0x48>
   30928:	d503201f 	nop
   3092c:	1038a923 	adr	x3, a1e50 <__frame_dummy_init_array_entry+0x68>
   30930:	aa0803e0 	mov	x0, x8
   30934:	aa0203e1 	mov	x1, x2
   30938:	94016aa1 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   3093c:	d503201f 	nop
   30940:	1038a7c3 	adr	x3, a1e38 <__frame_dummy_init_array_entry+0x50>
   30944:	aa0a03e0 	mov	x0, x10
   30948:	aa0203e1 	mov	x1, x2
   3094c:	94016a9c 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30950:	d503201f 	nop
   30954:	1038a5a2 	adr	x2, a1e08 <__frame_dummy_init_array_entry+0x20>
   30958:	aa0903e0 	mov	x0, x9
   3095c:	f85e83a1 	ldur	x1, [x29, #-24]
   30960:	94016727 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30964:	d503201f 	nop
   30968:	1038a5c2 	adr	x2, a1e20 <__frame_dummy_init_array_entry+0x38>
   3096c:	aa0a03e0 	mov	x0, x10
   30970:	f85e83a1 	ldur	x1, [x29, #-24]
   30974:	94016722 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30978:	d503201f 	nop
   3097c:	1038a762 	adr	x2, a1e68 <__frame_dummy_init_array_entry+0x80>
   30980:	aa0903e0 	mov	x0, x9
   30984:	f85e83a1 	ldur	x1, [x29, #-24]
   30988:	9401671d 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3098c:	d503201f 	nop
   30990:	1038a308 	adr	x8, a1df0 <__frame_dummy_init_array_entry+0x8>
   30994:	aa0a03e0 	mov	x0, x10
   30998:	aa0203e1 	mov	x1, x2
   3099c:	aa0803e2 	mov	x2, x8
   309a0:	94016717 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

00000000000309b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_>:
   309b0:	6db63bef 	stp	d15, d14, [sp, #-160]!
   309b4:	6d0133ed 	stp	d13, d12, [sp, #16]
   309b8:	6d022beb 	stp	d11, d10, [sp, #32]
   309bc:	6d0323e9 	stp	d9, d8, [sp, #48]
   309c0:	a9047bfd 	stp	x29, x30, [sp, #64]
   309c4:	a9056ffc 	stp	x28, x27, [sp, #80]
   309c8:	a90667fa 	stp	x26, x25, [sp, #96]
   309cc:	a9075ff8 	stp	x24, x23, [sp, #112]
   309d0:	a90857f6 	stp	x22, x21, [sp, #128]
   309d4:	a9094ff4 	stp	x20, x19, [sp, #144]
   309d8:	910103fd 	add	x29, sp, #0x40
   309dc:	d10683ff 	sub	sp, sp, #0x1a0
   309e0:	d341fc8b 	lsr	x11, x4, #1
   309e4:	f100409f 	cmp	x4, #0x10
   309e8:	a90193e0 	stp	x0, x4, [sp, #24]
   309ec:	54000083 	b.cc	309fc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x4c>  // b.lo, b.ul, b.last
   309f0:	f9401c0c 	ldr	x12, [x0, #56]
   309f4:	f27f099f 	tst	x12, #0xe
   309f8:	54000460 	b.eq	30a84 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0xd4>  // b.none
   309fc:	aa1f03e8 	mov	x8, xzr
   30a00:	eb0b011f 	cmp	x8, x11
   30a04:	54000282 	b.cs	30a54 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0xa4>  // b.hs, b.nlast
   30a08:	eb080049 	subs	x9, x2, x8
   30a0c:	54003de3 	b.cc	311c8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x818>  // b.lo, b.ul, b.last
   30a10:	d37ff90a 	lsl	x10, x8, #1
   30a14:	f94013e2 	ldr	x2, [sp, #32]
   30a18:	eb0a0046 	subs	x6, x2, x10
   30a1c:	54003e03 	b.cc	311dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x82c>  // b.lo, b.ul, b.last
   30a20:	8b081028 	add	x8, x1, x8, lsl #4
   30a24:	8b0a1065 	add	x5, x3, x10, lsl #4
   30a28:	d503201f 	nop
   30a2c:	30edeac1 	adr	x1, c785 <GCC_except_table0+0x1895>
   30a30:	5280004a 	mov	w10, #0x2                   	// #2
   30a34:	a900abff 	stp	xzr, x10, [sp, #8]
   30a38:	f90003ea 	str	x10, [sp]
   30a3c:	f9400fe0 	ldr	x0, [sp, #24]
   30a40:	528000c2 	mov	w2, #0x6                   	// #6
   30a44:	aa0803e3 	mov	x3, x8
   30a48:	aa0903e4 	mov	x4, x9
   30a4c:	aa1f03e7 	mov	x7, xzr
   30a50:	940053b4 	bl	45920 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   30a54:	910683ff 	add	sp, sp, #0x1a0
   30a58:	a9494ff4 	ldp	x20, x19, [sp, #144]
   30a5c:	a94857f6 	ldp	x22, x21, [sp, #128]
   30a60:	a9475ff8 	ldp	x24, x23, [sp, #112]
   30a64:	a94667fa 	ldp	x26, x25, [sp, #96]
   30a68:	a9456ffc 	ldp	x28, x27, [sp, #80]
   30a6c:	a9447bfd 	ldp	x29, x30, [sp, #64]
   30a70:	6d4323e9 	ldp	d9, d8, [sp, #48]
   30a74:	6d422beb 	ldp	d11, d10, [sp, #32]
   30a78:	6d4133ed 	ldp	d13, d12, [sp, #16]
   30a7c:	6cca3bef 	ldp	d15, d14, [sp], #160
   30a80:	d65f03c0 	ret
   30a84:	aa1f03ed 	mov	x13, xzr
   30a88:	aa1f03ee 	mov	x14, xzr
   30a8c:	d341fd8f 	lsr	x15, x12, #1
   30a90:	d344fd90 	lsr	x16, x12, #4
   30a94:	f9401008 	ldr	x8, [x0, #32]
   30a98:	91003c89 	add	x9, x4, #0xf
   30a9c:	d344fd2a 	lsr	x10, x9, #4
   30aa0:	91003889 	add	x9, x4, #0xe
   30aa4:	d344fd29 	lsr	x9, x9, #4
   30aa8:	a9052be9 	stp	x9, x10, [sp, #80]
   30aac:	91003489 	add	x9, x4, #0xd
   30ab0:	d344fd2a 	lsr	x10, x9, #4
   30ab4:	91003089 	add	x9, x4, #0xc
   30ab8:	d344fd29 	lsr	x9, x9, #4
   30abc:	a9042be9 	stp	x9, x10, [sp, #64]
   30ac0:	91002c89 	add	x9, x4, #0xb
   30ac4:	d344fd2a 	lsr	x10, x9, #4
   30ac8:	91002889 	add	x9, x4, #0xa
   30acc:	d344fd29 	lsr	x9, x9, #4
   30ad0:	a9032be9 	stp	x9, x10, [sp, #48]
   30ad4:	91002489 	add	x9, x4, #0x9
   30ad8:	d344fd34 	lsr	x20, x9, #4
   30adc:	91002089 	add	x9, x4, #0x8
   30ae0:	d344fd35 	lsr	x21, x9, #4
   30ae4:	91001c89 	add	x9, x4, #0x7
   30ae8:	d344fd36 	lsr	x22, x9, #4
   30aec:	91001889 	add	x9, x4, #0x6
   30af0:	d344fd37 	lsr	x23, x9, #4
   30af4:	91001489 	add	x9, x4, #0x5
   30af8:	d344fd38 	lsr	x24, x9, #4
   30afc:	91001089 	add	x9, x4, #0x4
   30b00:	d344fd39 	lsr	x25, x9, #4
   30b04:	91000c89 	add	x9, x4, #0x3
   30b08:	d344fd3a 	lsr	x26, x9, #4
   30b0c:	91000889 	add	x9, x4, #0x2
   30b10:	d344fd3b 	lsr	x27, x9, #4
   30b14:	91000489 	add	x9, x4, #0x1
   30b18:	d344fd3c 	lsr	x28, x9, #4
   30b1c:	d344fc9e 	lsr	x30, x4, #4
   30b20:	d37df211 	lsl	x17, x16, #3
   30b24:	91008108 	add	x8, x8, #0x20
   30b28:	f90017e8 	str	x8, [sp, #40]
   30b2c:	5280010a 	mov	w10, #0x8                   	// #8
   30b30:	928000a0 	mov	x0, #0xfffffffffffffffa    	// #-6
   30b34:	f2e1ffe0 	movk	x0, #0xfff, lsl #48
   30b38:	aa0103e4 	mov	x4, x1
   30b3c:	d503201f 	nop
   30b40:	aa0a03e8 	mov	x8, x10
   30b44:	b4002490 	cbz	x16, 30fd4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x624>
   30b48:	aa1f03e9 	mov	x9, xzr
   30b4c:	d379e1ca 	lsl	x10, x14, #7
   30b50:	8b0c1032 	add	x18, x1, x12, lsl #4
   30b54:	8b0a0247 	add	x7, x18, x10
   30b58:	ad4304fc 	ldp	q28, q1, [x7, #96]
   30b5c:	8b0a002a 	add	x10, x1, x10
   30b60:	ad4264f8 	ldp	q24, q25, [x7, #64]
   30b64:	ad43215f 	ldp	q31, q8, [x10, #96]
   30b68:	ad425d5b 	ldp	q27, q23, [x10, #64]
   30b6c:	ad410940 	ldp	q0, q2, [x10, #32]
   30b70:	ad3b83a1 	stp	q1, q0, [x29, #-144]
   30b74:	3dc00540 	ldr	q0, [x10, #16]
   30b78:	ad3c8ba0 	stp	q0, q2, [x29, #-112]
   30b7c:	8b0c01aa 	add	x10, x13, x12
   30b80:	6f00e40e 	movi	v14.2d, #0x0
   30b84:	f94017f2 	ldr	x18, [sp, #40]
   30b88:	d1000585 	sub	x5, x12, #0x1
   30b8c:	6f00e401 	movi	v1.2d, #0x0
   30b90:	6f00e402 	movi	v2.2d, #0x0
   30b94:	ad413cfd 	ldp	q29, q15, [x7, #32]
   30b98:	6f00e403 	movi	v3.2d, #0x0
   30b9c:	6f00e404 	movi	v4.2d, #0x0
   30ba0:	6f00e405 	movi	v5.2d, #0x0
   30ba4:	6f00e406 	movi	v6.2d, #0x0
   30ba8:	6f00e416 	movi	v22.2d, #0x0
   30bac:	3dc004fa 	ldr	q26, [x7, #16]
   30bb0:	3cd803a0 	ldur	q0, [x29, #-128]
   30bb4:	4e7ad407 	fadd	v7.2d, v0.2d, v26.2d
   30bb8:	3c9303a7 	stur	q7, [x29, #-208]
   30bbc:	3cda03aa 	ldur	q10, [x29, #-96]
   30bc0:	4ebd1fad 	mov	v13.16b, v29.16b
   30bc4:	4e7dd547 	fadd	v7.2d, v10.2d, v29.2d
   30bc8:	3c9403a7 	stur	q7, [x29, #-192]
   30bcc:	4ebb1f60 	mov	v0.16b, v27.16b
   30bd0:	4eaf1dec 	mov	v12.16b, v15.16b
   30bd4:	4e6fd77e 	fadd	v30.2d, v27.2d, v15.2d
   30bd8:	8b091086 	add	x6, x4, x9, lsl #4
   30bdc:	4eb71efb 	mov	v27.16b, v23.16b
   30be0:	4e78d6e7 	fadd	v7.2d, v23.2d, v24.2d
   30be4:	3c9203a7 	stur	q7, [x29, #-224]
   30be8:	4ebf1fe7 	mov	v7.16b, v31.16b
   30bec:	4eb91f37 	mov	v23.16b, v25.16b
   30bf0:	4e79d7e9 	fadd	v9.2d, v31.2d, v25.2d
   30bf4:	aa1203f3 	mov	x19, x18
   30bf8:	4ddfce71 	ld1r	{v17.2d}, [x19], #8
   30bfc:	3d802bf1 	str	q17, [sp, #160]
   30c00:	4eb81f1f 	mov	v31.16b, v24.16b
   30c04:	3c9a03aa 	stur	q10, [x29, #-96]
   30c08:	4ea81d14 	mov	v20.16b, v8.16b
   30c0c:	4e7cd508 	fadd	v8.2d, v8.2d, v28.2d
   30c10:	4eb41e9d 	mov	v29.16b, v20.16b
   30c14:	3dc020d5 	ldr	q21, [x6, #128]
   30c18:	3dc000f3 	ldr	q19, [x7]
   30c1c:	4ea71cf8 	mov	v24.16b, v7.16b
   30c20:	3cd903a7 	ldur	q7, [x29, #-112]
   30c24:	4e73d4ef 	fadd	v15.2d, v7.2d, v19.2d
   30c28:	6d7e2e47 	ldp	d7, d11, [x18, #-32]
   30c2c:	4ebb1f79 	mov	v25.16b, v27.16b
   30c30:	4ea01c1b 	mov	v27.16b, v0.16b
   30c34:	4eb71ee0 	mov	v0.16b, v23.16b
   30c38:	3d8027f7 	str	q23, [sp, #144]
   30c3c:	3cd303b0 	ldur	q16, [x29, #-208]
   30c40:	4fc71206 	fmla	v6.2d, v16.2d, v7.d[0]
   30c44:	4ead1db0 	mov	v16.16b, v13.16b
   30c48:	4eac1d91 	mov	v17.16b, v12.16b
   30c4c:	3c9603ba 	stur	q26, [x29, #-160]
   30c50:	4e7ad76c 	fadd	v12.2d, v27.2d, v26.2d
   30c54:	3d803ffb 	str	q27, [sp, #240]
   30c58:	3cd403b2 	ldur	q18, [x29, #-192]
   30c5c:	4fc71245 	fmla	v5.2d, v18.2d, v7.d[0]
   30c60:	4e6dd72d 	fadd	v13.2d, v25.2d, v13.2d
   30c64:	3d801bf0 	str	q16, [sp, #96]
   30c68:	4fc713c4 	fmla	v4.2d, v30.2d, v7.d[0]
   30c6c:	4e71d71e 	fadd	v30.2d, v24.2d, v17.2d
   30c70:	3d8023f1 	str	q17, [sp, #128]
   30c74:	4eb81f17 	mov	v23.16b, v24.16b
   30c78:	3cd203b2 	ldur	q18, [x29, #-224]
   30c7c:	4fc71243 	fmla	v3.2d, v18.2d, v7.d[0]
   30c80:	4fc71122 	fmla	v2.2d, v9.2d, v7.d[0]
   30c84:	4e73d549 	fadd	v9.2d, v10.2d, v19.2d
   30c88:	3c9503b3 	stur	q19, [x29, #-176]
   30c8c:	3dc024d4 	ldr	q20, [x6, #144]
   30c90:	3cd703b2 	ldur	q18, [x29, #-144]
   30c94:	4e72d6b2 	fadd	v18.2d, v21.2d, v18.2d
   30c98:	3c9303b2 	stur	q18, [x29, #-208]
   30c9c:	4fc71101 	fmla	v1.2d, v8.2d, v7.d[0]
   30ca0:	3ce5788a 	ldr	q10, [x4, x5, lsl #4]
   30ca4:	4ebd1fb8 	mov	v24.16b, v29.16b
   30ca8:	4e7fd7a8 	fadd	v8.2d, v29.2d, v31.2d
   30cac:	3d801fff 	str	q31, [sp, #112]
   30cb0:	4fcb1185 	fmla	v5.2d, v12.2d, v11.d[0]
   30cb4:	4e60d6ac 	fadd	v12.2d, v21.2d, v0.2d
   30cb8:	4eb51eb2 	mov	v18.16b, v21.16b
   30cbc:	4fcb11a4 	fmla	v4.2d, v13.2d, v11.d[0]
   30cc0:	4e73d72d 	fadd	v13.2d, v25.2d, v19.2d
   30cc4:	4eb91f3d 	mov	v29.16b, v25.16b
   30cc8:	ad05dff9 	stp	q25, q23, [sp, #176]
   30ccc:	4fcb13c3 	fmla	v3.2d, v30.2d, v11.d[0]
   30cd0:	4e7ad6f5 	fadd	v21.2d, v23.2d, v26.2d
   30cd4:	4fc711f6 	fmla	v22.2d, v15.2d, v7.d[0]
   30cd8:	4e70d70f 	fadd	v15.2d, v24.2d, v16.2d
   30cdc:	4eb81f1a 	mov	v26.16b, v24.16b
   30ce0:	4fcb1126 	fmla	v6.2d, v9.2d, v11.d[0]
   30ce4:	d27fe927 	eor	x7, x9, #0xffffffffffffffe
   30ce8:	4e7cd698 	fadd	v24.2d, v20.2d, v28.2d
   30cec:	8b070147 	add	x7, x10, x7
   30cf0:	3ce77820 	ldr	q0, [x1, x7, lsl #4]
   30cf4:	4e71d650 	fadd	v16.2d, v18.2d, v17.2d
   30cf8:	3cd303b1 	ldur	q17, [x29, #-208]
   30cfc:	4fc7122e 	fmla	v14.2d, v17.2d, v7.d[0]
   30d00:	4fcb1102 	fmla	v2.2d, v8.2d, v11.d[0]
   30d04:	4eaa1d53 	mov	v19.16b, v10.16b
   30d08:	3cd803a7 	ldur	q7, [x29, #-128]
   30d0c:	4e6ad4fe 	fadd	v30.2d, v7.2d, v10.2d
   30d10:	4fcb1181 	fmla	v1.2d, v12.2d, v11.d[0]
   30d14:	4e6ad76a 	fadd	v10.2d, v27.2d, v10.2d
   30d18:	4eb31e67 	mov	v7.16b, v19.16b
   30d1c:	6d7f264c 	ldp	d12, d9, [x18, #-16]
   30d20:	4fcc11a5 	fmla	v5.2d, v13.2d, v12.d[0]
   30d24:	4e7fd699 	fadd	v25.2d, v20.2d, v31.2d
   30d28:	4fcc12a4 	fmla	v4.2d, v21.2d, v12.d[0]
   30d2c:	4fcc11e3 	fmla	v3.2d, v15.2d, v12.d[0]
   30d30:	4e73d6e8 	fadd	v8.2d, v23.2d, v19.2d
   30d34:	3cd503b5 	ldur	q21, [x29, #-176]
   30d38:	4e75d74d 	fadd	v13.2d, v26.2d, v21.2d
   30d3c:	4eba1f5c 	mov	v28.16b, v26.16b
   30d40:	3d8037fa 	str	q26, [sp, #208]
   30d44:	4fcb130e 	fmla	v14.2d, v24.2d, v11.d[0]
   30d48:	4fcc1202 	fmla	v2.2d, v16.2d, v12.d[0]
   30d4c:	4ea01c13 	mov	v19.16b, v0.16b
   30d50:	3cda03a0 	ldur	q0, [x29, #-96]
   30d54:	4e73d41f 	fadd	v31.2d, v0.2d, v19.2d
   30d58:	4eb21e50 	mov	v16.16b, v18.16b
   30d5c:	3cd603b7 	ldur	q23, [x29, #-160]
   30d60:	4e77d652 	fadd	v18.2d, v18.2d, v23.2d
   30d64:	4fcc1321 	fmla	v1.2d, v25.2d, v12.d[0]
   30d68:	d27ef927 	eor	x7, x9, #0xfffffffffffffffd
   30d6c:	ad456cd8 	ldp	q24, q27, [x6, #160]
   30d70:	8b070147 	add	x7, x10, x7
   30d74:	4e73d7ba 	fadd	v26.2d, v29.2d, v19.2d
   30d78:	3dc01bf1 	ldr	q17, [sp, #96]
   30d7c:	4e71d68f 	fadd	v15.2d, v20.2d, v17.2d
   30d80:	4fcb13d6 	fmla	v22.2d, v30.2d, v11.d[0]
   30d84:	4e73d780 	fadd	v0.2d, v28.2d, v19.2d
   30d88:	3c9803a0 	stur	q0, [x29, #-128]
   30d8c:	4eb31e60 	mov	v0.16b, v19.16b
   30d90:	3c9403b3 	stur	q19, [x29, #-192]
   30d94:	4fcc1146 	fmla	v6.2d, v10.2d, v12.d[0]
   30d98:	4fc911a4 	fmla	v4.2d, v13.2d, v9.d[0]
   30d9c:	3dc027f3 	ldr	q19, [sp, #144]
   30da0:	4e73d70a 	fadd	v10.2d, v24.2d, v19.2d
   30da4:	4fc91243 	fmla	v3.2d, v18.2d, v9.d[0]
   30da8:	3ce77839 	ldr	q25, [x1, x7, lsl #4]
   30dac:	4e67d60b 	fadd	v11.2d, v16.2d, v7.2d
   30db0:	4ea71cfc 	mov	v28.16b, v7.16b
   30db4:	3d803bf0 	str	q16, [sp, #224]
   30db8:	4fc91105 	fmla	v5.2d, v8.2d, v9.d[0]
   30dbc:	4fc911e2 	fmla	v2.2d, v15.2d, v9.d[0]
   30dc0:	ad43cbe7 	ldp	q7, q18, [sp, #112]
   30dc4:	4e72d713 	fadd	v19.2d, v24.2d, v18.2d
   30dc8:	d27ee527 	eor	x7, x9, #0xffffffffffffffc
   30dcc:	4e67d767 	fadd	v7.2d, v27.2d, v7.2d
   30dd0:	ad3c9fb4 	stp	q20, q7, [x29, #-112]
   30dd4:	8b070147 	add	x7, x10, x7
   30dd8:	3ce7783e 	ldr	q30, [x1, x7, lsl #4]
   30ddc:	4e75d68d 	fadd	v13.2d, v20.2d, v21.2d
   30de0:	4eb51ebd 	mov	v29.16b, v21.16b
   30de4:	4fcc13f6 	fmla	v22.2d, v31.2d, v12.d[0]
   30de8:	4e77d715 	fadd	v21.2d, v24.2d, v23.2d
   30dec:	4fc91346 	fmla	v6.2d, v26.2d, v9.d[0]
   30df0:	4eb11e37 	mov	v23.16b, v17.16b
   30df4:	4e71d77f 	fadd	v31.2d, v27.2d, v17.2d
   30df8:	4fcc114e 	fmla	v14.2d, v10.2d, v12.d[0]
   30dfc:	4e60d68c 	fadd	v12.2d, v20.2d, v0.2d
   30e00:	4fc91261 	fmla	v1.2d, v19.2d, v9.d[0]
   30e04:	3dc02be8 	ldr	q8, [sp, #160]
   30e08:	3cd803a0 	ldur	q0, [x29, #-128]
   30e0c:	4e60cd05 	fmla	v5.2d, v8.2d, v0.2d
   30e10:	3dc03fe7 	ldr	q7, [sp, #240]
   30e14:	4e79d4e0 	fadd	v0.2d, v7.2d, v25.2d
   30e18:	4e6bcd04 	fmla	v4.2d, v8.2d, v11.2d
   30e1c:	3dc033e7 	ldr	q7, [sp, #192]
   30e20:	4e79d4f3 	fadd	v19.2d, v7.2d, v25.2d
   30e24:	4e6dcd03 	fmla	v3.2d, v8.2d, v13.2d
   30e28:	4e79d60d 	fadd	v13.2d, v16.2d, v25.2d
   30e2c:	4e75cd02 	fmla	v2.2d, v8.2d, v21.2d
   30e30:	3dc02ff0 	ldr	q16, [sp, #176]
   30e34:	4e7ed611 	fadd	v17.2d, v16.2d, v30.2d
   30e38:	d27df927 	eor	x7, x9, #0xfffffffffffffffb
   30e3c:	ad4654da 	ldp	q26, q21, [x6, #192]
   30e40:	8b070147 	add	x7, x10, x7
   30e44:	4e72d750 	fadd	v16.2d, v26.2d, v18.2d
   30e48:	ad3bc3bc 	stp	q28, q16, [x29, #-144]
   30e4c:	fd40026a 	ldr	d10, [x19]
   30e50:	3ce77832 	ldr	q18, [x1, x7, lsl #4]
   30e54:	4e7cd70f 	fadd	v15.2d, v24.2d, v28.2d
   30e58:	3cda03b0 	ldur	q16, [x29, #-96]
   30e5c:	4fc9120e 	fmla	v14.2d, v16.2d, v9.d[0]
   30e60:	4e7dd76b 	fadd	v11.2d, v27.2d, v29.2d
   30e64:	4e7fcd01 	fmla	v1.2d, v8.2d, v31.2d
   30e68:	4fca1184 	fmla	v4.2d, v12.2d, v10.d[0]
   30e6c:	3dc037ff 	ldr	q31, [sp, #208]
   30e70:	4e7ed7ec 	fadd	v12.2d, v31.2d, v30.2d
   30e74:	4fca11e3 	fmla	v3.2d, v15.2d, v10.d[0]
   30e78:	ca000127 	eor	x7, x9, x0
   30e7c:	4fc91016 	fmla	v22.2d, v0.2d, v9.d[0]
   30e80:	8b070147 	add	x7, x10, x7
   30e84:	4e77d6b0 	fadd	v16.2d, v21.2d, v23.2d
   30e88:	3ce7782f 	ldr	q15, [x1, x7, lsl #4]
   30e8c:	4e73cd06 	fmla	v6.2d, v8.2d, v19.2d
   30e90:	4e7ed680 	fadd	v0.2d, v20.2d, v30.2d
   30e94:	3c9a03a0 	stur	q0, [x29, #-96]
   30e98:	4fca11a5 	fmla	v5.2d, v13.2d, v10.d[0]
   30e9c:	4fca1162 	fmla	v2.2d, v11.2d, v10.d[0]
   30ea0:	4e72d4fd 	fadd	v29.2d, v7.2d, v18.2d
   30ea4:	ad7acfb4 	ldp	q20, q19, [x29, #-176]
   30ea8:	4e73d749 	fadd	v9.2d, v26.2d, v19.2d
   30eac:	4e79d70b 	fadd	v11.2d, v24.2d, v25.2d
   30eb0:	4e71cd16 	fmla	v22.2d, v8.2d, v17.2d
   30eb4:	3cd403b7 	ldur	q23, [x29, #-192]
   30eb8:	4e77d760 	fadd	v0.2d, v27.2d, v23.2d
   30ebc:	4fca1186 	fmla	v6.2d, v12.2d, v10.d[0]
   30ec0:	4e7cd74c 	fadd	v12.2d, v26.2d, v28.2d
   30ec4:	3cd803b1 	ldur	q17, [x29, #-128]
   30ec8:	4e71cd0e 	fmla	v14.2d, v8.2d, v17.2d
   30ecc:	6d413648 	ldp	d8, d13, [x18, #16]
   30ed0:	4fca1121 	fmla	v1.2d, v9.2d, v10.d[0]
   30ed4:	4fc81164 	fmla	v4.2d, v11.2d, v8.d[0]
   30ed8:	3dc03bf1 	ldr	q17, [sp, #224]
   30edc:	4e72d629 	fadd	v9.2d, v17.2d, v18.2d
   30ee0:	4e74d6ab 	fadd	v11.2d, v21.2d, v20.2d
   30ee4:	4fca120e 	fmla	v14.2d, v16.2d, v10.d[0]
   30ee8:	4fc81003 	fmla	v3.2d, v0.2d, v8.d[0]
   30eec:	4e6fd7ff 	fadd	v31.2d, v31.2d, v15.2d
   30ef0:	ad4770c7 	ldp	q7, q28, [x6, #224]
   30ef4:	d27df526 	eor	x6, x9, #0xfffffffffffffff9
   30ef8:	4fca13b6 	fmla	v22.2d, v29.2d, v10.d[0]
   30efc:	8b060146 	add	x6, x10, x6
   30f00:	4e73d4f3 	fadd	v19.2d, v7.2d, v19.2d
   30f04:	3ce67820 	ldr	q0, [x1, x6, lsl #4]
   30f08:	3cda03bd 	ldur	q29, [x29, #-96]
   30f0c:	4fc813a5 	fmla	v5.2d, v29.2d, v8.d[0]
   30f10:	4fc81182 	fmla	v2.2d, v12.2d, v8.d[0]
   30f14:	4eaf1dea 	mov	v10.16b, v15.16b
   30f18:	3c9803b8 	stur	q24, [x29, #-128]
   30f1c:	4eb21e4f 	mov	v15.16b, v18.16b
   30f20:	4e72d70c 	fadd	v12.2d, v24.2d, v18.2d
   30f24:	3c9a03bb 	stur	q27, [x29, #-96]
   30f28:	4ebe1fd8 	mov	v24.16b, v30.16b
   30f2c:	4e7ed772 	fadd	v18.2d, v27.2d, v30.2d
   30f30:	4fc81161 	fmla	v1.2d, v11.2d, v8.d[0]
   30f34:	4eb51eab 	mov	v11.16b, v21.16b
   30f38:	4fcd1244 	fmla	v4.2d, v18.2d, v13.d[0]
   30f3c:	4eaa1d5d 	mov	v29.16b, v10.16b
   30f40:	3cd903b2 	ldur	q18, [x29, #-112]
   30f44:	4e6ad655 	fadd	v21.2d, v18.2d, v10.2d
   30f48:	4eba1f5b 	mov	v27.16b, v26.16b
   30f4c:	4e79d74a 	fadd	v10.2d, v26.2d, v25.2d
   30f50:	4ea01c1a 	mov	v26.16b, v0.16b
   30f54:	4fc81126 	fmla	v6.2d, v9.2d, v8.d[0]
   30f58:	4eb71ef2 	mov	v18.16b, v23.16b
   30f5c:	4eab1d77 	mov	v23.16b, v11.16b
   30f60:	4e72d569 	fadd	v9.2d, v11.2d, v18.2d
   30f64:	4fc813f6 	fmla	v22.2d, v31.2d, v8.d[0]
   30f68:	4ea71cff 	mov	v31.16b, v7.16b
   30f6c:	3cd703a0 	ldur	q0, [x29, #-144]
   30f70:	4e60d4e7 	fadd	v7.2d, v7.2d, v0.2d
   30f74:	4fc8126e 	fmla	v14.2d, v19.2d, v8.d[0]
   30f78:	4fcd1143 	fmla	v3.2d, v10.2d, v13.d[0]
   30f7c:	4e7ad631 	fadd	v17.2d, v17.2d, v26.2d
   30f80:	4ebc1f88 	mov	v8.16b, v28.16b
   30f84:	4e74d79e 	fadd	v30.2d, v28.2d, v20.2d
   30f88:	4fcd1185 	fmla	v5.2d, v12.2d, v13.d[0]
   30f8c:	4fcd1122 	fmla	v2.2d, v9.2d, v13.d[0]
   30f90:	d27de126 	eor	x6, x9, #0xffffffffffffff8
   30f94:	4fcd12a6 	fmla	v6.2d, v21.2d, v13.d[0]
   30f98:	4eb21e5c 	mov	v28.16b, v18.16b
   30f9c:	8b060146 	add	x6, x10, x6
   30fa0:	8b061027 	add	x7, x1, x6, lsl #4
   30fa4:	4fcd10e1 	fmla	v1.2d, v7.2d, v13.d[0]
   30fa8:	91002129 	add	x9, x9, #0x8
   30fac:	91010252 	add	x18, x18, #0x40
   30fb0:	4fcd1236 	fmla	v22.2d, v17.2d, v13.d[0]
   30fb4:	eb09023f 	cmp	x17, x9
   30fb8:	4fcd13ce 	fmla	v14.2d, v30.2d, v13.d[0]
   30fbc:	d10020a5 	sub	x5, x5, #0x8
   30fc0:	54ffdf81 	b.ne	30bb0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x200>  // b.any
   30fc4:	8b0f01a9 	add	x9, x13, x15
   30fc8:	eb02013f 	cmp	x9, x2
   30fcc:	540001a3 	b.cc	31000 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x650>  // b.lo, b.ul, b.last
   30fd0:	14000092 	b	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>
   30fd4:	6f00e40e 	movi	v14.2d, #0x0
   30fd8:	6f00e401 	movi	v1.2d, #0x0
   30fdc:	6f00e402 	movi	v2.2d, #0x0
   30fe0:	6f00e403 	movi	v3.2d, #0x0
   30fe4:	6f00e404 	movi	v4.2d, #0x0
   30fe8:	6f00e405 	movi	v5.2d, #0x0
   30fec:	6f00e406 	movi	v6.2d, #0x0
   30ff0:	6f00e416 	movi	v22.2d, #0x0
   30ff4:	8b0f01a9 	add	x9, x13, x15
   30ff8:	eb02013f 	cmp	x9, x2
   30ffc:	540010e2 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   31000:	d37ff9aa 	lsl	x10, x13, #1
   31004:	f9402ff2 	ldr	x18, [sp, #88]
   31008:	eb1201df 	cmp	x14, x18
   3100c:	54000f20 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   31010:	3ce97827 	ldr	q7, [x1, x9, lsl #4]
   31014:	3caa7867 	str	q7, [x3, x10, lsl #4]
   31018:	b2400149 	orr	x9, x10, #0x1
   3101c:	f9402bea 	ldr	x10, [sp, #80]
   31020:	eb0a01df 	cmp	x14, x10
   31024:	54000f00 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   31028:	3ca97876 	str	q22, [x3, x9, lsl #4]
   3102c:	b24001aa 	orr	x10, x13, #0x1
   31030:	8b0f0149 	add	x9, x10, x15
   31034:	eb02013f 	cmp	x9, x2
   31038:	54000f02 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   3103c:	d37ff94a 	lsl	x10, x10, #1
   31040:	f94027f2 	ldr	x18, [sp, #72]
   31044:	eb1201df 	cmp	x14, x18
   31048:	54000d40 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   3104c:	3ce97827 	ldr	q7, [x1, x9, lsl #4]
   31050:	3caa7867 	str	q7, [x3, x10, lsl #4]
   31054:	b2400149 	orr	x9, x10, #0x1
   31058:	f94023ea 	ldr	x10, [sp, #64]
   3105c:	eb0a01df 	cmp	x14, x10
   31060:	54000d20 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   31064:	3ca97866 	str	q6, [x3, x9, lsl #4]
   31068:	b27f01aa 	orr	x10, x13, #0x2
   3106c:	8b0f0149 	add	x9, x10, x15
   31070:	eb02013f 	cmp	x9, x2
   31074:	54000d22 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   31078:	d37ff94a 	lsl	x10, x10, #1
   3107c:	f9401ff2 	ldr	x18, [sp, #56]
   31080:	eb1201df 	cmp	x14, x18
   31084:	54000b60 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   31088:	3ce97826 	ldr	q6, [x1, x9, lsl #4]
   3108c:	3caa7866 	str	q6, [x3, x10, lsl #4]
   31090:	b2400149 	orr	x9, x10, #0x1
   31094:	f9401bea 	ldr	x10, [sp, #48]
   31098:	eb0a01df 	cmp	x14, x10
   3109c:	54000b40 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   310a0:	3ca97865 	str	q5, [x3, x9, lsl #4]
   310a4:	b24005aa 	orr	x10, x13, #0x3
   310a8:	8b0f0149 	add	x9, x10, x15
   310ac:	eb02013f 	cmp	x9, x2
   310b0:	54000b42 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   310b4:	d37ff94a 	lsl	x10, x10, #1
   310b8:	eb1401df 	cmp	x14, x20
   310bc:	540009a0 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   310c0:	3ce97825 	ldr	q5, [x1, x9, lsl #4]
   310c4:	3caa7865 	str	q5, [x3, x10, lsl #4]
   310c8:	b2400149 	orr	x9, x10, #0x1
   310cc:	eb1501df 	cmp	x14, x21
   310d0:	540009a0 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   310d4:	3ca97864 	str	q4, [x3, x9, lsl #4]
   310d8:	b27e01aa 	orr	x10, x13, #0x4
   310dc:	8b0f0149 	add	x9, x10, x15
   310e0:	eb02013f 	cmp	x9, x2
   310e4:	540009a2 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   310e8:	d37ff94a 	lsl	x10, x10, #1
   310ec:	eb1601df 	cmp	x14, x22
   310f0:	54000800 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   310f4:	3ce97824 	ldr	q4, [x1, x9, lsl #4]
   310f8:	3caa7864 	str	q4, [x3, x10, lsl #4]
   310fc:	b2400149 	orr	x9, x10, #0x1
   31100:	eb1701df 	cmp	x14, x23
   31104:	54000800 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   31108:	3ca97863 	str	q3, [x3, x9, lsl #4]
   3110c:	528000a9 	mov	w9, #0x5                   	// #5
   31110:	aa0901aa 	orr	x10, x13, x9
   31114:	8b0f0149 	add	x9, x10, x15
   31118:	eb02013f 	cmp	x9, x2
   3111c:	540007e2 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   31120:	d37ff94a 	lsl	x10, x10, #1
   31124:	eb1801df 	cmp	x14, x24
   31128:	54000640 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   3112c:	3ce97823 	ldr	q3, [x1, x9, lsl #4]
   31130:	3caa7863 	str	q3, [x3, x10, lsl #4]
   31134:	b2400149 	orr	x9, x10, #0x1
   31138:	eb1901df 	cmp	x14, x25
   3113c:	54000640 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   31140:	3ca97862 	str	q2, [x3, x9, lsl #4]
   31144:	b27f05aa 	orr	x10, x13, #0x6
   31148:	8b0f0149 	add	x9, x10, x15
   3114c:	eb02013f 	cmp	x9, x2
   31150:	54000642 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   31154:	d37ff94a 	lsl	x10, x10, #1
   31158:	eb1a01df 	cmp	x14, x26
   3115c:	540004a0 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   31160:	3ce97822 	ldr	q2, [x1, x9, lsl #4]
   31164:	3caa7862 	str	q2, [x3, x10, lsl #4]
   31168:	b2400149 	orr	x9, x10, #0x1
   3116c:	eb1b01df 	cmp	x14, x27
   31170:	540004a0 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   31174:	3ca97861 	str	q1, [x3, x9, lsl #4]
   31178:	b24009aa 	orr	x10, x13, #0x7
   3117c:	8b0f0149 	add	x9, x10, x15
   31180:	eb02013f 	cmp	x9, x2
   31184:	540004a2 	b.cs	31218 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x868>  // b.hs, b.nlast
   31188:	d37ff94a 	lsl	x10, x10, #1
   3118c:	eb1c01df 	cmp	x14, x28
   31190:	54000300 	b.eq	311f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x840>  // b.none
   31194:	3ce97821 	ldr	q1, [x1, x9, lsl #4]
   31198:	3caa7861 	str	q1, [x3, x10, lsl #4]
   3119c:	b2400149 	orr	x9, x10, #0x1
   311a0:	eb1e01df 	cmp	x14, x30
   311a4:	54000300 	b.eq	31204 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x854>  // b.none
   311a8:	9100210a 	add	x10, x8, #0x8
   311ac:	910005ce 	add	x14, x14, #0x1
   311b0:	3ca9786e 	str	q14, [x3, x9, lsl #4]
   311b4:	91020084 	add	x4, x4, #0x80
   311b8:	910021ad 	add	x13, x13, #0x8
   311bc:	eb0b015f 	cmp	x10, x11
   311c0:	54ffcc09 	b.ls	30b40 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x190>  // b.plast
   311c4:	17fffe0f 	b	30a00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb0_EB5_+0x50>
   311c8:	d503201f 	nop
   311cc:	10386423 	adr	x3, a1e50 <__frame_dummy_init_array_entry+0x68>
   311d0:	aa0803e0 	mov	x0, x8
   311d4:	aa0203e1 	mov	x1, x2
   311d8:	94016879 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   311dc:	d503201f 	nop
   311e0:	103862c3 	adr	x3, a1e38 <__frame_dummy_init_array_entry+0x50>
   311e4:	aa0a03e0 	mov	x0, x10
   311e8:	aa0203e1 	mov	x1, x2
   311ec:	94016874 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   311f0:	d503201f 	nop
   311f4:	103860a2 	adr	x2, a1e08 <__frame_dummy_init_array_entry+0x20>
   311f8:	aa0a03e0 	mov	x0, x10
   311fc:	f94013e1 	ldr	x1, [sp, #32]
   31200:	940164ff 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31204:	d503201f 	nop
   31208:	103860c2 	adr	x2, a1e20 <__frame_dummy_init_array_entry+0x38>
   3120c:	aa0903e0 	mov	x0, x9
   31210:	f94013e1 	ldr	x1, [sp, #32]
   31214:	940164fa 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31218:	d503201f 	nop
   3121c:	10385ea8 	adr	x8, a1df0 <__frame_dummy_init_array_entry+0x8>
   31220:	aa0903e0 	mov	x0, x9
   31224:	aa0203e1 	mov	x1, x2
   31228:	aa0803e2 	mov	x2, x8
   3122c:	940164f4 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000031230 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_>:
   31230:	6db733ed 	stp	d13, d12, [sp, #-144]!
   31234:	6d012beb 	stp	d11, d10, [sp, #16]
   31238:	6d0223e9 	stp	d9, d8, [sp, #32]
   3123c:	a9037bfd 	stp	x29, x30, [sp, #48]
   31240:	a9046ffc 	stp	x28, x27, [sp, #64]
   31244:	a90567fa 	stp	x26, x25, [sp, #80]
   31248:	a9065ff8 	stp	x24, x23, [sp, #96]
   3124c:	a90757f6 	stp	x22, x21, [sp, #112]
   31250:	a9084ff4 	stp	x20, x19, [sp, #128]
   31254:	9100c3fd 	add	x29, sp, #0x30
   31258:	d10843ff 	sub	sp, sp, #0x210
   3125c:	d342fc88 	lsr	x8, x4, #2
   31260:	f9007fe8 	str	x8, [sp, #248]
   31264:	f100809f 	cmp	x4, #0x20
   31268:	a90193e0 	stp	x0, x4, [sp, #24]
   3126c:	54000083 	b.cc	3127c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x4c>  // b.lo, b.ul, b.last
   31270:	f9401c09 	ldr	x9, [x0, #56]
   31274:	f27f093f 	tst	x9, #0xe
   31278:	54000480 	b.eq	31308 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0xd8>  // b.none
   3127c:	aa1f03e0 	mov	x0, xzr
   31280:	f9407fe8 	ldr	x8, [sp, #248]
   31284:	eb08001f 	cmp	x0, x8
   31288:	540002a2 	b.cs	312dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0xac>  // b.hs, b.nlast
   3128c:	eb000049 	subs	x9, x2, x0
   31290:	54003e23 	b.cc	31a54 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x824>  // b.lo, b.ul, b.last
   31294:	d37ef40a 	lsl	x10, x0, #2
   31298:	f94013e2 	ldr	x2, [sp, #32]
   3129c:	eb0a0046 	subs	x6, x2, x10
   312a0:	54003e23 	b.cc	31a64 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x834>  // b.lo, b.ul, b.last
   312a4:	8b001028 	add	x8, x1, x0, lsl #4
   312a8:	8b0a1065 	add	x5, x3, x10, lsl #4
   312ac:	5280004a 	mov	w10, #0x2                   	// #2
   312b0:	d503201f 	nop
   312b4:	30eda681 	adr	x1, c785 <GCC_except_table0+0x1895>
   312b8:	5280008b 	mov	w11, #0x4                   	// #4
   312bc:	a900abff 	stp	xzr, x10, [sp, #8]
   312c0:	f90003eb 	str	x11, [sp]
   312c4:	f9400fe0 	ldr	x0, [sp, #24]
   312c8:	528000c2 	mov	w2, #0x6                   	// #6
   312cc:	aa0803e3 	mov	x3, x8
   312d0:	aa0903e4 	mov	x4, x9
   312d4:	aa1f03e7 	mov	x7, xzr
   312d8:	94005192 	bl	45920 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   312dc:	910843ff 	add	sp, sp, #0x210
   312e0:	a9484ff4 	ldp	x20, x19, [sp, #128]
   312e4:	a94757f6 	ldp	x22, x21, [sp, #112]
   312e8:	a9465ff8 	ldp	x24, x23, [sp, #96]
   312ec:	a94567fa 	ldp	x26, x25, [sp, #80]
   312f0:	a9446ffc 	ldp	x28, x27, [sp, #64]
   312f4:	a9437bfd 	ldp	x29, x30, [sp, #48]
   312f8:	6d4223e9 	ldp	d9, d8, [sp, #32]
   312fc:	6d412beb 	ldp	d11, d10, [sp, #16]
   31300:	6cc933ed 	ldp	d13, d12, [sp], #144
   31304:	d65f03c0 	ret
   31308:	aa1f03ec 	mov	x12, xzr
   3130c:	aa1f03e8 	mov	x8, xzr
   31310:	d341fd2d 	lsr	x13, x9, #1
   31314:	d344fd3b 	lsr	x27, x9, #4
   31318:	f940100a 	ldr	x10, [x0, #32]
   3131c:	91007c8b 	add	x11, x4, #0x1f
   31320:	d345fd6b 	lsr	x11, x11, #5
   31324:	f90077eb 	str	x11, [sp, #232]
   31328:	9100748b 	add	x11, x4, #0x1d
   3132c:	d345fd6b 	lsr	x11, x11, #5
   31330:	f90073eb 	str	x11, [sp, #224]
   31334:	9100708b 	add	x11, x4, #0x1c
   31338:	d345fd6b 	lsr	x11, x11, #5
   3133c:	f9006feb 	str	x11, [sp, #216]
   31340:	91006c8b 	add	x11, x4, #0x1b
   31344:	d345fd6b 	lsr	x11, x11, #5
   31348:	f9006beb 	str	x11, [sp, #208]
   3134c:	9100648b 	add	x11, x4, #0x19
   31350:	d345fd6b 	lsr	x11, x11, #5
   31354:	f90067eb 	str	x11, [sp, #200]
   31358:	9100608b 	add	x11, x4, #0x18
   3135c:	d345fd6b 	lsr	x11, x11, #5
   31360:	f90063eb 	str	x11, [sp, #192]
   31364:	91005c8b 	add	x11, x4, #0x17
   31368:	d345fd6b 	lsr	x11, x11, #5
   3136c:	f9005feb 	str	x11, [sp, #184]
   31370:	9100548b 	add	x11, x4, #0x15
   31374:	d345fd6b 	lsr	x11, x11, #5
   31378:	f9005beb 	str	x11, [sp, #176]
   3137c:	9100508b 	add	x11, x4, #0x14
   31380:	d345fd6b 	lsr	x11, x11, #5
   31384:	f90057eb 	str	x11, [sp, #168]
   31388:	91004c8b 	add	x11, x4, #0x13
   3138c:	d345fd6b 	lsr	x11, x11, #5
   31390:	f90053eb 	str	x11, [sp, #160]
   31394:	9100448b 	add	x11, x4, #0x11
   31398:	d345fd6b 	lsr	x11, x11, #5
   3139c:	f9004feb 	str	x11, [sp, #152]
   313a0:	9100408b 	add	x11, x4, #0x10
   313a4:	d345fd6b 	lsr	x11, x11, #5
   313a8:	f9004beb 	str	x11, [sp, #144]
   313ac:	91003c8b 	add	x11, x4, #0xf
   313b0:	d345fd6b 	lsr	x11, x11, #5
   313b4:	f90047eb 	str	x11, [sp, #136]
   313b8:	9100348b 	add	x11, x4, #0xd
   313bc:	d345fd6b 	lsr	x11, x11, #5
   313c0:	f90043eb 	str	x11, [sp, #128]
   313c4:	9100308b 	add	x11, x4, #0xc
   313c8:	d345fd6b 	lsr	x11, x11, #5
   313cc:	f9003feb 	str	x11, [sp, #120]
   313d0:	91002c8b 	add	x11, x4, #0xb
   313d4:	d345fd6b 	lsr	x11, x11, #5
   313d8:	f9003beb 	str	x11, [sp, #112]
   313dc:	9100248b 	add	x11, x4, #0x9
   313e0:	d345fd6b 	lsr	x11, x11, #5
   313e4:	f90037eb 	str	x11, [sp, #104]
   313e8:	9100208b 	add	x11, x4, #0x8
   313ec:	d345fd6b 	lsr	x11, x11, #5
   313f0:	f90033eb 	str	x11, [sp, #96]
   313f4:	91001c8b 	add	x11, x4, #0x7
   313f8:	d345fd6b 	lsr	x11, x11, #5
   313fc:	f9002feb 	str	x11, [sp, #88]
   31400:	9100148b 	add	x11, x4, #0x5
   31404:	d345fd6b 	lsr	x11, x11, #5
   31408:	f9002beb 	str	x11, [sp, #80]
   3140c:	9100108b 	add	x11, x4, #0x4
   31410:	d345fd6b 	lsr	x11, x11, #5
   31414:	f90027eb 	str	x11, [sp, #72]
   31418:	91000c8b 	add	x11, x4, #0x3
   3141c:	d345fd6b 	lsr	x11, x11, #5
   31420:	f90023eb 	str	x11, [sp, #64]
   31424:	9100048b 	add	x11, x4, #0x1
   31428:	d345fd6b 	lsr	x11, x11, #5
   3142c:	f9001feb 	str	x11, [sp, #56]
   31430:	d345fc8b 	lsr	x11, x4, #5
   31434:	f9001beb 	str	x11, [sp, #48]
   31438:	8b09102b 	add	x11, x1, x9, lsl #4
   3143c:	d10303b3 	sub	x19, x29, #0xc0
   31440:	d1000534 	sub	x20, x9, #0x1
   31444:	91004149 	add	x9, x10, #0x10
   31448:	f90017e9 	str	x9, [sp, #40]
   3144c:	9101c275 	add	x21, x19, #0x70
   31450:	f9007beb 	str	x11, [sp, #240]
   31454:	d100417a 	sub	x26, x11, #0x10
   31458:	91024037 	add	x23, x1, #0x90
   3145c:	5280010a 	mov	w10, #0x8                   	// #8
   31460:	52800138 	mov	w24, #0x9                   	// #9
   31464:	910403f9 	add	x25, sp, #0x100
   31468:	d503201f 	nop
   3146c:	d503201f 	nop
   31470:	d379e189 	lsl	x9, x12, #7
   31474:	8b09002b 	add	x11, x1, x9
   31478:	ad428560 	ldp	q0, q1, [x11, #80]
   3147c:	ad0a07e0 	stp	q0, q1, [sp, #320]
   31480:	ad438560 	ldp	q0, q1, [x11, #112]
   31484:	ad408d62 	ldp	q2, q3, [x11, #16]
   31488:	ad0b07e0 	stp	q0, q1, [sp, #352]
   3148c:	ad080fe2 	stp	q2, q3, [sp, #256]
   31490:	ad418560 	ldp	q0, q1, [x11, #48]
   31494:	ad0907e0 	stp	q0, q1, [sp, #288]
   31498:	f9407beb 	ldr	x11, [sp, #240]
   3149c:	8b090169 	add	x9, x11, x9
   314a0:	ad400520 	ldp	q0, q1, [x9]
   314a4:	ad410d22 	ldp	q2, q3, [x9, #32]
   314a8:	ad3b0fa2 	stp	q2, q3, [x29, #-160]
   314ac:	ad3a07a0 	stp	q0, q1, [x29, #-192]
   314b0:	aa0a03e0 	mov	x0, x10
   314b4:	ad420520 	ldp	q0, q1, [x9, #64]
   314b8:	ad430d22 	ldp	q2, q3, [x9, #96]
   314bc:	ad3d0fa2 	stp	q2, q3, [x29, #-96]
   314c0:	ad3c07a0 	stp	q0, q1, [x29, #-128]
   314c4:	6f00e400 	movi	v0.2d, #0x0
   314c8:	6f00e402 	movi	v2.2d, #0x0
   314cc:	b400123b 	cbz	x27, 31710 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x4e0>
   314d0:	f94017fe 	ldr	x30, [sp, #40]
   314d4:	6f00e405 	movi	v5.2d, #0x0
   314d8:	6f00e410 	movi	v16.2d, #0x0
   314dc:	aa1703ea 	mov	x10, x23
   314e0:	6f00e413 	movi	v19.2d, #0x0
   314e4:	6f00e416 	movi	v22.2d, #0x0
   314e8:	aa1a03f6 	mov	x22, x26
   314ec:	6f00e419 	movi	v25.2d, #0x0
   314f0:	6f00e41c 	movi	v28.2d, #0x0
   314f4:	6f00e401 	movi	v1.2d, #0x0
   314f8:	6f00e404 	movi	v4.2d, #0x0
   314fc:	6f00e407 	movi	v7.2d, #0x0
   31500:	6f00e412 	movi	v18.2d, #0x0
   31504:	6f00e415 	movi	v21.2d, #0x0
   31508:	6f00e418 	movi	v24.2d, #0x0
   3150c:	6f00e41b 	movi	v27.2d, #0x0
   31510:	6f00e41e 	movi	v30.2d, #0x0
   31514:	6f00e403 	movi	v3.2d, #0x0
   31518:	6f00e406 	movi	v6.2d, #0x0
   3151c:	6f00e411 	movi	v17.2d, #0x0
   31520:	6f00e414 	movi	v20.2d, #0x0
   31524:	6f00e417 	movi	v23.2d, #0x0
   31528:	6f00e41a 	movi	v26.2d, #0x0
   3152c:	6f00e41d 	movi	v29.2d, #0x0
   31530:	aa1b03ee 	mov	x14, x27
   31534:	6f00e41f 	movi	v31.2d, #0x0
   31538:	d503201f 	nop
   3153c:	d503201f 	nop
   31540:	aa1f03fc 	mov	x28, xzr
   31544:	aa1f03ef 	mov	x15, xzr
   31548:	aa1e03e9 	mov	x9, x30
   3154c:	d503201f 	nop
   31550:	d37cedf2 	lsl	x18, x15, #4
   31554:	92400b90 	and	x16, x28, #0x7
   31558:	110009f1 	add	w17, w15, #0x2
   3155c:	11000de5 	add	w5, w15, #0x3
   31560:	d27e01e6 	eor	x6, x15, #0x4
   31564:	110015e7 	add	w7, w15, #0x5
   31568:	110019eb 	add	w11, w15, #0x6
   3156c:	510005e4 	sub	w4, w15, #0x1
   31570:	910005ef 	add	x15, x15, #0x1
   31574:	3cf07a6a 	ldr	q10, [x19, x16, lsl #4]
   31578:	924009f0 	and	x16, x15, #0x7
   3157c:	3cf07b2b 	ldr	q11, [x25, x16, lsl #4]
   31580:	11000790 	add	w16, w28, #0x1
   31584:	92400a10 	and	x16, x16, #0x7
   31588:	3cf07a6c 	ldr	q12, [x19, x16, lsl #4]
   3158c:	3cdf0128 	ldur	q8, [x9, #-16]
   31590:	3cf26b2d 	ldr	q13, [x25, x18]
   31594:	4fc811bf 	fmla	v31.2d, v13.2d, v8.d[0]
   31598:	fc418529 	ldr	d9, [x9], #24
   3159c:	4fc911bc 	fmla	v28.2d, v13.2d, v9.d[0]
   315a0:	4e6ad5ad 	fadd	v13.2d, v13.2d, v10.2d
   315a4:	4fc9115f 	fmla	v31.2d, v10.2d, v9.d[0]
   315a8:	4fc8115c 	fmla	v28.2d, v10.2d, v8.d[0]
   315ac:	4fc819be 	fmla	v30.2d, v13.2d, v8.d[1]
   315b0:	92400a30 	and	x16, x17, #0x7
   315b4:	3cf07b2a 	ldr	q10, [x25, x16, lsl #4]
   315b8:	11000b90 	add	w16, w28, #0x2
   315bc:	92400a10 	and	x16, x16, #0x7
   315c0:	3cf07a6d 	ldr	q13, [x19, x16, lsl #4]
   315c4:	4fc8117d 	fmla	v29.2d, v11.2d, v8.d[0]
   315c8:	4fc91179 	fmla	v25.2d, v11.2d, v9.d[0]
   315cc:	4fc9119d 	fmla	v29.2d, v12.2d, v9.d[0]
   315d0:	4fc81199 	fmla	v25.2d, v12.2d, v8.d[0]
   315d4:	4e6cd56b 	fadd	v11.2d, v11.2d, v12.2d
   315d8:	924008b0 	and	x16, x5, #0x7
   315dc:	3cf07b2c 	ldr	q12, [x25, x16, lsl #4]
   315e0:	4fc8197b 	fmla	v27.2d, v11.2d, v8.d[1]
   315e4:	11000f90 	add	w16, w28, #0x3
   315e8:	92400a10 	and	x16, x16, #0x7
   315ec:	3cf07a6b 	ldr	q11, [x19, x16, lsl #4]
   315f0:	4fc8115a 	fmla	v26.2d, v10.2d, v8.d[0]
   315f4:	4fc911ba 	fmla	v26.2d, v13.2d, v9.d[0]
   315f8:	4fc91156 	fmla	v22.2d, v10.2d, v9.d[0]
   315fc:	4fc811b6 	fmla	v22.2d, v13.2d, v8.d[0]
   31600:	4e6dd54a 	fadd	v10.2d, v10.2d, v13.2d
   31604:	4fc81958 	fmla	v24.2d, v10.2d, v8.d[1]
   31608:	3ce67b2a 	ldr	q10, [x25, x6, lsl #4]
   3160c:	11001390 	add	w16, w28, #0x4
   31610:	92400a10 	and	x16, x16, #0x7
   31614:	3cf07a6d 	ldr	q13, [x19, x16, lsl #4]
   31618:	4fc81197 	fmla	v23.2d, v12.2d, v8.d[0]
   3161c:	4fc91177 	fmla	v23.2d, v11.2d, v9.d[0]
   31620:	4fc91193 	fmla	v19.2d, v12.2d, v9.d[0]
   31624:	4fc81173 	fmla	v19.2d, v11.2d, v8.d[0]
   31628:	4e6bd58b 	fadd	v11.2d, v12.2d, v11.2d
   3162c:	924008f0 	and	x16, x7, #0x7
   31630:	3cf07b2c 	ldr	q12, [x25, x16, lsl #4]
   31634:	4fc81975 	fmla	v21.2d, v11.2d, v8.d[1]
   31638:	11001790 	add	w16, w28, #0x5
   3163c:	92400a10 	and	x16, x16, #0x7
   31640:	3cf07a6b 	ldr	q11, [x19, x16, lsl #4]
   31644:	4fc81154 	fmla	v20.2d, v10.2d, v8.d[0]
   31648:	4fc911b4 	fmla	v20.2d, v13.2d, v9.d[0]
   3164c:	4fc91150 	fmla	v16.2d, v10.2d, v9.d[0]
   31650:	4fc811b0 	fmla	v16.2d, v13.2d, v8.d[0]
   31654:	4e6dd54a 	fadd	v10.2d, v10.2d, v13.2d
   31658:	4fc81952 	fmla	v18.2d, v10.2d, v8.d[1]
   3165c:	4fc81191 	fmla	v17.2d, v12.2d, v8.d[0]
   31660:	4fc91171 	fmla	v17.2d, v11.2d, v9.d[0]
   31664:	4fc91185 	fmla	v5.2d, v12.2d, v9.d[0]
   31668:	9240096b 	and	x11, x11, #0x7
   3166c:	3ceb7b2a 	ldr	q10, [x25, x11, lsl #4]
   31670:	4fc81165 	fmla	v5.2d, v11.2d, v8.d[0]
   31674:	4e6bd58b 	fadd	v11.2d, v12.2d, v11.2d
   31678:	4fc81967 	fmla	v7.2d, v11.2d, v8.d[1]
   3167c:	11001b8b 	add	w11, w28, #0x6
   31680:	9240096b 	and	x11, x11, #0x7
   31684:	3ceb7a6b 	ldr	q11, [x19, x11, lsl #4]
   31688:	4fc81146 	fmla	v6.2d, v10.2d, v8.d[0]
   3168c:	9240088b 	and	x11, x4, #0x7
   31690:	3ceb7b2c 	ldr	q12, [x25, x11, lsl #4]
   31694:	4fc91166 	fmla	v6.2d, v11.2d, v9.d[0]
   31698:	4e6bd54d 	fadd	v13.2d, v10.2d, v11.2d
   3169c:	4fc91142 	fmla	v2.2d, v10.2d, v9.d[0]
   316a0:	3cf2694a 	ldr	q10, [x10, x18]
   316a4:	3cb26b2a 	str	q10, [x25, x18]
   316a8:	d37cef8b 	lsl	x11, x28, #4
   316ac:	3ceb6aaa 	ldr	q10, [x21, x11]
   316b0:	4fc81162 	fmla	v2.2d, v11.2d, v8.d[0]
   316b4:	3ceb6acb 	ldr	q11, [x22, x11]
   316b8:	3cab6aab 	str	q11, [x21, x11]
   316bc:	4fc819a4 	fmla	v4.2d, v13.2d, v8.d[1]
   316c0:	4fc81183 	fmla	v3.2d, v12.2d, v8.d[0]
   316c4:	4fc91143 	fmla	v3.2d, v10.2d, v9.d[0]
   316c8:	4fc91180 	fmla	v0.2d, v12.2d, v9.d[0]
   316cc:	4fc81140 	fmla	v0.2d, v10.2d, v8.d[0]
   316d0:	d100079c 	sub	x28, x28, #0x1
   316d4:	4e6ad589 	fadd	v9.2d, v12.2d, v10.2d
   316d8:	f10021ff 	cmp	x15, #0x8
   316dc:	4fc81921 	fmla	v1.2d, v9.2d, v8.d[1]
   316e0:	54fff381 	b.ne	31550 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x320>  // b.any
   316e4:	d10005ce 	sub	x14, x14, #0x1
   316e8:	d10202d6 	sub	x22, x22, #0x80
   316ec:	9102014a 	add	x10, x10, #0x80
   316f0:	910303de 	add	x30, x30, #0xc0
   316f4:	b5fff26e 	cbnz	x14, 31540 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x310>
   316f8:	8b0d010a 	add	x10, x8, x13
   316fc:	eb02015f 	cmp	x10, x2
   31700:	540003a3 	b.cc	31774 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x544>  // b.lo, b.ul, b.last
   31704:	140000dd 	b	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>
   31708:	d503201f 	nop
   3170c:	d503201f 	nop
   31710:	6f00e405 	movi	v5.2d, #0x0
   31714:	6f00e410 	movi	v16.2d, #0x0
   31718:	6f00e413 	movi	v19.2d, #0x0
   3171c:	6f00e416 	movi	v22.2d, #0x0
   31720:	6f00e419 	movi	v25.2d, #0x0
   31724:	6f00e41c 	movi	v28.2d, #0x0
   31728:	6f00e401 	movi	v1.2d, #0x0
   3172c:	6f00e404 	movi	v4.2d, #0x0
   31730:	6f00e407 	movi	v7.2d, #0x0
   31734:	6f00e412 	movi	v18.2d, #0x0
   31738:	6f00e415 	movi	v21.2d, #0x0
   3173c:	6f00e418 	movi	v24.2d, #0x0
   31740:	6f00e41b 	movi	v27.2d, #0x0
   31744:	6f00e41e 	movi	v30.2d, #0x0
   31748:	6f00e403 	movi	v3.2d, #0x0
   3174c:	6f00e406 	movi	v6.2d, #0x0
   31750:	6f00e411 	movi	v17.2d, #0x0
   31754:	6f00e414 	movi	v20.2d, #0x0
   31758:	6f00e417 	movi	v23.2d, #0x0
   3175c:	6f00e41a 	movi	v26.2d, #0x0
   31760:	6f00e41d 	movi	v29.2d, #0x0
   31764:	6f00e41f 	movi	v31.2d, #0x0
   31768:	8b0d010a 	add	x10, x8, x13
   3176c:	eb02015f 	cmp	x10, x2
   31770:	54001842 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   31774:	d37ef509 	lsl	x9, x8, #2
   31778:	f94077eb 	ldr	x11, [sp, #232]
   3177c:	eb0b019f 	cmp	x12, x11
   31780:	54001880 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   31784:	3cea7828 	ldr	q8, [x1, x10, lsl #4]
   31788:	8b09106b 	add	x11, x3, x9, lsl #4
   3178c:	3d800168 	str	q8, [x11]
   31790:	b27f012a 	orr	x10, x9, #0x2
   31794:	f94073ee 	ldr	x14, [sp, #224]
   31798:	eb0e019f 	cmp	x12, x14
   3179c:	54001840 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   317a0:	3caa787e 	str	q30, [x3, x10, lsl #4]
   317a4:	b2400529 	orr	x9, x9, #0x3
   317a8:	f9406fea 	ldr	x10, [sp, #216]
   317ac:	eb0a019f 	cmp	x12, x10
   317b0:	3d80057f 	str	q31, [x11, #16]
   317b4:	54001820 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   317b8:	3ca9787c 	str	q28, [x3, x9, lsl #4]
   317bc:	b2400109 	orr	x9, x8, #0x1
   317c0:	8b0d012a 	add	x10, x9, x13
   317c4:	eb02015f 	cmp	x10, x2
   317c8:	54001582 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   317cc:	d37ef529 	lsl	x9, x9, #2
   317d0:	f9406beb 	ldr	x11, [sp, #208]
   317d4:	eb0b019f 	cmp	x12, x11
   317d8:	540015c0 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   317dc:	3cea783c 	ldr	q28, [x1, x10, lsl #4]
   317e0:	8b09106b 	add	x11, x3, x9, lsl #4
   317e4:	3d80017c 	str	q28, [x11]
   317e8:	b27f012a 	orr	x10, x9, #0x2
   317ec:	f94067ee 	ldr	x14, [sp, #200]
   317f0:	eb0e019f 	cmp	x12, x14
   317f4:	54001580 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   317f8:	3caa787b 	str	q27, [x3, x10, lsl #4]
   317fc:	b2400529 	orr	x9, x9, #0x3
   31800:	f94063ea 	ldr	x10, [sp, #192]
   31804:	eb0a019f 	cmp	x12, x10
   31808:	3d80057d 	str	q29, [x11, #16]
   3180c:	54001560 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   31810:	3ca97879 	str	q25, [x3, x9, lsl #4]
   31814:	b27f0109 	orr	x9, x8, #0x2
   31818:	8b0d012a 	add	x10, x9, x13
   3181c:	eb02015f 	cmp	x10, x2
   31820:	540012c2 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   31824:	d37ef529 	lsl	x9, x9, #2
   31828:	f9405feb 	ldr	x11, [sp, #184]
   3182c:	eb0b019f 	cmp	x12, x11
   31830:	54001300 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   31834:	3cea7839 	ldr	q25, [x1, x10, lsl #4]
   31838:	8b09106b 	add	x11, x3, x9, lsl #4
   3183c:	3d800179 	str	q25, [x11]
   31840:	b27f012a 	orr	x10, x9, #0x2
   31844:	f9405bee 	ldr	x14, [sp, #176]
   31848:	eb0e019f 	cmp	x12, x14
   3184c:	540012c0 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   31850:	3caa7878 	str	q24, [x3, x10, lsl #4]
   31854:	b2400529 	orr	x9, x9, #0x3
   31858:	f94057ea 	ldr	x10, [sp, #168]
   3185c:	eb0a019f 	cmp	x12, x10
   31860:	3d80057a 	str	q26, [x11, #16]
   31864:	540012a0 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   31868:	3ca97876 	str	q22, [x3, x9, lsl #4]
   3186c:	b2400509 	orr	x9, x8, #0x3
   31870:	8b0d012a 	add	x10, x9, x13
   31874:	eb02015f 	cmp	x10, x2
   31878:	54001002 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   3187c:	d37ef529 	lsl	x9, x9, #2
   31880:	f94053eb 	ldr	x11, [sp, #160]
   31884:	eb0b019f 	cmp	x12, x11
   31888:	54001040 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   3188c:	3cea7836 	ldr	q22, [x1, x10, lsl #4]
   31890:	8b09106b 	add	x11, x3, x9, lsl #4
   31894:	3d800176 	str	q22, [x11]
   31898:	b27f012a 	orr	x10, x9, #0x2
   3189c:	f9404fee 	ldr	x14, [sp, #152]
   318a0:	eb0e019f 	cmp	x12, x14
   318a4:	54001000 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   318a8:	3caa7875 	str	q21, [x3, x10, lsl #4]
   318ac:	b2400529 	orr	x9, x9, #0x3
   318b0:	f9404bea 	ldr	x10, [sp, #144]
   318b4:	eb0a019f 	cmp	x12, x10
   318b8:	3d800577 	str	q23, [x11, #16]
   318bc:	54000fe0 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   318c0:	3ca97873 	str	q19, [x3, x9, lsl #4]
   318c4:	b27e0109 	orr	x9, x8, #0x4
   318c8:	8b0d012a 	add	x10, x9, x13
   318cc:	eb02015f 	cmp	x10, x2
   318d0:	54000d42 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   318d4:	d37ef529 	lsl	x9, x9, #2
   318d8:	f94047eb 	ldr	x11, [sp, #136]
   318dc:	eb0b019f 	cmp	x12, x11
   318e0:	54000d80 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   318e4:	3cea7833 	ldr	q19, [x1, x10, lsl #4]
   318e8:	8b09106b 	add	x11, x3, x9, lsl #4
   318ec:	3d800173 	str	q19, [x11]
   318f0:	b27f012a 	orr	x10, x9, #0x2
   318f4:	f94043ee 	ldr	x14, [sp, #128]
   318f8:	eb0e019f 	cmp	x12, x14
   318fc:	54000d40 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   31900:	3caa7872 	str	q18, [x3, x10, lsl #4]
   31904:	b2400529 	orr	x9, x9, #0x3
   31908:	f9403fea 	ldr	x10, [sp, #120]
   3190c:	eb0a019f 	cmp	x12, x10
   31910:	3d800574 	str	q20, [x11, #16]
   31914:	54000d20 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   31918:	3ca97870 	str	q16, [x3, x9, lsl #4]
   3191c:	528000a9 	mov	w9, #0x5                   	// #5
   31920:	aa090109 	orr	x9, x8, x9
   31924:	8b0d012a 	add	x10, x9, x13
   31928:	eb02015f 	cmp	x10, x2
   3192c:	54000a62 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   31930:	d37ef529 	lsl	x9, x9, #2
   31934:	f9403beb 	ldr	x11, [sp, #112]
   31938:	eb0b019f 	cmp	x12, x11
   3193c:	54000aa0 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   31940:	3cea7830 	ldr	q16, [x1, x10, lsl #4]
   31944:	8b09106b 	add	x11, x3, x9, lsl #4
   31948:	3d800170 	str	q16, [x11]
   3194c:	b27f012a 	orr	x10, x9, #0x2
   31950:	f94037ee 	ldr	x14, [sp, #104]
   31954:	eb0e019f 	cmp	x12, x14
   31958:	54000a60 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   3195c:	3caa7867 	str	q7, [x3, x10, lsl #4]
   31960:	b2400529 	orr	x9, x9, #0x3
   31964:	f94033ea 	ldr	x10, [sp, #96]
   31968:	eb0a019f 	cmp	x12, x10
   3196c:	3d800571 	str	q17, [x11, #16]
   31970:	54000a40 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   31974:	3ca97865 	str	q5, [x3, x9, lsl #4]
   31978:	b27f0509 	orr	x9, x8, #0x6
   3197c:	8b0d012a 	add	x10, x9, x13
   31980:	eb02015f 	cmp	x10, x2
   31984:	540007a2 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   31988:	d37ef529 	lsl	x9, x9, #2
   3198c:	f9402feb 	ldr	x11, [sp, #88]
   31990:	eb0b019f 	cmp	x12, x11
   31994:	540007e0 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   31998:	3cea7825 	ldr	q5, [x1, x10, lsl #4]
   3199c:	8b09106b 	add	x11, x3, x9, lsl #4
   319a0:	3d800165 	str	q5, [x11]
   319a4:	b27f012a 	orr	x10, x9, #0x2
   319a8:	f9402bee 	ldr	x14, [sp, #80]
   319ac:	eb0e019f 	cmp	x12, x14
   319b0:	540007a0 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   319b4:	3caa7864 	str	q4, [x3, x10, lsl #4]
   319b8:	b2400529 	orr	x9, x9, #0x3
   319bc:	f94027ea 	ldr	x10, [sp, #72]
   319c0:	eb0a019f 	cmp	x12, x10
   319c4:	3d800566 	str	q6, [x11, #16]
   319c8:	54000780 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   319cc:	3ca97862 	str	q2, [x3, x9, lsl #4]
   319d0:	b2400908 	orr	x8, x8, #0x7
   319d4:	8b0d010a 	add	x10, x8, x13
   319d8:	eb02015f 	cmp	x10, x2
   319dc:	540004e2 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x848>  // b.hs, b.nlast
   319e0:	d37ef509 	lsl	x9, x8, #2
   319e4:	f94023e8 	ldr	x8, [sp, #64]
   319e8:	eb08019f 	cmp	x12, x8
   319ec:	54000520 	b.eq	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x860>  // b.none
   319f0:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   319f4:	8b091068 	add	x8, x3, x9, lsl #4
   319f8:	3d800102 	str	q2, [x8]
   319fc:	b27f012a 	orr	x10, x9, #0x2
   31a00:	f9401feb 	ldr	x11, [sp, #56]
   31a04:	eb0b019f 	cmp	x12, x11
   31a08:	540004e0 	b.eq	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x874>  // b.none
   31a0c:	3caa7861 	str	q1, [x3, x10, lsl #4]
   31a10:	b2400529 	orr	x9, x9, #0x3
   31a14:	f9401bea 	ldr	x10, [sp, #48]
   31a18:	eb0a019f 	cmp	x12, x10
   31a1c:	3d800503 	str	q3, [x8, #16]
   31a20:	540004c0 	b.eq	31ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x888>  // b.none
   31a24:	9100200a 	add	x10, x0, #0x8
   31a28:	9100058c 	add	x12, x12, #0x1
   31a2c:	3ca97860 	str	q0, [x3, x9, lsl #4]
   31a30:	9102035a 	add	x26, x26, #0x80
   31a34:	91002294 	add	x20, x20, #0x8
   31a38:	910202f7 	add	x23, x23, #0x80
   31a3c:	91002318 	add	x24, x24, #0x8
   31a40:	f9407fe8 	ldr	x8, [sp, #248]
   31a44:	eb08015f 	cmp	x10, x8
   31a48:	aa0003e8 	mov	x8, x0
   31a4c:	54ffd129 	b.ls	31470 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x240>  // b.plast
   31a50:	17fffe0c 	b	31280 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5slideKj8_Kb1_EB5_+0x50>
   31a54:	d503201f 	nop
   31a58:	10381fc3 	adr	x3, a1e50 <__frame_dummy_init_array_entry+0x68>
   31a5c:	aa0203e1 	mov	x1, x2
   31a60:	94016657 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   31a64:	d503201f 	nop
   31a68:	10381e83 	adr	x3, a1e38 <__frame_dummy_init_array_entry+0x50>
   31a6c:	aa0a03e0 	mov	x0, x10
   31a70:	aa0203e1 	mov	x1, x2
   31a74:	94016652 	bl	8b3bc <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   31a78:	d503201f 	nop
   31a7c:	10381ba8 	adr	x8, a1df0 <__frame_dummy_init_array_entry+0x8>
   31a80:	aa0a03e0 	mov	x0, x10
   31a84:	aa0203e1 	mov	x1, x2
   31a88:	aa0803e2 	mov	x2, x8
   31a8c:	940162dc 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31a90:	d503201f 	nop
   31a94:	10381ba2 	adr	x2, a1e08 <__frame_dummy_init_array_entry+0x20>
   31a98:	aa0903e0 	mov	x0, x9
   31a9c:	f94013e1 	ldr	x1, [sp, #32]
   31aa0:	940162d7 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31aa4:	d503201f 	nop
   31aa8:	10381bc2 	adr	x2, a1e20 <__frame_dummy_init_array_entry+0x38>
   31aac:	aa0a03e0 	mov	x0, x10
   31ab0:	f94013e1 	ldr	x1, [sp, #32]
   31ab4:	940162d2 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31ab8:	d503201f 	nop
   31abc:	10381d62 	adr	x2, a1e68 <__frame_dummy_init_array_entry+0x80>
   31ac0:	aa0903e0 	mov	x0, x9
   31ac4:	f94013e1 	ldr	x1, [sp, #32]
   31ac8:	940162cd 	bl	8a5fc <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:
