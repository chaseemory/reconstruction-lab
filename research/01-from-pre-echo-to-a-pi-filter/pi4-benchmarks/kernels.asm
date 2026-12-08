
interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002ee30 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_>:
   2ee30:	d100c3ff 	sub	sp, sp, #0x30
   2ee34:	a9027bfd 	stp	x29, x30, [sp, #32]
   2ee38:	910083fd 	add	x29, sp, #0x20
   2ee3c:	f940180b 	ldr	x11, [x0, #48]
   2ee40:	b400192b 	cbz	x11, 2f164 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x334>
   2ee44:	d100056d 	sub	x13, x11, #0x1
   2ee48:	f9401c0e 	ldr	x14, [x0, #56]
   2ee4c:	f940100f 	ldr	x15, [x0, #32]
   2ee50:	39410008 	ldrb	w8, [x0, #64]
   2ee54:	9acb088c 	udiv	x12, x4, x11
   2ee58:	36000888 	tbz	w8, #0, 2ef68 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x138>
   2ee5c:	eb04017f 	cmp	x11, x4
   2ee60:	54001368 	b.hi	2f0cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x29c>  // b.pmore
   2ee64:	aa1f03f0 	mov	x16, xzr
   2ee68:	d341fdd1 	lsr	x17, x14, #1
   2ee6c:	924005d2 	and	x18, x14, #0x3
   2ee70:	927ef5c5 	and	x5, x14, #0xfffffffffffffffc
   2ee74:	91008026 	add	x6, x1, #0x20
   2ee78:	52800029 	mov	w9, #0x1                   	// #1
   2ee7c:	d503201f 	nop
   2ee80:	aa0903e8 	mov	x8, x9
   2ee84:	b40000ee 	cbz	x14, 2eea0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x70>
   2ee88:	f10011df 	cmp	x14, #0x4
   2ee8c:	54000122 	b.cs	2eeb0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x80>  // b.hs, b.nlast
   2ee90:	aa1f03e9 	mov	x9, xzr
   2ee94:	6f00e400 	movi	v0.2d, #0x0
   2ee98:	14000017 	b	2eef4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0xc4>
   2ee9c:	d503201f 	nop
   2eea0:	6f00e400 	movi	v0.2d, #0x0
   2eea4:	1400001d 	b	2ef18 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0xe8>
   2eea8:	d503201f 	nop
   2eeac:	d503201f 	nop
   2eeb0:	aa1f03e9 	mov	x9, xzr
   2eeb4:	6f00e400 	movi	v0.2d, #0x0
   2eeb8:	aa0603ea 	mov	x10, x6
   2eebc:	910041e7 	add	x7, x15, #0x10
   2eec0:	6d7f08e1 	ldp	d1, d2, [x7, #-16]
   2eec4:	ad7f9143 	ldp	q3, q4, [x10, #-16]
   2eec8:	4fc11060 	fmla	v0.2d, v3.2d, v1.d[0]
   2eecc:	4fc21080 	fmla	v0.2d, v4.2d, v2.d[0]
   2eed0:	6cc208e1 	ldp	d1, d2, [x7], #32
   2eed4:	ad409143 	ldp	q3, q4, [x10, #16]
   2eed8:	4fc11060 	fmla	v0.2d, v3.2d, v1.d[0]
   2eedc:	91001129 	add	x9, x9, #0x4
   2eee0:	4fc21080 	fmla	v0.2d, v4.2d, v2.d[0]
   2eee4:	9101014a 	add	x10, x10, #0x40
   2eee8:	eb0900bf 	cmp	x5, x9
   2eeec:	54fffea1 	b.ne	2eec0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x90>  // b.any
   2eef0:	b4000152 	cbz	x18, 2ef18 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0xe8>
   2eef4:	8b08012a 	add	x10, x9, x8
   2eef8:	8b090de9 	add	x9, x15, x9, lsl #3
   2eefc:	924005c7 	and	x7, x14, #0x3
   2ef00:	fc408521 	ldr	d1, [x9], #8
   2ef04:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   2ef08:	4fc11040 	fmla	v0.2d, v2.2d, v1.d[0]
   2ef0c:	9100054a 	add	x10, x10, #0x1
   2ef10:	f10004e7 	subs	x7, x7, #0x1
   2ef14:	54ffff61 	b.ne	2ef00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0xd0>  // b.any
   2ef18:	8b10022a 	add	x10, x17, x16
   2ef1c:	eb02015f 	cmp	x10, x2
   2ef20:	540010c2 	b.cs	2f138 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x308>  // b.hs, b.nlast
   2ef24:	9b0b7e09 	mul	x9, x16, x11
   2ef28:	eb04013f 	cmp	x9, x4
   2ef2c:	54000fc2 	b.cs	2f124 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x2f4>  // b.hs, b.nlast
   2ef30:	8b0a102a 	add	x10, x1, x10, lsl #4
   2ef34:	3dc00141 	ldr	q1, [x10]
   2ef38:	8b09106a 	add	x10, x3, x9, lsl #4
   2ef3c:	3d800141 	str	q1, [x10]
   2ef40:	8b0901aa 	add	x10, x13, x9
   2ef44:	eb04015f 	cmp	x10, x4
   2ef48:	54000e42 	b.cs	2f110 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x2e0>  // b.hs, b.nlast
   2ef4c:	91000509 	add	x9, x8, #0x1
   2ef50:	3caa7860 	str	q0, [x3, x10, lsl #4]
   2ef54:	91000610 	add	x16, x16, #0x1
   2ef58:	910040c6 	add	x6, x6, #0x10
   2ef5c:	eb0c011f 	cmp	x8, x12
   2ef60:	54fff903 	b.cc	2ee80 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x50>  // b.lo, b.ul, b.last
   2ef64:	14000042 	b	2f06c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x23c>
   2ef68:	f9400808 	ldr	x8, [x0, #16]
   2ef6c:	b4000ac8 	cbz	x8, 2f0c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x294>
   2ef70:	eb04017f 	cmp	x11, x4
   2ef74:	54000ac8 	b.hi	2f0cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x29c>  // b.pmore
   2ef78:	aa1f03e9 	mov	x9, xzr
   2ef7c:	f9400410 	ldr	x16, [x0, #8]
   2ef80:	924005d1 	and	x17, x14, #0x3
   2ef84:	927ef5d2 	and	x18, x14, #0xfffffffffffffffc
   2ef88:	91008025 	add	x5, x1, #0x20
   2ef8c:	52800026 	mov	w6, #0x1                   	// #1
   2ef90:	aa0603e8 	mov	x8, x6
   2ef94:	b40000ee 	cbz	x14, 2efb0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x180>
   2ef98:	f10011df 	cmp	x14, #0x4
   2ef9c:	54000122 	b.cs	2efc0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x190>  // b.hs, b.nlast
   2efa0:	aa1f03ea 	mov	x10, xzr
   2efa4:	6f00e400 	movi	v0.2d, #0x0
   2efa8:	14000017 	b	2f004 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x1d4>
   2efac:	d503201f 	nop
   2efb0:	6f00e400 	movi	v0.2d, #0x0
   2efb4:	1400001d 	b	2f028 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x1f8>
   2efb8:	d503201f 	nop
   2efbc:	d503201f 	nop
   2efc0:	aa1f03ea 	mov	x10, xzr
   2efc4:	6f00e400 	movi	v0.2d, #0x0
   2efc8:	aa0503e6 	mov	x6, x5
   2efcc:	910041e7 	add	x7, x15, #0x10
   2efd0:	6d7f08e1 	ldp	d1, d2, [x7, #-16]
   2efd4:	ad7f90c3 	ldp	q3, q4, [x6, #-16]
   2efd8:	4fc11060 	fmla	v0.2d, v3.2d, v1.d[0]
   2efdc:	4fc21080 	fmla	v0.2d, v4.2d, v2.d[0]
   2efe0:	6cc208e1 	ldp	d1, d2, [x7], #32
   2efe4:	ad4090c3 	ldp	q3, q4, [x6, #16]
   2efe8:	4fc11060 	fmla	v0.2d, v3.2d, v1.d[0]
   2efec:	9100114a 	add	x10, x10, #0x4
   2eff0:	4fc21080 	fmla	v0.2d, v4.2d, v2.d[0]
   2eff4:	910100c6 	add	x6, x6, #0x40
   2eff8:	eb0a025f 	cmp	x18, x10
   2effc:	54fffea1 	b.ne	2efd0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x1a0>  // b.any
   2f000:	b4000151 	cbz	x17, 2f028 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x1f8>
   2f004:	8b080146 	add	x6, x10, x8
   2f008:	8b0a0dea 	add	x10, x15, x10, lsl #3
   2f00c:	924005c7 	and	x7, x14, #0x3
   2f010:	fc408541 	ldr	d1, [x10], #8
   2f014:	3ce67822 	ldr	q2, [x1, x6, lsl #4]
   2f018:	4fc11040 	fmla	v0.2d, v2.2d, v1.d[0]
   2f01c:	910004c6 	add	x6, x6, #0x1
   2f020:	f10004e7 	subs	x7, x7, #0x1
   2f024:	54ffff61 	b.ne	2f010 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x1e0>  // b.any
   2f028:	eb02013f 	cmp	x9, x2
   2f02c:	54000a62 	b.cs	2f178 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x348>  // b.hs, b.nlast
   2f030:	f9400a0a 	ldr	x10, [x16, #16]
   2f034:	b40008ea 	cbz	x10, 2f150 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x320>
   2f038:	9b0b352a 	madd	x10, x9, x11, x13
   2f03c:	eb04015f 	cmp	x10, x4
   2f040:	54000682 	b.cs	2f110 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x2e0>  // b.hs, b.nlast
   2f044:	f9400606 	ldr	x6, [x16, #8]
   2f048:	3ce97821 	ldr	q1, [x1, x9, lsl #4]
   2f04c:	fd4000c2 	ldr	d2, [x6]
   2f050:	4fc21020 	fmla	v0.2d, v1.2d, v2.d[0]
   2f054:	91000506 	add	x6, x8, #0x1
   2f058:	3caa7860 	str	q0, [x3, x10, lsl #4]
   2f05c:	91000529 	add	x9, x9, #0x1
   2f060:	910040a5 	add	x5, x5, #0x10
   2f064:	eb0c011f 	cmp	x8, x12
   2f068:	54fff943 	b.cc	2ef90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x160>  // b.lo, b.ul, b.last
   2f06c:	eb0c011f 	cmp	x8, x12
   2f070:	54000342 	b.cs	2f0d8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x2a8>  // b.hs, b.nlast
   2f074:	eb080049 	subs	x9, x2, x8
   2f078:	54000363 	b.cc	2f0e4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x2b4>  // b.lo, b.ul, b.last
   2f07c:	9b0b7d0a 	mul	x10, x8, x11
   2f080:	eb0a0086 	subs	x6, x4, x10
   2f084:	540003a3 	b.cc	2f0f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x2c8>  // b.lo, b.ul, b.last
   2f088:	8b081028 	add	x8, x1, x8, lsl #4
   2f08c:	8b0a1065 	add	x5, x3, x10, lsl #4
   2f090:	d503201f 	nop
   2f094:	50ee95c1 	adr	x1, c34e <GCC_except_table0+0x1892>
   2f098:	5280004a 	mov	w10, #0x2                   	// #2
   2f09c:	a9007feb 	stp	x11, xzr, [sp]
   2f0a0:	f9000bea 	str	x10, [sp, #16]
   2f0a4:	528000c2 	mov	w2, #0x6                   	// #6
   2f0a8:	aa0803e3 	mov	x3, x8
   2f0ac:	aa0903e4 	mov	x4, x9
   2f0b0:	aa1f03e7 	mov	x7, xzr
   2f0b4:	94004b33 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   2f0b8:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2f0bc:	9100c3ff 	add	sp, sp, #0x30
   2f0c0:	d65f03c0 	ret
   2f0c4:	eb04017f 	cmp	x11, x4
   2f0c8:	54000549 	b.ls	2f170 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x340>  // b.plast
   2f0cc:	aa1f03e8 	mov	x8, xzr
   2f0d0:	eb0c03ff 	cmp	xzr, x12
   2f0d4:	54fffd03 	b.cc	2f074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x244>  // b.lo, b.ul, b.last
   2f0d8:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2f0dc:	9100c3ff 	add	sp, sp, #0x30
   2f0e0:	d65f03c0 	ret
   2f0e4:	d503201f 	nop
   2f0e8:	10371ec3 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   2f0ec:	aa0803e0 	mov	x0, x8
   2f0f0:	aa0203e1 	mov	x1, x2
   2f0f4:	94015e61 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2f0f8:	d503201f 	nop
   2f0fc:	10371d63 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   2f100:	aa0a03e0 	mov	x0, x10
   2f104:	aa0403e1 	mov	x1, x4
   2f108:	aa0403e2 	mov	x2, x4
   2f10c:	94015e5b 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2f110:	d503201f 	nop
   2f114:	103721e2 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   2f118:	aa0a03e0 	mov	x0, x10
   2f11c:	aa0403e1 	mov	x1, x4
   2f120:	94015ae6 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f124:	d503201f 	nop
   2f128:	10372082 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   2f12c:	aa0903e0 	mov	x0, x9
   2f130:	aa0403e1 	mov	x1, x4
   2f134:	94015ae1 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f138:	d503201f 	nop
   2f13c:	10371f28 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   2f140:	aa0a03e0 	mov	x0, x10
   2f144:	aa0203e1 	mov	x1, x2
   2f148:	aa0803e2 	mov	x2, x8
   2f14c:	94015adb 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f150:	d503201f 	nop
   2f154:	10371da2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   2f158:	aa1f03e0 	mov	x0, xzr
   2f15c:	aa1f03e1 	mov	x1, xzr
   2f160:	94015ad6 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f164:	d503201f 	nop
   2f168:	10371940 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   2f16c:	94015ef3 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>
   2f170:	b5000102 	cbnz	x2, 2f190 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_KBT_EB5_+0x360>
   2f174:	aa1f03e9 	mov	x9, xzr
   2f178:	d503201f 	nop
   2f17c:	10371ae8 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   2f180:	aa0903e0 	mov	x0, x9
   2f184:	aa0203e1 	mov	x1, x2
   2f188:	aa0803e2 	mov	x2, x8
   2f18c:	94015acb 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f190:	d503201f 	nop
   2f194:	10371ae2 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   2f198:	aa1f03e0 	mov	x0, xzr
   2f19c:	aa1f03e1 	mov	x1, xzr
   2f1a0:	94015ac6 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002f1b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_>:
   2f1b0:	d10103ff 	sub	sp, sp, #0x40
   2f1b4:	a9027bfd 	stp	x29, x30, [sp, #32]
   2f1b8:	f9001bf3 	str	x19, [sp, #48]
   2f1bc:	910083fd 	add	x29, sp, #0x20
   2f1c0:	f940180b 	ldr	x11, [x0, #48]
   2f1c4:	b4001c8b 	cbz	x11, 2f554 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x3a4>
   2f1c8:	f9401c0d 	ldr	x13, [x0, #56]
   2f1cc:	d100096e 	sub	x14, x11, #0x2
   2f1d0:	f940100f 	ldr	x15, [x0, #32]
   2f1d4:	39410008 	ldrb	w8, [x0, #64]
   2f1d8:	9acb088c 	udiv	x12, x4, x11
   2f1dc:	36000a28 	tbz	w8, #0, 2f320 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x170>
   2f1e0:	d341fdb0 	lsr	x16, x13, #1
   2f1e4:	eb100048 	subs	x8, x2, x16
   2f1e8:	9a8833e8 	csel	x8, xzr, x8, cc	// cc = lo, ul, last
   2f1ec:	eb04017f 	cmp	x11, x4
   2f1f0:	54001648 	b.hi	2f4b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x308>  // b.pmore
   2f1f4:	aa1f03f1 	mov	x17, xzr
   2f1f8:	91000512 	add	x18, x8, #0x1
   2f1fc:	924005a5 	and	x5, x13, #0x3
   2f200:	927ef5a6 	and	x6, x13, #0xfffffffffffffffc
   2f204:	91008027 	add	x7, x1, #0x20
   2f208:	5280002a 	mov	w10, #0x1                   	// #1
   2f20c:	d503201f 	nop
   2f210:	aa0a03e8 	mov	x8, x10
   2f214:	b40000ed 	cbz	x13, 2f230 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x80>
   2f218:	f10011bf 	cmp	x13, #0x4
   2f21c:	54000122 	b.cs	2f240 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x90>  // b.hs, b.nlast
   2f220:	aa1f03e9 	mov	x9, xzr
   2f224:	6f00e400 	movi	v0.2d, #0x0
   2f228:	6f00e401 	movi	v1.2d, #0x0
   2f22c:	1400001b 	b	2f298 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0xe8>
   2f230:	6f00e400 	movi	v0.2d, #0x0
   2f234:	6f00e401 	movi	v1.2d, #0x0
   2f238:	14000022 	b	2f2c0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x110>
   2f23c:	d503201f 	nop
   2f240:	aa1f03e9 	mov	x9, xzr
   2f244:	6f00e400 	movi	v0.2d, #0x0
   2f248:	aa0703ea 	mov	x10, x7
   2f24c:	910081f3 	add	x19, x15, #0x20
   2f250:	6f00e401 	movi	v1.2d, #0x0
   2f254:	ad7f0e62 	ldp	q2, q3, [x19, #-32]
   2f258:	ad7f9544 	ldp	q4, q5, [x10, #-16]
   2f25c:	4fc21081 	fmla	v1.2d, v4.2d, v2.d[0]
   2f260:	4fc21880 	fmla	v0.2d, v4.2d, v2.d[1]
   2f264:	4fc310a1 	fmla	v1.2d, v5.2d, v3.d[0]
   2f268:	4fc318a0 	fmla	v0.2d, v5.2d, v3.d[1]
   2f26c:	acc20e62 	ldp	q2, q3, [x19], #64
   2f270:	ad409544 	ldp	q4, q5, [x10, #16]
   2f274:	4fc21081 	fmla	v1.2d, v4.2d, v2.d[0]
   2f278:	4fc21880 	fmla	v0.2d, v4.2d, v2.d[1]
   2f27c:	91001129 	add	x9, x9, #0x4
   2f280:	4fc310a1 	fmla	v1.2d, v5.2d, v3.d[0]
   2f284:	4fc318a0 	fmla	v0.2d, v5.2d, v3.d[1]
   2f288:	9101014a 	add	x10, x10, #0x40
   2f28c:	eb0900df 	cmp	x6, x9
   2f290:	54fffe21 	b.ne	2f254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0xa4>  // b.any
   2f294:	b4000165 	cbz	x5, 2f2c0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x110>
   2f298:	8b08012a 	add	x10, x9, x8
   2f29c:	8b0911e9 	add	x9, x15, x9, lsl #4
   2f2a0:	924005b3 	and	x19, x13, #0x3
   2f2a4:	3cc10522 	ldr	q2, [x9], #16
   2f2a8:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   2f2ac:	4fc21061 	fmla	v1.2d, v3.2d, v2.d[0]
   2f2b0:	4fc21860 	fmla	v0.2d, v3.2d, v2.d[1]
   2f2b4:	9100054a 	add	x10, x10, #0x1
   2f2b8:	f1000673 	subs	x19, x19, #0x1
   2f2bc:	54ffff41 	b.ne	2f2a4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0xf4>  // b.any
   2f2c0:	8b11020a 	add	x10, x16, x17
   2f2c4:	eb12011f 	cmp	x8, x18
   2f2c8:	54001260 	b.eq	2f514 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x364>  // b.none
   2f2cc:	9b0b7e29 	mul	x9, x17, x11
   2f2d0:	eb04013f 	cmp	x9, x4
   2f2d4:	540012c2 	b.cs	2f52c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x37c>  // b.hs, b.nlast
   2f2d8:	8b0a102a 	add	x10, x1, x10, lsl #4
   2f2dc:	3dc00142 	ldr	q2, [x10]
   2f2e0:	8b09106a 	add	x10, x3, x9, lsl #4
   2f2e4:	3d800142 	str	q2, [x10]
   2f2e8:	8b0901c9 	add	x9, x14, x9
   2f2ec:	eb04013f 	cmp	x9, x4
   2f2f0:	54001082 	b.cs	2f500 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x350>  // b.hs, b.nlast
   2f2f4:	3ca97861 	str	q1, [x3, x9, lsl #4]
   2f2f8:	91000529 	add	x9, x9, #0x1
   2f2fc:	eb04013f 	cmp	x9, x4
   2f300:	54001002 	b.cs	2f500 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x350>  // b.hs, b.nlast
   2f304:	9100050a 	add	x10, x8, #0x1
   2f308:	3ca97860 	str	q0, [x3, x9, lsl #4]
   2f30c:	91000631 	add	x17, x17, #0x1
   2f310:	910040e7 	add	x7, x7, #0x10
   2f314:	eb0c011f 	cmp	x8, x12
   2f318:	54fff7c3 	b.cc	2f210 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x60>  // b.lo, b.ul, b.last
   2f31c:	1400004e 	b	2f454 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x2a4>
   2f320:	f9400808 	ldr	x8, [x0, #16]
   2f324:	b4000c68 	cbz	x8, 2f4b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x300>
   2f328:	eb04017f 	cmp	x11, x4
   2f32c:	54000c68 	b.hi	2f4b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x308>  // b.pmore
   2f330:	aa1f03ea 	mov	x10, xzr
   2f334:	91000450 	add	x16, x2, #0x1
   2f338:	f9400411 	ldr	x17, [x0, #8]
   2f33c:	924005b2 	and	x18, x13, #0x3
   2f340:	927ef5a5 	and	x5, x13, #0xfffffffffffffffc
   2f344:	91008026 	add	x6, x1, #0x20
   2f348:	52800027 	mov	w7, #0x1                   	// #1
   2f34c:	d503201f 	nop
   2f350:	aa0703e8 	mov	x8, x7
   2f354:	b40000ed 	cbz	x13, 2f370 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x1c0>
   2f358:	f10011bf 	cmp	x13, #0x4
   2f35c:	54000122 	b.cs	2f380 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x1d0>  // b.hs, b.nlast
   2f360:	aa1f03e9 	mov	x9, xzr
   2f364:	6f00e400 	movi	v0.2d, #0x0
   2f368:	6f00e401 	movi	v1.2d, #0x0
   2f36c:	1400001b 	b	2f3d8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x228>
   2f370:	6f00e400 	movi	v0.2d, #0x0
   2f374:	6f00e401 	movi	v1.2d, #0x0
   2f378:	14000022 	b	2f400 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x250>
   2f37c:	d503201f 	nop
   2f380:	aa1f03e9 	mov	x9, xzr
   2f384:	6f00e400 	movi	v0.2d, #0x0
   2f388:	aa0603e7 	mov	x7, x6
   2f38c:	910081f3 	add	x19, x15, #0x20
   2f390:	6f00e401 	movi	v1.2d, #0x0
   2f394:	ad7f0e62 	ldp	q2, q3, [x19, #-32]
   2f398:	ad7f94e4 	ldp	q4, q5, [x7, #-16]
   2f39c:	4fc21081 	fmla	v1.2d, v4.2d, v2.d[0]
   2f3a0:	4fc21880 	fmla	v0.2d, v4.2d, v2.d[1]
   2f3a4:	4fc310a1 	fmla	v1.2d, v5.2d, v3.d[0]
   2f3a8:	4fc318a0 	fmla	v0.2d, v5.2d, v3.d[1]
   2f3ac:	acc20e62 	ldp	q2, q3, [x19], #64
   2f3b0:	ad4094e4 	ldp	q4, q5, [x7, #16]
   2f3b4:	4fc21081 	fmla	v1.2d, v4.2d, v2.d[0]
   2f3b8:	4fc21880 	fmla	v0.2d, v4.2d, v2.d[1]
   2f3bc:	91001129 	add	x9, x9, #0x4
   2f3c0:	4fc310a1 	fmla	v1.2d, v5.2d, v3.d[0]
   2f3c4:	4fc318a0 	fmla	v0.2d, v5.2d, v3.d[1]
   2f3c8:	910100e7 	add	x7, x7, #0x40
   2f3cc:	eb0900bf 	cmp	x5, x9
   2f3d0:	54fffe21 	b.ne	2f394 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x1e4>  // b.any
   2f3d4:	b4000172 	cbz	x18, 2f400 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x250>
   2f3d8:	8b080127 	add	x7, x9, x8
   2f3dc:	8b0911e9 	add	x9, x15, x9, lsl #4
   2f3e0:	924005b3 	and	x19, x13, #0x3
   2f3e4:	3cc10522 	ldr	q2, [x9], #16
   2f3e8:	3ce77823 	ldr	q3, [x1, x7, lsl #4]
   2f3ec:	4fc21061 	fmla	v1.2d, v3.2d, v2.d[0]
   2f3f0:	4fc21860 	fmla	v0.2d, v3.2d, v2.d[1]
   2f3f4:	910004e7 	add	x7, x7, #0x1
   2f3f8:	f1000673 	subs	x19, x19, #0x1
   2f3fc:	54ffff41 	b.ne	2f3e4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x234>  // b.any
   2f400:	eb10011f 	cmp	x8, x16
   2f404:	54000b20 	b.eq	2f568 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x3b8>  // b.none
   2f408:	f9400a29 	ldr	x9, [x17, #16]
   2f40c:	b40009a9 	cbz	x9, 2f540 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x390>
   2f410:	9b0b3949 	madd	x9, x10, x11, x14
   2f414:	eb04013f 	cmp	x9, x4
   2f418:	54000742 	b.cs	2f500 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x350>  // b.hs, b.nlast
   2f41c:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   2f420:	f9400627 	ldr	x7, [x17, #8]
   2f424:	fd4000e3 	ldr	d3, [x7]
   2f428:	4fc31041 	fmla	v1.2d, v2.2d, v3.d[0]
   2f42c:	3ca97861 	str	q1, [x3, x9, lsl #4]
   2f430:	91000529 	add	x9, x9, #0x1
   2f434:	eb04013f 	cmp	x9, x4
   2f438:	54000642 	b.cs	2f500 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x350>  // b.hs, b.nlast
   2f43c:	91000507 	add	x7, x8, #0x1
   2f440:	3ca97860 	str	q0, [x3, x9, lsl #4]
   2f444:	9100054a 	add	x10, x10, #0x1
   2f448:	910040c6 	add	x6, x6, #0x10
   2f44c:	eb0c011f 	cmp	x8, x12
   2f450:	54fff803 	b.cc	2f350 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x1a0>  // b.lo, b.ul, b.last
   2f454:	eb0c011f 	cmp	x8, x12
   2f458:	54000362 	b.cs	2f4c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x314>  // b.hs, b.nlast
   2f45c:	eb080049 	subs	x9, x2, x8
   2f460:	540003a3 	b.cc	2f4d4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x324>  // b.lo, b.ul, b.last
   2f464:	9b0b7d0a 	mul	x10, x8, x11
   2f468:	eb0a0086 	subs	x6, x4, x10
   2f46c:	540003e3 	b.cc	2f4e8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x338>  // b.lo, b.ul, b.last
   2f470:	8b081028 	add	x8, x1, x8, lsl #4
   2f474:	8b0a1065 	add	x5, x3, x10, lsl #4
   2f478:	d503201f 	nop
   2f47c:	50ee7681 	adr	x1, c34e <GCC_except_table0+0x1892>
   2f480:	5280004a 	mov	w10, #0x2                   	// #2
   2f484:	a9007feb 	stp	x11, xzr, [sp]
   2f488:	f9000bea 	str	x10, [sp, #16]
   2f48c:	528000c2 	mov	w2, #0x6                   	// #6
   2f490:	aa0803e3 	mov	x3, x8
   2f494:	aa0903e4 	mov	x4, x9
   2f498:	aa1f03e7 	mov	x7, xzr
   2f49c:	94004a39 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   2f4a0:	f9401bf3 	ldr	x19, [sp, #48]
   2f4a4:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2f4a8:	910103ff 	add	sp, sp, #0x40
   2f4ac:	d65f03c0 	ret
   2f4b0:	eb04017f 	cmp	x11, x4
   2f4b4:	54000569 	b.ls	2f560 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x3b0>  // b.plast
   2f4b8:	aa1f03e8 	mov	x8, xzr
   2f4bc:	eb0c03ff 	cmp	xzr, x12
   2f4c0:	54fffce3 	b.cc	2f45c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x2ac>  // b.lo, b.ul, b.last
   2f4c4:	f9401bf3 	ldr	x19, [sp, #48]
   2f4c8:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2f4cc:	910103ff 	add	sp, sp, #0x40
   2f4d0:	d65f03c0 	ret
   2f4d4:	d503201f 	nop
   2f4d8:	1036ff43 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   2f4dc:	aa0803e0 	mov	x0, x8
   2f4e0:	aa0203e1 	mov	x1, x2
   2f4e4:	94015d65 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2f4e8:	d503201f 	nop
   2f4ec:	1036fde3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   2f4f0:	aa0a03e0 	mov	x0, x10
   2f4f4:	aa0403e1 	mov	x1, x4
   2f4f8:	aa0403e2 	mov	x2, x4
   2f4fc:	94015d5f 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2f500:	d503201f 	nop
   2f504:	10370262 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   2f508:	aa0903e0 	mov	x0, x9
   2f50c:	aa0403e1 	mov	x1, x4
   2f510:	940159ea 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f514:	d503201f 	nop
   2f518:	10370048 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   2f51c:	aa0a03e0 	mov	x0, x10
   2f520:	aa0203e1 	mov	x1, x2
   2f524:	aa0803e2 	mov	x2, x8
   2f528:	940159e4 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f52c:	d503201f 	nop
   2f530:	10370042 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   2f534:	aa0903e0 	mov	x0, x9
   2f538:	aa0403e1 	mov	x1, x4
   2f53c:	940159df 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f540:	d503201f 	nop
   2f544:	1036fe22 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   2f548:	aa1f03e0 	mov	x0, xzr
   2f54c:	aa1f03e1 	mov	x1, xzr
   2f550:	940159da 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f554:	d503201f 	nop
   2f558:	1036f9c0 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   2f55c:	94015df7 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>
   2f560:	aa0201a8 	orr	x8, x13, x2
   2f564:	b50000e8 	cbnz	x8, 2f580 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj2_EB5_+0x3d0>
   2f568:	d503201f 	nop
   2f56c:	1036fb68 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   2f570:	aa0203e0 	mov	x0, x2
   2f574:	aa0203e1 	mov	x1, x2
   2f578:	aa0803e2 	mov	x2, x8
   2f57c:	940159cf 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f580:	d503201f 	nop
   2f584:	1036fb62 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   2f588:	aa1f03e0 	mov	x0, xzr
   2f58c:	aa1f03e1 	mov	x1, xzr
   2f590:	940159ca 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002f5a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_>:
   2f5a0:	d10143ff 	sub	sp, sp, #0x50
   2f5a4:	a9027bfd 	stp	x29, x30, [sp, #32]
   2f5a8:	f9001bf5 	str	x21, [sp, #48]
   2f5ac:	a9044ff4 	stp	x20, x19, [sp, #64]
   2f5b0:	910083fd 	add	x29, sp, #0x20
   2f5b4:	f940180d 	ldr	x13, [x0, #48]
   2f5b8:	b400176d 	cbz	x13, 2f8a4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x304>
   2f5bc:	eb0401bf 	cmp	x13, x4
   2f5c0:	9acd088e 	udiv	x14, x4, x13
   2f5c4:	54000069 	b.ls	2f5d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x30>  // b.plast
   2f5c8:	aa1f03e9 	mov	x9, xzr
   2f5cc:	14000067 	b	2f768 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x1c8>
   2f5d0:	aa1f03e8 	mov	x8, xzr
   2f5d4:	f9401c0f 	ldr	x15, [x0, #56]
   2f5d8:	f9401010 	ldr	x16, [x0, #32]
   2f5dc:	39410011 	ldrb	w17, [x0, #64]
   2f5e0:	d1000db2 	sub	x18, x13, #0x3
   2f5e4:	91008025 	add	x5, x1, #0x20
   2f5e8:	d341fde6 	lsr	x6, x15, #1
   2f5ec:	927ff9e7 	and	x7, x15, #0xfffffffffffffffe
   2f5f0:	a940cc14 	ldp	x20, x19, [x0, #8]
   2f5f4:	5280002b 	mov	w11, #0x1                   	// #1
   2f5f8:	52800315 	mov	w21, #0x18                  	// #24
   2f5fc:	d503201f 	nop
   2f600:	aa0b03e9 	mov	x9, x11
   2f604:	b400010f 	cbz	x15, 2f624 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x84>
   2f608:	f10005ff 	cmp	x15, #0x1
   2f60c:	54000141 	b.ne	2f634 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x94>  // b.any
   2f610:	aa1f03ea 	mov	x10, xzr
   2f614:	6f00e400 	movi	v0.2d, #0x0
   2f618:	6f00e401 	movi	v1.2d, #0x0
   2f61c:	6f00e402 	movi	v2.2d, #0x0
   2f620:	1400001d 	b	2f694 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0xf4>
   2f624:	6f00e400 	movi	v0.2d, #0x0
   2f628:	6f00e401 	movi	v1.2d, #0x0
   2f62c:	6f00e402 	movi	v2.2d, #0x0
   2f630:	14000022 	b	2f6b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x118>
   2f634:	aa1f03ea 	mov	x10, xzr
   2f638:	6f00e400 	movi	v0.2d, #0x0
   2f63c:	aa0503eb 	mov	x11, x5
   2f640:	9100620c 	add	x12, x16, #0x18
   2f644:	6f00e401 	movi	v1.2d, #0x0
   2f648:	6f00e402 	movi	v2.2d, #0x0
   2f64c:	d503201f 	nop
   2f650:	3cde8183 	ldur	q3, [x12, #-24]
   2f654:	ad7f9564 	ldp	q4, q5, [x11, #-16]
   2f658:	4fc31082 	fmla	v2.2d, v4.2d, v3.d[0]
   2f65c:	4fc31881 	fmla	v1.2d, v4.2d, v3.d[1]
   2f660:	fc5f8183 	ldur	d3, [x12, #-8]
   2f664:	4fc31080 	fmla	v0.2d, v4.2d, v3.d[0]
   2f668:	9100094a 	add	x10, x10, #0x2
   2f66c:	3dc00183 	ldr	q3, [x12]
   2f670:	fd400984 	ldr	d4, [x12, #16]
   2f674:	4fc310a2 	fmla	v2.2d, v5.2d, v3.d[0]
   2f678:	4fc318a1 	fmla	v1.2d, v5.2d, v3.d[1]
   2f67c:	4fc410a0 	fmla	v0.2d, v5.2d, v4.d[0]
   2f680:	9100c18c 	add	x12, x12, #0x30
   2f684:	9100816b 	add	x11, x11, #0x20
   2f688:	eb0a00ff 	cmp	x7, x10
   2f68c:	54fffe21 	b.ne	2f650 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0xb0>  // b.any
   2f690:	3600014f 	tbz	w15, #0, 2f6b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x118>
   2f694:	9100050b 	add	x11, x8, #0x1
   2f698:	9b15414c 	madd	x12, x10, x21, x16
   2f69c:	3dc00183 	ldr	q3, [x12]
   2f6a0:	8b0a016a 	add	x10, x11, x10
   2f6a4:	3cea7824 	ldr	q4, [x1, x10, lsl #4]
   2f6a8:	fd400985 	ldr	d5, [x12, #16]
   2f6ac:	4fc31082 	fmla	v2.2d, v4.2d, v3.d[0]
   2f6b0:	4fc31881 	fmla	v1.2d, v4.2d, v3.d[1]
   2f6b4:	4fc51080 	fmla	v0.2d, v4.2d, v5.d[0]
   2f6b8:	9b0d7d0b 	mul	x11, x8, x13
   2f6bc:	8b0b024a 	add	x10, x18, x11
   2f6c0:	34000231 	cbz	w17, 2f704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x164>
   2f6c4:	8b0800cc 	add	x12, x6, x8
   2f6c8:	eb02019f 	cmp	x12, x2
   2f6cc:	54000aa2 	b.cs	2f820 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x280>  // b.hs, b.nlast
   2f6d0:	eb04017f 	cmp	x11, x4
   2f6d4:	54000c82 	b.cs	2f864 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x2c4>  // b.hs, b.nlast
   2f6d8:	8b0c102c 	add	x12, x1, x12, lsl #4
   2f6dc:	3dc00183 	ldr	q3, [x12]
   2f6e0:	8b0b106b 	add	x11, x3, x11, lsl #4
   2f6e4:	3d800163 	str	q3, [x11]
   2f6e8:	eb04015f 	cmp	x10, x4
   2f6ec:	54000d22 	b.cs	2f890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x2f0>  // b.hs, b.nlast
   2f6f0:	3caa7862 	str	q2, [x3, x10, lsl #4]
   2f6f4:	9100054b 	add	x11, x10, #0x1
   2f6f8:	eb04017f 	cmp	x11, x4
   2f6fc:	54000223 	b.cc	2f740 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x1a0>  // b.lo, b.ul, b.last
   2f700:	14000042 	b	2f808 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x268>
   2f704:	eb02011f 	cmp	x8, x2
   2f708:	54000a22 	b.cs	2f84c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x2ac>  // b.hs, b.nlast
   2f70c:	b4000b73 	cbz	x19, 2f878 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x2d8>
   2f710:	f9400a8b 	ldr	x11, [x20, #16]
   2f714:	b400092b 	cbz	x11, 2f838 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x298>
   2f718:	eb04015f 	cmp	x10, x4
   2f71c:	54000ba2 	b.cs	2f890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x2f0>  // b.hs, b.nlast
   2f720:	3ce87823 	ldr	q3, [x1, x8, lsl #4]
   2f724:	f940068b 	ldr	x11, [x20, #8]
   2f728:	fd400164 	ldr	d4, [x11]
   2f72c:	4fc41062 	fmla	v2.2d, v3.2d, v4.d[0]
   2f730:	3caa7862 	str	q2, [x3, x10, lsl #4]
   2f734:	9100054b 	add	x11, x10, #0x1
   2f738:	eb04017f 	cmp	x11, x4
   2f73c:	54000a82 	b.cs	2f88c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x2ec>  // b.hs, b.nlast
   2f740:	3cab7861 	str	q1, [x3, x11, lsl #4]
   2f744:	9100094a 	add	x10, x10, #0x2
   2f748:	eb04015f 	cmp	x10, x4
   2f74c:	54000a22 	b.cs	2f890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x2f0>  // b.hs, b.nlast
   2f750:	9100052b 	add	x11, x9, #0x1
   2f754:	3caa7860 	str	q0, [x3, x10, lsl #4]
   2f758:	91000508 	add	x8, x8, #0x1
   2f75c:	910040a5 	add	x5, x5, #0x10
   2f760:	eb0e013f 	cmp	x9, x14
   2f764:	54fff4e3 	b.cc	2f600 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x60>  // b.lo, b.ul, b.last
   2f768:	eb0e013f 	cmp	x9, x14
   2f76c:	540002e2 	b.cs	2f7c8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x228>  // b.hs, b.nlast
   2f770:	eb090048 	subs	x8, x2, x9
   2f774:	54000343 	b.cc	2f7dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x23c>  // b.lo, b.ul, b.last
   2f778:	9b0d7d2a 	mul	x10, x9, x13
   2f77c:	eb0a0086 	subs	x6, x4, x10
   2f780:	54000383 	b.cc	2f7f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj3_EB5_+0x250>  // b.lo, b.ul, b.last
   2f784:	8b091029 	add	x9, x1, x9, lsl #4
   2f788:	8b0a1065 	add	x5, x3, x10, lsl #4
   2f78c:	d503201f 	nop
   2f790:	50ee5de1 	adr	x1, c34e <GCC_except_table0+0x1892>
   2f794:	5280004a 	mov	w10, #0x2                   	// #2
   2f798:	a9007fed 	stp	x13, xzr, [sp]
   2f79c:	f9000bea 	str	x10, [sp, #16]
   2f7a0:	528000c2 	mov	w2, #0x6                   	// #6
   2f7a4:	aa0903e3 	mov	x3, x9
   2f7a8:	aa0803e4 	mov	x4, x8
   2f7ac:	aa1f03e7 	mov	x7, xzr
   2f7b0:	94004974 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   2f7b4:	a9444ff4 	ldp	x20, x19, [sp, #64]
   2f7b8:	f9401bf5 	ldr	x21, [sp, #48]
   2f7bc:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2f7c0:	910143ff 	add	sp, sp, #0x50
   2f7c4:	d65f03c0 	ret
   2f7c8:	a9444ff4 	ldp	x20, x19, [sp, #64]
   2f7cc:	f9401bf5 	ldr	x21, [sp, #48]
   2f7d0:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2f7d4:	910143ff 	add	sp, sp, #0x50
   2f7d8:	d65f03c0 	ret
   2f7dc:	d503201f 	nop
   2f7e0:	1036e703 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   2f7e4:	aa0903e0 	mov	x0, x9
   2f7e8:	aa0203e1 	mov	x1, x2
   2f7ec:	94015ca3 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2f7f0:	d503201f 	nop
   2f7f4:	1036e5a3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   2f7f8:	aa0a03e0 	mov	x0, x10
   2f7fc:	aa0403e1 	mov	x1, x4
   2f800:	aa0403e2 	mov	x2, x4
   2f804:	94015c9d 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2f808:	aa0b03ea 	mov	x10, x11
   2f80c:	d503201f 	nop
   2f810:	1036ea02 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   2f814:	aa0a03e0 	mov	x0, x10
   2f818:	aa0403e1 	mov	x1, x4
   2f81c:	94015927 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f820:	d503201f 	nop
   2f824:	1036e7e8 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   2f828:	aa0c03e0 	mov	x0, x12
   2f82c:	aa0203e1 	mov	x1, x2
   2f830:	aa0803e2 	mov	x2, x8
   2f834:	94015921 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f838:	d503201f 	nop
   2f83c:	1036e662 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   2f840:	aa1f03e0 	mov	x0, xzr
   2f844:	aa1f03e1 	mov	x1, xzr
   2f848:	9401591c 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f84c:	d503201f 	nop
   2f850:	1036e449 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   2f854:	aa0803e0 	mov	x0, x8
   2f858:	aa0203e1 	mov	x1, x2
   2f85c:	aa0903e2 	mov	x2, x9
   2f860:	94015916 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f864:	d503201f 	nop
   2f868:	1036e682 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   2f86c:	aa0b03e0 	mov	x0, x11
   2f870:	aa0403e1 	mov	x1, x4
   2f874:	94015911 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f878:	d503201f 	nop
   2f87c:	1036e3a2 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   2f880:	aa1f03e0 	mov	x0, xzr
   2f884:	aa1f03e1 	mov	x1, xzr
   2f888:	9401590c 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f88c:	aa0b03ea 	mov	x10, x11
   2f890:	d503201f 	nop
   2f894:	1036e5e2 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   2f898:	aa0a03e0 	mov	x0, x10
   2f89c:	aa0403e1 	mov	x1, x4
   2f8a0:	94015906 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2f8a4:	d503201f 	nop
   2f8a8:	1036df40 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   2f8ac:	94015d23 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002f8b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_>:
   2f8b0:	d10103ff 	sub	sp, sp, #0x40
   2f8b4:	a9027bfd 	stp	x29, x30, [sp, #32]
   2f8b8:	a9034ff4 	stp	x20, x19, [sp, #48]
   2f8bc:	910083fd 	add	x29, sp, #0x20
   2f8c0:	f940180d 	ldr	x13, [x0, #48]
   2f8c4:	b40018ad 	cbz	x13, 2fbd8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x328>
   2f8c8:	eb0401bf 	cmp	x13, x4
   2f8cc:	9acd088e 	udiv	x14, x4, x13
   2f8d0:	54000069 	b.ls	2f8dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x2c>  // b.plast
   2f8d4:	aa1f03e9 	mov	x9, xzr
   2f8d8:	14000073 	b	2faa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x1f4>
   2f8dc:	aa1f03e8 	mov	x8, xzr
   2f8e0:	f9401c0f 	ldr	x15, [x0, #56]
   2f8e4:	f9401010 	ldr	x16, [x0, #32]
   2f8e8:	39410011 	ldrb	w17, [x0, #64]
   2f8ec:	d10011b2 	sub	x18, x13, #0x4
   2f8f0:	d341fde5 	lsr	x5, x15, #1
   2f8f4:	927ff9e6 	and	x6, x15, #0xfffffffffffffffe
   2f8f8:	a9409c13 	ldp	x19, x7, [x0, #8]
   2f8fc:	91008034 	add	x20, x1, #0x20
   2f900:	5280002b 	mov	w11, #0x1                   	// #1
   2f904:	aa0b03e9 	mov	x9, x11
   2f908:	b400014f 	cbz	x15, 2f930 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x80>
   2f90c:	f10005ff 	cmp	x15, #0x1
   2f910:	540001a1 	b.ne	2f944 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x94>  // b.any
   2f914:	aa1f03ea 	mov	x10, xzr
   2f918:	6f00e400 	movi	v0.2d, #0x0
   2f91c:	6f00e401 	movi	v1.2d, #0x0
   2f920:	6f00e402 	movi	v2.2d, #0x0
   2f924:	6f00e403 	movi	v3.2d, #0x0
   2f928:	14000021 	b	2f9ac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0xfc>
   2f92c:	d503201f 	nop
   2f930:	6f00e400 	movi	v0.2d, #0x0
   2f934:	6f00e401 	movi	v1.2d, #0x0
   2f938:	6f00e402 	movi	v2.2d, #0x0
   2f93c:	6f00e403 	movi	v3.2d, #0x0
   2f940:	14000025 	b	2f9d4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x124>
   2f944:	aa1f03ea 	mov	x10, xzr
   2f948:	6f00e400 	movi	v0.2d, #0x0
   2f94c:	aa1403eb 	mov	x11, x20
   2f950:	9100820c 	add	x12, x16, #0x20
   2f954:	6f00e401 	movi	v1.2d, #0x0
   2f958:	6f00e402 	movi	v2.2d, #0x0
   2f95c:	6f00e403 	movi	v3.2d, #0x0
   2f960:	3cde0184 	ldur	q4, [x12, #-32]
   2f964:	ad7f9965 	ldp	q5, q6, [x11, #-16]
   2f968:	4fc410a3 	fmla	v3.2d, v5.2d, v4.d[0]
   2f96c:	4fc418a2 	fmla	v2.2d, v5.2d, v4.d[1]
   2f970:	6d7f1d84 	ldp	d4, d7, [x12, #-16]
   2f974:	4fc410a1 	fmla	v1.2d, v5.2d, v4.d[0]
   2f978:	4fc710a0 	fmla	v0.2d, v5.2d, v7.d[0]
   2f97c:	9100094a 	add	x10, x10, #0x2
   2f980:	3dc00184 	ldr	q4, [x12]
   2f984:	6d411d85 	ldp	d5, d7, [x12, #16]
   2f988:	4fc410c3 	fmla	v3.2d, v6.2d, v4.d[0]
   2f98c:	4fc418c2 	fmla	v2.2d, v6.2d, v4.d[1]
   2f990:	4fc510c1 	fmla	v1.2d, v6.2d, v5.d[0]
   2f994:	4fc710c0 	fmla	v0.2d, v6.2d, v7.d[0]
   2f998:	9101018c 	add	x12, x12, #0x40
   2f99c:	9100816b 	add	x11, x11, #0x20
   2f9a0:	eb0a00df 	cmp	x6, x10
   2f9a4:	54fffde1 	b.ne	2f960 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0xb0>  // b.any
   2f9a8:	3600016f 	tbz	w15, #0, 2f9d4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x124>
   2f9ac:	9100050b 	add	x11, x8, #0x1
   2f9b0:	8b0a160c 	add	x12, x16, x10, lsl #5
   2f9b4:	3dc00184 	ldr	q4, [x12]
   2f9b8:	8b0a016a 	add	x10, x11, x10
   2f9bc:	3cea7825 	ldr	q5, [x1, x10, lsl #4]
   2f9c0:	6d411d86 	ldp	d6, d7, [x12, #16]
   2f9c4:	4fc410a3 	fmla	v3.2d, v5.2d, v4.d[0]
   2f9c8:	4fc418a2 	fmla	v2.2d, v5.2d, v4.d[1]
   2f9cc:	4fc610a1 	fmla	v1.2d, v5.2d, v6.d[0]
   2f9d0:	4fc710a0 	fmla	v0.2d, v5.2d, v7.d[0]
   2f9d4:	9b0d7d0b 	mul	x11, x8, x13
   2f9d8:	8b0b024a 	add	x10, x18, x11
   2f9dc:	340002b1 	cbz	w17, 2fa30 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x180>
   2f9e0:	8b0800ac 	add	x12, x5, x8
   2f9e4:	eb02019f 	cmp	x12, x2
   2f9e8:	54000d62 	b.cs	2fb94 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x2e4>  // b.hs, b.nlast
   2f9ec:	eb04017f 	cmp	x11, x4
   2f9f0:	54000b22 	b.cs	2fb54 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x2a4>  // b.hs, b.nlast
   2f9f4:	8b0c102c 	add	x12, x1, x12, lsl #4
   2f9f8:	3dc00184 	ldr	q4, [x12]
   2f9fc:	8b0b106b 	add	x11, x3, x11, lsl #4
   2fa00:	3d800164 	str	q4, [x11]
   2fa04:	eb04015f 	cmp	x10, x4
   2fa08:	54000de2 	b.cs	2fbc4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x314>  // b.hs, b.nlast
   2fa0c:	3caa7863 	str	q3, [x3, x10, lsl #4]
   2fa10:	9100054b 	add	x11, x10, #0x1
   2fa14:	eb04017f 	cmp	x11, x4
   2fa18:	54000922 	b.cs	2fb3c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x28c>  // b.hs, b.nlast
   2fa1c:	3cab7862 	str	q2, [x3, x11, lsl #4]
   2fa20:	9100094b 	add	x11, x10, #0x2
   2fa24:	eb04017f 	cmp	x11, x4
   2fa28:	540002a3 	b.cc	2fa7c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x1cc>  // b.lo, b.ul, b.last
   2fa2c:	14000044 	b	2fb3c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x28c>
   2fa30:	eb02011f 	cmp	x8, x2
   2fa34:	54000a42 	b.cs	2fb7c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x2cc>  // b.hs, b.nlast
   2fa38:	b4000987 	cbz	x7, 2fb68 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x2b8>
   2fa3c:	f9400a6b 	ldr	x11, [x19, #16]
   2fa40:	b4000b6b 	cbz	x11, 2fbac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x2fc>
   2fa44:	eb04015f 	cmp	x10, x4
   2fa48:	54000be2 	b.cs	2fbc4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x314>  // b.hs, b.nlast
   2fa4c:	3ce87824 	ldr	q4, [x1, x8, lsl #4]
   2fa50:	f940066b 	ldr	x11, [x19, #8]
   2fa54:	fd400165 	ldr	d5, [x11]
   2fa58:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   2fa5c:	3caa7863 	str	q3, [x3, x10, lsl #4]
   2fa60:	9100054b 	add	x11, x10, #0x1
   2fa64:	eb04017f 	cmp	x11, x4
   2fa68:	54000ac2 	b.cs	2fbc0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x310>  // b.hs, b.nlast
   2fa6c:	3cab7862 	str	q2, [x3, x11, lsl #4]
   2fa70:	9100094b 	add	x11, x10, #0x2
   2fa74:	eb04017f 	cmp	x11, x4
   2fa78:	54000622 	b.cs	2fb3c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x28c>  // b.hs, b.nlast
   2fa7c:	3cab7861 	str	q1, [x3, x11, lsl #4]
   2fa80:	91000d4a 	add	x10, x10, #0x3
   2fa84:	eb04015f 	cmp	x10, x4
   2fa88:	540009e2 	b.cs	2fbc4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x314>  // b.hs, b.nlast
   2fa8c:	9100052b 	add	x11, x9, #0x1
   2fa90:	3caa7860 	str	q0, [x3, x10, lsl #4]
   2fa94:	91004294 	add	x20, x20, #0x10
   2fa98:	91000508 	add	x8, x8, #0x1
   2fa9c:	eb0e013f 	cmp	x9, x14
   2faa0:	54fff323 	b.cc	2f904 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x54>  // b.lo, b.ul, b.last
   2faa4:	eb0e013f 	cmp	x9, x14
   2faa8:	540002c2 	b.cs	2fb00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x250>  // b.hs, b.nlast
   2faac:	eb090048 	subs	x8, x2, x9
   2fab0:	54000303 	b.cc	2fb10 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x260>  // b.lo, b.ul, b.last
   2fab4:	9b0d7d2a 	mul	x10, x9, x13
   2fab8:	eb0a0086 	subs	x6, x4, x10
   2fabc:	54000343 	b.cc	2fb24 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj1_Kj4_EB5_+0x274>  // b.lo, b.ul, b.last
   2fac0:	8b091029 	add	x9, x1, x9, lsl #4
   2fac4:	8b0a1065 	add	x5, x3, x10, lsl #4
   2fac8:	d503201f 	nop
   2facc:	50ee4401 	adr	x1, c34e <GCC_except_table0+0x1892>
   2fad0:	5280004a 	mov	w10, #0x2                   	// #2
   2fad4:	a9007fed 	stp	x13, xzr, [sp]
   2fad8:	f9000bea 	str	x10, [sp, #16]
   2fadc:	528000c2 	mov	w2, #0x6                   	// #6
   2fae0:	aa0903e3 	mov	x3, x9
   2fae4:	aa0803e4 	mov	x4, x8
   2fae8:	aa1f03e7 	mov	x7, xzr
   2faec:	940048a5 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   2faf0:	a9434ff4 	ldp	x20, x19, [sp, #48]
   2faf4:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2faf8:	910103ff 	add	sp, sp, #0x40
   2fafc:	d65f03c0 	ret
   2fb00:	a9434ff4 	ldp	x20, x19, [sp, #48]
   2fb04:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2fb08:	910103ff 	add	sp, sp, #0x40
   2fb0c:	d65f03c0 	ret
   2fb10:	d503201f 	nop
   2fb14:	1036cd63 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   2fb18:	aa0903e0 	mov	x0, x9
   2fb1c:	aa0203e1 	mov	x1, x2
   2fb20:	94015bd6 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2fb24:	d503201f 	nop
   2fb28:	1036cc03 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   2fb2c:	aa0a03e0 	mov	x0, x10
   2fb30:	aa0403e1 	mov	x1, x4
   2fb34:	aa0403e2 	mov	x2, x4
   2fb38:	94015bd0 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2fb3c:	aa0b03ea 	mov	x10, x11
   2fb40:	d503201f 	nop
   2fb44:	1036d062 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   2fb48:	aa0a03e0 	mov	x0, x10
   2fb4c:	aa0403e1 	mov	x1, x4
   2fb50:	9401585a 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fb54:	d503201f 	nop
   2fb58:	1036cf02 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   2fb5c:	aa0b03e0 	mov	x0, x11
   2fb60:	aa0403e1 	mov	x1, x4
   2fb64:	94015855 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fb68:	d503201f 	nop
   2fb6c:	1036cc22 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   2fb70:	aa1f03e0 	mov	x0, xzr
   2fb74:	aa1f03e1 	mov	x1, xzr
   2fb78:	94015850 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fb7c:	d503201f 	nop
   2fb80:	1036cac9 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   2fb84:	aa0803e0 	mov	x0, x8
   2fb88:	aa0203e1 	mov	x1, x2
   2fb8c:	aa0903e2 	mov	x2, x9
   2fb90:	9401584a 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fb94:	d503201f 	nop
   2fb98:	1036cc48 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   2fb9c:	aa0c03e0 	mov	x0, x12
   2fba0:	aa0203e1 	mov	x1, x2
   2fba4:	aa0803e2 	mov	x2, x8
   2fba8:	94015844 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fbac:	d503201f 	nop
   2fbb0:	1036cac2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   2fbb4:	aa1f03e0 	mov	x0, xzr
   2fbb8:	aa1f03e1 	mov	x1, xzr
   2fbbc:	9401583f 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fbc0:	aa0b03ea 	mov	x10, x11
   2fbc4:	d503201f 	nop
   2fbc8:	1036cc42 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   2fbcc:	aa0a03e0 	mov	x0, x10
   2fbd0:	aa0403e1 	mov	x1, x4
   2fbd4:	94015839 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fbd8:	d503201f 	nop
   2fbdc:	1036c5a0 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   2fbe0:	94015c56 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002fbf0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_>:
   2fbf0:	d10103ff 	sub	sp, sp, #0x40
   2fbf4:	a9027bfd 	stp	x29, x30, [sp, #32]
   2fbf8:	a9034ff4 	stp	x20, x19, [sp, #48]
   2fbfc:	910083fd 	add	x29, sp, #0x20
   2fc00:	f940180c 	ldr	x12, [x0, #48]
   2fc04:	b40018cc 	cbz	x12, 2ff1c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x32c>
   2fc08:	9acc088d 	udiv	x13, x4, x12
   2fc0c:	f10009bf 	cmp	x13, #0x2
   2fc10:	54000062 	b.cs	2fc1c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2c>  // b.hs, b.nlast
   2fc14:	aa1f03e8 	mov	x8, xzr
   2fc18:	1400007a 	b	2fe00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x210>
   2fc1c:	aa1f03e9 	mov	x9, xzr
   2fc20:	f9401c0e 	ldr	x14, [x0, #56]
   2fc24:	f940100f 	ldr	x15, [x0, #32]
   2fc28:	39410010 	ldrb	w16, [x0, #64]
   2fc2c:	d1000991 	sub	x17, x12, #0x2
   2fc30:	d341fdd2 	lsr	x18, x14, #1
   2fc34:	927ff9c5 	and	x5, x14, #0xfffffffffffffffe
   2fc38:	a9409807 	ldp	x7, x6, [x0, #8]
   2fc3c:	91008033 	add	x19, x1, #0x20
   2fc40:	5280004b 	mov	w11, #0x2                   	// #2
   2fc44:	aa0b03e8 	mov	x8, x11
   2fc48:	b400014e 	cbz	x14, 2fc70 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x80>
   2fc4c:	f10005df 	cmp	x14, #0x1
   2fc50:	540001a1 	b.ne	2fc84 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x94>  // b.any
   2fc54:	aa1f03ea 	mov	x10, xzr
   2fc58:	6f00e400 	movi	v0.2d, #0x0
   2fc5c:	6f00e401 	movi	v1.2d, #0x0
   2fc60:	6f00e402 	movi	v2.2d, #0x0
   2fc64:	6f00e403 	movi	v3.2d, #0x0
   2fc68:	1400001f 	b	2fce4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0xf4>
   2fc6c:	d503201f 	nop
   2fc70:	6f00e400 	movi	v0.2d, #0x0
   2fc74:	6f00e401 	movi	v1.2d, #0x0
   2fc78:	6f00e402 	movi	v2.2d, #0x0
   2fc7c:	6f00e403 	movi	v3.2d, #0x0
   2fc80:	14000022 	b	2fd08 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x118>
   2fc84:	aa1f03ea 	mov	x10, xzr
   2fc88:	6f00e400 	movi	v0.2d, #0x0
   2fc8c:	aa1303eb 	mov	x11, x19
   2fc90:	910041f4 	add	x20, x15, #0x10
   2fc94:	6f00e401 	movi	v1.2d, #0x0
   2fc98:	6f00e402 	movi	v2.2d, #0x0
   2fc9c:	6f00e403 	movi	v3.2d, #0x0
   2fca0:	ad7f9564 	ldp	q4, q5, [x11, #-16]
   2fca4:	ad7f9e86 	ldp	q6, q7, [x20, #-16]
   2fca8:	4fc61083 	fmla	v3.2d, v4.2d, v6.d[0]
   2fcac:	4fc61882 	fmla	v2.2d, v4.2d, v6.d[1]
   2fcb0:	4fc610a1 	fmla	v1.2d, v5.2d, v6.d[0]
   2fcb4:	4fc618a0 	fmla	v0.2d, v5.2d, v6.d[1]
   2fcb8:	4fc710a3 	fmla	v3.2d, v5.2d, v7.d[0]
   2fcbc:	4fc718a2 	fmla	v2.2d, v5.2d, v7.d[1]
   2fcc0:	3dc00564 	ldr	q4, [x11, #16]
   2fcc4:	4fc71081 	fmla	v1.2d, v4.2d, v7.d[0]
   2fcc8:	4fc71880 	fmla	v0.2d, v4.2d, v7.d[1]
   2fccc:	9100094a 	add	x10, x10, #0x2
   2fcd0:	91008294 	add	x20, x20, #0x20
   2fcd4:	9100816b 	add	x11, x11, #0x20
   2fcd8:	eb0a00bf 	cmp	x5, x10
   2fcdc:	54fffe21 	b.ne	2fca0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0xb0>  // b.any
   2fce0:	3600014e 	tbz	w14, #0, 2fd08 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x118>
   2fce4:	3cea79e4 	ldr	q4, [x15, x10, lsl #4]
   2fce8:	b240012b 	orr	x11, x9, #0x1
   2fcec:	8b0a016a 	add	x10, x11, x10
   2fcf0:	8b0a102a 	add	x10, x1, x10, lsl #4
   2fcf4:	ad401945 	ldp	q5, q6, [x10]
   2fcf8:	4fc410a3 	fmla	v3.2d, v5.2d, v4.d[0]
   2fcfc:	4fc418a2 	fmla	v2.2d, v5.2d, v4.d[1]
   2fd00:	4fc410c1 	fmla	v1.2d, v6.2d, v4.d[0]
   2fd04:	4fc418c0 	fmla	v0.2d, v6.2d, v4.d[1]
   2fd08:	36000150 	tbz	w16, #0, 2fd30 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x140>
   2fd0c:	8b12012b 	add	x11, x9, x18
   2fd10:	eb02017f 	cmp	x11, x2
   2fd14:	54000d62 	b.cs	2fec0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2d0>  // b.hs, b.nlast
   2fd18:	9b0c7d2a 	mul	x10, x9, x12
   2fd1c:	eb04015f 	cmp	x10, x4
   2fd20:	54000c62 	b.cs	2feac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2bc>  // b.hs, b.nlast
   2fd24:	3ceb7824 	ldr	q4, [x1, x11, lsl #4]
   2fd28:	3caa7864 	str	q4, [x3, x10, lsl #4]
   2fd2c:	1400000b 	b	2fd58 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x168>
   2fd30:	eb02013f 	cmp	x9, x2
   2fd34:	54000e82 	b.cs	2ff04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x314>  // b.hs, b.nlast
   2fd38:	b4000d06 	cbz	x6, 2fed8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2e8>
   2fd3c:	f94008ea 	ldr	x10, [x7, #16]
   2fd40:	b4000d6a 	cbz	x10, 2feec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2fc>
   2fd44:	3ce97824 	ldr	q4, [x1, x9, lsl #4]
   2fd48:	f94004ea 	ldr	x10, [x7, #8]
   2fd4c:	fd400145 	ldr	d5, [x10]
   2fd50:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   2fd54:	9b0c7d2a 	mul	x10, x9, x12
   2fd58:	8b0a022a 	add	x10, x17, x10
   2fd5c:	eb04015f 	cmp	x10, x4
   2fd60:	540009c2 	b.cs	2fe98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2a8>  // b.hs, b.nlast
   2fd64:	3caa7863 	str	q3, [x3, x10, lsl #4]
   2fd68:	9100054a 	add	x10, x10, #0x1
   2fd6c:	eb04015f 	cmp	x10, x4
   2fd70:	54000942 	b.cs	2fe98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2a8>  // b.hs, b.nlast
   2fd74:	b2400134 	orr	x20, x9, #0x1
   2fd78:	3caa7862 	str	q2, [x3, x10, lsl #4]
   2fd7c:	36000150 	tbz	w16, #0, 2fda4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x1b4>
   2fd80:	8b12028b 	add	x11, x20, x18
   2fd84:	eb02017f 	cmp	x11, x2
   2fd88:	540009c2 	b.cs	2fec0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2d0>  // b.hs, b.nlast
   2fd8c:	9b0c7e8a 	mul	x10, x20, x12
   2fd90:	eb04015f 	cmp	x10, x4
   2fd94:	540008c2 	b.cs	2feac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2bc>  // b.hs, b.nlast
   2fd98:	3ceb7822 	ldr	q2, [x1, x11, lsl #4]
   2fd9c:	3caa7862 	str	q2, [x3, x10, lsl #4]
   2fda0:	1400000a 	b	2fdc8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x1d8>
   2fda4:	eb02029f 	cmp	x20, x2
   2fda8:	54000ac2 	b.cs	2ff00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x310>  // b.hs, b.nlast
   2fdac:	b4000966 	cbz	x6, 2fed8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2e8>
   2fdb0:	f94008ea 	ldr	x10, [x7, #16]
   2fdb4:	b40009ca 	cbz	x10, 2feec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2fc>
   2fdb8:	3cf47822 	ldr	q2, [x1, x20, lsl #4]
   2fdbc:	f94004ea 	ldr	x10, [x7, #8]
   2fdc0:	fd400143 	ldr	d3, [x10]
   2fdc4:	4fc31041 	fmla	v1.2d, v2.2d, v3.d[0]
   2fdc8:	b2400129 	orr	x9, x9, #0x1
   2fdcc:	9b0c452a 	madd	x10, x9, x12, x17
   2fdd0:	eb04015f 	cmp	x10, x4
   2fdd4:	54000622 	b.cs	2fe98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2a8>  // b.hs, b.nlast
   2fdd8:	3caa7861 	str	q1, [x3, x10, lsl #4]
   2fddc:	9100054a 	add	x10, x10, #0x1
   2fde0:	eb04015f 	cmp	x10, x4
   2fde4:	540005a2 	b.cs	2fe98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x2a8>  // b.hs, b.nlast
   2fde8:	9100090b 	add	x11, x8, #0x2
   2fdec:	3caa7860 	str	q0, [x3, x10, lsl #4]
   2fdf0:	91008273 	add	x19, x19, #0x20
   2fdf4:	eb0d017f 	cmp	x11, x13
   2fdf8:	aa0803e9 	mov	x9, x8
   2fdfc:	54fff249 	b.ls	2fc44 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x54>  // b.plast
   2fe00:	eb0d011f 	cmp	x8, x13
   2fe04:	540002c2 	b.cs	2fe5c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x26c>  // b.hs, b.nlast
   2fe08:	eb080049 	subs	x9, x2, x8
   2fe0c:	54000303 	b.cc	2fe6c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x27c>  // b.lo, b.ul, b.last
   2fe10:	9b0c7d0a 	mul	x10, x8, x12
   2fe14:	eb0a0086 	subs	x6, x4, x10
   2fe18:	54000343 	b.cc	2fe80 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_KBT_EB5_+0x290>  // b.lo, b.ul, b.last
   2fe1c:	8b081028 	add	x8, x1, x8, lsl #4
   2fe20:	8b0a1065 	add	x5, x3, x10, lsl #4
   2fe24:	d503201f 	nop
   2fe28:	50ee2921 	adr	x1, c34e <GCC_except_table0+0x1892>
   2fe2c:	5280004a 	mov	w10, #0x2                   	// #2
   2fe30:	a9007fec 	stp	x12, xzr, [sp]
   2fe34:	f9000bea 	str	x10, [sp, #16]
   2fe38:	528000c2 	mov	w2, #0x6                   	// #6
   2fe3c:	aa0803e3 	mov	x3, x8
   2fe40:	aa0903e4 	mov	x4, x9
   2fe44:	aa1f03e7 	mov	x7, xzr
   2fe48:	940047ce 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   2fe4c:	a9434ff4 	ldp	x20, x19, [sp, #48]
   2fe50:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2fe54:	910103ff 	add	sp, sp, #0x40
   2fe58:	d65f03c0 	ret
   2fe5c:	a9434ff4 	ldp	x20, x19, [sp, #48]
   2fe60:	a9427bfd 	ldp	x29, x30, [sp, #32]
   2fe64:	910103ff 	add	sp, sp, #0x40
   2fe68:	d65f03c0 	ret
   2fe6c:	d503201f 	nop
   2fe70:	1036b283 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   2fe74:	aa0803e0 	mov	x0, x8
   2fe78:	aa0203e1 	mov	x1, x2
   2fe7c:	94015aff 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2fe80:	d503201f 	nop
   2fe84:	1036b123 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   2fe88:	aa0a03e0 	mov	x0, x10
   2fe8c:	aa0403e1 	mov	x1, x4
   2fe90:	aa0403e2 	mov	x2, x4
   2fe94:	94015af9 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   2fe98:	d503201f 	nop
   2fe9c:	1036b5a2 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   2fea0:	aa0a03e0 	mov	x0, x10
   2fea4:	aa0403e1 	mov	x1, x4
   2fea8:	94015784 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2feac:	d503201f 	nop
   2feb0:	1036b442 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   2feb4:	aa0a03e0 	mov	x0, x10
   2feb8:	aa0403e1 	mov	x1, x4
   2febc:	9401577f 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fec0:	d503201f 	nop
   2fec4:	1036b2e8 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   2fec8:	aa0b03e0 	mov	x0, x11
   2fecc:	aa0203e1 	mov	x1, x2
   2fed0:	aa0803e2 	mov	x2, x8
   2fed4:	94015779 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2fed8:	d503201f 	nop
   2fedc:	1036b0a2 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   2fee0:	aa1f03e0 	mov	x0, xzr
   2fee4:	aa1f03e1 	mov	x1, xzr
   2fee8:	94015774 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2feec:	d503201f 	nop
   2fef0:	1036b0c2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   2fef4:	aa1f03e0 	mov	x0, xzr
   2fef8:	aa1f03e1 	mov	x1, xzr
   2fefc:	9401576f 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2ff00:	aa1403e9 	mov	x9, x20
   2ff04:	d503201f 	nop
   2ff08:	1036ae88 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   2ff0c:	aa0903e0 	mov	x0, x9
   2ff10:	aa0203e1 	mov	x1, x2
   2ff14:	aa0803e2 	mov	x2, x8
   2ff18:	94015768 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   2ff1c:	d503201f 	nop
   2ff20:	1036ab80 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   2ff24:	94015b85 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

000000000002ff30 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_>:
   2ff30:	d10103ff 	sub	sp, sp, #0x40
   2ff34:	a9027bfd 	stp	x29, x30, [sp, #32]
   2ff38:	a9034ff4 	stp	x20, x19, [sp, #48]
   2ff3c:	910083fd 	add	x29, sp, #0x20
   2ff40:	f940180c 	ldr	x12, [x0, #48]
   2ff44:	b400164c 	cbz	x12, 3020c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x2dc>
   2ff48:	9acc088d 	udiv	x13, x4, x12
   2ff4c:	f10009bf 	cmp	x13, #0x2
   2ff50:	54000062 	b.cs	2ff5c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x2c>  // b.hs, b.nlast
   2ff54:	aa1f03e9 	mov	x9, xzr
   2ff58:	14000066 	b	300f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x1c0>
   2ff5c:	aa1f03e8 	mov	x8, xzr
   2ff60:	f9401c0e 	ldr	x14, [x0, #56]
   2ff64:	d100058f 	sub	x15, x12, #0x1
   2ff68:	f9401010 	ldr	x16, [x0, #32]
   2ff6c:	39410011 	ldrb	w17, [x0, #64]
   2ff70:	d341fdd2 	lsr	x18, x14, #1
   2ff74:	927ff9c5 	and	x5, x14, #0xfffffffffffffffe
   2ff78:	a9409807 	ldp	x7, x6, [x0, #8]
   2ff7c:	91008033 	add	x19, x1, #0x20
   2ff80:	5280004b 	mov	w11, #0x2                   	// #2
   2ff84:	aa0b03e9 	mov	x9, x11
   2ff88:	b40000ee 	cbz	x14, 2ffa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x74>
   2ff8c:	f10005df 	cmp	x14, #0x1
   2ff90:	54000101 	b.ne	2ffb0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x80>  // b.any
   2ff94:	aa1f03ea 	mov	x10, xzr
   2ff98:	6f00e400 	movi	v0.2d, #0x0
   2ff9c:	6f00e401 	movi	v1.2d, #0x0
   2ffa0:	14000016 	b	2fff8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0xc8>
   2ffa4:	6f00e400 	movi	v0.2d, #0x0
   2ffa8:	6f00e401 	movi	v1.2d, #0x0
   2ffac:	1400001a 	b	30014 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0xe4>
   2ffb0:	aa1f03ea 	mov	x10, xzr
   2ffb4:	6f00e400 	movi	v0.2d, #0x0
   2ffb8:	aa1303eb 	mov	x11, x19
   2ffbc:	91002214 	add	x20, x16, #0x8
   2ffc0:	6f00e401 	movi	v1.2d, #0x0
   2ffc4:	ad7f8d62 	ldp	q2, q3, [x11, #-16]
   2ffc8:	6d7f9684 	ldp	d4, d5, [x20, #-8]
   2ffcc:	4fc41041 	fmla	v1.2d, v2.2d, v4.d[0]
   2ffd0:	4fc41060 	fmla	v0.2d, v3.2d, v4.d[0]
   2ffd4:	4fc51061 	fmla	v1.2d, v3.2d, v5.d[0]
   2ffd8:	3dc00562 	ldr	q2, [x11, #16]
   2ffdc:	4fc51040 	fmla	v0.2d, v2.2d, v5.d[0]
   2ffe0:	9100094a 	add	x10, x10, #0x2
   2ffe4:	91004294 	add	x20, x20, #0x10
   2ffe8:	9100816b 	add	x11, x11, #0x20
   2ffec:	eb0a00bf 	cmp	x5, x10
   2fff0:	54fffea1 	b.ne	2ffc4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x94>  // b.any
   2fff4:	3600010e 	tbz	w14, #0, 30014 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0xe4>
   2fff8:	b240010b 	orr	x11, x8, #0x1
   2fffc:	fc6a7a02 	ldr	d2, [x16, x10, lsl #3]
   30000:	8b0a016a 	add	x10, x11, x10
   30004:	8b0a102a 	add	x10, x1, x10, lsl #4
   30008:	ad401143 	ldp	q3, q4, [x10]
   3000c:	4fc21061 	fmla	v1.2d, v3.2d, v2.d[0]
   30010:	4fc21080 	fmla	v0.2d, v4.2d, v2.d[0]
   30014:	360002f1 	tbz	w17, #0, 30070 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x140>
   30018:	8b12010a 	add	x10, x8, x18
   3001c:	eb02015f 	cmp	x10, x2
   30020:	54000c82 	b.cs	301b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x280>  // b.hs, b.nlast
   30024:	9b0c7d0b 	mul	x11, x8, x12
   30028:	eb04017f 	cmp	x11, x4
   3002c:	54000b82 	b.cs	3019c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x26c>  // b.hs, b.nlast
   30030:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   30034:	3cab7862 	str	q2, [x3, x11, lsl #4]
   30038:	8b0b01ea 	add	x10, x15, x11
   3003c:	eb04015f 	cmp	x10, x4
   30040:	54000a42 	b.cs	30188 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x258>  // b.hs, b.nlast
   30044:	3caa7861 	str	q1, [x3, x10, lsl #4]
   30048:	b240010b 	orr	x11, x8, #0x1
   3004c:	8b12016a 	add	x10, x11, x18
   30050:	eb02015f 	cmp	x10, x2
   30054:	54000ae2 	b.cs	301b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x280>  // b.hs, b.nlast
   30058:	9b0c7d6b 	mul	x11, x11, x12
   3005c:	eb04017f 	cmp	x11, x4
   30060:	540009e2 	b.cs	3019c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x26c>  // b.hs, b.nlast
   30064:	3cea7821 	ldr	q1, [x1, x10, lsl #4]
   30068:	3cab7861 	str	q1, [x3, x11, lsl #4]
   3006c:	14000017 	b	300c8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x198>
   30070:	eb02011f 	cmp	x8, x2
   30074:	54000c02 	b.cs	301f4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x2c4>  // b.hs, b.nlast
   30078:	b4000b26 	cbz	x6, 301dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x2ac>
   3007c:	f94008ea 	ldr	x10, [x7, #16]
   30080:	b4000a4a 	cbz	x10, 301c8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x298>
   30084:	9b0c3d0a 	madd	x10, x8, x12, x15
   30088:	eb04015f 	cmp	x10, x4
   3008c:	540007e2 	b.cs	30188 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x258>  // b.hs, b.nlast
   30090:	3ce87822 	ldr	q2, [x1, x8, lsl #4]
   30094:	f94004eb 	ldr	x11, [x7, #8]
   30098:	fd400163 	ldr	d3, [x11]
   3009c:	4fc31041 	fmla	v1.2d, v2.2d, v3.d[0]
   300a0:	3caa7861 	str	q1, [x3, x10, lsl #4]
   300a4:	b240010a 	orr	x10, x8, #0x1
   300a8:	eb02015f 	cmp	x10, x2
   300ac:	54000a22 	b.cs	301f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x2c0>  // b.hs, b.nlast
   300b0:	f94008eb 	ldr	x11, [x7, #16]
   300b4:	b40008ab 	cbz	x11, 301c8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x298>
   300b8:	3cea7821 	ldr	q1, [x1, x10, lsl #4]
   300bc:	f94004ea 	ldr	x10, [x7, #8]
   300c0:	fd400142 	ldr	d2, [x10]
   300c4:	4fc21020 	fmla	v0.2d, v1.2d, v2.d[0]
   300c8:	b2400108 	orr	x8, x8, #0x1
   300cc:	9b0c3d0a 	madd	x10, x8, x12, x15
   300d0:	eb04015f 	cmp	x10, x4
   300d4:	540005a2 	b.cs	30188 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x258>  // b.hs, b.nlast
   300d8:	9100092b 	add	x11, x9, #0x2
   300dc:	3caa7860 	str	q0, [x3, x10, lsl #4]
   300e0:	91008273 	add	x19, x19, #0x20
   300e4:	eb0d017f 	cmp	x11, x13
   300e8:	aa0903e8 	mov	x8, x9
   300ec:	54fff4c9 	b.ls	2ff84 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x54>  // b.plast
   300f0:	eb0d013f 	cmp	x9, x13
   300f4:	540002c2 	b.cs	3014c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x21c>  // b.hs, b.nlast
   300f8:	eb090048 	subs	x8, x2, x9
   300fc:	54000303 	b.cc	3015c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x22c>  // b.lo, b.ul, b.last
   30100:	9b0c7d2a 	mul	x10, x9, x12
   30104:	eb0a0086 	subs	x6, x4, x10
   30108:	54000343 	b.cc	30170 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj1_EB5_+0x240>  // b.lo, b.ul, b.last
   3010c:	8b091029 	add	x9, x1, x9, lsl #4
   30110:	8b0a1065 	add	x5, x3, x10, lsl #4
   30114:	d503201f 	nop
   30118:	50ee11a1 	adr	x1, c34e <GCC_except_table0+0x1892>
   3011c:	5280004a 	mov	w10, #0x2                   	// #2
   30120:	a9007fec 	stp	x12, xzr, [sp]
   30124:	f9000bea 	str	x10, [sp, #16]
   30128:	528000c2 	mov	w2, #0x6                   	// #6
   3012c:	aa0903e3 	mov	x3, x9
   30130:	aa0803e4 	mov	x4, x8
   30134:	aa1f03e7 	mov	x7, xzr
   30138:	94004712 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   3013c:	a9434ff4 	ldp	x20, x19, [sp, #48]
   30140:	a9427bfd 	ldp	x29, x30, [sp, #32]
   30144:	910103ff 	add	sp, sp, #0x40
   30148:	d65f03c0 	ret
   3014c:	a9434ff4 	ldp	x20, x19, [sp, #48]
   30150:	a9427bfd 	ldp	x29, x30, [sp, #32]
   30154:	910103ff 	add	sp, sp, #0x40
   30158:	d65f03c0 	ret
   3015c:	d503201f 	nop
   30160:	10369b03 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   30164:	aa0903e0 	mov	x0, x9
   30168:	aa0203e1 	mov	x1, x2
   3016c:	94015a43 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30170:	d503201f 	nop
   30174:	103699a3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   30178:	aa0a03e0 	mov	x0, x10
   3017c:	aa0403e1 	mov	x1, x4
   30180:	aa0403e2 	mov	x2, x4
   30184:	94015a3d 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30188:	d503201f 	nop
   3018c:	10369e22 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   30190:	aa0a03e0 	mov	x0, x10
   30194:	aa0403e1 	mov	x1, x4
   30198:	940156c8 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3019c:	d503201f 	nop
   301a0:	10369cc2 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   301a4:	aa0b03e0 	mov	x0, x11
   301a8:	aa0403e1 	mov	x1, x4
   301ac:	940156c3 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   301b0:	d503201f 	nop
   301b4:	10369b68 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   301b8:	aa0a03e0 	mov	x0, x10
   301bc:	aa0203e1 	mov	x1, x2
   301c0:	aa0803e2 	mov	x2, x8
   301c4:	940156bd 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   301c8:	d503201f 	nop
   301cc:	103699e2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   301d0:	aa1f03e0 	mov	x0, xzr
   301d4:	aa1f03e1 	mov	x1, xzr
   301d8:	940156b8 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   301dc:	d503201f 	nop
   301e0:	10369882 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   301e4:	aa1f03e0 	mov	x0, xzr
   301e8:	aa1f03e1 	mov	x1, xzr
   301ec:	940156b3 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   301f0:	aa0a03e8 	mov	x8, x10
   301f4:	d503201f 	nop
   301f8:	10369709 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   301fc:	aa0803e0 	mov	x0, x8
   30200:	aa0203e1 	mov	x1, x2
   30204:	aa0903e2 	mov	x2, x9
   30208:	940156ac 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3020c:	d503201f 	nop
   30210:	10369400 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   30214:	94015ac9 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000030220 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_>:
   30220:	d10143ff 	sub	sp, sp, #0x50
   30224:	a9027bfd 	stp	x29, x30, [sp, #32]
   30228:	f9001bf5 	str	x21, [sp, #48]
   3022c:	a9044ff4 	stp	x20, x19, [sp, #64]
   30230:	910083fd 	add	x29, sp, #0x20
   30234:	f940180c 	ldr	x12, [x0, #48]
   30238:	b4001d4c 	cbz	x12, 305e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x3c0>
   3023c:	9acc088d 	udiv	x13, x4, x12
   30240:	f10009bf 	cmp	x13, #0x2
   30244:	54000062 	b.cs	30250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x30>  // b.hs, b.nlast
   30248:	aa1f03e8 	mov	x8, xzr
   3024c:	14000095 	b	304a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x280>
   30250:	aa1f03e9 	mov	x9, xzr
   30254:	f9401c0e 	ldr	x14, [x0, #56]
   30258:	f940100f 	ldr	x15, [x0, #32]
   3025c:	39410010 	ldrb	w16, [x0, #64]
   30260:	d1000d91 	sub	x17, x12, #0x3
   30264:	91008032 	add	x18, x1, #0x20
   30268:	d341fdc5 	lsr	x5, x14, #1
   3026c:	927ff9c6 	and	x6, x14, #0xfffffffffffffffe
   30270:	a9409c13 	ldp	x19, x7, [x0, #8]
   30274:	5280004b 	mov	w11, #0x2                   	// #2
   30278:	52800314 	mov	w20, #0x18                  	// #24
   3027c:	d503201f 	nop
   30280:	aa0b03e8 	mov	x8, x11
   30284:	b400016e 	cbz	x14, 302b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x90>
   30288:	f10005df 	cmp	x14, #0x1
   3028c:	54000221 	b.ne	302d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0xb0>  // b.any
   30290:	aa1f03ea 	mov	x10, xzr
   30294:	6f00e400 	movi	v0.2d, #0x0
   30298:	6f00e401 	movi	v1.2d, #0x0
   3029c:	6f00e402 	movi	v2.2d, #0x0
   302a0:	6f00e403 	movi	v3.2d, #0x0
   302a4:	6f00e404 	movi	v4.2d, #0x0
   302a8:	6f00e405 	movi	v5.2d, #0x0
   302ac:	1400002a 	b	30354 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x134>
   302b0:	6f00e400 	movi	v0.2d, #0x0
   302b4:	6f00e401 	movi	v1.2d, #0x0
   302b8:	6f00e402 	movi	v2.2d, #0x0
   302bc:	6f00e403 	movi	v3.2d, #0x0
   302c0:	6f00e404 	movi	v4.2d, #0x0
   302c4:	6f00e405 	movi	v5.2d, #0x0
   302c8:	14000030 	b	30388 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x168>
   302cc:	d503201f 	nop
   302d0:	aa1f03ea 	mov	x10, xzr
   302d4:	6f00e400 	movi	v0.2d, #0x0
   302d8:	aa1203eb 	mov	x11, x18
   302dc:	910061f5 	add	x21, x15, #0x18
   302e0:	6f00e401 	movi	v1.2d, #0x0
   302e4:	6f00e402 	movi	v2.2d, #0x0
   302e8:	6f00e403 	movi	v3.2d, #0x0
   302ec:	6f00e404 	movi	v4.2d, #0x0
   302f0:	6f00e405 	movi	v5.2d, #0x0
   302f4:	3cde82a6 	ldur	q6, [x21, #-24]
   302f8:	fc5f82a7 	ldur	d7, [x21, #-8]
   302fc:	ad7fc570 	ldp	q16, q17, [x11, #-16]
   30300:	4fc61205 	fmla	v5.2d, v16.2d, v6.d[0]
   30304:	4fc61a04 	fmla	v4.2d, v16.2d, v6.d[1]
   30308:	4fc71203 	fmla	v3.2d, v16.2d, v7.d[0]
   3030c:	4fc61222 	fmla	v2.2d, v17.2d, v6.d[0]
   30310:	4fc61a21 	fmla	v1.2d, v17.2d, v6.d[1]
   30314:	4fc71220 	fmla	v0.2d, v17.2d, v7.d[0]
   30318:	3dc002a6 	ldr	q6, [x21]
   3031c:	fd400aa7 	ldr	d7, [x21, #16]
   30320:	4fc61225 	fmla	v5.2d, v17.2d, v6.d[0]
   30324:	4fc61a24 	fmla	v4.2d, v17.2d, v6.d[1]
   30328:	4fc71223 	fmla	v3.2d, v17.2d, v7.d[0]
   3032c:	3dc00570 	ldr	q16, [x11, #16]
   30330:	4fc61202 	fmla	v2.2d, v16.2d, v6.d[0]
   30334:	9100094a 	add	x10, x10, #0x2
   30338:	4fc61a01 	fmla	v1.2d, v16.2d, v6.d[1]
   3033c:	9100c2b5 	add	x21, x21, #0x30
   30340:	9100816b 	add	x11, x11, #0x20
   30344:	eb0a00df 	cmp	x6, x10
   30348:	4fc71200 	fmla	v0.2d, v16.2d, v7.d[0]
   3034c:	54fffd41 	b.ne	302f4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0xd4>  // b.any
   30350:	360001ce 	tbz	w14, #0, 30388 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x168>
   30354:	b240012b 	orr	x11, x9, #0x1
   30358:	9b143d55 	madd	x21, x10, x20, x15
   3035c:	3dc002a6 	ldr	q6, [x21]
   30360:	8b0a016a 	add	x10, x11, x10
   30364:	fd400aa7 	ldr	d7, [x21, #16]
   30368:	8b0a102a 	add	x10, x1, x10, lsl #4
   3036c:	ad404550 	ldp	q16, q17, [x10]
   30370:	4fc61205 	fmla	v5.2d, v16.2d, v6.d[0]
   30374:	4fc61a04 	fmla	v4.2d, v16.2d, v6.d[1]
   30378:	4fc71203 	fmla	v3.2d, v16.2d, v7.d[0]
   3037c:	4fc61222 	fmla	v2.2d, v17.2d, v6.d[0]
   30380:	4fc61a21 	fmla	v1.2d, v17.2d, v6.d[1]
   30384:	4fc71220 	fmla	v0.2d, v17.2d, v7.d[0]
   30388:	36000150 	tbz	w16, #0, 303b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x190>
   3038c:	8b05012b 	add	x11, x9, x5
   30390:	eb02017f 	cmp	x11, x2
   30394:	54000ec2 	b.cs	3056c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x34c>  // b.hs, b.nlast
   30398:	9b0c7d2a 	mul	x10, x9, x12
   3039c:	eb04015f 	cmp	x10, x4
   303a0:	54000dc2 	b.cs	30558 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x338>  // b.hs, b.nlast
   303a4:	3ceb7826 	ldr	q6, [x1, x11, lsl #4]
   303a8:	3caa7866 	str	q6, [x3, x10, lsl #4]
   303ac:	1400000b 	b	303d8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x1b8>
   303b0:	eb02013f 	cmp	x9, x2
   303b4:	540010a2 	b.cs	305c8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x3a8>  // b.hs, b.nlast
   303b8:	b4000e67 	cbz	x7, 30584 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x364>
   303bc:	f9400a6a 	ldr	x10, [x19, #16]
   303c0:	b4000eca 	cbz	x10, 30598 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x378>
   303c4:	3ce97826 	ldr	q6, [x1, x9, lsl #4]
   303c8:	f940066a 	ldr	x10, [x19, #8]
   303cc:	fd400147 	ldr	d7, [x10]
   303d0:	4fc710c5 	fmla	v5.2d, v6.2d, v7.d[0]
   303d4:	9b0c7d2a 	mul	x10, x9, x12
   303d8:	8b0a022a 	add	x10, x17, x10
   303dc:	eb04015f 	cmp	x10, x4
   303e0:	54000e82 	b.cs	305b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x390>  // b.hs, b.nlast
   303e4:	3caa7865 	str	q5, [x3, x10, lsl #4]
   303e8:	9100054b 	add	x11, x10, #0x1
   303ec:	eb04017f 	cmp	x11, x4
   303f0:	54000de2 	b.cs	305ac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x38c>  // b.hs, b.nlast
   303f4:	3cab7864 	str	q4, [x3, x11, lsl #4]
   303f8:	9100094a 	add	x10, x10, #0x2
   303fc:	eb04015f 	cmp	x10, x4
   30400:	54000d82 	b.cs	305b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x390>  // b.hs, b.nlast
   30404:	b2400135 	orr	x21, x9, #0x1
   30408:	3caa7863 	str	q3, [x3, x10, lsl #4]
   3040c:	36000150 	tbz	w16, #0, 30434 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x214>
   30410:	8b0502ab 	add	x11, x21, x5
   30414:	eb02017f 	cmp	x11, x2
   30418:	54000aa2 	b.cs	3056c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x34c>  // b.hs, b.nlast
   3041c:	9b0c7eaa 	mul	x10, x21, x12
   30420:	eb04015f 	cmp	x10, x4
   30424:	540009a2 	b.cs	30558 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x338>  // b.hs, b.nlast
   30428:	3ceb7823 	ldr	q3, [x1, x11, lsl #4]
   3042c:	3caa7863 	str	q3, [x3, x10, lsl #4]
   30430:	1400000a 	b	30458 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x238>
   30434:	eb0202bf 	cmp	x21, x2
   30438:	54000c62 	b.cs	305c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x3a4>  // b.hs, b.nlast
   3043c:	b4000a47 	cbz	x7, 30584 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x364>
   30440:	f9400a6a 	ldr	x10, [x19, #16]
   30444:	b4000aaa 	cbz	x10, 30598 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x378>
   30448:	3cf57823 	ldr	q3, [x1, x21, lsl #4]
   3044c:	f940066a 	ldr	x10, [x19, #8]
   30450:	fd400144 	ldr	d4, [x10]
   30454:	4fc41062 	fmla	v2.2d, v3.2d, v4.d[0]
   30458:	b2400129 	orr	x9, x9, #0x1
   3045c:	9b0c452a 	madd	x10, x9, x12, x17
   30460:	eb04015f 	cmp	x10, x4
   30464:	54000a62 	b.cs	305b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x390>  // b.hs, b.nlast
   30468:	3caa7862 	str	q2, [x3, x10, lsl #4]
   3046c:	91000549 	add	x9, x10, #0x1
   30470:	eb04013f 	cmp	x9, x4
   30474:	54000662 	b.cs	30540 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x320>  // b.hs, b.nlast
   30478:	3ca97861 	str	q1, [x3, x9, lsl #4]
   3047c:	9100094a 	add	x10, x10, #0x2
   30480:	eb04015f 	cmp	x10, x4
   30484:	54000962 	b.cs	305b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x390>  // b.hs, b.nlast
   30488:	9100090b 	add	x11, x8, #0x2
   3048c:	3caa7860 	str	q0, [x3, x10, lsl #4]
   30490:	91008252 	add	x18, x18, #0x20
   30494:	eb0d017f 	cmp	x11, x13
   30498:	aa0803e9 	mov	x9, x8
   3049c:	54ffef29 	b.ls	30280 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x60>  // b.plast
   304a0:	eb0d011f 	cmp	x8, x13
   304a4:	540002e2 	b.cs	30500 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x2e0>  // b.hs, b.nlast
   304a8:	eb080049 	subs	x9, x2, x8
   304ac:	54000343 	b.cc	30514 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x2f4>  // b.lo, b.ul, b.last
   304b0:	9b0c7d0a 	mul	x10, x8, x12
   304b4:	eb0a0086 	subs	x6, x4, x10
   304b8:	54000383 	b.cc	30528 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj3_EB5_+0x308>  // b.lo, b.ul, b.last
   304bc:	8b081028 	add	x8, x1, x8, lsl #4
   304c0:	8b0a1065 	add	x5, x3, x10, lsl #4
   304c4:	d503201f 	nop
   304c8:	50edf421 	adr	x1, c34e <GCC_except_table0+0x1892>
   304cc:	5280004a 	mov	w10, #0x2                   	// #2
   304d0:	a9007fec 	stp	x12, xzr, [sp]
   304d4:	f9000bea 	str	x10, [sp, #16]
   304d8:	528000c2 	mov	w2, #0x6                   	// #6
   304dc:	aa0803e3 	mov	x3, x8
   304e0:	aa0903e4 	mov	x4, x9
   304e4:	aa1f03e7 	mov	x7, xzr
   304e8:	94004626 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   304ec:	a9444ff4 	ldp	x20, x19, [sp, #64]
   304f0:	f9401bf5 	ldr	x21, [sp, #48]
   304f4:	a9427bfd 	ldp	x29, x30, [sp, #32]
   304f8:	910143ff 	add	sp, sp, #0x50
   304fc:	d65f03c0 	ret
   30500:	a9444ff4 	ldp	x20, x19, [sp, #64]
   30504:	f9401bf5 	ldr	x21, [sp, #48]
   30508:	a9427bfd 	ldp	x29, x30, [sp, #32]
   3050c:	910143ff 	add	sp, sp, #0x50
   30510:	d65f03c0 	ret
   30514:	d503201f 	nop
   30518:	10367d43 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   3051c:	aa0803e0 	mov	x0, x8
   30520:	aa0203e1 	mov	x1, x2
   30524:	94015955 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30528:	d503201f 	nop
   3052c:	10367be3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   30530:	aa0a03e0 	mov	x0, x10
   30534:	aa0403e1 	mov	x1, x4
   30538:	aa0403e2 	mov	x2, x4
   3053c:	9401594f 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30540:	aa0903ea 	mov	x10, x9
   30544:	d503201f 	nop
   30548:	10368042 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   3054c:	aa0a03e0 	mov	x0, x10
   30550:	aa0403e1 	mov	x1, x4
   30554:	940155d9 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30558:	d503201f 	nop
   3055c:	10367ee2 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   30560:	aa0a03e0 	mov	x0, x10
   30564:	aa0403e1 	mov	x1, x4
   30568:	940155d4 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3056c:	d503201f 	nop
   30570:	10367d88 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   30574:	aa0b03e0 	mov	x0, x11
   30578:	aa0203e1 	mov	x1, x2
   3057c:	aa0803e2 	mov	x2, x8
   30580:	940155ce 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30584:	d503201f 	nop
   30588:	10367b42 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   3058c:	aa1f03e0 	mov	x0, xzr
   30590:	aa1f03e1 	mov	x1, xzr
   30594:	940155c9 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30598:	d503201f 	nop
   3059c:	10367b62 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   305a0:	aa1f03e0 	mov	x0, xzr
   305a4:	aa1f03e1 	mov	x1, xzr
   305a8:	940155c4 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   305ac:	aa0b03ea 	mov	x10, x11
   305b0:	d503201f 	nop
   305b4:	10367ce2 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   305b8:	aa0a03e0 	mov	x0, x10
   305bc:	aa0403e1 	mov	x1, x4
   305c0:	940155be 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   305c4:	aa1503e9 	mov	x9, x21
   305c8:	d503201f 	nop
   305cc:	10367868 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   305d0:	aa0903e0 	mov	x0, x9
   305d4:	aa0203e1 	mov	x1, x2
   305d8:	aa0803e2 	mov	x2, x8
   305dc:	940155b7 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   305e0:	d503201f 	nop
   305e4:	10367560 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   305e8:	940159d4 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

00000000000305f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_>:
   305f0:	d10103ff 	sub	sp, sp, #0x40
   305f4:	a9027bfd 	stp	x29, x30, [sp, #32]
   305f8:	f9001bf3 	str	x19, [sp, #48]
   305fc:	910083fd 	add	x29, sp, #0x20
   30600:	f940180c 	ldr	x12, [x0, #48]
   30604:	b4001a2c 	cbz	x12, 30948 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x358>
   30608:	9acc088d 	udiv	x13, x4, x12
   3060c:	f10009bf 	cmp	x13, #0x2
   30610:	54000062 	b.cs	3061c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2c>  // b.hs, b.nlast
   30614:	aa1f03e8 	mov	x8, xzr
   30618:	1400007e 	b	30810 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x220>
   3061c:	aa1f03e9 	mov	x9, xzr
   30620:	f9401c0e 	ldr	x14, [x0, #56]
   30624:	f9401008 	ldr	x8, [x0, #32]
   30628:	3941000f 	ldrb	w15, [x0, #64]
   3062c:	d1001190 	sub	x16, x12, #0x4
   30630:	d341fdd1 	lsr	x17, x14, #1
   30634:	91006112 	add	x18, x8, #0x18
   30638:	a9409406 	ldp	x6, x5, [x0, #8]
   3063c:	91008027 	add	x7, x1, #0x20
   30640:	5280004b 	mov	w11, #0x2                   	// #2
   30644:	aa0b03e8 	mov	x8, x11
   30648:	6f00e400 	movi	v0.2d, #0x0
   3064c:	6f00e401 	movi	v1.2d, #0x0
   30650:	b40004ae 	cbz	x14, 306e4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0xf4>
   30654:	aa0e03ea 	mov	x10, x14
   30658:	aa0703eb 	mov	x11, x7
   3065c:	aa1203f3 	mov	x19, x18
   30660:	6f00e402 	movi	v2.2d, #0x0
   30664:	6f00e403 	movi	v3.2d, #0x0
   30668:	6f00e404 	movi	v4.2d, #0x0
   3066c:	6f00e405 	movi	v5.2d, #0x0
   30670:	6f00e406 	movi	v6.2d, #0x0
   30674:	6f00e407 	movi	v7.2d, #0x0
   30678:	d503201f 	nop
   3067c:	d503201f 	nop
   30680:	3cde8270 	ldur	q16, [x19, #-24]
   30684:	6d7fca71 	ldp	d17, d18, [x19, #-8]
   30688:	ad7fd173 	ldp	q19, q20, [x11, #-16]
   3068c:	4fd01267 	fmla	v7.2d, v19.2d, v16.d[0]
   30690:	4fd01a66 	fmla	v6.2d, v19.2d, v16.d[1]
   30694:	4fd11265 	fmla	v5.2d, v19.2d, v17.d[0]
   30698:	4fd21264 	fmla	v4.2d, v19.2d, v18.d[0]
   3069c:	4fd01283 	fmla	v3.2d, v20.2d, v16.d[0]
   306a0:	4fd01a82 	fmla	v2.2d, v20.2d, v16.d[1]
   306a4:	4fd11281 	fmla	v1.2d, v20.2d, v17.d[0]
   306a8:	91008273 	add	x19, x19, #0x20
   306ac:	9100416b 	add	x11, x11, #0x10
   306b0:	f100054a 	subs	x10, x10, #0x1
   306b4:	4fd21280 	fmla	v0.2d, v20.2d, v18.d[0]
   306b8:	54fffe41 	b.ne	30680 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x90>  // b.any
   306bc:	3600022f 	tbz	w15, #0, 30700 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x110>
   306c0:	8b11012b 	add	x11, x9, x17
   306c4:	eb02017f 	cmp	x11, x2
   306c8:	54001122 	b.cs	308ec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2fc>  // b.hs, b.nlast
   306cc:	9b0c7d2a 	mul	x10, x9, x12
   306d0:	eb04015f 	cmp	x10, x4
   306d4:	54001022 	b.cs	308d8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2e8>  // b.hs, b.nlast
   306d8:	3ceb7830 	ldr	q16, [x1, x11, lsl #4]
   306dc:	3caa7870 	str	q16, [x3, x10, lsl #4]
   306e0:	14000012 	b	30728 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x138>
   306e4:	6f00e402 	movi	v2.2d, #0x0
   306e8:	6f00e403 	movi	v3.2d, #0x0
   306ec:	6f00e404 	movi	v4.2d, #0x0
   306f0:	6f00e405 	movi	v5.2d, #0x0
   306f4:	6f00e406 	movi	v6.2d, #0x0
   306f8:	6f00e407 	movi	v7.2d, #0x0
   306fc:	3707fe2f 	tbnz	w15, #0, 306c0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0xd0>
   30700:	eb02013f 	cmp	x9, x2
   30704:	54001162 	b.cs	30930 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x340>  // b.hs, b.nlast
   30708:	b4000fe5 	cbz	x5, 30904 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x314>
   3070c:	f94008ca 	ldr	x10, [x6, #16]
   30710:	b400104a 	cbz	x10, 30918 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x328>
   30714:	3ce97830 	ldr	q16, [x1, x9, lsl #4]
   30718:	f94004ca 	ldr	x10, [x6, #8]
   3071c:	fd400151 	ldr	d17, [x10]
   30720:	4fd11207 	fmla	v7.2d, v16.2d, v17.d[0]
   30724:	9b0c7d2a 	mul	x10, x9, x12
   30728:	8b0a020a 	add	x10, x16, x10
   3072c:	eb04015f 	cmp	x10, x4
   30730:	54000ca2 	b.cs	308c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2d4>  // b.hs, b.nlast
   30734:	3caa7867 	str	q7, [x3, x10, lsl #4]
   30738:	9100054b 	add	x11, x10, #0x1
   3073c:	eb04017f 	cmp	x11, x4
   30740:	54000c02 	b.cs	308c0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2d0>  // b.hs, b.nlast
   30744:	3cab7866 	str	q6, [x3, x11, lsl #4]
   30748:	9100094b 	add	x11, x10, #0x2
   3074c:	eb04017f 	cmp	x11, x4
   30750:	54000b82 	b.cs	308c0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2d0>  // b.hs, b.nlast
   30754:	3cab7865 	str	q5, [x3, x11, lsl #4]
   30758:	91000d4a 	add	x10, x10, #0x3
   3075c:	eb04015f 	cmp	x10, x4
   30760:	54000b22 	b.cs	308c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2d4>  // b.hs, b.nlast
   30764:	b2400133 	orr	x19, x9, #0x1
   30768:	3caa7864 	str	q4, [x3, x10, lsl #4]
   3076c:	3600014f 	tbz	w15, #0, 30794 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x1a4>
   30770:	8b11026b 	add	x11, x19, x17
   30774:	eb02017f 	cmp	x11, x2
   30778:	54000ba2 	b.cs	308ec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2fc>  // b.hs, b.nlast
   3077c:	9b0c7e6a 	mul	x10, x19, x12
   30780:	eb04015f 	cmp	x10, x4
   30784:	54000aa2 	b.cs	308d8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2e8>  // b.hs, b.nlast
   30788:	3ceb7824 	ldr	q4, [x1, x11, lsl #4]
   3078c:	3caa7864 	str	q4, [x3, x10, lsl #4]
   30790:	1400000a 	b	307b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x1c8>
   30794:	eb02027f 	cmp	x19, x2
   30798:	54000ca2 	b.cs	3092c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x33c>  // b.hs, b.nlast
   3079c:	b4000b45 	cbz	x5, 30904 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x314>
   307a0:	f94008ca 	ldr	x10, [x6, #16]
   307a4:	b4000baa 	cbz	x10, 30918 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x328>
   307a8:	3cf37824 	ldr	q4, [x1, x19, lsl #4]
   307ac:	f94004ca 	ldr	x10, [x6, #8]
   307b0:	fd400145 	ldr	d5, [x10]
   307b4:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   307b8:	b2400129 	orr	x9, x9, #0x1
   307bc:	9b0c412a 	madd	x10, x9, x12, x16
   307c0:	eb04015f 	cmp	x10, x4
   307c4:	54000802 	b.cs	308c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2d4>  // b.hs, b.nlast
   307c8:	3caa7863 	str	q3, [x3, x10, lsl #4]
   307cc:	91000549 	add	x9, x10, #0x1
   307d0:	eb04013f 	cmp	x9, x4
   307d4:	540006a2 	b.cs	308a8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2b8>  // b.hs, b.nlast
   307d8:	3ca97862 	str	q2, [x3, x9, lsl #4]
   307dc:	91000949 	add	x9, x10, #0x2
   307e0:	eb04013f 	cmp	x9, x4
   307e4:	54000622 	b.cs	308a8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2b8>  // b.hs, b.nlast
   307e8:	3ca97861 	str	q1, [x3, x9, lsl #4]
   307ec:	91000d4a 	add	x10, x10, #0x3
   307f0:	eb04015f 	cmp	x10, x4
   307f4:	54000682 	b.cs	308c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2d4>  // b.hs, b.nlast
   307f8:	9100090b 	add	x11, x8, #0x2
   307fc:	3caa7860 	str	q0, [x3, x10, lsl #4]
   30800:	910080e7 	add	x7, x7, #0x20
   30804:	eb0d017f 	cmp	x11, x13
   30808:	aa0803e9 	mov	x9, x8
   3080c:	54fff1c9 	b.ls	30644 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x54>  // b.plast
   30810:	eb0d011f 	cmp	x8, x13
   30814:	540002c2 	b.cs	3086c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x27c>  // b.hs, b.nlast
   30818:	eb080049 	subs	x9, x2, x8
   3081c:	54000303 	b.cc	3087c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x28c>  // b.lo, b.ul, b.last
   30820:	9b0c7d0a 	mul	x10, x8, x12
   30824:	eb0a0086 	subs	x6, x4, x10
   30828:	54000343 	b.cc	30890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj2_Kj4_EB5_+0x2a0>  // b.lo, b.ul, b.last
   3082c:	8b081028 	add	x8, x1, x8, lsl #4
   30830:	8b0a1065 	add	x5, x3, x10, lsl #4
   30834:	d503201f 	nop
   30838:	50edd8a1 	adr	x1, c34e <GCC_except_table0+0x1892>
   3083c:	5280004a 	mov	w10, #0x2                   	// #2
   30840:	a9007fec 	stp	x12, xzr, [sp]
   30844:	f9000bea 	str	x10, [sp, #16]
   30848:	528000c2 	mov	w2, #0x6                   	// #6
   3084c:	aa0803e3 	mov	x3, x8
   30850:	aa0903e4 	mov	x4, x9
   30854:	aa1f03e7 	mov	x7, xzr
   30858:	9400454a 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   3085c:	f9401bf3 	ldr	x19, [sp, #48]
   30860:	a9427bfd 	ldp	x29, x30, [sp, #32]
   30864:	910103ff 	add	sp, sp, #0x40
   30868:	d65f03c0 	ret
   3086c:	f9401bf3 	ldr	x19, [sp, #48]
   30870:	a9427bfd 	ldp	x29, x30, [sp, #32]
   30874:	910103ff 	add	sp, sp, #0x40
   30878:	d65f03c0 	ret
   3087c:	d503201f 	nop
   30880:	10366203 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   30884:	aa0803e0 	mov	x0, x8
   30888:	aa0203e1 	mov	x1, x2
   3088c:	9401587b 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30890:	d503201f 	nop
   30894:	103660a3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   30898:	aa0a03e0 	mov	x0, x10
   3089c:	aa0403e1 	mov	x1, x4
   308a0:	aa0403e2 	mov	x2, x4
   308a4:	94015875 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   308a8:	aa0903ea 	mov	x10, x9
   308ac:	d503201f 	nop
   308b0:	10366502 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   308b4:	aa0a03e0 	mov	x0, x10
   308b8:	aa0403e1 	mov	x1, x4
   308bc:	940154ff 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   308c0:	aa0b03ea 	mov	x10, x11
   308c4:	d503201f 	nop
   308c8:	10366442 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   308cc:	aa0a03e0 	mov	x0, x10
   308d0:	aa0403e1 	mov	x1, x4
   308d4:	940154f9 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   308d8:	d503201f 	nop
   308dc:	103662e2 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   308e0:	aa0a03e0 	mov	x0, x10
   308e4:	aa0403e1 	mov	x1, x4
   308e8:	940154f4 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   308ec:	d503201f 	nop
   308f0:	10366188 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   308f4:	aa0b03e0 	mov	x0, x11
   308f8:	aa0203e1 	mov	x1, x2
   308fc:	aa0803e2 	mov	x2, x8
   30900:	940154ee 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30904:	d503201f 	nop
   30908:	10365f42 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   3090c:	aa1f03e0 	mov	x0, xzr
   30910:	aa1f03e1 	mov	x1, xzr
   30914:	940154e9 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30918:	d503201f 	nop
   3091c:	10365f62 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   30920:	aa1f03e0 	mov	x0, xzr
   30924:	aa1f03e1 	mov	x1, xzr
   30928:	940154e4 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3092c:	aa1303e9 	mov	x9, x19
   30930:	d503201f 	nop
   30934:	10365d28 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   30938:	aa0903e0 	mov	x0, x9
   3093c:	aa0203e1 	mov	x1, x2
   30940:	aa0803e2 	mov	x2, x8
   30944:	940154dd 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30948:	d503201f 	nop
   3094c:	10365a20 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   30950:	940158fa 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000030960 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_>:
   30960:	d10103ff 	sub	sp, sp, #0x40
   30964:	a9027bfd 	stp	x29, x30, [sp, #32]
   30968:	f9001bf3 	str	x19, [sp, #48]
   3096c:	910083fd 	add	x29, sp, #0x20
   30970:	f940180c 	ldr	x12, [x0, #48]
   30974:	b40027ec 	cbz	x12, 30e70 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x510>
   30978:	9acc088d 	udiv	x13, x4, x12
   3097c:	f10011bf 	cmp	x13, #0x4
   30980:	54000062 	b.cs	3098c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x2c>  // b.hs, b.nlast
   30984:	aa1f03e8 	mov	x8, xzr
   30988:	140000e5 	b	30d1c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x3bc>
   3098c:	aa1f03e9 	mov	x9, xzr
   30990:	f9401c0e 	ldr	x14, [x0, #56]
   30994:	f9401008 	ldr	x8, [x0, #32]
   30998:	3941000f 	ldrb	w15, [x0, #64]
   3099c:	d1001190 	sub	x16, x12, #0x4
   309a0:	d341fdd1 	lsr	x17, x14, #1
   309a4:	91006112 	add	x18, x8, #0x18
   309a8:	a9409406 	ldp	x6, x5, [x0, #8]
   309ac:	91010027 	add	x7, x1, #0x40
   309b0:	5280008b 	mov	w11, #0x4                   	// #4
   309b4:	aa0b03e8 	mov	x8, x11
   309b8:	6f00e400 	movi	v0.2d, #0x0
   309bc:	6f00e401 	movi	v1.2d, #0x0
   309c0:	b400070e 	cbz	x14, 30aa0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x140>
   309c4:	aa0703ea 	mov	x10, x7
   309c8:	6f00e402 	movi	v2.2d, #0x0
   309cc:	6f00e403 	movi	v3.2d, #0x0
   309d0:	aa0e03eb 	mov	x11, x14
   309d4:	6f00e404 	movi	v4.2d, #0x0
   309d8:	6f00e405 	movi	v5.2d, #0x0
   309dc:	aa1203f3 	mov	x19, x18
   309e0:	6f00e406 	movi	v6.2d, #0x0
   309e4:	6f00e407 	movi	v7.2d, #0x0
   309e8:	6f00e410 	movi	v16.2d, #0x0
   309ec:	6f00e411 	movi	v17.2d, #0x0
   309f0:	6f00e412 	movi	v18.2d, #0x0
   309f4:	6f00e413 	movi	v19.2d, #0x0
   309f8:	6f00e414 	movi	v20.2d, #0x0
   309fc:	6f00e415 	movi	v21.2d, #0x0
   30a00:	6f00e416 	movi	v22.2d, #0x0
   30a04:	6f00e417 	movi	v23.2d, #0x0
   30a08:	d503201f 	nop
   30a0c:	d503201f 	nop
   30a10:	3cde8278 	ldur	q24, [x19, #-24]
   30a14:	ad7ee959 	ldp	q25, q26, [x10, #-48]
   30a18:	4fd81337 	fmla	v23.2d, v25.2d, v24.d[0]
   30a1c:	6d7ff27b 	ldp	d27, d28, [x19, #-8]
   30a20:	4fd81b36 	fmla	v22.2d, v25.2d, v24.d[1]
   30a24:	4fdb1335 	fmla	v21.2d, v25.2d, v27.d[0]
   30a28:	4fdc1334 	fmla	v20.2d, v25.2d, v28.d[0]
   30a2c:	4fd81353 	fmla	v19.2d, v26.2d, v24.d[0]
   30a30:	4fd81b52 	fmla	v18.2d, v26.2d, v24.d[1]
   30a34:	4fdb1351 	fmla	v17.2d, v26.2d, v27.d[0]
   30a38:	4fdc1350 	fmla	v16.2d, v26.2d, v28.d[0]
   30a3c:	ad7fe959 	ldp	q25, q26, [x10, #-16]
   30a40:	4fd81327 	fmla	v7.2d, v25.2d, v24.d[0]
   30a44:	4fd81b26 	fmla	v6.2d, v25.2d, v24.d[1]
   30a48:	4fdb1325 	fmla	v5.2d, v25.2d, v27.d[0]
   30a4c:	4fdc1324 	fmla	v4.2d, v25.2d, v28.d[0]
   30a50:	4fd81343 	fmla	v3.2d, v26.2d, v24.d[0]
   30a54:	4fd81b42 	fmla	v2.2d, v26.2d, v24.d[1]
   30a58:	4fdb1341 	fmla	v1.2d, v26.2d, v27.d[0]
   30a5c:	91008273 	add	x19, x19, #0x20
   30a60:	f100056b 	subs	x11, x11, #0x1
   30a64:	9100414a 	add	x10, x10, #0x10
   30a68:	4fdc1340 	fmla	v0.2d, v26.2d, v28.d[0]
   30a6c:	54fffd21 	b.ne	30a10 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0xb0>  // b.any
   30a70:	3600036f 	tbz	w15, #0, 30adc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x17c>
   30a74:	8b11012a 	add	x10, x9, x17
   30a78:	eb02015f 	cmp	x10, x2
   30a7c:	54001b22 	b.cs	30de0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x480>  // b.hs, b.nlast
   30a80:	9b0c7d2b 	mul	x11, x9, x12
   30a84:	eb04017f 	cmp	x11, x4
   30a88:	54001a22 	b.cs	30dcc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x46c>  // b.hs, b.nlast
   30a8c:	3cea7838 	ldr	q24, [x1, x10, lsl #4]
   30a90:	3cab7878 	str	q24, [x3, x11, lsl #4]
   30a94:	1400001c 	b	30b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x1a4>
   30a98:	d503201f 	nop
   30a9c:	d503201f 	nop
   30aa0:	6f00e402 	movi	v2.2d, #0x0
   30aa4:	6f00e403 	movi	v3.2d, #0x0
   30aa8:	6f00e404 	movi	v4.2d, #0x0
   30aac:	6f00e405 	movi	v5.2d, #0x0
   30ab0:	6f00e406 	movi	v6.2d, #0x0
   30ab4:	6f00e407 	movi	v7.2d, #0x0
   30ab8:	6f00e410 	movi	v16.2d, #0x0
   30abc:	6f00e411 	movi	v17.2d, #0x0
   30ac0:	6f00e412 	movi	v18.2d, #0x0
   30ac4:	6f00e413 	movi	v19.2d, #0x0
   30ac8:	6f00e414 	movi	v20.2d, #0x0
   30acc:	6f00e415 	movi	v21.2d, #0x0
   30ad0:	6f00e416 	movi	v22.2d, #0x0
   30ad4:	6f00e417 	movi	v23.2d, #0x0
   30ad8:	3707fcef 	tbnz	w15, #0, 30a74 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x114>
   30adc:	eb02013f 	cmp	x9, x2
   30ae0:	54001bc2 	b.cs	30e58 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4f8>  // b.hs, b.nlast
   30ae4:	b40018a5 	cbz	x5, 30df8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x498>
   30ae8:	f94008ca 	ldr	x10, [x6, #16]
   30aec:	b400190a 	cbz	x10, 30e0c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4ac>
   30af0:	3ce97838 	ldr	q24, [x1, x9, lsl #4]
   30af4:	f94004ca 	ldr	x10, [x6, #8]
   30af8:	fd400159 	ldr	d25, [x10]
   30afc:	4fd91317 	fmla	v23.2d, v24.2d, v25.d[0]
   30b00:	9b0c7d2b 	mul	x11, x9, x12
   30b04:	8b0b020a 	add	x10, x16, x11
   30b08:	eb04015f 	cmp	x10, x4
   30b0c:	54001562 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30b10:	3caa7877 	str	q23, [x3, x10, lsl #4]
   30b14:	9100054b 	add	x11, x10, #0x1
   30b18:	eb04017f 	cmp	x11, x4
   30b1c:	540014c2 	b.cs	30db4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x454>  // b.hs, b.nlast
   30b20:	3cab7876 	str	q22, [x3, x11, lsl #4]
   30b24:	9100094b 	add	x11, x10, #0x2
   30b28:	eb04017f 	cmp	x11, x4
   30b2c:	54001442 	b.cs	30db4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x454>  // b.hs, b.nlast
   30b30:	3cab7875 	str	q21, [x3, x11, lsl #4]
   30b34:	91000d4a 	add	x10, x10, #0x3
   30b38:	eb04015f 	cmp	x10, x4
   30b3c:	540013e2 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30b40:	b240012b 	orr	x11, x9, #0x1
   30b44:	3caa7874 	str	q20, [x3, x10, lsl #4]
   30b48:	3600014f 	tbz	w15, #0, 30b70 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x210>
   30b4c:	8b11016a 	add	x10, x11, x17
   30b50:	eb02015f 	cmp	x10, x2
   30b54:	54001462 	b.cs	30de0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x480>  // b.hs, b.nlast
   30b58:	9b0c7d6b 	mul	x11, x11, x12
   30b5c:	eb04017f 	cmp	x11, x4
   30b60:	54001362 	b.cs	30dcc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x46c>  // b.hs, b.nlast
   30b64:	3cea7834 	ldr	q20, [x1, x10, lsl #4]
   30b68:	3cab7874 	str	q20, [x3, x11, lsl #4]
   30b6c:	1400000a 	b	30b94 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x234>
   30b70:	eb02017f 	cmp	x11, x2
   30b74:	54001622 	b.cs	30e38 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4d8>  // b.hs, b.nlast
   30b78:	b4001405 	cbz	x5, 30df8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x498>
   30b7c:	f94008ca 	ldr	x10, [x6, #16]
   30b80:	b400146a 	cbz	x10, 30e0c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4ac>
   30b84:	3ceb7834 	ldr	q20, [x1, x11, lsl #4]
   30b88:	f94004ca 	ldr	x10, [x6, #8]
   30b8c:	fd400155 	ldr	d21, [x10]
   30b90:	4fd51293 	fmla	v19.2d, v20.2d, v21.d[0]
   30b94:	b240012a 	orr	x10, x9, #0x1
   30b98:	9b0c414a 	madd	x10, x10, x12, x16
   30b9c:	eb04015f 	cmp	x10, x4
   30ba0:	540010c2 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30ba4:	3caa7873 	str	q19, [x3, x10, lsl #4]
   30ba8:	9100054b 	add	x11, x10, #0x1
   30bac:	eb04017f 	cmp	x11, x4
   30bb0:	54001022 	b.cs	30db4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x454>  // b.hs, b.nlast
   30bb4:	3cab7872 	str	q18, [x3, x11, lsl #4]
   30bb8:	9100094b 	add	x11, x10, #0x2
   30bbc:	eb04017f 	cmp	x11, x4
   30bc0:	54000fa2 	b.cs	30db4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x454>  // b.hs, b.nlast
   30bc4:	3cab7871 	str	q17, [x3, x11, lsl #4]
   30bc8:	91000d4a 	add	x10, x10, #0x3
   30bcc:	eb04015f 	cmp	x10, x4
   30bd0:	54000f42 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30bd4:	b27f012b 	orr	x11, x9, #0x2
   30bd8:	3caa7870 	str	q16, [x3, x10, lsl #4]
   30bdc:	3600014f 	tbz	w15, #0, 30c04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x2a4>
   30be0:	8b11016a 	add	x10, x11, x17
   30be4:	eb02015f 	cmp	x10, x2
   30be8:	54000fc2 	b.cs	30de0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x480>  // b.hs, b.nlast
   30bec:	9b0c7d6b 	mul	x11, x11, x12
   30bf0:	eb04017f 	cmp	x11, x4
   30bf4:	54000ec2 	b.cs	30dcc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x46c>  // b.hs, b.nlast
   30bf8:	3cea7830 	ldr	q16, [x1, x10, lsl #4]
   30bfc:	3cab7870 	str	q16, [x3, x11, lsl #4]
   30c00:	1400000a 	b	30c28 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x2c8>
   30c04:	eb02017f 	cmp	x11, x2
   30c08:	54001262 	b.cs	30e54 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4f4>  // b.hs, b.nlast
   30c0c:	b4000f65 	cbz	x5, 30df8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x498>
   30c10:	f94008ca 	ldr	x10, [x6, #16]
   30c14:	b4000fca 	cbz	x10, 30e0c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4ac>
   30c18:	3ceb7830 	ldr	q16, [x1, x11, lsl #4]
   30c1c:	f94004ca 	ldr	x10, [x6, #8]
   30c20:	fd400151 	ldr	d17, [x10]
   30c24:	4fd11207 	fmla	v7.2d, v16.2d, v17.d[0]
   30c28:	b27f012a 	orr	x10, x9, #0x2
   30c2c:	9b0c414a 	madd	x10, x10, x12, x16
   30c30:	eb04015f 	cmp	x10, x4
   30c34:	54000c22 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30c38:	3caa7867 	str	q7, [x3, x10, lsl #4]
   30c3c:	9100054b 	add	x11, x10, #0x1
   30c40:	eb04017f 	cmp	x11, x4
   30c44:	54000b82 	b.cs	30db4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x454>  // b.hs, b.nlast
   30c48:	3cab7866 	str	q6, [x3, x11, lsl #4]
   30c4c:	9100094b 	add	x11, x10, #0x2
   30c50:	eb04017f 	cmp	x11, x4
   30c54:	54000b02 	b.cs	30db4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x454>  // b.hs, b.nlast
   30c58:	3cab7865 	str	q5, [x3, x11, lsl #4]
   30c5c:	91000d4a 	add	x10, x10, #0x3
   30c60:	eb04015f 	cmp	x10, x4
   30c64:	54000aa2 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30c68:	b240052b 	orr	x11, x9, #0x3
   30c6c:	3caa7864 	str	q4, [x3, x10, lsl #4]
   30c70:	3600018f 	tbz	w15, #0, 30ca0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x340>
   30c74:	8b11016a 	add	x10, x11, x17
   30c78:	eb02015f 	cmp	x10, x2
   30c7c:	54000b22 	b.cs	30de0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x480>  // b.hs, b.nlast
   30c80:	9b0c7d6b 	mul	x11, x11, x12
   30c84:	eb04017f 	cmp	x11, x4
   30c88:	54000a22 	b.cs	30dcc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x46c>  // b.hs, b.nlast
   30c8c:	3cea7824 	ldr	q4, [x1, x10, lsl #4]
   30c90:	3cab7864 	str	q4, [x3, x11, lsl #4]
   30c94:	1400000c 	b	30cc4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x364>
   30c98:	d503201f 	nop
   30c9c:	d503201f 	nop
   30ca0:	eb02017f 	cmp	x11, x2
   30ca4:	54000ca2 	b.cs	30e38 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4d8>  // b.hs, b.nlast
   30ca8:	b4000a85 	cbz	x5, 30df8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x498>
   30cac:	f94008ca 	ldr	x10, [x6, #16]
   30cb0:	b4000aea 	cbz	x10, 30e0c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4ac>
   30cb4:	3ceb7824 	ldr	q4, [x1, x11, lsl #4]
   30cb8:	f94004ca 	ldr	x10, [x6, #8]
   30cbc:	fd400145 	ldr	d5, [x10]
   30cc0:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   30cc4:	b2400529 	orr	x9, x9, #0x3
   30cc8:	9b0c412a 	madd	x10, x9, x12, x16
   30ccc:	eb04015f 	cmp	x10, x4
   30cd0:	54000742 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30cd4:	3caa7863 	str	q3, [x3, x10, lsl #4]
   30cd8:	91000549 	add	x9, x10, #0x1
   30cdc:	eb04013f 	cmp	x9, x4
   30ce0:	54000a02 	b.cs	30e20 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4c0>  // b.hs, b.nlast
   30ce4:	3ca97862 	str	q2, [x3, x9, lsl #4]
   30ce8:	91000949 	add	x9, x10, #0x2
   30cec:	eb04013f 	cmp	x9, x4
   30cf0:	54000982 	b.cs	30e20 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x4c0>  // b.hs, b.nlast
   30cf4:	3ca97861 	str	q1, [x3, x9, lsl #4]
   30cf8:	91000d4a 	add	x10, x10, #0x3
   30cfc:	eb04015f 	cmp	x10, x4
   30d00:	540005c2 	b.cs	30db8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x458>  // b.hs, b.nlast
   30d04:	9100110b 	add	x11, x8, #0x4
   30d08:	3caa7860 	str	q0, [x3, x10, lsl #4]
   30d0c:	910100e7 	add	x7, x7, #0x40
   30d10:	eb0d017f 	cmp	x11, x13
   30d14:	aa0803e9 	mov	x9, x8
   30d18:	54ffe4e9 	b.ls	309b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x54>  // b.plast
   30d1c:	eb0d011f 	cmp	x8, x13
   30d20:	540002c2 	b.cs	30d78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x418>  // b.hs, b.nlast
   30d24:	eb080049 	subs	x9, x2, x8
   30d28:	54000303 	b.cc	30d88 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x428>  // b.lo, b.ul, b.last
   30d2c:	9b0c7d0a 	mul	x10, x8, x12
   30d30:	eb0a0086 	subs	x6, x4, x10
   30d34:	54000343 	b.cc	30d9c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_KBT_EB5_+0x43c>  // b.lo, b.ul, b.last
   30d38:	8b081028 	add	x8, x1, x8, lsl #4
   30d3c:	8b0a1065 	add	x5, x3, x10, lsl #4
   30d40:	d503201f 	nop
   30d44:	50edb041 	adr	x1, c34e <GCC_except_table0+0x1892>
   30d48:	5280004a 	mov	w10, #0x2                   	// #2
   30d4c:	a9007fec 	stp	x12, xzr, [sp]
   30d50:	f9000bea 	str	x10, [sp, #16]
   30d54:	528000c2 	mov	w2, #0x6                   	// #6
   30d58:	aa0803e3 	mov	x3, x8
   30d5c:	aa0903e4 	mov	x4, x9
   30d60:	aa1f03e7 	mov	x7, xzr
   30d64:	94004407 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   30d68:	f9401bf3 	ldr	x19, [sp, #48]
   30d6c:	a9427bfd 	ldp	x29, x30, [sp, #32]
   30d70:	910103ff 	add	sp, sp, #0x40
   30d74:	d65f03c0 	ret
   30d78:	f9401bf3 	ldr	x19, [sp, #48]
   30d7c:	a9427bfd 	ldp	x29, x30, [sp, #32]
   30d80:	910103ff 	add	sp, sp, #0x40
   30d84:	d65f03c0 	ret
   30d88:	d503201f 	nop
   30d8c:	103639a3 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   30d90:	aa0803e0 	mov	x0, x8
   30d94:	aa0203e1 	mov	x1, x2
   30d98:	94015738 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30d9c:	d503201f 	nop
   30da0:	10363843 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   30da4:	aa0a03e0 	mov	x0, x10
   30da8:	aa0403e1 	mov	x1, x4
   30dac:	aa0403e2 	mov	x2, x4
   30db0:	94015732 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   30db4:	aa0b03ea 	mov	x10, x11
   30db8:	d503201f 	nop
   30dbc:	10363ca2 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   30dc0:	aa0a03e0 	mov	x0, x10
   30dc4:	aa0403e1 	mov	x1, x4
   30dc8:	940153bc 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30dcc:	d503201f 	nop
   30dd0:	10363b42 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   30dd4:	aa0b03e0 	mov	x0, x11
   30dd8:	aa0403e1 	mov	x1, x4
   30ddc:	940153b7 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30de0:	d503201f 	nop
   30de4:	103639e8 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   30de8:	aa0a03e0 	mov	x0, x10
   30dec:	aa0203e1 	mov	x1, x2
   30df0:	aa0803e2 	mov	x2, x8
   30df4:	940153b1 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30df8:	d503201f 	nop
   30dfc:	103637a2 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   30e00:	aa1f03e0 	mov	x0, xzr
   30e04:	aa1f03e1 	mov	x1, xzr
   30e08:	940153ac 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30e0c:	d503201f 	nop
   30e10:	103637c2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   30e14:	aa1f03e0 	mov	x0, xzr
   30e18:	aa1f03e1 	mov	x1, xzr
   30e1c:	940153a7 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30e20:	aa0903ea 	mov	x10, x9
   30e24:	d503201f 	nop
   30e28:	10363942 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   30e2c:	aa0a03e0 	mov	x0, x10
   30e30:	aa0403e1 	mov	x1, x4
   30e34:	940153a1 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30e38:	aa0b03e9 	mov	x9, x11
   30e3c:	d503201f 	nop
   30e40:	103634c8 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   30e44:	aa0903e0 	mov	x0, x9
   30e48:	aa0203e1 	mov	x1, x2
   30e4c:	aa0803e2 	mov	x2, x8
   30e50:	9401539a 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30e54:	aa0b03e9 	mov	x9, x11
   30e58:	d503201f 	nop
   30e5c:	103633e8 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   30e60:	aa0903e0 	mov	x0, x9
   30e64:	aa0203e1 	mov	x1, x2
   30e68:	aa0803e2 	mov	x2, x8
   30e6c:	94015393 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   30e70:	d503201f 	nop
   30e74:	103630e0 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   30e78:	940157b0 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000030e80 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_>:
   30e80:	d10103ff 	sub	sp, sp, #0x40
   30e84:	a9027bfd 	stp	x29, x30, [sp, #32]
   30e88:	a9034ff4 	stp	x20, x19, [sp, #48]
   30e8c:	910083fd 	add	x29, sp, #0x20
   30e90:	f940180c 	ldr	x12, [x0, #48]
   30e94:	b400202c 	cbz	x12, 31298 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x418>
   30e98:	9acc088d 	udiv	x13, x4, x12
   30e9c:	f10011bf 	cmp	x13, #0x4
   30ea0:	54000062 	b.cs	30eac <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x2c>  // b.hs, b.nlast
   30ea4:	aa1f03e9 	mov	x9, xzr
   30ea8:	140000ae 	b	31160 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x2e0>
   30eac:	aa1f03e8 	mov	x8, xzr
   30eb0:	f9401c0e 	ldr	x14, [x0, #56]
   30eb4:	d100058f 	sub	x15, x12, #0x1
   30eb8:	f9401010 	ldr	x16, [x0, #32]
   30ebc:	39410011 	ldrb	w17, [x0, #64]
   30ec0:	d341fdd2 	lsr	x18, x14, #1
   30ec4:	927ff9c5 	and	x5, x14, #0xfffffffffffffffe
   30ec8:	a9409807 	ldp	x7, x6, [x0, #8]
   30ecc:	9100c033 	add	x19, x1, #0x30
   30ed0:	5280008b 	mov	w11, #0x4                   	// #4
   30ed4:	aa0b03e9 	mov	x9, x11
   30ed8:	b400014e 	cbz	x14, 30f00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x80>
   30edc:	f10005df 	cmp	x14, #0x1
   30ee0:	540001a1 	b.ne	30f14 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x94>  // b.any
   30ee4:	aa1f03ea 	mov	x10, xzr
   30ee8:	6f00e400 	movi	v0.2d, #0x0
   30eec:	6f00e401 	movi	v1.2d, #0x0
   30ef0:	6f00e402 	movi	v2.2d, #0x0
   30ef4:	6f00e403 	movi	v3.2d, #0x0
   30ef8:	1400001f 	b	30f74 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0xf4>
   30efc:	d503201f 	nop
   30f00:	6f00e400 	movi	v0.2d, #0x0
   30f04:	6f00e401 	movi	v1.2d, #0x0
   30f08:	6f00e402 	movi	v2.2d, #0x0
   30f0c:	6f00e403 	movi	v3.2d, #0x0
   30f10:	14000023 	b	30f9c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x11c>
   30f14:	aa1f03ea 	mov	x10, xzr
   30f18:	6f00e400 	movi	v0.2d, #0x0
   30f1c:	aa1303eb 	mov	x11, x19
   30f20:	91002214 	add	x20, x16, #0x8
   30f24:	6f00e401 	movi	v1.2d, #0x0
   30f28:	6f00e402 	movi	v2.2d, #0x0
   30f2c:	6f00e403 	movi	v3.2d, #0x0
   30f30:	ad7f1564 	ldp	q4, q5, [x11, #-32]
   30f34:	6d7f9e86 	ldp	d6, d7, [x20, #-8]
   30f38:	4fc61083 	fmla	v3.2d, v4.2d, v6.d[0]
   30f3c:	4fc610a2 	fmla	v2.2d, v5.2d, v6.d[0]
   30f40:	ad404164 	ldp	q4, q16, [x11]
   30f44:	4fc61081 	fmla	v1.2d, v4.2d, v6.d[0]
   30f48:	4fc61200 	fmla	v0.2d, v16.2d, v6.d[0]
   30f4c:	4fc710a3 	fmla	v3.2d, v5.2d, v7.d[0]
   30f50:	4fc71082 	fmla	v2.2d, v4.2d, v7.d[0]
   30f54:	4fc71201 	fmla	v1.2d, v16.2d, v7.d[0]
   30f58:	3cc20d64 	ldr	q4, [x11, #32]!
   30f5c:	4fc71080 	fmla	v0.2d, v4.2d, v7.d[0]
   30f60:	9100094a 	add	x10, x10, #0x2
   30f64:	91004294 	add	x20, x20, #0x10
   30f68:	eb0a00bf 	cmp	x5, x10
   30f6c:	54fffe21 	b.ne	30f30 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0xb0>  // b.any
   30f70:	3600016e 	tbz	w14, #0, 30f9c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x11c>
   30f74:	b240010b 	orr	x11, x8, #0x1
   30f78:	fc6a7a04 	ldr	d4, [x16, x10, lsl #3]
   30f7c:	8b0a016a 	add	x10, x11, x10
   30f80:	8b0a102a 	add	x10, x1, x10, lsl #4
   30f84:	ad401945 	ldp	q5, q6, [x10]
   30f88:	4fc410a3 	fmla	v3.2d, v5.2d, v4.d[0]
   30f8c:	4fc410c2 	fmla	v2.2d, v6.2d, v4.d[0]
   30f90:	ad411945 	ldp	q5, q6, [x10, #32]
   30f94:	4fc410a1 	fmla	v1.2d, v5.2d, v4.d[0]
   30f98:	4fc410c0 	fmla	v0.2d, v6.2d, v4.d[0]
   30f9c:	360006b1 	tbz	w17, #0, 31070 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x1f0>
   30fa0:	8b12010a 	add	x10, x8, x18
   30fa4:	eb02015f 	cmp	x10, x2
   30fa8:	540013c2 	b.cs	31220 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3a0>  // b.hs, b.nlast
   30fac:	9b0c7d0b 	mul	x11, x8, x12
   30fb0:	eb04017f 	cmp	x11, x4
   30fb4:	540012c2 	b.cs	3120c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x38c>  // b.hs, b.nlast
   30fb8:	3cea7824 	ldr	q4, [x1, x10, lsl #4]
   30fbc:	3cab7864 	str	q4, [x3, x11, lsl #4]
   30fc0:	8b0b01ea 	add	x10, x15, x11
   30fc4:	eb04015f 	cmp	x10, x4
   30fc8:	54001182 	b.cs	311f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x378>  // b.hs, b.nlast
   30fcc:	3caa7863 	str	q3, [x3, x10, lsl #4]
   30fd0:	b240010b 	orr	x11, x8, #0x1
   30fd4:	8b12016a 	add	x10, x11, x18
   30fd8:	eb02015f 	cmp	x10, x2
   30fdc:	54001222 	b.cs	31220 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3a0>  // b.hs, b.nlast
   30fe0:	9b0c7d6b 	mul	x11, x11, x12
   30fe4:	eb04017f 	cmp	x11, x4
   30fe8:	54001122 	b.cs	3120c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x38c>  // b.hs, b.nlast
   30fec:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   30ff0:	3cab7863 	str	q3, [x3, x11, lsl #4]
   30ff4:	b240010a 	orr	x10, x8, #0x1
   30ff8:	9b0c3d4a 	madd	x10, x10, x12, x15
   30ffc:	eb04015f 	cmp	x10, x4
   31000:	54000fc2 	b.cs	311f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x378>  // b.hs, b.nlast
   31004:	3caa7862 	str	q2, [x3, x10, lsl #4]
   31008:	b27f010b 	orr	x11, x8, #0x2
   3100c:	8b12016a 	add	x10, x11, x18
   31010:	eb02015f 	cmp	x10, x2
   31014:	54001062 	b.cs	31220 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3a0>  // b.hs, b.nlast
   31018:	9b0c7d6b 	mul	x11, x11, x12
   3101c:	eb04017f 	cmp	x11, x4
   31020:	54000f62 	b.cs	3120c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x38c>  // b.hs, b.nlast
   31024:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   31028:	3cab7862 	str	q2, [x3, x11, lsl #4]
   3102c:	b27f010a 	orr	x10, x8, #0x2
   31030:	9b0c3d4a 	madd	x10, x10, x12, x15
   31034:	eb04015f 	cmp	x10, x4
   31038:	54000e02 	b.cs	311f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x378>  // b.hs, b.nlast
   3103c:	3caa7861 	str	q1, [x3, x10, lsl #4]
   31040:	b240050b 	orr	x11, x8, #0x3
   31044:	8b12016a 	add	x10, x11, x18
   31048:	eb02015f 	cmp	x10, x2
   3104c:	54000ea2 	b.cs	31220 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3a0>  // b.hs, b.nlast
   31050:	9b0c7d6b 	mul	x11, x11, x12
   31054:	eb04017f 	cmp	x11, x4
   31058:	54000da2 	b.cs	3120c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x38c>  // b.hs, b.nlast
   3105c:	3cea7821 	ldr	q1, [x1, x10, lsl #4]
   31060:	3cab7861 	str	q1, [x3, x11, lsl #4]
   31064:	14000035 	b	31138 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x2b8>
   31068:	d503201f 	nop
   3106c:	d503201f 	nop
   31070:	eb02011f 	cmp	x8, x2
   31074:	54001062 	b.cs	31280 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x400>  // b.hs, b.nlast
   31078:	b4000f86 	cbz	x6, 31268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3e8>
   3107c:	f94008ea 	ldr	x10, [x7, #16]
   31080:	b4000dca 	cbz	x10, 31238 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3b8>
   31084:	9b0c3d0a 	madd	x10, x8, x12, x15
   31088:	eb04015f 	cmp	x10, x4
   3108c:	54000b62 	b.cs	311f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x378>  // b.hs, b.nlast
   31090:	3ce87824 	ldr	q4, [x1, x8, lsl #4]
   31094:	f94004eb 	ldr	x11, [x7, #8]
   31098:	fd400165 	ldr	d5, [x11]
   3109c:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   310a0:	3caa7863 	str	q3, [x3, x10, lsl #4]
   310a4:	b240010b 	orr	x11, x8, #0x1
   310a8:	eb02017f 	cmp	x11, x2
   310ac:	54000d02 	b.cs	3124c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3cc>  // b.hs, b.nlast
   310b0:	f94008ea 	ldr	x10, [x7, #16]
   310b4:	b4000c2a 	cbz	x10, 31238 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3b8>
   310b8:	b240010a 	orr	x10, x8, #0x1
   310bc:	9b0c3d4a 	madd	x10, x10, x12, x15
   310c0:	eb04015f 	cmp	x10, x4
   310c4:	540009a2 	b.cs	311f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x378>  // b.hs, b.nlast
   310c8:	3ceb7823 	ldr	q3, [x1, x11, lsl #4]
   310cc:	f94004eb 	ldr	x11, [x7, #8]
   310d0:	fd400164 	ldr	d4, [x11]
   310d4:	4fc41062 	fmla	v2.2d, v3.2d, v4.d[0]
   310d8:	3caa7862 	str	q2, [x3, x10, lsl #4]
   310dc:	b27f010b 	orr	x11, x8, #0x2
   310e0:	eb02017f 	cmp	x11, x2
   310e4:	54000b42 	b.cs	3124c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3cc>  // b.hs, b.nlast
   310e8:	f94008ea 	ldr	x10, [x7, #16]
   310ec:	b4000a6a 	cbz	x10, 31238 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3b8>
   310f0:	b27f010a 	orr	x10, x8, #0x2
   310f4:	9b0c3d4a 	madd	x10, x10, x12, x15
   310f8:	eb04015f 	cmp	x10, x4
   310fc:	540007e2 	b.cs	311f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x378>  // b.hs, b.nlast
   31100:	3ceb7822 	ldr	q2, [x1, x11, lsl #4]
   31104:	f94004eb 	ldr	x11, [x7, #8]
   31108:	fd400163 	ldr	d3, [x11]
   3110c:	4fc31041 	fmla	v1.2d, v2.2d, v3.d[0]
   31110:	3caa7861 	str	q1, [x3, x10, lsl #4]
   31114:	b240050a 	orr	x10, x8, #0x3
   31118:	eb02015f 	cmp	x10, x2
   3111c:	54000b02 	b.cs	3127c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3fc>  // b.hs, b.nlast
   31120:	f94008eb 	ldr	x11, [x7, #16]
   31124:	b40008ab 	cbz	x11, 31238 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x3b8>
   31128:	3cea7821 	ldr	q1, [x1, x10, lsl #4]
   3112c:	f94004ea 	ldr	x10, [x7, #8]
   31130:	fd400142 	ldr	d2, [x10]
   31134:	4fc21020 	fmla	v0.2d, v1.2d, v2.d[0]
   31138:	b2400508 	orr	x8, x8, #0x3
   3113c:	9b0c3d0a 	madd	x10, x8, x12, x15
   31140:	eb04015f 	cmp	x10, x4
   31144:	540005a2 	b.cs	311f8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x378>  // b.hs, b.nlast
   31148:	9100112b 	add	x11, x9, #0x4
   3114c:	3caa7860 	str	q0, [x3, x10, lsl #4]
   31150:	91010273 	add	x19, x19, #0x40
   31154:	eb0d017f 	cmp	x11, x13
   31158:	aa0903e8 	mov	x8, x9
   3115c:	54ffebc9 	b.ls	30ed4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x54>  // b.plast
   31160:	eb0d013f 	cmp	x9, x13
   31164:	540002c2 	b.cs	311bc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x33c>  // b.hs, b.nlast
   31168:	eb090048 	subs	x8, x2, x9
   3116c:	54000303 	b.cc	311cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x34c>  // b.lo, b.ul, b.last
   31170:	9b0c7d2a 	mul	x10, x9, x12
   31174:	eb0a0086 	subs	x6, x4, x10
   31178:	54000343 	b.cc	311e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj1_EB5_+0x360>  // b.lo, b.ul, b.last
   3117c:	8b091029 	add	x9, x1, x9, lsl #4
   31180:	8b0a1065 	add	x5, x3, x10, lsl #4
   31184:	d503201f 	nop
   31188:	50ed8e21 	adr	x1, c34e <GCC_except_table0+0x1892>
   3118c:	5280004a 	mov	w10, #0x2                   	// #2
   31190:	a9007fec 	stp	x12, xzr, [sp]
   31194:	f9000bea 	str	x10, [sp, #16]
   31198:	528000c2 	mov	w2, #0x6                   	// #6
   3119c:	aa0903e3 	mov	x3, x9
   311a0:	aa0803e4 	mov	x4, x8
   311a4:	aa1f03e7 	mov	x7, xzr
   311a8:	940042f6 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   311ac:	a9434ff4 	ldp	x20, x19, [sp, #48]
   311b0:	a9427bfd 	ldp	x29, x30, [sp, #32]
   311b4:	910103ff 	add	sp, sp, #0x40
   311b8:	d65f03c0 	ret
   311bc:	a9434ff4 	ldp	x20, x19, [sp, #48]
   311c0:	a9427bfd 	ldp	x29, x30, [sp, #32]
   311c4:	910103ff 	add	sp, sp, #0x40
   311c8:	d65f03c0 	ret
   311cc:	d503201f 	nop
   311d0:	10361783 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   311d4:	aa0903e0 	mov	x0, x9
   311d8:	aa0203e1 	mov	x1, x2
   311dc:	94015627 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   311e0:	d503201f 	nop
   311e4:	10361623 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   311e8:	aa0a03e0 	mov	x0, x10
   311ec:	aa0403e1 	mov	x1, x4
   311f0:	aa0403e2 	mov	x2, x4
   311f4:	94015621 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   311f8:	d503201f 	nop
   311fc:	10361aa2 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   31200:	aa0a03e0 	mov	x0, x10
   31204:	aa0403e1 	mov	x1, x4
   31208:	940152ac 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3120c:	d503201f 	nop
   31210:	10361942 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   31214:	aa0b03e0 	mov	x0, x11
   31218:	aa0403e1 	mov	x1, x4
   3121c:	940152a7 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31220:	d503201f 	nop
   31224:	103617e8 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   31228:	aa0a03e0 	mov	x0, x10
   3122c:	aa0203e1 	mov	x1, x2
   31230:	aa0803e2 	mov	x2, x8
   31234:	940152a1 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31238:	d503201f 	nop
   3123c:	10361662 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   31240:	aa1f03e0 	mov	x0, xzr
   31244:	aa1f03e1 	mov	x1, xzr
   31248:	9401529c 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3124c:	aa0b03e8 	mov	x8, x11
   31250:	d503201f 	nop
   31254:	10361429 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   31258:	aa0803e0 	mov	x0, x8
   3125c:	aa0203e1 	mov	x1, x2
   31260:	aa0903e2 	mov	x2, x9
   31264:	94015295 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31268:	d503201f 	nop
   3126c:	10361422 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   31270:	aa1f03e0 	mov	x0, xzr
   31274:	aa1f03e1 	mov	x1, xzr
   31278:	94015290 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3127c:	aa0a03e8 	mov	x8, x10
   31280:	d503201f 	nop
   31284:	103612a9 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   31288:	aa0803e0 	mov	x0, x8
   3128c:	aa0203e1 	mov	x1, x2
   31290:	aa0903e2 	mov	x2, x9
   31294:	94015289 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31298:	d503201f 	nop
   3129c:	10360fa0 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   312a0:	940156a6 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

00000000000312b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_>:
   312b0:	d10103ff 	sub	sp, sp, #0x40
   312b4:	a9027bfd 	stp	x29, x30, [sp, #32]
   312b8:	f9001bf3 	str	x19, [sp, #48]
   312bc:	910083fd 	add	x29, sp, #0x20
   312c0:	f940180c 	ldr	x12, [x0, #48]
   312c4:	b4001e4c 	cbz	x12, 3168c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3dc>
   312c8:	9acc088d 	udiv	x13, x4, x12
   312cc:	f10011bf 	cmp	x13, #0x4
   312d0:	54000062 	b.cs	312dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x2c>  // b.hs, b.nlast
   312d4:	aa1f03e8 	mov	x8, xzr
   312d8:	140000a6 	b	31570 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x2c0>
   312dc:	aa1f03e9 	mov	x9, xzr
   312e0:	f9401c0e 	ldr	x14, [x0, #56]
   312e4:	f940100f 	ldr	x15, [x0, #32]
   312e8:	39410010 	ldrb	w16, [x0, #64]
   312ec:	d1000991 	sub	x17, x12, #0x2
   312f0:	d341fdd2 	lsr	x18, x14, #1
   312f4:	a9409406 	ldp	x6, x5, [x0, #8]
   312f8:	91010027 	add	x7, x1, #0x40
   312fc:	5280008b 	mov	w11, #0x4                   	// #4
   31300:	aa0b03e8 	mov	x8, x11
   31304:	6f00e400 	movi	v0.2d, #0x0
   31308:	6f00e401 	movi	v1.2d, #0x0
   3130c:	b400044e 	cbz	x14, 31394 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0xe4>
   31310:	aa0703ea 	mov	x10, x7
   31314:	aa0e03eb 	mov	x11, x14
   31318:	aa0f03f3 	mov	x19, x15
   3131c:	6f00e402 	movi	v2.2d, #0x0
   31320:	6f00e403 	movi	v3.2d, #0x0
   31324:	6f00e404 	movi	v4.2d, #0x0
   31328:	6f00e405 	movi	v5.2d, #0x0
   3132c:	6f00e406 	movi	v6.2d, #0x0
   31330:	6f00e407 	movi	v7.2d, #0x0
   31334:	3cc10670 	ldr	q16, [x19], #16
   31338:	ad7ec951 	ldp	q17, q18, [x10, #-48]
   3133c:	4fd01227 	fmla	v7.2d, v17.2d, v16.d[0]
   31340:	4fd01a26 	fmla	v6.2d, v17.2d, v16.d[1]
   31344:	4fd01245 	fmla	v5.2d, v18.2d, v16.d[0]
   31348:	4fd01a44 	fmla	v4.2d, v18.2d, v16.d[1]
   3134c:	ad7fc951 	ldp	q17, q18, [x10, #-16]
   31350:	4fd01223 	fmla	v3.2d, v17.2d, v16.d[0]
   31354:	4fd01a22 	fmla	v2.2d, v17.2d, v16.d[1]
   31358:	4fd01241 	fmla	v1.2d, v18.2d, v16.d[0]
   3135c:	f100056b 	subs	x11, x11, #0x1
   31360:	9100414a 	add	x10, x10, #0x10
   31364:	4fd01a40 	fmla	v0.2d, v18.2d, v16.d[1]
   31368:	54fffe61 	b.ne	31334 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x84>  // b.any
   3136c:	36000230 	tbz	w16, #0, 313b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x100>
   31370:	8b12012a 	add	x10, x9, x18
   31374:	eb02015f 	cmp	x10, x2
   31378:	540015c2 	b.cs	31630 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x380>  // b.hs, b.nlast
   3137c:	9b0c7d2b 	mul	x11, x9, x12
   31380:	eb04017f 	cmp	x11, x4
   31384:	540014c2 	b.cs	3161c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x36c>  // b.hs, b.nlast
   31388:	3cea7830 	ldr	q16, [x1, x10, lsl #4]
   3138c:	3cab7870 	str	q16, [x3, x11, lsl #4]
   31390:	14000012 	b	313d8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x128>
   31394:	6f00e402 	movi	v2.2d, #0x0
   31398:	6f00e403 	movi	v3.2d, #0x0
   3139c:	6f00e404 	movi	v4.2d, #0x0
   313a0:	6f00e405 	movi	v5.2d, #0x0
   313a4:	6f00e406 	movi	v6.2d, #0x0
   313a8:	6f00e407 	movi	v7.2d, #0x0
   313ac:	3707fe30 	tbnz	w16, #0, 31370 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0xc0>
   313b0:	eb02013f 	cmp	x9, x2
   313b4:	54001602 	b.cs	31674 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3c4>  // b.hs, b.nlast
   313b8:	b4001485 	cbz	x5, 31648 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x398>
   313bc:	f94008ca 	ldr	x10, [x6, #16]
   313c0:	b40014ea 	cbz	x10, 3165c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3ac>
   313c4:	3ce97830 	ldr	q16, [x1, x9, lsl #4]
   313c8:	f94004ca 	ldr	x10, [x6, #8]
   313cc:	fd400151 	ldr	d17, [x10]
   313d0:	4fd11207 	fmla	v7.2d, v16.2d, v17.d[0]
   313d4:	9b0c7d2b 	mul	x11, x9, x12
   313d8:	8b0b022a 	add	x10, x17, x11
   313dc:	eb04015f 	cmp	x10, x4
   313e0:	54001142 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   313e4:	3caa7867 	str	q7, [x3, x10, lsl #4]
   313e8:	9100054a 	add	x10, x10, #0x1
   313ec:	eb04015f 	cmp	x10, x4
   313f0:	540010c2 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   313f4:	b240012b 	orr	x11, x9, #0x1
   313f8:	3caa7866 	str	q6, [x3, x10, lsl #4]
   313fc:	36000150 	tbz	w16, #0, 31424 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x174>
   31400:	8b12016a 	add	x10, x11, x18
   31404:	eb02015f 	cmp	x10, x2
   31408:	54001142 	b.cs	31630 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x380>  // b.hs, b.nlast
   3140c:	9b0c7d6b 	mul	x11, x11, x12
   31410:	eb04017f 	cmp	x11, x4
   31414:	54001042 	b.cs	3161c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x36c>  // b.hs, b.nlast
   31418:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   3141c:	3cab7866 	str	q6, [x3, x11, lsl #4]
   31420:	1400000a 	b	31448 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x198>
   31424:	eb02017f 	cmp	x11, x2
   31428:	54001242 	b.cs	31670 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3c0>  // b.hs, b.nlast
   3142c:	b40010e5 	cbz	x5, 31648 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x398>
   31430:	f94008ca 	ldr	x10, [x6, #16]
   31434:	b400114a 	cbz	x10, 3165c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3ac>
   31438:	3ceb7826 	ldr	q6, [x1, x11, lsl #4]
   3143c:	f94004ca 	ldr	x10, [x6, #8]
   31440:	fd400147 	ldr	d7, [x10]
   31444:	4fc710c5 	fmla	v5.2d, v6.2d, v7.d[0]
   31448:	b240012a 	orr	x10, x9, #0x1
   3144c:	9b0c454a 	madd	x10, x10, x12, x17
   31450:	eb04015f 	cmp	x10, x4
   31454:	54000da2 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   31458:	3caa7865 	str	q5, [x3, x10, lsl #4]
   3145c:	9100054a 	add	x10, x10, #0x1
   31460:	eb04015f 	cmp	x10, x4
   31464:	54000d22 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   31468:	b27f012b 	orr	x11, x9, #0x2
   3146c:	3caa7864 	str	q4, [x3, x10, lsl #4]
   31470:	36000190 	tbz	w16, #0, 314a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x1f0>
   31474:	8b12016a 	add	x10, x11, x18
   31478:	eb02015f 	cmp	x10, x2
   3147c:	54000da2 	b.cs	31630 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x380>  // b.hs, b.nlast
   31480:	9b0c7d6b 	mul	x11, x11, x12
   31484:	eb04017f 	cmp	x11, x4
   31488:	54000ca2 	b.cs	3161c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x36c>  // b.hs, b.nlast
   3148c:	3cea7824 	ldr	q4, [x1, x10, lsl #4]
   31490:	3cab7864 	str	q4, [x3, x11, lsl #4]
   31494:	1400000c 	b	314c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x214>
   31498:	d503201f 	nop
   3149c:	d503201f 	nop
   314a0:	eb02017f 	cmp	x11, x2
   314a4:	54000e62 	b.cs	31670 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3c0>  // b.hs, b.nlast
   314a8:	b4000d05 	cbz	x5, 31648 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x398>
   314ac:	f94008ca 	ldr	x10, [x6, #16]
   314b0:	b4000d6a 	cbz	x10, 3165c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3ac>
   314b4:	3ceb7824 	ldr	q4, [x1, x11, lsl #4]
   314b8:	f94004ca 	ldr	x10, [x6, #8]
   314bc:	fd400145 	ldr	d5, [x10]
   314c0:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   314c4:	b27f012a 	orr	x10, x9, #0x2
   314c8:	9b0c454a 	madd	x10, x10, x12, x17
   314cc:	eb04015f 	cmp	x10, x4
   314d0:	540009c2 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   314d4:	3caa7863 	str	q3, [x3, x10, lsl #4]
   314d8:	9100054a 	add	x10, x10, #0x1
   314dc:	eb04015f 	cmp	x10, x4
   314e0:	54000942 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   314e4:	b240052b 	orr	x11, x9, #0x3
   314e8:	3caa7862 	str	q2, [x3, x10, lsl #4]
   314ec:	36000150 	tbz	w16, #0, 31514 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x264>
   314f0:	8b12016a 	add	x10, x11, x18
   314f4:	eb02015f 	cmp	x10, x2
   314f8:	540009c2 	b.cs	31630 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x380>  // b.hs, b.nlast
   314fc:	9b0c7d6b 	mul	x11, x11, x12
   31500:	eb04017f 	cmp	x11, x4
   31504:	540008c2 	b.cs	3161c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x36c>  // b.hs, b.nlast
   31508:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   3150c:	3cab7862 	str	q2, [x3, x11, lsl #4]
   31510:	1400000a 	b	31538 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x288>
   31514:	eb02017f 	cmp	x11, x2
   31518:	54000ac2 	b.cs	31670 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3c0>  // b.hs, b.nlast
   3151c:	b4000965 	cbz	x5, 31648 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x398>
   31520:	f94008ca 	ldr	x10, [x6, #16]
   31524:	b40009ca 	cbz	x10, 3165c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x3ac>
   31528:	3ceb7822 	ldr	q2, [x1, x11, lsl #4]
   3152c:	f94004ca 	ldr	x10, [x6, #8]
   31530:	fd400143 	ldr	d3, [x10]
   31534:	4fc31041 	fmla	v1.2d, v2.2d, v3.d[0]
   31538:	b2400529 	orr	x9, x9, #0x3
   3153c:	9b0c452a 	madd	x10, x9, x12, x17
   31540:	eb04015f 	cmp	x10, x4
   31544:	54000622 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   31548:	3caa7861 	str	q1, [x3, x10, lsl #4]
   3154c:	9100054a 	add	x10, x10, #0x1
   31550:	eb04015f 	cmp	x10, x4
   31554:	540005a2 	b.cs	31608 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x358>  // b.hs, b.nlast
   31558:	9100110b 	add	x11, x8, #0x4
   3155c:	3caa7860 	str	q0, [x3, x10, lsl #4]
   31560:	910100e7 	add	x7, x7, #0x40
   31564:	eb0d017f 	cmp	x11, x13
   31568:	aa0803e9 	mov	x9, x8
   3156c:	54ffeca9 	b.ls	31300 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x50>  // b.plast
   31570:	eb0d011f 	cmp	x8, x13
   31574:	540002c2 	b.cs	315cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x31c>  // b.hs, b.nlast
   31578:	eb080049 	subs	x9, x2, x8
   3157c:	54000303 	b.cc	315dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x32c>  // b.lo, b.ul, b.last
   31580:	9b0c7d0a 	mul	x10, x8, x12
   31584:	eb0a0086 	subs	x6, x4, x10
   31588:	54000343 	b.cc	315f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj2_EB5_+0x340>  // b.lo, b.ul, b.last
   3158c:	8b081028 	add	x8, x1, x8, lsl #4
   31590:	8b0a1065 	add	x5, x3, x10, lsl #4
   31594:	d503201f 	nop
   31598:	50ed6da1 	adr	x1, c34e <GCC_except_table0+0x1892>
   3159c:	5280004a 	mov	w10, #0x2                   	// #2
   315a0:	a9007fec 	stp	x12, xzr, [sp]
   315a4:	f9000bea 	str	x10, [sp, #16]
   315a8:	528000c2 	mov	w2, #0x6                   	// #6
   315ac:	aa0803e3 	mov	x3, x8
   315b0:	aa0903e4 	mov	x4, x9
   315b4:	aa1f03e7 	mov	x7, xzr
   315b8:	940041f2 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   315bc:	f9401bf3 	ldr	x19, [sp, #48]
   315c0:	a9427bfd 	ldp	x29, x30, [sp, #32]
   315c4:	910103ff 	add	sp, sp, #0x40
   315c8:	d65f03c0 	ret
   315cc:	f9401bf3 	ldr	x19, [sp, #48]
   315d0:	a9427bfd 	ldp	x29, x30, [sp, #32]
   315d4:	910103ff 	add	sp, sp, #0x40
   315d8:	d65f03c0 	ret
   315dc:	d503201f 	nop
   315e0:	1035f703 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   315e4:	aa0803e0 	mov	x0, x8
   315e8:	aa0203e1 	mov	x1, x2
   315ec:	94015523 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   315f0:	d503201f 	nop
   315f4:	1035f5a3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   315f8:	aa0a03e0 	mov	x0, x10
   315fc:	aa0403e1 	mov	x1, x4
   31600:	aa0403e2 	mov	x2, x4
   31604:	9401551d 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   31608:	d503201f 	nop
   3160c:	1035fa22 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   31610:	aa0a03e0 	mov	x0, x10
   31614:	aa0403e1 	mov	x1, x4
   31618:	940151a8 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3161c:	d503201f 	nop
   31620:	1035f8c2 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   31624:	aa0b03e0 	mov	x0, x11
   31628:	aa0403e1 	mov	x1, x4
   3162c:	940151a3 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31630:	d503201f 	nop
   31634:	1035f768 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   31638:	aa0a03e0 	mov	x0, x10
   3163c:	aa0203e1 	mov	x1, x2
   31640:	aa0803e2 	mov	x2, x8
   31644:	9401519d 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31648:	d503201f 	nop
   3164c:	1035f522 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   31650:	aa1f03e0 	mov	x0, xzr
   31654:	aa1f03e1 	mov	x1, xzr
   31658:	94015198 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3165c:	d503201f 	nop
   31660:	1035f542 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   31664:	aa1f03e0 	mov	x0, xzr
   31668:	aa1f03e1 	mov	x1, xzr
   3166c:	94015193 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31670:	aa0b03e9 	mov	x9, x11
   31674:	d503201f 	nop
   31678:	1035f308 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   3167c:	aa0903e0 	mov	x0, x9
   31680:	aa0203e1 	mov	x1, x2
   31684:	aa0803e2 	mov	x2, x8
   31688:	9401518c 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3168c:	d503201f 	nop
   31690:	1035f000 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   31694:	940155a9 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

00000000000316a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_>:
   316a0:	d10103ff 	sub	sp, sp, #0x40
   316a4:	a9027bfd 	stp	x29, x30, [sp, #32]
   316a8:	f9001bf3 	str	x19, [sp, #48]
   316ac:	910083fd 	add	x29, sp, #0x20
   316b0:	f940180c 	ldr	x12, [x0, #48]
   316b4:	b400240c 	cbz	x12, 31b34 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x494>
   316b8:	9acc088d 	udiv	x13, x4, x12
   316bc:	f10011bf 	cmp	x13, #0x4
   316c0:	54000062 	b.cs	316cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x2c>  // b.hs, b.nlast
   316c4:	aa1f03e8 	mov	x8, xzr
   316c8:	140000c6 	b	319e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x340>
   316cc:	aa1f03e9 	mov	x9, xzr
   316d0:	f9401c0e 	ldr	x14, [x0, #56]
   316d4:	f9401008 	ldr	x8, [x0, #32]
   316d8:	3941000f 	ldrb	w15, [x0, #64]
   316dc:	d1000d90 	sub	x16, x12, #0x3
   316e0:	d341fdd1 	lsr	x17, x14, #1
   316e4:	91004112 	add	x18, x8, #0x10
   316e8:	a9409406 	ldp	x6, x5, [x0, #8]
   316ec:	91010027 	add	x7, x1, #0x40
   316f0:	5280008b 	mov	w11, #0x4                   	// #4
   316f4:	aa0b03e8 	mov	x8, x11
   316f8:	6f00e400 	movi	v0.2d, #0x0
   316fc:	6f00e401 	movi	v1.2d, #0x0
   31700:	b40005ae 	cbz	x14, 317b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x114>
   31704:	aa0703ea 	mov	x10, x7
   31708:	6f00e402 	movi	v2.2d, #0x0
   3170c:	6f00e403 	movi	v3.2d, #0x0
   31710:	aa0e03eb 	mov	x11, x14
   31714:	6f00e404 	movi	v4.2d, #0x0
   31718:	6f00e405 	movi	v5.2d, #0x0
   3171c:	aa1203f3 	mov	x19, x18
   31720:	6f00e406 	movi	v6.2d, #0x0
   31724:	6f00e407 	movi	v7.2d, #0x0
   31728:	6f00e410 	movi	v16.2d, #0x0
   3172c:	6f00e411 	movi	v17.2d, #0x0
   31730:	6f00e412 	movi	v18.2d, #0x0
   31734:	6f00e413 	movi	v19.2d, #0x0
   31738:	d503201f 	nop
   3173c:	d503201f 	nop
   31740:	3cdf0274 	ldur	q20, [x19, #-16]
   31744:	fc418675 	ldr	d21, [x19], #24
   31748:	ad7edd56 	ldp	q22, q23, [x10, #-48]
   3174c:	4fd412d3 	fmla	v19.2d, v22.2d, v20.d[0]
   31750:	4fd41ad2 	fmla	v18.2d, v22.2d, v20.d[1]
   31754:	4fd512d1 	fmla	v17.2d, v22.2d, v21.d[0]
   31758:	4fd412f0 	fmla	v16.2d, v23.2d, v20.d[0]
   3175c:	4fd41ae7 	fmla	v7.2d, v23.2d, v20.d[1]
   31760:	4fd512e6 	fmla	v6.2d, v23.2d, v21.d[0]
   31764:	ad7fdd56 	ldp	q22, q23, [x10, #-16]
   31768:	4fd412c5 	fmla	v5.2d, v22.2d, v20.d[0]
   3176c:	4fd41ac4 	fmla	v4.2d, v22.2d, v20.d[1]
   31770:	4fd512c3 	fmla	v3.2d, v22.2d, v21.d[0]
   31774:	4fd412e2 	fmla	v2.2d, v23.2d, v20.d[0]
   31778:	4fd41ae1 	fmla	v1.2d, v23.2d, v20.d[1]
   3177c:	f100056b 	subs	x11, x11, #0x1
   31780:	9100414a 	add	x10, x10, #0x10
   31784:	4fd512e0 	fmla	v0.2d, v23.2d, v21.d[0]
   31788:	54fffdc1 	b.ne	31740 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0xa0>  // b.any
   3178c:	360002af 	tbz	w15, #0, 317e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x140>
   31790:	8b11012a 	add	x10, x9, x17
   31794:	eb02015f 	cmp	x10, x2
   31798:	54001862 	b.cs	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x404>  // b.hs, b.nlast
   3179c:	9b0c7d2b 	mul	x11, x9, x12
   317a0:	eb04017f 	cmp	x11, x4
   317a4:	54001762 	b.cs	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3f0>  // b.hs, b.nlast
   317a8:	3cea7834 	ldr	q20, [x1, x10, lsl #4]
   317ac:	3cab7874 	str	q20, [x3, x11, lsl #4]
   317b0:	14000016 	b	31808 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x168>
   317b4:	6f00e402 	movi	v2.2d, #0x0
   317b8:	6f00e403 	movi	v3.2d, #0x0
   317bc:	6f00e404 	movi	v4.2d, #0x0
   317c0:	6f00e405 	movi	v5.2d, #0x0
   317c4:	6f00e406 	movi	v6.2d, #0x0
   317c8:	6f00e407 	movi	v7.2d, #0x0
   317cc:	6f00e410 	movi	v16.2d, #0x0
   317d0:	6f00e411 	movi	v17.2d, #0x0
   317d4:	6f00e412 	movi	v18.2d, #0x0
   317d8:	6f00e413 	movi	v19.2d, #0x0
   317dc:	3707fdaf 	tbnz	w15, #0, 31790 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0xf0>
   317e0:	eb02013f 	cmp	x9, x2
   317e4:	540019c2 	b.cs	31b1c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x47c>  // b.hs, b.nlast
   317e8:	b40016a5 	cbz	x5, 31abc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x41c>
   317ec:	f94008ca 	ldr	x10, [x6, #16]
   317f0:	b400170a 	cbz	x10, 31ad0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x430>
   317f4:	3ce97834 	ldr	q20, [x1, x9, lsl #4]
   317f8:	f94004ca 	ldr	x10, [x6, #8]
   317fc:	fd400155 	ldr	d21, [x10]
   31800:	4fd51293 	fmla	v19.2d, v20.2d, v21.d[0]
   31804:	9b0c7d2b 	mul	x11, x9, x12
   31808:	8b0b020a 	add	x10, x16, x11
   3180c:	eb04015f 	cmp	x10, x4
   31810:	540017a2 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   31814:	3caa7873 	str	q19, [x3, x10, lsl #4]
   31818:	9100054b 	add	x11, x10, #0x1
   3181c:	eb04017f 	cmp	x11, x4
   31820:	540012c2 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3d8>  // b.hs, b.nlast
   31824:	3cab7872 	str	q18, [x3, x11, lsl #4]
   31828:	9100094a 	add	x10, x10, #0x2
   3182c:	eb04015f 	cmp	x10, x4
   31830:	540016a2 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   31834:	b240012b 	orr	x11, x9, #0x1
   31838:	3caa7871 	str	q17, [x3, x10, lsl #4]
   3183c:	3600014f 	tbz	w15, #0, 31864 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x1c4>
   31840:	8b11016a 	add	x10, x11, x17
   31844:	eb02015f 	cmp	x10, x2
   31848:	540012e2 	b.cs	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x404>  // b.hs, b.nlast
   3184c:	9b0c7d6b 	mul	x11, x11, x12
   31850:	eb04017f 	cmp	x11, x4
   31854:	540011e2 	b.cs	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3f0>  // b.hs, b.nlast
   31858:	3cea7831 	ldr	q17, [x1, x10, lsl #4]
   3185c:	3cab7871 	str	q17, [x3, x11, lsl #4]
   31860:	1400000a 	b	31888 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x1e8>
   31864:	eb02017f 	cmp	x11, x2
   31868:	540013e2 	b.cs	31ae4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x444>  // b.hs, b.nlast
   3186c:	b4001285 	cbz	x5, 31abc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x41c>
   31870:	f94008ca 	ldr	x10, [x6, #16]
   31874:	b40012ea 	cbz	x10, 31ad0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x430>
   31878:	3ceb7831 	ldr	q17, [x1, x11, lsl #4]
   3187c:	f94004ca 	ldr	x10, [x6, #8]
   31880:	fd400152 	ldr	d18, [x10]
   31884:	4fd21230 	fmla	v16.2d, v17.2d, v18.d[0]
   31888:	b240012a 	orr	x10, x9, #0x1
   3188c:	9b0c414a 	madd	x10, x10, x12, x16
   31890:	eb04015f 	cmp	x10, x4
   31894:	54001382 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   31898:	3caa7870 	str	q16, [x3, x10, lsl #4]
   3189c:	9100054b 	add	x11, x10, #0x1
   318a0:	eb04017f 	cmp	x11, x4
   318a4:	54000ea2 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3d8>  // b.hs, b.nlast
   318a8:	3cab7867 	str	q7, [x3, x11, lsl #4]
   318ac:	9100094a 	add	x10, x10, #0x2
   318b0:	eb04015f 	cmp	x10, x4
   318b4:	54001282 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   318b8:	b27f012b 	orr	x11, x9, #0x2
   318bc:	3caa7866 	str	q6, [x3, x10, lsl #4]
   318c0:	3600018f 	tbz	w15, #0, 318f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x250>
   318c4:	8b11016a 	add	x10, x11, x17
   318c8:	eb02015f 	cmp	x10, x2
   318cc:	54000ec2 	b.cs	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x404>  // b.hs, b.nlast
   318d0:	9b0c7d6b 	mul	x11, x11, x12
   318d4:	eb04017f 	cmp	x11, x4
   318d8:	54000dc2 	b.cs	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3f0>  // b.hs, b.nlast
   318dc:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   318e0:	3cab7866 	str	q6, [x3, x11, lsl #4]
   318e4:	1400000c 	b	31914 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x274>
   318e8:	d503201f 	nop
   318ec:	d503201f 	nop
   318f0:	eb02017f 	cmp	x11, x2
   318f4:	54001122 	b.cs	31b18 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x478>  // b.hs, b.nlast
   318f8:	b4000e25 	cbz	x5, 31abc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x41c>
   318fc:	f94008ca 	ldr	x10, [x6, #16]
   31900:	b4000e8a 	cbz	x10, 31ad0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x430>
   31904:	3ceb7826 	ldr	q6, [x1, x11, lsl #4]
   31908:	f94004ca 	ldr	x10, [x6, #8]
   3190c:	fd400147 	ldr	d7, [x10]
   31910:	4fc710c5 	fmla	v5.2d, v6.2d, v7.d[0]
   31914:	b27f012a 	orr	x10, x9, #0x2
   31918:	9b0c414a 	madd	x10, x10, x12, x16
   3191c:	eb04015f 	cmp	x10, x4
   31920:	54000f22 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   31924:	3caa7865 	str	q5, [x3, x10, lsl #4]
   31928:	9100054b 	add	x11, x10, #0x1
   3192c:	eb04017f 	cmp	x11, x4
   31930:	54000a42 	b.cs	31a78 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3d8>  // b.hs, b.nlast
   31934:	3cab7864 	str	q4, [x3, x11, lsl #4]
   31938:	9100094a 	add	x10, x10, #0x2
   3193c:	eb04015f 	cmp	x10, x4
   31940:	54000e22 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   31944:	b240052b 	orr	x11, x9, #0x3
   31948:	3caa7863 	str	q3, [x3, x10, lsl #4]
   3194c:	3600014f 	tbz	w15, #0, 31974 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x2d4>
   31950:	8b11016a 	add	x10, x11, x17
   31954:	eb02015f 	cmp	x10, x2
   31958:	54000a62 	b.cs	31aa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x404>  // b.hs, b.nlast
   3195c:	9b0c7d6b 	mul	x11, x11, x12
   31960:	eb04017f 	cmp	x11, x4
   31964:	54000962 	b.cs	31a90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3f0>  // b.hs, b.nlast
   31968:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   3196c:	3cab7863 	str	q3, [x3, x11, lsl #4]
   31970:	1400000a 	b	31998 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x2f8>
   31974:	eb02017f 	cmp	x11, x2
   31978:	54000b62 	b.cs	31ae4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x444>  // b.hs, b.nlast
   3197c:	b4000a05 	cbz	x5, 31abc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x41c>
   31980:	f94008ca 	ldr	x10, [x6, #16]
   31984:	b4000a6a 	cbz	x10, 31ad0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x430>
   31988:	3ceb7823 	ldr	q3, [x1, x11, lsl #4]
   3198c:	f94004ca 	ldr	x10, [x6, #8]
   31990:	fd400144 	ldr	d4, [x10]
   31994:	4fc41062 	fmla	v2.2d, v3.2d, v4.d[0]
   31998:	b2400529 	orr	x9, x9, #0x3
   3199c:	9b0c412a 	madd	x10, x9, x12, x16
   319a0:	eb04015f 	cmp	x10, x4
   319a4:	54000b02 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   319a8:	3caa7862 	str	q2, [x3, x10, lsl #4]
   319ac:	91000549 	add	x9, x10, #0x1
   319b0:	eb04013f 	cmp	x9, x4
   319b4:	54000a62 	b.cs	31b00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x460>  // b.hs, b.nlast
   319b8:	3ca97861 	str	q1, [x3, x9, lsl #4]
   319bc:	9100094a 	add	x10, x10, #0x2
   319c0:	eb04015f 	cmp	x10, x4
   319c4:	54000a02 	b.cs	31b04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x464>  // b.hs, b.nlast
   319c8:	9100110b 	add	x11, x8, #0x4
   319cc:	3caa7860 	str	q0, [x3, x10, lsl #4]
   319d0:	910100e7 	add	x7, x7, #0x40
   319d4:	eb0d017f 	cmp	x11, x13
   319d8:	aa0803e9 	mov	x9, x8
   319dc:	54ffe8c9 	b.ls	316f4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x54>  // b.plast
   319e0:	eb0d011f 	cmp	x8, x13
   319e4:	540002c2 	b.cs	31a3c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x39c>  // b.hs, b.nlast
   319e8:	eb080049 	subs	x9, x2, x8
   319ec:	54000303 	b.cc	31a4c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3ac>  // b.lo, b.ul, b.last
   319f0:	9b0c7d0a 	mul	x10, x8, x12
   319f4:	eb0a0086 	subs	x6, x4, x10
   319f8:	54000343 	b.cc	31a60 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj4_Kj3_EB5_+0x3c0>  // b.lo, b.ul, b.last
   319fc:	8b081028 	add	x8, x1, x8, lsl #4
   31a00:	8b0a1065 	add	x5, x3, x10, lsl #4
   31a04:	d503201f 	nop
   31a08:	50ed4a21 	adr	x1, c34e <GCC_except_table0+0x1892>
   31a0c:	5280004a 	mov	w10, #0x2                   	// #2
   31a10:	a9007fec 	stp	x12, xzr, [sp]
   31a14:	f9000bea 	str	x10, [sp, #16]
   31a18:	528000c2 	mov	w2, #0x6                   	// #6
   31a1c:	aa0803e3 	mov	x3, x8
   31a20:	aa0903e4 	mov	x4, x9
   31a24:	aa1f03e7 	mov	x7, xzr
   31a28:	940040d6 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   31a2c:	f9401bf3 	ldr	x19, [sp, #48]
   31a30:	a9427bfd 	ldp	x29, x30, [sp, #32]
   31a34:	910103ff 	add	sp, sp, #0x40
   31a38:	d65f03c0 	ret
   31a3c:	f9401bf3 	ldr	x19, [sp, #48]
   31a40:	a9427bfd 	ldp	x29, x30, [sp, #32]
   31a44:	910103ff 	add	sp, sp, #0x40
   31a48:	d65f03c0 	ret
   31a4c:	d503201f 	nop
   31a50:	1035d383 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   31a54:	aa0803e0 	mov	x0, x8
   31a58:	aa0203e1 	mov	x1, x2
   31a5c:	94015407 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   31a60:	d503201f 	nop
   31a64:	1035d223 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   31a68:	aa0a03e0 	mov	x0, x10
   31a6c:	aa0403e1 	mov	x1, x4
   31a70:	aa0403e2 	mov	x2, x4
   31a74:	94015401 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   31a78:	aa0b03ea 	mov	x10, x11
   31a7c:	d503201f 	nop
   31a80:	1035d682 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   31a84:	aa0a03e0 	mov	x0, x10
   31a88:	aa0403e1 	mov	x1, x4
   31a8c:	9401508b 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31a90:	d503201f 	nop
   31a94:	1035d522 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   31a98:	aa0b03e0 	mov	x0, x11
   31a9c:	aa0403e1 	mov	x1, x4
   31aa0:	94015086 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31aa4:	d503201f 	nop
   31aa8:	1035d3c8 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   31aac:	aa0a03e0 	mov	x0, x10
   31ab0:	aa0203e1 	mov	x1, x2
   31ab4:	aa0803e2 	mov	x2, x8
   31ab8:	94015080 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31abc:	d503201f 	nop
   31ac0:	1035d182 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   31ac4:	aa1f03e0 	mov	x0, xzr
   31ac8:	aa1f03e1 	mov	x1, xzr
   31acc:	9401507b 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31ad0:	d503201f 	nop
   31ad4:	1035d1a2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   31ad8:	aa1f03e0 	mov	x0, xzr
   31adc:	aa1f03e1 	mov	x1, xzr
   31ae0:	94015076 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31ae4:	aa0b03e9 	mov	x9, x11
   31ae8:	d503201f 	nop
   31aec:	1035cf68 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   31af0:	aa0903e0 	mov	x0, x9
   31af4:	aa0203e1 	mov	x1, x2
   31af8:	aa0803e2 	mov	x2, x8
   31afc:	9401506f 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31b00:	aa0903ea 	mov	x10, x9
   31b04:	d503201f 	nop
   31b08:	1035d242 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   31b0c:	aa0a03e0 	mov	x0, x10
   31b10:	aa0403e1 	mov	x1, x4
   31b14:	94015069 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31b18:	aa0b03e9 	mov	x9, x11
   31b1c:	d503201f 	nop
   31b20:	1035cdc8 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   31b24:	aa0903e0 	mov	x0, x9
   31b28:	aa0203e1 	mov	x1, x2
   31b2c:	aa0803e2 	mov	x2, x8
   31b30:	94015062 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   31b34:	d503201f 	nop
   31b38:	1035cac0 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   31b3c:	9401547f 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000031b40 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_>:
   31b40:	d10143ff 	sub	sp, sp, #0x50
   31b44:	a9027bfd 	stp	x29, x30, [sp, #32]
   31b48:	f9001bf5 	str	x21, [sp, #48]
   31b4c:	a9044ff4 	stp	x20, x19, [sp, #64]
   31b50:	910083fd 	add	x29, sp, #0x20
   31b54:	f940180c 	ldr	x12, [x0, #48]
   31b58:	b4002d4c 	cbz	x12, 32100 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x5c0>
   31b5c:	9acc088d 	udiv	x13, x4, x12
   31b60:	f10021bf 	cmp	x13, #0x8
   31b64:	54000062 	b.cs	31b70 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x30>  // b.hs, b.nlast
   31b68:	aa1f03e9 	mov	x9, xzr
   31b6c:	14000115 	b	31fc0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x480>
   31b70:	aa1f03e8 	mov	x8, xzr
   31b74:	f9401c0e 	ldr	x14, [x0, #56]
   31b78:	d100058f 	sub	x15, x12, #0x1
   31b7c:	f9401010 	ldr	x16, [x0, #32]
   31b80:	39410011 	ldrb	w17, [x0, #64]
   31b84:	91010032 	add	x18, x1, #0x40
   31b88:	d341fdc5 	lsr	x5, x14, #1
   31b8c:	a9409807 	ldp	x7, x6, [x0, #8]
   31b90:	5280010b 	mov	w11, #0x8                   	// #8
   31b94:	528000b3 	mov	w19, #0x5                   	// #5
   31b98:	d503201f 	nop
   31b9c:	d503201f 	nop
   31ba0:	aa0b03e9 	mov	x9, x11
   31ba4:	6f00e400 	movi	v0.2d, #0x0
   31ba8:	b400114e 	cbz	x14, 31dd0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x290>
   31bac:	aa1203f5 	mov	x21, x18
   31bb0:	6f00e401 	movi	v1.2d, #0x0
   31bb4:	aa1003ea 	mov	x10, x16
   31bb8:	aa0e03eb 	mov	x11, x14
   31bbc:	6f00e402 	movi	v2.2d, #0x0
   31bc0:	6f00e403 	movi	v3.2d, #0x0
   31bc4:	6f00e404 	movi	v4.2d, #0x0
   31bc8:	6f00e405 	movi	v5.2d, #0x0
   31bcc:	6f00e406 	movi	v6.2d, #0x0
   31bd0:	6f00e407 	movi	v7.2d, #0x0
   31bd4:	aa1203f4 	mov	x20, x18
   31bd8:	d503201f 	nop
   31bdc:	d503201f 	nop
   31be0:	4ddfcd50 	ld1r	{v16.2d}, [x10], #8
   31be4:	ad7ecab1 	ldp	q17, q18, [x21, #-48]
   31be8:	4e71ce07 	fmla	v7.2d, v16.2d, v17.2d
   31bec:	4e72ce06 	fmla	v6.2d, v16.2d, v18.2d
   31bf0:	ad7fcab1 	ldp	q17, q18, [x21, #-16]
   31bf4:	4e71ce05 	fmla	v5.2d, v16.2d, v17.2d
   31bf8:	4e72ce04 	fmla	v4.2d, v16.2d, v18.2d
   31bfc:	3cc10e91 	ldr	q17, [x20, #16]!
   31c00:	4e71ce03 	fmla	v3.2d, v16.2d, v17.2d
   31c04:	ad414ab1 	ldp	q17, q18, [x21, #32]
   31c08:	4e71ce02 	fmla	v2.2d, v16.2d, v17.2d
   31c0c:	4e72ce01 	fmla	v1.2d, v16.2d, v18.2d
   31c10:	3dc012b1 	ldr	q17, [x21, #64]
   31c14:	4e71ce00 	fmla	v0.2d, v16.2d, v17.2d
   31c18:	f100056b 	subs	x11, x11, #0x1
   31c1c:	aa1403f5 	mov	x21, x20
   31c20:	54fffe01 	b.ne	31be0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0xa0>  // b.any
   31c24:	36000e71 	tbz	w17, #0, 31df0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x2b0>
   31c28:	8b05010a 	add	x10, x8, x5
   31c2c:	eb02015f 	cmp	x10, x2
   31c30:	540022c2 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31c34:	9b0c7d0b 	mul	x11, x8, x12
   31c38:	eb04017f 	cmp	x11, x4
   31c3c:	540021c2 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31c40:	3cea7830 	ldr	q16, [x1, x10, lsl #4]
   31c44:	3cab7870 	str	q16, [x3, x11, lsl #4]
   31c48:	8b0b01ea 	add	x10, x15, x11
   31c4c:	eb04015f 	cmp	x10, x4
   31c50:	54002082 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31c54:	3caa7867 	str	q7, [x3, x10, lsl #4]
   31c58:	b240010b 	orr	x11, x8, #0x1
   31c5c:	8b05016a 	add	x10, x11, x5
   31c60:	eb02015f 	cmp	x10, x2
   31c64:	54002122 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31c68:	9b0c7d6b 	mul	x11, x11, x12
   31c6c:	eb04017f 	cmp	x11, x4
   31c70:	54002022 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31c74:	3cea7827 	ldr	q7, [x1, x10, lsl #4]
   31c78:	3cab7867 	str	q7, [x3, x11, lsl #4]
   31c7c:	b240010a 	orr	x10, x8, #0x1
   31c80:	9b0c3d4a 	madd	x10, x10, x12, x15
   31c84:	eb04015f 	cmp	x10, x4
   31c88:	54001ec2 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31c8c:	3caa7866 	str	q6, [x3, x10, lsl #4]
   31c90:	b27f010b 	orr	x11, x8, #0x2
   31c94:	8b05016a 	add	x10, x11, x5
   31c98:	eb02015f 	cmp	x10, x2
   31c9c:	54001f62 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31ca0:	9b0c7d6b 	mul	x11, x11, x12
   31ca4:	eb04017f 	cmp	x11, x4
   31ca8:	54001e62 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31cac:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   31cb0:	3cab7866 	str	q6, [x3, x11, lsl #4]
   31cb4:	b27f010a 	orr	x10, x8, #0x2
   31cb8:	9b0c3d4a 	madd	x10, x10, x12, x15
   31cbc:	eb04015f 	cmp	x10, x4
   31cc0:	54001d02 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31cc4:	3caa7865 	str	q5, [x3, x10, lsl #4]
   31cc8:	b240050b 	orr	x11, x8, #0x3
   31ccc:	8b05016a 	add	x10, x11, x5
   31cd0:	eb02015f 	cmp	x10, x2
   31cd4:	54001da2 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31cd8:	9b0c7d6b 	mul	x11, x11, x12
   31cdc:	eb04017f 	cmp	x11, x4
   31ce0:	54001ca2 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31ce4:	3cea7825 	ldr	q5, [x1, x10, lsl #4]
   31ce8:	3cab7865 	str	q5, [x3, x11, lsl #4]
   31cec:	b240050a 	orr	x10, x8, #0x3
   31cf0:	9b0c3d4a 	madd	x10, x10, x12, x15
   31cf4:	eb04015f 	cmp	x10, x4
   31cf8:	54001b42 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31cfc:	3caa7864 	str	q4, [x3, x10, lsl #4]
   31d00:	b27e010b 	orr	x11, x8, #0x4
   31d04:	8b05016a 	add	x10, x11, x5
   31d08:	eb02015f 	cmp	x10, x2
   31d0c:	54001be2 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31d10:	9b0c7d6b 	mul	x11, x11, x12
   31d14:	eb04017f 	cmp	x11, x4
   31d18:	54001ae2 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31d1c:	3cea7824 	ldr	q4, [x1, x10, lsl #4]
   31d20:	3cab7864 	str	q4, [x3, x11, lsl #4]
   31d24:	b27e010a 	orr	x10, x8, #0x4
   31d28:	9b0c3d4a 	madd	x10, x10, x12, x15
   31d2c:	eb04015f 	cmp	x10, x4
   31d30:	54001982 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31d34:	3caa7863 	str	q3, [x3, x10, lsl #4]
   31d38:	aa13010b 	orr	x11, x8, x19
   31d3c:	8b05016a 	add	x10, x11, x5
   31d40:	eb02015f 	cmp	x10, x2
   31d44:	54001a22 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31d48:	9b0c7d6b 	mul	x11, x11, x12
   31d4c:	eb04017f 	cmp	x11, x4
   31d50:	54001922 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31d54:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   31d58:	3cab7863 	str	q3, [x3, x11, lsl #4]
   31d5c:	aa13010a 	orr	x10, x8, x19
   31d60:	9b0c3d4a 	madd	x10, x10, x12, x15
   31d64:	eb04015f 	cmp	x10, x4
   31d68:	540017c2 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31d6c:	3caa7862 	str	q2, [x3, x10, lsl #4]
   31d70:	b27f050b 	orr	x11, x8, #0x6
   31d74:	8b05016a 	add	x10, x11, x5
   31d78:	eb02015f 	cmp	x10, x2
   31d7c:	54001862 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31d80:	9b0c7d6b 	mul	x11, x11, x12
   31d84:	eb04017f 	cmp	x11, x4
   31d88:	54001762 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31d8c:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   31d90:	3cab7862 	str	q2, [x3, x11, lsl #4]
   31d94:	b27f050a 	orr	x10, x8, #0x6
   31d98:	9b0c3d4a 	madd	x10, x10, x12, x15
   31d9c:	eb04015f 	cmp	x10, x4
   31da0:	54001602 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31da4:	3caa7861 	str	q1, [x3, x10, lsl #4]
   31da8:	b240090b 	orr	x11, x8, #0x7
   31dac:	8b05016a 	add	x10, x11, x5
   31db0:	eb02015f 	cmp	x10, x2
   31db4:	540016a2 	b.cs	32088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x548>  // b.hs, b.nlast
   31db8:	9b0c7d6b 	mul	x11, x11, x12
   31dbc:	eb04017f 	cmp	x11, x4
   31dc0:	540015a2 	b.cs	32074 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x534>  // b.hs, b.nlast
   31dc4:	3cea7821 	ldr	q1, [x1, x10, lsl #4]
   31dc8:	3cab7861 	str	q1, [x3, x11, lsl #4]
   31dcc:	14000073 	b	31f98 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x458>
   31dd0:	6f00e401 	movi	v1.2d, #0x0
   31dd4:	6f00e402 	movi	v2.2d, #0x0
   31dd8:	6f00e403 	movi	v3.2d, #0x0
   31ddc:	6f00e404 	movi	v4.2d, #0x0
   31de0:	6f00e405 	movi	v5.2d, #0x0
   31de4:	6f00e406 	movi	v6.2d, #0x0
   31de8:	6f00e407 	movi	v7.2d, #0x0
   31dec:	3707f1f1 	tbnz	w17, #0, 31c28 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0xe8>
   31df0:	eb02011f 	cmp	x8, x2
   31df4:	54001622 	b.cs	320b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x578>  // b.hs, b.nlast
   31df8:	b40016c6 	cbz	x6, 320d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x590>
   31dfc:	f94008ea 	ldr	x10, [x7, #16]
   31e00:	b400150a 	cbz	x10, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31e04:	9b0c3d0a 	madd	x10, x8, x12, x15
   31e08:	eb04015f 	cmp	x10, x4
   31e0c:	540012a2 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31e10:	3ce87830 	ldr	q16, [x1, x8, lsl #4]
   31e14:	f94004eb 	ldr	x11, [x7, #8]
   31e18:	fd400171 	ldr	d17, [x11]
   31e1c:	4fd11207 	fmla	v7.2d, v16.2d, v17.d[0]
   31e20:	3caa7867 	str	q7, [x3, x10, lsl #4]
   31e24:	b240010b 	orr	x11, x8, #0x1
   31e28:	eb02017f 	cmp	x11, x2
   31e2c:	54001442 	b.cs	320b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x574>  // b.hs, b.nlast
   31e30:	f94008ea 	ldr	x10, [x7, #16]
   31e34:	b400136a 	cbz	x10, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31e38:	b240010a 	orr	x10, x8, #0x1
   31e3c:	9b0c3d4a 	madd	x10, x10, x12, x15
   31e40:	eb04015f 	cmp	x10, x4
   31e44:	540010e2 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31e48:	3ceb7827 	ldr	q7, [x1, x11, lsl #4]
   31e4c:	f94004eb 	ldr	x11, [x7, #8]
   31e50:	fd400170 	ldr	d16, [x11]
   31e54:	4fd010e6 	fmla	v6.2d, v7.2d, v16.d[0]
   31e58:	3caa7866 	str	q6, [x3, x10, lsl #4]
   31e5c:	b27f010b 	orr	x11, x8, #0x2
   31e60:	eb02017f 	cmp	x11, x2
   31e64:	54001282 	b.cs	320b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x574>  // b.hs, b.nlast
   31e68:	f94008ea 	ldr	x10, [x7, #16]
   31e6c:	b40011aa 	cbz	x10, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31e70:	b27f010a 	orr	x10, x8, #0x2
   31e74:	9b0c3d4a 	madd	x10, x10, x12, x15
   31e78:	eb04015f 	cmp	x10, x4
   31e7c:	54000f22 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31e80:	3ceb7826 	ldr	q6, [x1, x11, lsl #4]
   31e84:	f94004eb 	ldr	x11, [x7, #8]
   31e88:	fd400167 	ldr	d7, [x11]
   31e8c:	4fc710c5 	fmla	v5.2d, v6.2d, v7.d[0]
   31e90:	3caa7865 	str	q5, [x3, x10, lsl #4]
   31e94:	b240050b 	orr	x11, x8, #0x3
   31e98:	eb02017f 	cmp	x11, x2
   31e9c:	540010c2 	b.cs	320b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x574>  // b.hs, b.nlast
   31ea0:	f94008ea 	ldr	x10, [x7, #16]
   31ea4:	b4000fea 	cbz	x10, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31ea8:	b240050a 	orr	x10, x8, #0x3
   31eac:	9b0c3d4a 	madd	x10, x10, x12, x15
   31eb0:	eb04015f 	cmp	x10, x4
   31eb4:	54000d62 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31eb8:	3ceb7825 	ldr	q5, [x1, x11, lsl #4]
   31ebc:	f94004eb 	ldr	x11, [x7, #8]
   31ec0:	fd400166 	ldr	d6, [x11]
   31ec4:	4fc610a4 	fmla	v4.2d, v5.2d, v6.d[0]
   31ec8:	3caa7864 	str	q4, [x3, x10, lsl #4]
   31ecc:	b27e010b 	orr	x11, x8, #0x4
   31ed0:	eb02017f 	cmp	x11, x2
   31ed4:	54000f02 	b.cs	320b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x574>  // b.hs, b.nlast
   31ed8:	f94008ea 	ldr	x10, [x7, #16]
   31edc:	b4000e2a 	cbz	x10, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31ee0:	b27e010a 	orr	x10, x8, #0x4
   31ee4:	9b0c3d4a 	madd	x10, x10, x12, x15
   31ee8:	eb04015f 	cmp	x10, x4
   31eec:	54000ba2 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31ef0:	3ceb7824 	ldr	q4, [x1, x11, lsl #4]
   31ef4:	f94004eb 	ldr	x11, [x7, #8]
   31ef8:	fd400165 	ldr	d5, [x11]
   31efc:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   31f00:	3caa7863 	str	q3, [x3, x10, lsl #4]
   31f04:	aa13010b 	orr	x11, x8, x19
   31f08:	eb02017f 	cmp	x11, x2
   31f0c:	54000d42 	b.cs	320b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x574>  // b.hs, b.nlast
   31f10:	f94008ea 	ldr	x10, [x7, #16]
   31f14:	b4000c6a 	cbz	x10, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31f18:	aa13010a 	orr	x10, x8, x19
   31f1c:	9b0c3d4a 	madd	x10, x10, x12, x15
   31f20:	eb04015f 	cmp	x10, x4
   31f24:	540009e2 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31f28:	3ceb7823 	ldr	q3, [x1, x11, lsl #4]
   31f2c:	f94004eb 	ldr	x11, [x7, #8]
   31f30:	fd400164 	ldr	d4, [x11]
   31f34:	4fc41062 	fmla	v2.2d, v3.2d, v4.d[0]
   31f38:	3caa7862 	str	q2, [x3, x10, lsl #4]
   31f3c:	b27f050b 	orr	x11, x8, #0x6
   31f40:	eb02017f 	cmp	x11, x2
   31f44:	54000b82 	b.cs	320b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x574>  // b.hs, b.nlast
   31f48:	f94008ea 	ldr	x10, [x7, #16]
   31f4c:	b4000aaa 	cbz	x10, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31f50:	b27f050a 	orr	x10, x8, #0x6
   31f54:	9b0c3d4a 	madd	x10, x10, x12, x15
   31f58:	eb04015f 	cmp	x10, x4
   31f5c:	54000822 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31f60:	3ceb7822 	ldr	q2, [x1, x11, lsl #4]
   31f64:	f94004eb 	ldr	x11, [x7, #8]
   31f68:	fd400163 	ldr	d3, [x11]
   31f6c:	4fc31041 	fmla	v1.2d, v2.2d, v3.d[0]
   31f70:	3caa7861 	str	q1, [x3, x10, lsl #4]
   31f74:	b240090a 	orr	x10, x8, #0x7
   31f78:	eb02015f 	cmp	x10, x2
   31f7c:	54000b42 	b.cs	320e4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x5a4>  // b.hs, b.nlast
   31f80:	f94008eb 	ldr	x11, [x7, #16]
   31f84:	b40008eb 	cbz	x11, 320a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x560>
   31f88:	3cea7821 	ldr	q1, [x1, x10, lsl #4]
   31f8c:	f94004ea 	ldr	x10, [x7, #8]
   31f90:	fd400142 	ldr	d2, [x10]
   31f94:	4fc21020 	fmla	v0.2d, v1.2d, v2.d[0]
   31f98:	b2400908 	orr	x8, x8, #0x7
   31f9c:	9b0c3d0a 	madd	x10, x8, x12, x15
   31fa0:	eb04015f 	cmp	x10, x4
   31fa4:	540005e2 	b.cs	32060 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x520>  // b.hs, b.nlast
   31fa8:	9100212b 	add	x11, x9, #0x8
   31fac:	3caa7860 	str	q0, [x3, x10, lsl #4]
   31fb0:	91020252 	add	x18, x18, #0x80
   31fb4:	eb0d017f 	cmp	x11, x13
   31fb8:	aa0903e8 	mov	x8, x9
   31fbc:	54ffdf29 	b.ls	31ba0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x60>  // b.plast
   31fc0:	eb0d013f 	cmp	x9, x13
   31fc4:	540002e2 	b.cs	32020 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x4e0>  // b.hs, b.nlast
   31fc8:	eb090048 	subs	x8, x2, x9
   31fcc:	54000343 	b.cc	32034 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x4f4>  // b.lo, b.ul, b.last
   31fd0:	9b0c7d2a 	mul	x10, x9, x12
   31fd4:	eb0a0086 	subs	x6, x4, x10
   31fd8:	54000383 	b.cc	32048 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj1_EB5_+0x508>  // b.lo, b.ul, b.last
   31fdc:	8b091029 	add	x9, x1, x9, lsl #4
   31fe0:	8b0a1065 	add	x5, x3, x10, lsl #4
   31fe4:	d503201f 	nop
   31fe8:	50ed1b21 	adr	x1, c34e <GCC_except_table0+0x1892>
   31fec:	5280004a 	mov	w10, #0x2                   	// #2
   31ff0:	a9007fec 	stp	x12, xzr, [sp]
   31ff4:	f9000bea 	str	x10, [sp, #16]
   31ff8:	528000c2 	mov	w2, #0x6                   	// #6
   31ffc:	aa0903e3 	mov	x3, x9
   32000:	aa0803e4 	mov	x4, x8
   32004:	aa1f03e7 	mov	x7, xzr
   32008:	94003f5e 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   3200c:	a9444ff4 	ldp	x20, x19, [sp, #64]
   32010:	f9401bf5 	ldr	x21, [sp, #48]
   32014:	a9427bfd 	ldp	x29, x30, [sp, #32]
   32018:	910143ff 	add	sp, sp, #0x50
   3201c:	d65f03c0 	ret
   32020:	a9444ff4 	ldp	x20, x19, [sp, #64]
   32024:	f9401bf5 	ldr	x21, [sp, #48]
   32028:	a9427bfd 	ldp	x29, x30, [sp, #32]
   3202c:	910143ff 	add	sp, sp, #0x50
   32030:	d65f03c0 	ret
   32034:	d503201f 	nop
   32038:	1035a443 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   3203c:	aa0903e0 	mov	x0, x9
   32040:	aa0203e1 	mov	x1, x2
   32044:	9401528d 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   32048:	d503201f 	nop
   3204c:	1035a2e3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   32050:	aa0a03e0 	mov	x0, x10
   32054:	aa0403e1 	mov	x1, x4
   32058:	aa0403e2 	mov	x2, x4
   3205c:	94015287 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   32060:	d503201f 	nop
   32064:	1035a762 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   32068:	aa0a03e0 	mov	x0, x10
   3206c:	aa0403e1 	mov	x1, x4
   32070:	94014f12 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32074:	d503201f 	nop
   32078:	1035a602 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   3207c:	aa0b03e0 	mov	x0, x11
   32080:	aa0403e1 	mov	x1, x4
   32084:	94014f0d 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32088:	d503201f 	nop
   3208c:	1035a4a8 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   32090:	aa0a03e0 	mov	x0, x10
   32094:	aa0203e1 	mov	x1, x2
   32098:	aa0803e2 	mov	x2, x8
   3209c:	94014f07 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   320a0:	d503201f 	nop
   320a4:	1035a322 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   320a8:	aa1f03e0 	mov	x0, xzr
   320ac:	aa1f03e1 	mov	x1, xzr
   320b0:	94014f02 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   320b4:	aa0b03e8 	mov	x8, x11
   320b8:	d503201f 	nop
   320bc:	1035a0e9 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   320c0:	aa0803e0 	mov	x0, x8
   320c4:	aa0203e1 	mov	x1, x2
   320c8:	aa0903e2 	mov	x2, x9
   320cc:	94014efb 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   320d0:	d503201f 	nop
   320d4:	1035a0e2 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   320d8:	aa1f03e0 	mov	x0, xzr
   320dc:	aa1f03e1 	mov	x1, xzr
   320e0:	94014ef6 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   320e4:	aa0a03e8 	mov	x8, x10
   320e8:	d503201f 	nop
   320ec:	10359f69 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   320f0:	aa0803e0 	mov	x0, x8
   320f4:	aa0203e1 	mov	x1, x2
   320f8:	aa0903e2 	mov	x2, x9
   320fc:	94014eef 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32100:	d503201f 	nop
   32104:	10359c60 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   32108:	9401530c 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000032110 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_>:
   32110:	d10143ff 	sub	sp, sp, #0x50
   32114:	a9027bfd 	stp	x29, x30, [sp, #32]
   32118:	f9001bf5 	str	x21, [sp, #48]
   3211c:	a9044ff4 	stp	x20, x19, [sp, #64]
   32120:	910083fd 	add	x29, sp, #0x20
   32124:	f940180c 	ldr	x12, [x0, #48]
   32128:	b40031cc 	cbz	x12, 32760 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x650>
   3212c:	9acc088d 	udiv	x13, x4, x12
   32130:	f10021bf 	cmp	x13, #0x8
   32134:	54000062 	b.cs	32140 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x30>  // b.hs, b.nlast
   32138:	aa1f03e9 	mov	x9, xzr
   3213c:	14000140 	b	3263c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x52c>
   32140:	aa1f03e8 	mov	x8, xzr
   32144:	f9401c0e 	ldr	x14, [x0, #56]
   32148:	f940100f 	ldr	x15, [x0, #32]
   3214c:	39410010 	ldrb	w16, [x0, #64]
   32150:	d1000991 	sub	x17, x12, #0x2
   32154:	91010032 	add	x18, x1, #0x40
   32158:	d341fdc5 	lsr	x5, x14, #1
   3215c:	a9409807 	ldp	x7, x6, [x0, #8]
   32160:	5280010b 	mov	w11, #0x8                   	// #8
   32164:	528000b3 	mov	w19, #0x5                   	// #5
   32168:	d503201f 	nop
   3216c:	d503201f 	nop
   32170:	aa0b03e9 	mov	x9, x11
   32174:	6f00e400 	movi	v0.2d, #0x0
   32178:	6f00e401 	movi	v1.2d, #0x0
   3217c:	b400072e 	cbz	x14, 32260 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x150>
   32180:	aa1203f4 	mov	x20, x18
   32184:	6f00e402 	movi	v2.2d, #0x0
   32188:	6f00e403 	movi	v3.2d, #0x0
   3218c:	aa0e03ea 	mov	x10, x14
   32190:	6f00e404 	movi	v4.2d, #0x0
   32194:	6f00e405 	movi	v5.2d, #0x0
   32198:	aa0f03eb 	mov	x11, x15
   3219c:	6f00e406 	movi	v6.2d, #0x0
   321a0:	6f00e407 	movi	v7.2d, #0x0
   321a4:	6f00e410 	movi	v16.2d, #0x0
   321a8:	6f00e411 	movi	v17.2d, #0x0
   321ac:	6f00e412 	movi	v18.2d, #0x0
   321b0:	6f00e413 	movi	v19.2d, #0x0
   321b4:	6f00e414 	movi	v20.2d, #0x0
   321b8:	6f00e415 	movi	v21.2d, #0x0
   321bc:	6f00e416 	movi	v22.2d, #0x0
   321c0:	aa1203f5 	mov	x21, x18
   321c4:	6f00e417 	movi	v23.2d, #0x0
   321c8:	d503201f 	nop
   321cc:	d503201f 	nop
   321d0:	3cc10578 	ldr	q24, [x11], #16
   321d4:	ad7eea99 	ldp	q25, q26, [x20, #-48]
   321d8:	4fd81337 	fmla	v23.2d, v25.2d, v24.d[0]
   321dc:	4fd81b36 	fmla	v22.2d, v25.2d, v24.d[1]
   321e0:	4fd81355 	fmla	v21.2d, v26.2d, v24.d[0]
   321e4:	4fd81b54 	fmla	v20.2d, v26.2d, v24.d[1]
   321e8:	ad7fea99 	ldp	q25, q26, [x20, #-16]
   321ec:	4fd81333 	fmla	v19.2d, v25.2d, v24.d[0]
   321f0:	4fd81b32 	fmla	v18.2d, v25.2d, v24.d[1]
   321f4:	4fd81351 	fmla	v17.2d, v26.2d, v24.d[0]
   321f8:	4fd81b50 	fmla	v16.2d, v26.2d, v24.d[1]
   321fc:	3cc10eb9 	ldr	q25, [x21, #16]!
   32200:	4fd81327 	fmla	v7.2d, v25.2d, v24.d[0]
   32204:	4fd81b26 	fmla	v6.2d, v25.2d, v24.d[1]
   32208:	ad416a99 	ldp	q25, q26, [x20, #32]
   3220c:	4fd81325 	fmla	v5.2d, v25.2d, v24.d[0]
   32210:	4fd81b24 	fmla	v4.2d, v25.2d, v24.d[1]
   32214:	4fd81343 	fmla	v3.2d, v26.2d, v24.d[0]
   32218:	4fd81b42 	fmla	v2.2d, v26.2d, v24.d[1]
   3221c:	3dc01299 	ldr	q25, [x20, #64]
   32220:	4fd81321 	fmla	v1.2d, v25.2d, v24.d[0]
   32224:	f100054a 	subs	x10, x10, #0x1
   32228:	aa1503f4 	mov	x20, x21
   3222c:	4fd81b20 	fmla	v0.2d, v25.2d, v24.d[1]
   32230:	54fffd01 	b.ne	321d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0xc0>  // b.any
   32234:	36000350 	tbz	w16, #0, 3229c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x18c>
   32238:	8b05010a 	add	x10, x8, x5
   3223c:	eb02015f 	cmp	x10, x2
   32240:	54002622 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   32244:	9b0c7d0b 	mul	x11, x8, x12
   32248:	eb04017f 	cmp	x11, x4
   3224c:	54002522 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   32250:	3cea7838 	ldr	q24, [x1, x10, lsl #4]
   32254:	3cab7878 	str	q24, [x3, x11, lsl #4]
   32258:	1400001a 	b	322c0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x1b0>
   3225c:	d503201f 	nop
   32260:	6f00e402 	movi	v2.2d, #0x0
   32264:	6f00e403 	movi	v3.2d, #0x0
   32268:	6f00e404 	movi	v4.2d, #0x0
   3226c:	6f00e405 	movi	v5.2d, #0x0
   32270:	6f00e406 	movi	v6.2d, #0x0
   32274:	6f00e407 	movi	v7.2d, #0x0
   32278:	6f00e410 	movi	v16.2d, #0x0
   3227c:	6f00e411 	movi	v17.2d, #0x0
   32280:	6f00e412 	movi	v18.2d, #0x0
   32284:	6f00e413 	movi	v19.2d, #0x0
   32288:	6f00e414 	movi	v20.2d, #0x0
   3228c:	6f00e415 	movi	v21.2d, #0x0
   32290:	6f00e416 	movi	v22.2d, #0x0
   32294:	6f00e417 	movi	v23.2d, #0x0
   32298:	3707fd10 	tbnz	w16, #0, 32238 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x128>
   3229c:	eb02011f 	cmp	x8, x2
   322a0:	54002542 	b.cs	32748 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x638>  // b.hs, b.nlast
   322a4:	b40023c6 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   322a8:	f94008ea 	ldr	x10, [x7, #16]
   322ac:	b400242a 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   322b0:	3ce87838 	ldr	q24, [x1, x8, lsl #4]
   322b4:	f94004ea 	ldr	x10, [x7, #8]
   322b8:	fd400159 	ldr	d25, [x10]
   322bc:	4fd91317 	fmla	v23.2d, v24.2d, v25.d[0]
   322c0:	9b0c450a 	madd	x10, x8, x12, x17
   322c4:	eb04015f 	cmp	x10, x4
   322c8:	540020a2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   322cc:	3caa7877 	str	q23, [x3, x10, lsl #4]
   322d0:	9100054a 	add	x10, x10, #0x1
   322d4:	eb04015f 	cmp	x10, x4
   322d8:	54002022 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   322dc:	b240010b 	orr	x11, x8, #0x1
   322e0:	3caa7876 	str	q22, [x3, x10, lsl #4]
   322e4:	36000170 	tbz	w16, #0, 32310 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x200>
   322e8:	8b05016a 	add	x10, x11, x5
   322ec:	eb02015f 	cmp	x10, x2
   322f0:	540020a2 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   322f4:	9b0c7d6b 	mul	x11, x11, x12
   322f8:	eb04017f 	cmp	x11, x4
   322fc:	54001fa2 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   32300:	3cea7836 	ldr	q22, [x1, x10, lsl #4]
   32304:	3cab7876 	str	q22, [x3, x11, lsl #4]
   32308:	1400000b 	b	32334 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x224>
   3230c:	d503201f 	nop
   32310:	eb02017f 	cmp	x11, x2
   32314:	54002182 	b.cs	32744 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x634>  // b.hs, b.nlast
   32318:	b4002026 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   3231c:	f94008ea 	ldr	x10, [x7, #16]
   32320:	b400208a 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   32324:	3ceb7836 	ldr	q22, [x1, x11, lsl #4]
   32328:	f94004ea 	ldr	x10, [x7, #8]
   3232c:	fd400157 	ldr	d23, [x10]
   32330:	4fd712d5 	fmla	v21.2d, v22.2d, v23.d[0]
   32334:	b240010a 	orr	x10, x8, #0x1
   32338:	9b0c454a 	madd	x10, x10, x12, x17
   3233c:	eb04015f 	cmp	x10, x4
   32340:	54001ce2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32344:	3caa7875 	str	q21, [x3, x10, lsl #4]
   32348:	9100054a 	add	x10, x10, #0x1
   3234c:	eb04015f 	cmp	x10, x4
   32350:	54001c62 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32354:	b27f010b 	orr	x11, x8, #0x2
   32358:	3caa7874 	str	q20, [x3, x10, lsl #4]
   3235c:	36000150 	tbz	w16, #0, 32384 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x274>
   32360:	8b05016a 	add	x10, x11, x5
   32364:	eb02015f 	cmp	x10, x2
   32368:	54001ce2 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   3236c:	9b0c7d6b 	mul	x11, x11, x12
   32370:	eb04017f 	cmp	x11, x4
   32374:	54001be2 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   32378:	3cea7834 	ldr	q20, [x1, x10, lsl #4]
   3237c:	3cab7874 	str	q20, [x3, x11, lsl #4]
   32380:	1400000a 	b	323a8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x298>
   32384:	eb02017f 	cmp	x11, x2
   32388:	54001de2 	b.cs	32744 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x634>  // b.hs, b.nlast
   3238c:	b4001c86 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   32390:	f94008ea 	ldr	x10, [x7, #16]
   32394:	b4001cea 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   32398:	3ceb7834 	ldr	q20, [x1, x11, lsl #4]
   3239c:	f94004ea 	ldr	x10, [x7, #8]
   323a0:	fd400155 	ldr	d21, [x10]
   323a4:	4fd51293 	fmla	v19.2d, v20.2d, v21.d[0]
   323a8:	b27f010a 	orr	x10, x8, #0x2
   323ac:	9b0c454a 	madd	x10, x10, x12, x17
   323b0:	eb04015f 	cmp	x10, x4
   323b4:	54001942 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   323b8:	3caa7873 	str	q19, [x3, x10, lsl #4]
   323bc:	9100054a 	add	x10, x10, #0x1
   323c0:	eb04015f 	cmp	x10, x4
   323c4:	540018c2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   323c8:	b240050b 	orr	x11, x8, #0x3
   323cc:	3caa7872 	str	q18, [x3, x10, lsl #4]
   323d0:	36000190 	tbz	w16, #0, 32400 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x2f0>
   323d4:	8b05016a 	add	x10, x11, x5
   323d8:	eb02015f 	cmp	x10, x2
   323dc:	54001942 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   323e0:	9b0c7d6b 	mul	x11, x11, x12
   323e4:	eb04017f 	cmp	x11, x4
   323e8:	54001842 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   323ec:	3cea7832 	ldr	q18, [x1, x10, lsl #4]
   323f0:	3cab7872 	str	q18, [x3, x11, lsl #4]
   323f4:	1400000c 	b	32424 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x314>
   323f8:	d503201f 	nop
   323fc:	d503201f 	nop
   32400:	eb02017f 	cmp	x11, x2
   32404:	54001a02 	b.cs	32744 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x634>  // b.hs, b.nlast
   32408:	b40018a6 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   3240c:	f94008ea 	ldr	x10, [x7, #16]
   32410:	b400190a 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   32414:	3ceb7832 	ldr	q18, [x1, x11, lsl #4]
   32418:	f94004ea 	ldr	x10, [x7, #8]
   3241c:	fd400153 	ldr	d19, [x10]
   32420:	4fd31251 	fmla	v17.2d, v18.2d, v19.d[0]
   32424:	b240050a 	orr	x10, x8, #0x3
   32428:	9b0c454a 	madd	x10, x10, x12, x17
   3242c:	eb04015f 	cmp	x10, x4
   32430:	54001562 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32434:	3caa7871 	str	q17, [x3, x10, lsl #4]
   32438:	9100054a 	add	x10, x10, #0x1
   3243c:	eb04015f 	cmp	x10, x4
   32440:	540014e2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32444:	b27e010b 	orr	x11, x8, #0x4
   32448:	3caa7870 	str	q16, [x3, x10, lsl #4]
   3244c:	36000150 	tbz	w16, #0, 32474 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x364>
   32450:	8b05016a 	add	x10, x11, x5
   32454:	eb02015f 	cmp	x10, x2
   32458:	54001562 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   3245c:	9b0c7d6b 	mul	x11, x11, x12
   32460:	eb04017f 	cmp	x11, x4
   32464:	54001462 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   32468:	3cea7830 	ldr	q16, [x1, x10, lsl #4]
   3246c:	3cab7870 	str	q16, [x3, x11, lsl #4]
   32470:	1400000a 	b	32498 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x388>
   32474:	eb02017f 	cmp	x11, x2
   32478:	54001662 	b.cs	32744 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x634>  // b.hs, b.nlast
   3247c:	b4001506 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   32480:	f94008ea 	ldr	x10, [x7, #16]
   32484:	b400156a 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   32488:	3ceb7830 	ldr	q16, [x1, x11, lsl #4]
   3248c:	f94004ea 	ldr	x10, [x7, #8]
   32490:	fd400151 	ldr	d17, [x10]
   32494:	4fd11207 	fmla	v7.2d, v16.2d, v17.d[0]
   32498:	b27e010a 	orr	x10, x8, #0x4
   3249c:	9b0c454a 	madd	x10, x10, x12, x17
   324a0:	eb04015f 	cmp	x10, x4
   324a4:	540011c2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   324a8:	3caa7867 	str	q7, [x3, x10, lsl #4]
   324ac:	9100054a 	add	x10, x10, #0x1
   324b0:	eb04015f 	cmp	x10, x4
   324b4:	54001142 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   324b8:	aa13010b 	orr	x11, x8, x19
   324bc:	3caa7866 	str	q6, [x3, x10, lsl #4]
   324c0:	36000190 	tbz	w16, #0, 324f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x3e0>
   324c4:	8b05016a 	add	x10, x11, x5
   324c8:	eb02015f 	cmp	x10, x2
   324cc:	540011c2 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   324d0:	9b0c7d6b 	mul	x11, x11, x12
   324d4:	eb04017f 	cmp	x11, x4
   324d8:	540010c2 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   324dc:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   324e0:	3cab7866 	str	q6, [x3, x11, lsl #4]
   324e4:	1400000c 	b	32514 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x404>
   324e8:	d503201f 	nop
   324ec:	d503201f 	nop
   324f0:	eb02017f 	cmp	x11, x2
   324f4:	54001282 	b.cs	32744 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x634>  // b.hs, b.nlast
   324f8:	b4001126 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   324fc:	f94008ea 	ldr	x10, [x7, #16]
   32500:	b400118a 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   32504:	3ceb7826 	ldr	q6, [x1, x11, lsl #4]
   32508:	f94004ea 	ldr	x10, [x7, #8]
   3250c:	fd400147 	ldr	d7, [x10]
   32510:	4fc710c5 	fmla	v5.2d, v6.2d, v7.d[0]
   32514:	aa13010a 	orr	x10, x8, x19
   32518:	9b0c454a 	madd	x10, x10, x12, x17
   3251c:	eb04015f 	cmp	x10, x4
   32520:	54000de2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32524:	3caa7865 	str	q5, [x3, x10, lsl #4]
   32528:	9100054a 	add	x10, x10, #0x1
   3252c:	eb04015f 	cmp	x10, x4
   32530:	54000d62 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32534:	b27f050b 	orr	x11, x8, #0x6
   32538:	3caa7864 	str	q4, [x3, x10, lsl #4]
   3253c:	36000150 	tbz	w16, #0, 32564 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x454>
   32540:	8b05016a 	add	x10, x11, x5
   32544:	eb02015f 	cmp	x10, x2
   32548:	54000de2 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   3254c:	9b0c7d6b 	mul	x11, x11, x12
   32550:	eb04017f 	cmp	x11, x4
   32554:	54000ce2 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   32558:	3cea7824 	ldr	q4, [x1, x10, lsl #4]
   3255c:	3cab7864 	str	q4, [x3, x11, lsl #4]
   32560:	1400000a 	b	32588 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x478>
   32564:	eb02017f 	cmp	x11, x2
   32568:	54000ee2 	b.cs	32744 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x634>  // b.hs, b.nlast
   3256c:	b4000d86 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   32570:	f94008ea 	ldr	x10, [x7, #16]
   32574:	b4000dea 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   32578:	3ceb7824 	ldr	q4, [x1, x11, lsl #4]
   3257c:	f94004ea 	ldr	x10, [x7, #8]
   32580:	fd400145 	ldr	d5, [x10]
   32584:	4fc51083 	fmla	v3.2d, v4.2d, v5.d[0]
   32588:	b27f050a 	orr	x10, x8, #0x6
   3258c:	9b0c454a 	madd	x10, x10, x12, x17
   32590:	eb04015f 	cmp	x10, x4
   32594:	54000a42 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32598:	3caa7863 	str	q3, [x3, x10, lsl #4]
   3259c:	9100054a 	add	x10, x10, #0x1
   325a0:	eb04015f 	cmp	x10, x4
   325a4:	540009c2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   325a8:	b240090b 	orr	x11, x8, #0x7
   325ac:	3caa7862 	str	q2, [x3, x10, lsl #4]
   325b0:	36000190 	tbz	w16, #0, 325e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x4d0>
   325b4:	8b05016a 	add	x10, x11, x5
   325b8:	eb02015f 	cmp	x10, x2
   325bc:	54000a42 	b.cs	32704 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5f4>  // b.hs, b.nlast
   325c0:	9b0c7d6b 	mul	x11, x11, x12
   325c4:	eb04017f 	cmp	x11, x4
   325c8:	54000942 	b.cs	326f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5e0>  // b.hs, b.nlast
   325cc:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   325d0:	3cab7862 	str	q2, [x3, x11, lsl #4]
   325d4:	1400000c 	b	32604 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x4f4>
   325d8:	d503201f 	nop
   325dc:	d503201f 	nop
   325e0:	eb02017f 	cmp	x11, x2
   325e4:	54000b02 	b.cs	32744 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x634>  // b.hs, b.nlast
   325e8:	b40009a6 	cbz	x6, 3271c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60c>
   325ec:	f94008ea 	ldr	x10, [x7, #16]
   325f0:	b4000a0a 	cbz	x10, 32730 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x620>
   325f4:	3ceb7822 	ldr	q2, [x1, x11, lsl #4]
   325f8:	f94004ea 	ldr	x10, [x7, #8]
   325fc:	fd400143 	ldr	d3, [x10]
   32600:	4fc31041 	fmla	v1.2d, v2.2d, v3.d[0]
   32604:	b2400908 	orr	x8, x8, #0x7
   32608:	9b0c450a 	madd	x10, x8, x12, x17
   3260c:	eb04015f 	cmp	x10, x4
   32610:	54000662 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32614:	3caa7861 	str	q1, [x3, x10, lsl #4]
   32618:	9100054a 	add	x10, x10, #0x1
   3261c:	eb04015f 	cmp	x10, x4
   32620:	540005e2 	b.cs	326dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5cc>  // b.hs, b.nlast
   32624:	9100212b 	add	x11, x9, #0x8
   32628:	3caa7860 	str	q0, [x3, x10, lsl #4]
   3262c:	91020252 	add	x18, x18, #0x80
   32630:	eb0d017f 	cmp	x11, x13
   32634:	aa0903e8 	mov	x8, x9
   32638:	54ffd9c9 	b.ls	32170 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x60>  // b.plast
   3263c:	eb0d013f 	cmp	x9, x13
   32640:	540002e2 	b.cs	3269c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x58c>  // b.hs, b.nlast
   32644:	eb090048 	subs	x8, x2, x9
   32648:	54000343 	b.cc	326b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5a0>  // b.lo, b.ul, b.last
   3264c:	9b0c7d2a 	mul	x10, x9, x12
   32650:	eb0a0086 	subs	x6, x4, x10
   32654:	54000383 	b.cc	326c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj2_EB5_+0x5b4>  // b.lo, b.ul, b.last
   32658:	8b091029 	add	x9, x1, x9, lsl #4
   3265c:	8b0a1065 	add	x5, x3, x10, lsl #4
   32660:	d503201f 	nop
   32664:	50ece741 	adr	x1, c34e <GCC_except_table0+0x1892>
   32668:	5280004a 	mov	w10, #0x2                   	// #2
   3266c:	a9007fec 	stp	x12, xzr, [sp]
   32670:	f9000bea 	str	x10, [sp, #16]
   32674:	528000c2 	mov	w2, #0x6                   	// #6
   32678:	aa0903e3 	mov	x3, x9
   3267c:	aa0803e4 	mov	x4, x8
   32680:	aa1f03e7 	mov	x7, xzr
   32684:	94003dbf 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   32688:	a9444ff4 	ldp	x20, x19, [sp, #64]
   3268c:	f9401bf5 	ldr	x21, [sp, #48]
   32690:	a9427bfd 	ldp	x29, x30, [sp, #32]
   32694:	910143ff 	add	sp, sp, #0x50
   32698:	d65f03c0 	ret
   3269c:	a9444ff4 	ldp	x20, x19, [sp, #64]
   326a0:	f9401bf5 	ldr	x21, [sp, #48]
   326a4:	a9427bfd 	ldp	x29, x30, [sp, #32]
   326a8:	910143ff 	add	sp, sp, #0x50
   326ac:	d65f03c0 	ret
   326b0:	d503201f 	nop
   326b4:	10357063 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   326b8:	aa0903e0 	mov	x0, x9
   326bc:	aa0203e1 	mov	x1, x2
   326c0:	940150ee 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   326c4:	d503201f 	nop
   326c8:	10356f03 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   326cc:	aa0a03e0 	mov	x0, x10
   326d0:	aa0403e1 	mov	x1, x4
   326d4:	aa0403e2 	mov	x2, x4
   326d8:	940150e8 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   326dc:	d503201f 	nop
   326e0:	10357382 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   326e4:	aa0a03e0 	mov	x0, x10
   326e8:	aa0403e1 	mov	x1, x4
   326ec:	94014d73 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   326f0:	d503201f 	nop
   326f4:	10357222 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   326f8:	aa0b03e0 	mov	x0, x11
   326fc:	aa0403e1 	mov	x1, x4
   32700:	94014d6e 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32704:	d503201f 	nop
   32708:	103570c8 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   3270c:	aa0a03e0 	mov	x0, x10
   32710:	aa0203e1 	mov	x1, x2
   32714:	aa0803e2 	mov	x2, x8
   32718:	94014d68 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3271c:	d503201f 	nop
   32720:	10356e82 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   32724:	aa1f03e0 	mov	x0, xzr
   32728:	aa1f03e1 	mov	x1, xzr
   3272c:	94014d63 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32730:	d503201f 	nop
   32734:	10356ea2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   32738:	aa1f03e0 	mov	x0, xzr
   3273c:	aa1f03e1 	mov	x1, xzr
   32740:	94014d5e 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32744:	aa0b03e8 	mov	x8, x11
   32748:	d503201f 	nop
   3274c:	10356c69 	adr	x9, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   32750:	aa0803e0 	mov	x0, x8
   32754:	aa0203e1 	mov	x1, x2
   32758:	aa0903e2 	mov	x2, x9
   3275c:	94014d57 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32760:	d503201f 	nop
   32764:	10356960 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   32768:	94015174 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000032770 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_>:
   32770:	fc170fec 	str	d12, [sp, #-144]!
   32774:	6d012beb 	stp	d11, d10, [sp, #16]
   32778:	6d0223e9 	stp	d9, d8, [sp, #32]
   3277c:	a9037bfd 	stp	x29, x30, [sp, #48]
   32780:	a9046ffc 	stp	x28, x27, [sp, #64]
   32784:	a90567fa 	stp	x26, x25, [sp, #80]
   32788:	a9065ff8 	stp	x24, x23, [sp, #96]
   3278c:	a90757f6 	stp	x22, x21, [sp, #112]
   32790:	a9084ff4 	stp	x20, x19, [sp, #128]
   32794:	9100c3fd 	add	x29, sp, #0x30
   32798:	d10703ff 	sub	sp, sp, #0x1c0
   3279c:	f940180b 	ldr	x11, [x0, #48]
   327a0:	b4001e6b 	cbz	x11, 32b6c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x3fc>
   327a4:	9acb088c 	udiv	x12, x4, x11
   327a8:	f100219f 	cmp	x12, #0x8
   327ac:	f81d83a3 	stur	x3, [x29, #-40]
   327b0:	a90207e0 	stp	x0, x1, [sp, #32]
   327b4:	54000062 	b.cs	327c0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x50>  // b.hs, b.nlast
   327b8:	aa1f03e8 	mov	x8, xzr
   327bc:	140000a0 	b	32a3c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x2cc>
   327c0:	aa1f03ed 	mov	x13, xzr
   327c4:	aa1f03ee 	mov	x14, xzr
   327c8:	f9401c0f 	ldr	x15, [x0, #56]
   327cc:	91010030 	add	x16, x1, #0x40
   327d0:	f9401008 	ldr	x8, [x0, #32]
   327d4:	d37df171 	lsl	x17, x11, #3
   327d8:	d379e172 	lsl	x18, x11, #7
   327dc:	39410005 	ldrb	w5, [x0, #64]
   327e0:	d37ced66 	lsl	x6, x11, #4
   327e4:	52800109 	mov	w9, #0x8                   	// #8
   327e8:	a9409c13 	ldp	x19, x7, [x0, #8]
   327ec:	d10040d4 	sub	x20, x6, #0x10
   327f0:	d341fdf5 	lsr	x21, x15, #1
   327f4:	91004100 	add	x0, x8, #0x10
   327f8:	d37ceeb7 	lsl	x23, x21, #4
   327fc:	6f00e400 	movi	v0.2d, #0x0
   32800:	aa0303f8 	mov	x24, x3
   32804:	aa0103f9 	mov	x25, x1
   32808:	d503201f 	nop
   3280c:	d503201f 	nop
   32810:	aa0903e8 	mov	x8, x9
   32814:	ad0c83e0 	stp	q0, q0, [sp, #400]
   32818:	ad0b83e0 	stp	q0, q0, [sp, #368]
   3281c:	ad0a83e0 	stp	q0, q0, [sp, #336]
   32820:	ad0983e0 	stp	q0, q0, [sp, #304]
   32824:	ad0883e0 	stp	q0, q0, [sp, #272]
   32828:	ad0783e0 	stp	q0, q0, [sp, #240]
   3282c:	ad0683e0 	stp	q0, q0, [sp, #208]
   32830:	ad0583e0 	stp	q0, q0, [sp, #176]
   32834:	ad0483e0 	stp	q0, q0, [sp, #144]
   32838:	ad0383e0 	stp	q0, q0, [sp, #112]
   3283c:	ad0283e0 	stp	q0, q0, [sp, #80]
   32840:	ad0183e0 	stp	q0, q0, [sp, #48]
   32844:	b400082f 	cbz	x15, 32948 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x1d8>
   32848:	ad44c7f2 	ldp	q18, q17, [sp, #144]
   3284c:	ad459ff0 	ldp	q16, q7, [sp, #176]
   32850:	ad4697e6 	ldp	q6, q5, [sp, #208]
   32854:	ad478fe4 	ldp	q4, q3, [sp, #240]
   32858:	ad4887e2 	ldp	q2, q1, [sp, #272]
   3285c:	ad41ffe8 	ldp	q8, q31, [sp, #48]
   32860:	ad42f7fe 	ldp	q30, q29, [sp, #80]
   32864:	ad43effc 	ldp	q28, q27, [sp, #112]
   32868:	ad49dff8 	ldp	q24, q23, [sp, #304]
   3286c:	ad4ad7f6 	ldp	q22, q21, [sp, #336]
   32870:	ad4bcff4 	ldp	q20, q19, [sp, #368]
   32874:	aa1003fb 	mov	x27, x16
   32878:	aa0f03e9 	mov	x9, x15
   3287c:	aa0003ea 	mov	x10, x0
   32880:	aa1003fa 	mov	x26, x16
   32884:	ad4ce7fa 	ldp	q26, q25, [sp, #400]
   32888:	d503201f 	nop
   3288c:	d503201f 	nop
   32890:	3cdf0149 	ldur	q9, [x10, #-16]
   32894:	ad7eaf6a 	ldp	q10, q11, [x27, #-48]
   32898:	4fc91148 	fmla	v8.2d, v10.2d, v9.d[0]
   3289c:	4fc9195f 	fmla	v31.2d, v10.2d, v9.d[1]
   328a0:	fc41854c 	ldr	d12, [x10], #24
   328a4:	4fcc115e 	fmla	v30.2d, v10.2d, v12.d[0]
   328a8:	4fc9117d 	fmla	v29.2d, v11.2d, v9.d[0]
   328ac:	4fc9197c 	fmla	v28.2d, v11.2d, v9.d[1]
   328b0:	4fcc117b 	fmla	v27.2d, v11.2d, v12.d[0]
   328b4:	ad7faf6a 	ldp	q10, q11, [x27, #-16]
   328b8:	4fc91152 	fmla	v18.2d, v10.2d, v9.d[0]
   328bc:	4fc91951 	fmla	v17.2d, v10.2d, v9.d[1]
   328c0:	4fcc1150 	fmla	v16.2d, v10.2d, v12.d[0]
   328c4:	4fc91167 	fmla	v7.2d, v11.2d, v9.d[0]
   328c8:	4fc91966 	fmla	v6.2d, v11.2d, v9.d[1]
   328cc:	4fcc1165 	fmla	v5.2d, v11.2d, v12.d[0]
   328d0:	3cc10f4a 	ldr	q10, [x26, #16]!
   328d4:	4fc91144 	fmla	v4.2d, v10.2d, v9.d[0]
   328d8:	4fc91943 	fmla	v3.2d, v10.2d, v9.d[1]
   328dc:	4fcc1142 	fmla	v2.2d, v10.2d, v12.d[0]
   328e0:	ad412f6a 	ldp	q10, q11, [x27, #32]
   328e4:	4fc91141 	fmla	v1.2d, v10.2d, v9.d[0]
   328e8:	4fc91958 	fmla	v24.2d, v10.2d, v9.d[1]
   328ec:	4fcc1157 	fmla	v23.2d, v10.2d, v12.d[0]
   328f0:	4fc91176 	fmla	v22.2d, v11.2d, v9.d[0]
   328f4:	4fc91975 	fmla	v21.2d, v11.2d, v9.d[1]
   328f8:	4fcc1174 	fmla	v20.2d, v11.2d, v12.d[0]
   328fc:	3dc0136a 	ldr	q10, [x27, #64]
   32900:	4fc91153 	fmla	v19.2d, v10.2d, v9.d[0]
   32904:	4fc9195a 	fmla	v26.2d, v10.2d, v9.d[1]
   32908:	f1000529 	subs	x9, x9, #0x1
   3290c:	aa1a03fb 	mov	x27, x26
   32910:	4fcc1159 	fmla	v25.2d, v10.2d, v12.d[0]
   32914:	54fffbe1 	b.ne	32890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x120>  // b.any
   32918:	ad01ffe8 	stp	q8, q31, [sp, #48]
   3291c:	ad02f7fe 	stp	q30, q29, [sp, #80]
   32920:	ad03effc 	stp	q28, q27, [sp, #112]
   32924:	ad04c7f2 	stp	q18, q17, [sp, #144]
   32928:	ad059ff0 	stp	q16, q7, [sp, #176]
   3292c:	ad0697e6 	stp	q6, q5, [sp, #208]
   32930:	ad078fe4 	stp	q4, q3, [sp, #240]
   32934:	ad0887e2 	stp	q2, q1, [sp, #272]
   32938:	ad09dff8 	stp	q24, q23, [sp, #304]
   3293c:	ad0ad7f6 	stp	q22, q21, [sp, #336]
   32940:	ad0bcff4 	stp	q20, q19, [sp, #368]
   32944:	ad0ce7fa 	stp	q26, q25, [sp, #400]
   32948:	aa1f03fa 	mov	x26, xzr
   3294c:	9100c3fe 	add	x30, sp, #0x30
   32950:	aa1803fb 	mov	x27, x24
   32954:	aa1703fc 	mov	x28, x23
   32958:	aa0e03e9 	mov	x9, x14
   3295c:	d503201f 	nop
   32960:	36000125 	tbz	w5, #0, 32984 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x214>
   32964:	8b1a02aa 	add	x10, x21, x26
   32968:	eb02015f 	cmp	x10, x2
   3296c:	54000f42 	b.cs	32b54 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x3e4>  // b.hs, b.nlast
   32970:	eb04013f 	cmp	x9, x4
   32974:	54000dc2 	b.cs	32b2c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x3bc>  // b.hs, b.nlast
   32978:	3cfc6b21 	ldr	q1, [x25, x28]
   3297c:	3d800361 	str	q1, [x27]
   32980:	1400000d 	b	329b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x244>
   32984:	8b1a01aa 	add	x10, x13, x26
   32988:	eb02015f 	cmp	x10, x2
   3298c:	54000ba2 	b.cs	32b00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x390>  // b.hs, b.nlast
   32990:	b4000c47 	cbz	x7, 32b18 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x3a8>
   32994:	f9400a6a 	ldr	x10, [x19, #16]
   32998:	b4000d4a 	cbz	x10, 32b40 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x3d0>
   3299c:	3cfa7b21 	ldr	q1, [x25, x26, lsl #4]
   329a0:	3dc003c2 	ldr	q2, [x30]
   329a4:	f940066a 	ldr	x10, [x19, #8]
   329a8:	fd400143 	ldr	d3, [x10]
   329ac:	4fc31022 	fmla	v2.2d, v1.2d, v3.d[0]
   329b0:	3d8003c2 	str	q2, [x30]
   329b4:	8b090176 	add	x22, x11, x9
   329b8:	d1000eca 	sub	x10, x22, #0x3
   329bc:	eb04015f 	cmp	x10, x4
   329c0:	54000802 	b.cs	32ac0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x350>  // b.hs, b.nlast
   329c4:	3dc003c1 	ldr	q1, [x30]
   329c8:	8b14036a 	add	x10, x27, x20
   329cc:	3c9e0141 	stur	q1, [x10, #-32]
   329d0:	d1000ad6 	sub	x22, x22, #0x2
   329d4:	eb0402df 	cmp	x22, x4
   329d8:	54000702 	b.cs	32ab8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x348>  // b.hs, b.nlast
   329dc:	3dc007c1 	ldr	q1, [x30, #16]
   329e0:	3c9f0141 	stur	q1, [x10, #-16]
   329e4:	8b09016a 	add	x10, x11, x9
   329e8:	d100054a 	sub	x10, x10, #0x1
   329ec:	eb04015f 	cmp	x10, x4
   329f0:	54000682 	b.cs	32ac0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x350>  // b.hs, b.nlast
   329f4:	3dc00bc1 	ldr	q1, [x30, #32]
   329f8:	9100075a 	add	x26, x26, #0x1
   329fc:	9100c3de 	add	x30, x30, #0x30
   32a00:	8b0b0129 	add	x9, x9, x11
   32a04:	9100439c 	add	x28, x28, #0x10
   32a08:	3cb46b61 	str	q1, [x27, x20]
   32a0c:	8b06037b 	add	x27, x27, x6
   32a10:	f100235f 	cmp	x26, #0x8
   32a14:	54fffa61 	b.ne	32960 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x1f0>  // b.any
   32a18:	91002109 	add	x9, x8, #0x8
   32a1c:	91020210 	add	x16, x16, #0x80
   32a20:	8b1101ce 	add	x14, x14, x17
   32a24:	910021ad 	add	x13, x13, #0x8
   32a28:	91020339 	add	x25, x25, #0x80
   32a2c:	910022b5 	add	x21, x21, #0x8
   32a30:	8b120318 	add	x24, x24, x18
   32a34:	eb0c013f 	cmp	x9, x12
   32a38:	54ffeec9 	b.ls	32810 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0xa0>  // b.plast
   32a3c:	eb0c011f 	cmp	x8, x12
   32a40:	54000262 	b.cs	32a8c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x31c>  // b.hs, b.nlast
   32a44:	eb080049 	subs	x9, x2, x8
   32a48:	54000463 	b.cc	32ad4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x364>  // b.lo, b.ul, b.last
   32a4c:	9b0b7d0a 	mul	x10, x8, x11
   32a50:	eb0a0086 	subs	x6, x4, x10
   32a54:	540004a3 	b.cc	32ae8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj3_EB5_+0x378>  // b.lo, b.ul, b.last
   32a58:	a94233e0 	ldp	x0, x12, [sp, #32]
   32a5c:	8b081183 	add	x3, x12, x8, lsl #4
   32a60:	f85d83ac 	ldur	x12, [x29, #-40]
   32a64:	8b0a1185 	add	x5, x12, x10, lsl #4
   32a68:	d503201f 	nop
   32a6c:	50ecc701 	adr	x1, c34e <GCC_except_table0+0x1892>
   32a70:	5280004a 	mov	w10, #0x2                   	// #2
   32a74:	a9007feb 	stp	x11, xzr, [sp]
   32a78:	f9000bea 	str	x10, [sp, #16]
   32a7c:	528000c2 	mov	w2, #0x6                   	// #6
   32a80:	aa0903e4 	mov	x4, x9
   32a84:	aa1f03e7 	mov	x7, xzr
   32a88:	94003cbe 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   32a8c:	910703ff 	add	sp, sp, #0x1c0
   32a90:	a9484ff4 	ldp	x20, x19, [sp, #128]
   32a94:	a94757f6 	ldp	x22, x21, [sp, #112]
   32a98:	a9465ff8 	ldp	x24, x23, [sp, #96]
   32a9c:	a94567fa 	ldp	x26, x25, [sp, #80]
   32aa0:	a9446ffc 	ldp	x28, x27, [sp, #64]
   32aa4:	a9437bfd 	ldp	x29, x30, [sp, #48]
   32aa8:	6d4223e9 	ldp	d9, d8, [sp, #32]
   32aac:	6d412beb 	ldp	d11, d10, [sp, #16]
   32ab0:	fc4907ec 	ldr	d12, [sp], #144
   32ab4:	d65f03c0 	ret
   32ab8:	8b090168 	add	x8, x11, x9
   32abc:	d100090a 	sub	x10, x8, #0x2
   32ac0:	d503201f 	nop
   32ac4:	10355462 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   32ac8:	aa0a03e0 	mov	x0, x10
   32acc:	aa0403e1 	mov	x1, x4
   32ad0:	94014c7a 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32ad4:	d503201f 	nop
   32ad8:	10354f43 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   32adc:	aa0803e0 	mov	x0, x8
   32ae0:	aa0203e1 	mov	x1, x2
   32ae4:	94014fe5 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   32ae8:	d503201f 	nop
   32aec:	10354de3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   32af0:	aa0a03e0 	mov	x0, x10
   32af4:	aa0403e1 	mov	x1, x4
   32af8:	aa0403e2 	mov	x2, x4
   32afc:	94014fdf 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   32b00:	d503201f 	nop
   32b04:	10354ea8 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   32b08:	8b1a01a0 	add	x0, x13, x26
   32b0c:	aa0203e1 	mov	x1, x2
   32b10:	aa0803e2 	mov	x2, x8
   32b14:	94014c69 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32b18:	d503201f 	nop
   32b1c:	10354ea2 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   32b20:	aa1f03e0 	mov	x0, xzr
   32b24:	aa1f03e1 	mov	x1, xzr
   32b28:	94014c64 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32b2c:	d503201f 	nop
   32b30:	10355042 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   32b34:	aa0903e0 	mov	x0, x9
   32b38:	aa0403e1 	mov	x1, x4
   32b3c:	94014c5f 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32b40:	d503201f 	nop
   32b44:	10354e22 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   32b48:	aa1f03e0 	mov	x0, xzr
   32b4c:	aa1f03e1 	mov	x1, xzr
   32b50:	94014c5a 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32b54:	d503201f 	nop
   32b58:	10354e48 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   32b5c:	aa0a03e0 	mov	x0, x10
   32b60:	aa0203e1 	mov	x1, x2
   32b64:	aa0803e2 	mov	x2, x8
   32b68:	94014c54 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   32b6c:	d503201f 	nop
   32b70:	10354900 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   32b74:	94015071 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000032b80 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_>:
   32b80:	6db63bef 	stp	d15, d14, [sp, #-160]!
   32b84:	6d0133ed 	stp	d13, d12, [sp, #16]
   32b88:	6d022beb 	stp	d11, d10, [sp, #32]
   32b8c:	6d0323e9 	stp	d9, d8, [sp, #48]
   32b90:	a9047bfd 	stp	x29, x30, [sp, #64]
   32b94:	a9056ffc 	stp	x28, x27, [sp, #80]
   32b98:	a90667fa 	stp	x26, x25, [sp, #96]
   32b9c:	a9075ff8 	stp	x24, x23, [sp, #112]
   32ba0:	a90857f6 	stp	x22, x21, [sp, #128]
   32ba4:	a9094ff4 	stp	x20, x19, [sp, #144]
   32ba8:	910103fd 	add	x29, sp, #0x40
   32bac:	d110c3ff 	sub	sp, sp, #0x430
   32bb0:	f94003ff 	ldr	xzr, [sp]
   32bb4:	f940180b 	ldr	x11, [x0, #48]
   32bb8:	b40029eb 	cbz	x11, 330f4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x574>
   32bbc:	9acb088c 	udiv	x12, x4, x11
   32bc0:	f100219f 	cmp	x12, #0x8
   32bc4:	a9020fe1 	stp	x1, x3, [sp, #32]
   32bc8:	f9000fe0 	str	x0, [sp, #24]
   32bcc:	54000062 	b.cs	32bd8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x58>  // b.hs, b.nlast
   32bd0:	aa1f03e8 	mov	x8, xzr
   32bd4:	140000f4 	b	32fa4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x424>
   32bd8:	aa1f03ed 	mov	x13, xzr
   32bdc:	aa1f03ee 	mov	x14, xzr
   32be0:	f9401c0f 	ldr	x15, [x0, #56]
   32be4:	91010030 	add	x16, x1, #0x40
   32be8:	f9401008 	ldr	x8, [x0, #32]
   32bec:	d37df171 	lsl	x17, x11, #3
   32bf0:	d379e172 	lsl	x18, x11, #7
   32bf4:	39410005 	ldrb	w5, [x0, #64]
   32bf8:	d37ced66 	lsl	x6, x11, #4
   32bfc:	52800109 	mov	w9, #0x8                   	// #8
   32c00:	a9409c13 	ldp	x19, x7, [x0, #8]
   32c04:	d10080d4 	sub	x20, x6, #0x20
   32c08:	d341fdf5 	lsr	x21, x15, #1
   32c0c:	91006100 	add	x0, x8, #0x18
   32c10:	d37ceeb7 	lsl	x23, x21, #4
   32c14:	aa0303f8 	mov	x24, x3
   32c18:	aa0103f9 	mov	x25, x1
   32c1c:	d503201f 	nop
   32c20:	aa0903e8 	mov	x8, x9
   32c24:	6f00e400 	movi	v0.2d, #0x0
   32c28:	3d8107e0 	str	q0, [sp, #1040]
   32c2c:	ad1f83e0 	stp	q0, q0, [sp, #1008]
   32c30:	ad1e83e0 	stp	q0, q0, [sp, #976]
   32c34:	ad1d83e0 	stp	q0, q0, [sp, #944]
   32c38:	ad1c83e0 	stp	q0, q0, [sp, #912]
   32c3c:	ad1b83e0 	stp	q0, q0, [sp, #880]
   32c40:	ad1a83e0 	stp	q0, q0, [sp, #848]
   32c44:	ad1983e0 	stp	q0, q0, [sp, #816]
   32c48:	ad1883e0 	stp	q0, q0, [sp, #784]
   32c4c:	ad1783e0 	stp	q0, q0, [sp, #752]
   32c50:	ad1683e0 	stp	q0, q0, [sp, #720]
   32c54:	ad1583e0 	stp	q0, q0, [sp, #688]
   32c58:	ad1483e0 	stp	q0, q0, [sp, #656]
   32c5c:	ad1383e0 	stp	q0, q0, [sp, #624]
   32c60:	ad1283e0 	stp	q0, q0, [sp, #592]
   32c64:	ad1183e0 	stp	q0, q0, [sp, #560]
   32c68:	3d808be0 	str	q0, [sp, #544]
   32c6c:	b400118f 	cbz	x15, 32e9c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x31c>
   32c70:	ad5803e1 	ldp	q1, q0, [sp, #768]
   32c74:	ad0d87e0 	stp	q0, q1, [sp, #432]
   32c78:	ad5103e1 	ldp	q1, q0, [sp, #544]
   32c7c:	ad0f07e0 	stp	q0, q1, [sp, #480]
   32c80:	ad520be1 	ldp	q1, q2, [sp, #576]
   32c84:	3d8077e1 	str	q1, [sp, #464]
   32c88:	ad530fe1 	ldp	q1, q3, [sp, #608]
   32c8c:	ad0c8be1 	stp	q1, q2, [sp, #400]
   32c90:	ad540be1 	ldp	q1, q2, [sp, #640]
   32c94:	ad0b8fe1 	stp	q1, q3, [sp, #368]
   32c98:	ad550fe1 	ldp	q1, q3, [sp, #672]
   32c9c:	ad0a8be1 	stp	q1, q2, [sp, #336]
   32ca0:	ad560be1 	ldp	q1, q2, [sp, #704]
   32ca4:	ad098fe1 	stp	q1, q3, [sp, #304]
   32ca8:	ad5707e3 	ldp	q3, q1, [sp, #736]
   32cac:	ad088be1 	stp	q1, q2, [sp, #272]
   32cb0:	ad590be1 	ldp	q1, q2, [sp, #800]
   32cb4:	ad078fe1 	stp	q1, q3, [sp, #240]
   32cb8:	ad5a0fe1 	ldp	q1, q3, [sp, #832]
   32cbc:	ad068be1 	stp	q1, q2, [sp, #208]
   32cc0:	ad5b0be1 	ldp	q1, q2, [sp, #864]
   32cc4:	ad058fe1 	stp	q1, q3, [sp, #176]
   32cc8:	ad5c0fe1 	ldp	q1, q3, [sp, #896]
   32ccc:	ad048be1 	stp	q1, q2, [sp, #144]
   32cd0:	ad5d0be1 	ldp	q1, q2, [sp, #928]
   32cd4:	ad038fe1 	stp	q1, q3, [sp, #112]
   32cd8:	3dc0f3e0 	ldr	q0, [sp, #960]
   32cdc:	ad028be0 	stp	q0, q2, [sp, #80]
   32ce0:	ad5e83e2 	ldp	q2, q0, [sp, #976]
   32ce4:	3d8013e0 	str	q0, [sp, #64]
   32ce8:	ad5fc7e3 	ldp	q3, q17, [sp, #1008]
   32cec:	aa1003e9 	mov	x9, x16
   32cf0:	aa0f03ea 	mov	x10, x15
   32cf4:	aa0003fa 	mov	x26, x0
   32cf8:	3dc107e0 	ldr	q0, [sp, #1040]
   32cfc:	d503201f 	nop
   32d00:	3d800fe0 	str	q0, [sp, #48]
   32d04:	ad100be3 	stp	q3, q2, [sp, #512]
   32d08:	3cde8343 	ldur	q3, [x26, #-24]
   32d0c:	6d7fc342 	ldp	d2, d16, [x26, #-8]
   32d10:	ad7e9524 	ldp	q4, q5, [x9, #-48]
   32d14:	3dc07fe0 	ldr	q0, [sp, #496]
   32d18:	4fc31080 	fmla	v0.2d, v4.2d, v3.d[0]
   32d1c:	3d807fe0 	str	q0, [sp, #496]
   32d20:	3dc07be0 	ldr	q0, [sp, #480]
   32d24:	4fc31880 	fmla	v0.2d, v4.2d, v3.d[1]
   32d28:	3d807be0 	str	q0, [sp, #480]
   32d2c:	3dc077e0 	ldr	q0, [sp, #464]
   32d30:	4fc21080 	fmla	v0.2d, v4.2d, v2.d[0]
   32d34:	3d8077e0 	str	q0, [sp, #464]
   32d38:	ad4ccff4 	ldp	q20, q19, [sp, #400]
   32d3c:	4fd01093 	fmla	v19.2d, v4.2d, v16.d[0]
   32d40:	4fc310b4 	fmla	v20.2d, v5.2d, v3.d[0]
   32d44:	ad4bd7f6 	ldp	q22, q21, [sp, #368]
   32d48:	4fc318b5 	fmla	v21.2d, v5.2d, v3.d[1]
   32d4c:	4fc210b6 	fmla	v22.2d, v5.2d, v2.d[0]
   32d50:	ad4adff8 	ldp	q24, q23, [sp, #336]
   32d54:	4fd010b7 	fmla	v23.2d, v5.2d, v16.d[0]
   32d58:	ad7f9524 	ldp	q4, q5, [x9, #-16]
   32d5c:	4fc31098 	fmla	v24.2d, v4.2d, v3.d[0]
   32d60:	ad49e7fa 	ldp	q26, q25, [sp, #304]
   32d64:	4fc31899 	fmla	v25.2d, v4.2d, v3.d[1]
   32d68:	4fc2109a 	fmla	v26.2d, v4.2d, v2.d[0]
   32d6c:	ad48effc 	ldp	q28, q27, [sp, #272]
   32d70:	4fd0109b 	fmla	v27.2d, v4.2d, v16.d[0]
   32d74:	adc09120 	ldp	q0, q4, [x9, #16]!
   32d78:	ad47f7fe 	ldp	q30, q29, [sp, #240]
   32d7c:	4fc310bd 	fmla	v29.2d, v5.2d, v3.d[0]
   32d80:	4fc318bc 	fmla	v28.2d, v5.2d, v3.d[1]
   32d84:	ad4d9be7 	ldp	q7, q6, [sp, #432]
   32d88:	4fc210a6 	fmla	v6.2d, v5.2d, v2.d[0]
   32d8c:	4fd010a7 	fmla	v7.2d, v5.2d, v16.d[0]
   32d90:	4fc3101e 	fmla	v30.2d, v0.2d, v3.d[0]
   32d94:	ad46ffe8 	ldp	q8, q31, [sp, #208]
   32d98:	4fc3181f 	fmla	v31.2d, v0.2d, v3.d[1]
   32d9c:	4fc21008 	fmla	v8.2d, v0.2d, v2.d[0]
   32da0:	ad45a7ea 	ldp	q10, q9, [sp, #176]
   32da4:	4fd01009 	fmla	v9.2d, v0.2d, v16.d[0]
   32da8:	3dc00925 	ldr	q5, [x9, #32]
   32dac:	4fc3108a 	fmla	v10.2d, v4.2d, v3.d[0]
   32db0:	ad44afec 	ldp	q12, q11, [sp, #144]
   32db4:	4fc3188b 	fmla	v11.2d, v4.2d, v3.d[1]
   32db8:	4fc2108c 	fmla	v12.2d, v4.2d, v2.d[0]
   32dbc:	ad43b7ee 	ldp	q14, q13, [sp, #112]
   32dc0:	4fd0108d 	fmla	v13.2d, v4.2d, v16.d[0]
   32dc4:	4fc310ae 	fmla	v14.2d, v5.2d, v3.d[0]
   32dc8:	ad42bfe0 	ldp	q0, q15, [sp, #80]
   32dcc:	4fc318af 	fmla	v15.2d, v5.2d, v3.d[1]
   32dd0:	4fc210a0 	fmla	v0.2d, v5.2d, v2.d[0]
   32dd4:	3dc087e4 	ldr	q4, [sp, #528]
   32dd8:	4fd010a4 	fmla	v4.2d, v5.2d, v16.d[0]
   32ddc:	3d8087e4 	str	q4, [sp, #528]
   32de0:	3dc00d24 	ldr	q4, [x9, #48]
   32de4:	3dc013e5 	ldr	q5, [sp, #64]
   32de8:	4fc31085 	fmla	v5.2d, v4.2d, v3.d[0]
   32dec:	4eb11e21 	mov	v1.16b, v17.16b
   32df0:	ad504bf1 	ldp	q17, q18, [sp, #512]
   32df4:	4fc31891 	fmla	v17.2d, v4.2d, v3.d[1]
   32df8:	3d8083f1 	str	q17, [sp, #512]
   32dfc:	4ea11c31 	mov	v17.16b, v1.16b
   32e00:	ad4f8fe1 	ldp	q1, q3, [sp, #496]
   32e04:	4fc21091 	fmla	v17.2d, v4.2d, v2.d[0]
   32e08:	3d808be1 	str	q1, [sp, #544]
   32e0c:	ad4e8be1 	ldp	q1, q2, [sp, #464]
   32e10:	ad1187e2 	stp	q2, q1, [sp, #560]
   32e14:	ad0ccff4 	stp	q20, q19, [sp, #400]
   32e18:	ad12d3f3 	stp	q19, q20, [sp, #592]
   32e1c:	ad0bd7f6 	stp	q22, q21, [sp, #368]
   32e20:	ad13dbf5 	stp	q21, q22, [sp, #624]
   32e24:	ad0adff8 	stp	q24, q23, [sp, #336]
   32e28:	ad14e3f7 	stp	q23, q24, [sp, #656]
   32e2c:	ad09e7fa 	stp	q26, q25, [sp, #304]
   32e30:	ad15ebf9 	stp	q25, q26, [sp, #688]
   32e34:	ad08effc 	stp	q28, q27, [sp, #272]
   32e38:	ad16f7fb 	stp	q27, q29, [sp, #720]
   32e3c:	ad07f7fe 	stp	q30, q29, [sp, #240]
   32e40:	ad179bfc 	stp	q28, q6, [sp, #752]
   32e44:	ad0d9be7 	stp	q7, q6, [sp, #432]
   32e48:	ad18fbe7 	stp	q7, q30, [sp, #784]
   32e4c:	ad06ffe8 	stp	q8, q31, [sp, #208]
   32e50:	ad19a3ff 	stp	q31, q8, [sp, #816]
   32e54:	ad05a7ea 	stp	q10, q9, [sp, #176]
   32e58:	ad1aabe9 	stp	q9, q10, [sp, #848]
   32e5c:	ad04afec 	stp	q12, q11, [sp, #144]
   32e60:	ad1bb3eb 	stp	q11, q12, [sp, #880]
   32e64:	ad03b7ee 	stp	q14, q13, [sp, #112]
   32e68:	ad1cbbed 	stp	q13, q14, [sp, #912]
   32e6c:	ad02bfe0 	stp	q0, q15, [sp, #80]
   32e70:	ad1d83ef 	stp	q15, q0, [sp, #944]
   32e74:	3dc00fe0 	ldr	q0, [sp, #48]
   32e78:	4eb21e42 	mov	v2.16b, v18.16b
   32e7c:	ad1e97f2 	stp	q18, q5, [sp, #976]
   32e80:	3d8013e5 	str	q5, [sp, #64]
   32e84:	ad1fc7e3 	stp	q3, q17, [sp, #1008]
   32e88:	4fd01080 	fmla	v0.2d, v4.2d, v16.d[0]
   32e8c:	9100835a 	add	x26, x26, #0x20
   32e90:	f100054a 	subs	x10, x10, #0x1
   32e94:	3d8107e0 	str	q0, [sp, #1040]
   32e98:	54fff341 	b.ne	32d00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x180>  // b.any
   32e9c:	aa1f03fa 	mov	x26, xzr
   32ea0:	910883fe 	add	x30, sp, #0x220
   32ea4:	aa1803fb 	mov	x27, x24
   32ea8:	aa1703fc 	mov	x28, x23
   32eac:	aa0e03e9 	mov	x9, x14
   32eb0:	36000125 	tbz	w5, #0, 32ed4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x354>
   32eb4:	8b1a02aa 	add	x10, x21, x26
   32eb8:	eb02015f 	cmp	x10, x2
   32ebc:	54001102 	b.cs	330dc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x55c>  // b.hs, b.nlast
   32ec0:	eb04013f 	cmp	x9, x4
   32ec4:	54000f82 	b.cs	330b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x534>  // b.hs, b.nlast
   32ec8:	3cfc6b20 	ldr	q0, [x25, x28]
   32ecc:	3d800360 	str	q0, [x27]
   32ed0:	1400000d 	b	32f04 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x384>
   32ed4:	8b1a01aa 	add	x10, x13, x26
   32ed8:	eb02015f 	cmp	x10, x2
   32edc:	54000d62 	b.cs	33088 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x508>  // b.hs, b.nlast
   32ee0:	b4000e07 	cbz	x7, 330a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x520>
   32ee4:	f9400a6a 	ldr	x10, [x19, #16]
   32ee8:	b4000f0a 	cbz	x10, 330c8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x548>
   32eec:	3cfa7b20 	ldr	q0, [x25, x26, lsl #4]
   32ef0:	3dc003c1 	ldr	q1, [x30]
   32ef4:	f940066a 	ldr	x10, [x19, #8]
   32ef8:	fd400142 	ldr	d2, [x10]
   32efc:	4fc21001 	fmla	v1.2d, v0.2d, v2.d[0]
   32f00:	3d8003c1 	str	q1, [x30]
   32f04:	8b090176 	add	x22, x11, x9
   32f08:	d10012ca 	sub	x10, x22, #0x4
   32f0c:	eb04015f 	cmp	x10, x4
   32f10:	540009c2 	b.cs	33048 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x4c8>  // b.hs, b.nlast
   32f14:	3dc003c0 	ldr	q0, [x30]
   32f18:	8b14036a 	add	x10, x27, x20
   32f1c:	3c9e0140 	stur	q0, [x10, #-32]
   32f20:	d1000ed6 	sub	x22, x22, #0x3
   32f24:	eb0402df 	cmp	x22, x4
   32f28:	540007e2 	b.cs	33024 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x4a4>  // b.hs, b.nlast
   32f2c:	3dc007c0 	ldr	q0, [x30, #16]
   32f30:	3c9f0140 	stur	q0, [x10, #-16]
   32f34:	8b090176 	add	x22, x11, x9
   32f38:	d1000aca 	sub	x10, x22, #0x2
   32f3c:	eb04015f 	cmp	x10, x4
   32f40:	54000842 	b.cs	33048 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x4c8>  // b.hs, b.nlast
   32f44:	3dc00bc0 	ldr	q0, [x30, #32]
   32f48:	3cb46b60 	str	q0, [x27, x20]
   32f4c:	d10006ca 	sub	x10, x22, #0x1
   32f50:	eb04015f 	cmp	x10, x4
   32f54:	54000762 	b.cs	33040 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x4c0>  // b.hs, b.nlast
   32f58:	9100075a 	add	x26, x26, #0x1
   32f5c:	3dc00fc0 	ldr	q0, [x30, #48]
   32f60:	910103de 	add	x30, x30, #0x40
   32f64:	8b14036a 	add	x10, x27, x20
   32f68:	8b0b0129 	add	x9, x9, x11
   32f6c:	9100439c 	add	x28, x28, #0x10
   32f70:	3d800540 	str	q0, [x10, #16]
   32f74:	8b06037b 	add	x27, x27, x6
   32f78:	f100235f 	cmp	x26, #0x8
   32f7c:	54fff9a1 	b.ne	32eb0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x330>  // b.any
   32f80:	91002109 	add	x9, x8, #0x8
   32f84:	91020210 	add	x16, x16, #0x80
   32f88:	8b1101ce 	add	x14, x14, x17
   32f8c:	910021ad 	add	x13, x13, #0x8
   32f90:	91020339 	add	x25, x25, #0x80
   32f94:	910022b5 	add	x21, x21, #0x8
   32f98:	8b120318 	add	x24, x24, x18
   32f9c:	eb0c013f 	cmp	x9, x12
   32fa0:	54ffe409 	b.ls	32c20 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0xa0>  // b.plast
   32fa4:	eb0c011f 	cmp	x8, x12
   32fa8:	54000262 	b.cs	32ff4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x474>  // b.hs, b.nlast
   32fac:	eb080049 	subs	x9, x2, x8
   32fb0:	54000563 	b.cc	3305c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x4dc>  // b.lo, b.ul, b.last
   32fb4:	9b0b7d0a 	mul	x10, x8, x11
   32fb8:	eb0a0086 	subs	x6, x4, x10
   32fbc:	540005a3 	b.cc	33070 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5tiledKj8_Kj4_EB5_+0x4f0>  // b.lo, b.ul, b.last
   32fc0:	a94233ed 	ldp	x13, x12, [sp, #32]
   32fc4:	8b0811a3 	add	x3, x13, x8, lsl #4
   32fc8:	8b0a1185 	add	x5, x12, x10, lsl #4
   32fcc:	d503201f 	nop
   32fd0:	50ec9be1 	adr	x1, c34e <GCC_except_table0+0x1892>
   32fd4:	5280004a 	mov	w10, #0x2                   	// #2
   32fd8:	a9007feb 	stp	x11, xzr, [sp]
   32fdc:	f9000bea 	str	x10, [sp, #16]
   32fe0:	f9400fe0 	ldr	x0, [sp, #24]
   32fe4:	528000c2 	mov	w2, #0x6                   	// #6
   32fe8:	aa0903e4 	mov	x4, x9
   32fec:	aa1f03e7 	mov	x7, xzr
   32ff0:	94003b64 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   32ff4:	9110c3ff 	add	sp, sp, #0x430
   32ff8:	a9494ff4 	ldp	x20, x19, [sp, #144]
   32ffc:	a94857f6 	ldp	x22, x21, [sp, #128]
   33000:	a9475ff8 	ldp	x24, x23, [sp, #112]
   33004:	a94667fa 	ldp	x26, x25, [sp, #96]
   33008:	a9456ffc 	ldp	x28, x27, [sp, #80]
   3300c:	a9447bfd 	ldp	x29, x30, [sp, #64]
   33010:	6d4323e9 	ldp	d9, d8, [sp, #48]
   33014:	6d422beb 	ldp	d11, d10, [sp, #32]
   33018:	6d4133ed 	ldp	d13, d12, [sp, #16]
   3301c:	6cca3bef 	ldp	d15, d14, [sp], #160
   33020:	d65f03c0 	ret
   33024:	8b090168 	add	x8, x11, x9
   33028:	d1000d0a 	sub	x10, x8, #0x3
   3302c:	d503201f 	nop
   33030:	10352902 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   33034:	aa0a03e0 	mov	x0, x10
   33038:	aa0403e1 	mov	x1, x4
   3303c:	94014b1f 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   33040:	8b090168 	add	x8, x11, x9
   33044:	d100050a 	sub	x10, x8, #0x1
   33048:	d503201f 	nop
   3304c:	10352822 	adr	x2, 9d550 <__frame_dummy_init_array_entry+0xc8>
   33050:	aa0a03e0 	mov	x0, x10
   33054:	aa0403e1 	mov	x1, x4
   33058:	94014b18 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3305c:	d503201f 	nop
   33060:	10352303 	adr	x3, 9d4c0 <__frame_dummy_init_array_entry+0x38>
   33064:	aa0803e0 	mov	x0, x8
   33068:	aa0203e1 	mov	x1, x2
   3306c:	94014e83 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33070:	d503201f 	nop
   33074:	103521a3 	adr	x3, 9d4a8 <__frame_dummy_init_array_entry+0x20>
   33078:	aa0a03e0 	mov	x0, x10
   3307c:	aa0403e1 	mov	x1, x4
   33080:	aa0403e2 	mov	x2, x4
   33084:	94014e7d 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33088:	d503201f 	nop
   3308c:	10352268 	adr	x8, 9d4d8 <__frame_dummy_init_array_entry+0x50>
   33090:	8b1a01a0 	add	x0, x13, x26
   33094:	aa0203e1 	mov	x1, x2
   33098:	aa0803e2 	mov	x2, x8
   3309c:	94014b07 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   330a0:	d503201f 	nop
   330a4:	10352262 	adr	x2, 9d4f0 <__frame_dummy_init_array_entry+0x68>
   330a8:	aa1f03e0 	mov	x0, xzr
   330ac:	aa1f03e1 	mov	x1, xzr
   330b0:	94014b02 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   330b4:	d503201f 	nop
   330b8:	10352402 	adr	x2, 9d538 <__frame_dummy_init_array_entry+0xb0>
   330bc:	aa0903e0 	mov	x0, x9
   330c0:	aa0403e1 	mov	x1, x4
   330c4:	94014afd 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   330c8:	d503201f 	nop
   330cc:	103521e2 	adr	x2, 9d508 <__frame_dummy_init_array_entry+0x80>
   330d0:	aa1f03e0 	mov	x0, xzr
   330d4:	aa1f03e1 	mov	x1, xzr
   330d8:	94014af8 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   330dc:	d503201f 	nop
   330e0:	10352208 	adr	x8, 9d520 <__frame_dummy_init_array_entry+0x98>
   330e4:	aa0a03e0 	mov	x0, x10
   330e8:	aa0203e1 	mov	x1, x2
   330ec:	aa0803e2 	mov	x2, x8
   330f0:	94014af2 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   330f4:	d503201f 	nop
   330f8:	10351cc0 	adr	x0, 9d490 <__frame_dummy_init_array_entry+0x8>
   330fc:	94014f0f 	bl	86d38 <_RNvNtNtCsk9HyhTm3Iuh_4core9panicking11panic_const23panic_const_div_by_zero>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000033100 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_>:
   33100:	d100c3ff 	sub	sp, sp, #0x30
   33104:	a9027bfd 	stp	x29, x30, [sp, #32]
   33108:	910083fd 	add	x29, sp, #0x20
   3310c:	d341fc8c 	lsr	x12, x4, #1
   33110:	f100109f 	cmp	x4, #0x4
   33114:	54000062 	b.cs	33120 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x20>  // b.hs, b.nlast
   33118:	aa1f03e8 	mov	x8, xzr
   3311c:	1400005f 	b	33298 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x198>
   33120:	f9401c08 	ldr	x8, [x0, #56]
   33124:	d341fd0d 	lsr	x13, x8, #1
   33128:	b400076d 	cbz	x13, 33214 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x114>
   3312c:	aa1f03ee 	mov	x14, xzr
   33130:	8b081028 	add	x8, x1, x8, lsl #4
   33134:	9100410f 	add	x15, x8, #0x10
   33138:	f9401010 	ldr	x16, [x0, #32]
   3313c:	91008031 	add	x17, x1, #0x20
   33140:	5280004a 	mov	w10, #0x2                   	// #2
   33144:	aa1f03e9 	mov	x9, xzr
   33148:	aa0a03e8 	mov	x8, x10
   3314c:	b24001d2 	orr	x18, x14, #0x1
   33150:	6f00e400 	movi	v0.2d, #0x0
   33154:	aa1103ea 	mov	x10, x17
   33158:	aa0f03e5 	mov	x5, x15
   3315c:	6f00e401 	movi	v1.2d, #0x0
   33160:	aa0f03eb 	mov	x11, x15
   33164:	fc697a02 	ldr	d2, [x16, x9, lsl #3]
   33168:	3cdf0d63 	ldr	q3, [x11, #-16]!
   3316c:	ad7f9544 	ldp	q4, q5, [x10, #-16]
   33170:	4e63d483 	fadd	v3.2d, v4.2d, v3.2d
   33174:	91000529 	add	x9, x9, #0x1
   33178:	4fc21061 	fmla	v1.2d, v3.2d, v2.d[0]
   3317c:	3dc000a3 	ldr	q3, [x5]
   33180:	4e63d4a3 	fadd	v3.2d, v5.2d, v3.2d
   33184:	4fc21060 	fmla	v0.2d, v3.2d, v2.d[0]
   33188:	9100414a 	add	x10, x10, #0x10
   3318c:	eb0901bf 	cmp	x13, x9
   33190:	aa0b03e5 	mov	x5, x11
   33194:	54fffe81 	b.ne	33164 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x64>  // b.any
   33198:	8b0d01ca 	add	x10, x14, x13
   3319c:	eb02015f 	cmp	x10, x2
   331a0:	54000dc2 	b.cs	33358 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x258>  // b.hs, b.nlast
   331a4:	d37ff9c9 	lsl	x9, x14, #1
   331a8:	eb04013f 	cmp	x9, x4
   331ac:	54000ca2 	b.cs	33340 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x240>  // b.hs, b.nlast
   331b0:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   331b4:	3ca97862 	str	q2, [x3, x9, lsl #4]
   331b8:	b240012b 	orr	x11, x9, #0x1
   331bc:	eb04017f 	cmp	x11, x4
   331c0:	54000b42 	b.cs	33328 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x228>  // b.hs, b.nlast
   331c4:	3cab7861 	str	q1, [x3, x11, lsl #4]
   331c8:	8b0d024a 	add	x10, x18, x13
   331cc:	eb02015f 	cmp	x10, x2
   331d0:	54000c42 	b.cs	33358 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x258>  // b.hs, b.nlast
   331d4:	d37ffa49 	lsl	x9, x18, #1
   331d8:	eb04013f 	cmp	x9, x4
   331dc:	54000b22 	b.cs	33340 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x240>  // b.hs, b.nlast
   331e0:	3cea7821 	ldr	q1, [x1, x10, lsl #4]
   331e4:	3ca97861 	str	q1, [x3, x9, lsl #4]
   331e8:	b240012b 	orr	x11, x9, #0x1
   331ec:	eb04017f 	cmp	x11, x4
   331f0:	540009c2 	b.cs	33328 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x228>  // b.hs, b.nlast
   331f4:	9100090a 	add	x10, x8, #0x2
   331f8:	910009ce 	add	x14, x14, #0x2
   331fc:	3cab7860 	str	q0, [x3, x11, lsl #4]
   33200:	910081ef 	add	x15, x15, #0x20
   33204:	91008231 	add	x17, x17, #0x20
   33208:	eb0c015f 	cmp	x10, x12
   3320c:	54fff9c9 	b.ls	33144 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x44>  // b.plast
   33210:	14000022 	b	33298 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x198>
   33214:	aa1f03e9 	mov	x9, xzr
   33218:	aa1f03ea 	mov	x10, xzr
   3321c:	9100402d 	add	x13, x1, #0x10
   33220:	9100806e 	add	x14, x3, #0x20
   33224:	eb02015f 	cmp	x10, x2
   33228:	54000982 	b.cs	33358 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x258>  // b.hs, b.nlast
   3322c:	eb04013f 	cmp	x9, x4
   33230:	54000882 	b.cs	33340 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x240>  // b.hs, b.nlast
   33234:	3cdf01a0 	ldur	q0, [x13, #-16]
   33238:	3c9e01c0 	stur	q0, [x14, #-32]
   3323c:	9100052b 	add	x11, x9, #0x1
   33240:	eb04017f 	cmp	x11, x4
   33244:	54000722 	b.cs	33328 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x228>  // b.hs, b.nlast
   33248:	a93f7ddf 	stp	xzr, xzr, [x14, #-16]
   3324c:	91000548 	add	x8, x10, #0x1
   33250:	eb02011f 	cmp	x8, x2
   33254:	54000802 	b.cs	33354 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x254>  // b.hs, b.nlast
   33258:	91000928 	add	x8, x9, #0x2
   3325c:	eb04011f 	cmp	x8, x4
   33260:	540006e2 	b.cs	3333c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x23c>  // b.hs, b.nlast
   33264:	3cc205a0 	ldr	q0, [x13], #32
   33268:	3d8001c0 	str	q0, [x14]
   3326c:	91000d2b 	add	x11, x9, #0x3
   33270:	eb04017f 	cmp	x11, x4
   33274:	540005a2 	b.cs	33328 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x228>  // b.hs, b.nlast
   33278:	91000948 	add	x8, x10, #0x2
   3327c:	9100114a 	add	x10, x10, #0x4
   33280:	a9017ddf 	stp	xzr, xzr, [x14, #16]
   33284:	91001129 	add	x9, x9, #0x4
   33288:	910101ce 	add	x14, x14, #0x40
   3328c:	eb0c015f 	cmp	x10, x12
   33290:	aa0803ea 	mov	x10, x8
   33294:	54fffc89 	b.ls	33224 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x124>  // b.plast
   33298:	eb0c011f 	cmp	x8, x12
   3329c:	540002a2 	b.cs	332f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x1f0>  // b.hs, b.nlast
   332a0:	eb080049 	subs	x9, x2, x8
   332a4:	540002c3 	b.cc	332fc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x1fc>  // b.lo, b.ul, b.last
   332a8:	d37ff90a 	lsl	x10, x8, #1
   332ac:	eb0a0086 	subs	x6, x4, x10
   332b0:	54000303 	b.cc	33310 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb0_EB5_+0x210>  // b.lo, b.ul, b.last
   332b4:	8b081028 	add	x8, x1, x8, lsl #4
   332b8:	8b0a1065 	add	x5, x3, x10, lsl #4
   332bc:	d503201f 	nop
   332c0:	50ec8461 	adr	x1, c34e <GCC_except_table0+0x1892>
   332c4:	5280004a 	mov	w10, #0x2                   	// #2
   332c8:	a900abff 	stp	xzr, x10, [sp, #8]
   332cc:	f90003ea 	str	x10, [sp]
   332d0:	528000c2 	mov	w2, #0x6                   	// #6
   332d4:	aa0803e3 	mov	x3, x8
   332d8:	aa0903e4 	mov	x4, x9
   332dc:	aa1f03e7 	mov	x7, xzr
   332e0:	94003aa8 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   332e4:	a9427bfd 	ldp	x29, x30, [sp, #32]
   332e8:	9100c3ff 	add	sp, sp, #0x30
   332ec:	d65f03c0 	ret
   332f0:	a9427bfd 	ldp	x29, x30, [sp, #32]
   332f4:	9100c3ff 	add	sp, sp, #0x30
   332f8:	d65f03c0 	ret
   332fc:	d503201f 	nop
   33300:	10351403 	adr	x3, 9d580 <__frame_dummy_init_array_entry+0xf8>
   33304:	aa0803e0 	mov	x0, x8
   33308:	aa0203e1 	mov	x1, x2
   3330c:	94014ddb 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33310:	d503201f 	nop
   33314:	103512a3 	adr	x3, 9d568 <__frame_dummy_init_array_entry+0xe0>
   33318:	aa0a03e0 	mov	x0, x10
   3331c:	aa0403e1 	mov	x1, x4
   33320:	aa0403e2 	mov	x2, x4
   33324:	94014dd5 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33328:	d503201f 	nop
   3332c:	103514e2 	adr	x2, 9d5c8 <__frame_dummy_init_array_entry+0x140>
   33330:	aa0b03e0 	mov	x0, x11
   33334:	aa0403e1 	mov	x1, x4
   33338:	94014a60 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3333c:	91000929 	add	x9, x9, #0x2
   33340:	d503201f 	nop
   33344:	10351362 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   33348:	aa0903e0 	mov	x0, x9
   3334c:	aa0403e1 	mov	x1, x4
   33350:	94014a5a 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   33354:	aa0803ea 	mov	x10, x8
   33358:	d503201f 	nop
   3335c:	103511e8 	adr	x8, 9d598 <__frame_dummy_init_array_entry+0x110>
   33360:	aa0a03e0 	mov	x0, x10
   33364:	aa0203e1 	mov	x1, x2
   33368:	aa0803e2 	mov	x2, x8
   3336c:	94014a53 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000033370 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_>:
   33370:	d100c3ff 	sub	sp, sp, #0x30
   33374:	a9027bfd 	stp	x29, x30, [sp, #32]
   33378:	910083fd 	add	x29, sp, #0x20
   3337c:	d342fc8b 	lsr	x11, x4, #2
   33380:	f100209f 	cmp	x4, #0x8
   33384:	54000062 	b.cs	33390 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x20>  // b.hs, b.nlast
   33388:	aa1f03e8 	mov	x8, xzr
   3338c:	14000066 	b	33524 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x1b4>
   33390:	aa1f03ec 	mov	x12, xzr
   33394:	f9401c08 	ldr	x8, [x0, #56]
   33398:	d341fd0d 	lsr	x13, x8, #1
   3339c:	f9401009 	ldr	x9, [x0, #32]
   333a0:	9100412e 	add	x14, x9, #0x10
   333a4:	8b081028 	add	x8, x1, x8, lsl #4
   333a8:	9100410f 	add	x15, x8, #0x10
   333ac:	91008030 	add	x16, x1, #0x20
   333b0:	5280004a 	mov	w10, #0x2                   	// #2
   333b4:	aa0a03e8 	mov	x8, x10
   333b8:	b400054d 	cbz	x13, 33460 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0xf0>
   333bc:	aa1f03e9 	mov	x9, xzr
   333c0:	6f00e400 	movi	v0.2d, #0x0
   333c4:	aa1003ea 	mov	x10, x16
   333c8:	aa0f03e5 	mov	x5, x15
   333cc:	aa0e03f1 	mov	x17, x14
   333d0:	6f00e403 	movi	v3.2d, #0x0
   333d4:	6f00e402 	movi	v2.2d, #0x0
   333d8:	6f00e405 	movi	v5.2d, #0x0
   333dc:	6f00e401 	movi	v1.2d, #0x0
   333e0:	6f00e404 	movi	v4.2d, #0x0
   333e4:	aa0f03f2 	mov	x18, x15
   333e8:	d503201f 	nop
   333ec:	d503201f 	nop
   333f0:	3cdf0226 	ldur	q6, [x17, #-16]
   333f4:	91000529 	add	x9, x9, #0x1
   333f8:	fc418627 	ldr	d7, [x17], #24
   333fc:	3cdf0e50 	ldr	q16, [x18, #-16]!
   33400:	ad7fc951 	ldp	q17, q18, [x10, #-16]
   33404:	4fc61224 	fmla	v4.2d, v17.2d, v6.d[0]
   33408:	4fc71223 	fmla	v3.2d, v17.2d, v7.d[0]
   3340c:	4e70d631 	fadd	v17.2d, v17.2d, v16.2d
   33410:	4fc71204 	fmla	v4.2d, v16.2d, v7.d[0]
   33414:	4fc61203 	fmla	v3.2d, v16.2d, v6.d[0]
   33418:	4fc61a25 	fmla	v5.2d, v17.2d, v6.d[1]
   3341c:	3dc000b0 	ldr	q16, [x5]
   33420:	4e70d651 	fadd	v17.2d, v18.2d, v16.2d
   33424:	4fc61241 	fmla	v1.2d, v18.2d, v6.d[0]
   33428:	4fc71201 	fmla	v1.2d, v16.2d, v7.d[0]
   3342c:	4fc71240 	fmla	v0.2d, v18.2d, v7.d[0]
   33430:	4fc61200 	fmla	v0.2d, v16.2d, v6.d[0]
   33434:	9100414a 	add	x10, x10, #0x10
   33438:	eb0901bf 	cmp	x13, x9
   3343c:	aa1203e5 	mov	x5, x18
   33440:	4fc61a22 	fmla	v2.2d, v17.2d, v6.d[1]
   33444:	54fffd61 	b.ne	333f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x80>  // b.any
   33448:	8b0d018a 	add	x10, x12, x13
   3344c:	eb02015f 	cmp	x10, x2
   33450:	540001a3 	b.cc	33484 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x114>  // b.lo, b.ul, b.last
   33454:	14000068 	b	335f4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x284>
   33458:	d503201f 	nop
   3345c:	d503201f 	nop
   33460:	6f00e400 	movi	v0.2d, #0x0
   33464:	6f00e403 	movi	v3.2d, #0x0
   33468:	6f00e402 	movi	v2.2d, #0x0
   3346c:	6f00e405 	movi	v5.2d, #0x0
   33470:	6f00e401 	movi	v1.2d, #0x0
   33474:	6f00e404 	movi	v4.2d, #0x0
   33478:	8b0d018a 	add	x10, x12, x13
   3347c:	eb02015f 	cmp	x10, x2
   33480:	54000ba2 	b.cs	335f4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x284>  // b.hs, b.nlast
   33484:	d37ef589 	lsl	x9, x12, #2
   33488:	eb04013f 	cmp	x9, x4
   3348c:	54000aa2 	b.cs	335e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x270>  // b.hs, b.nlast
   33490:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   33494:	8b091071 	add	x17, x3, x9, lsl #4
   33498:	3d800226 	str	q6, [x17]
   3349c:	b27f012a 	orr	x10, x9, #0x2
   334a0:	eb04015f 	cmp	x10, x4
   334a4:	54000942 	b.cs	335cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x25c>  // b.hs, b.nlast
   334a8:	3caa7865 	str	q5, [x3, x10, lsl #4]
   334ac:	b2400529 	orr	x9, x9, #0x3
   334b0:	eb04013f 	cmp	x9, x4
   334b4:	3d800624 	str	q4, [x17, #16]
   334b8:	54000802 	b.cs	335b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x248>  // b.hs, b.nlast
   334bc:	3ca97863 	str	q3, [x3, x9, lsl #4]
   334c0:	b2400189 	orr	x9, x12, #0x1
   334c4:	8b0d012a 	add	x10, x9, x13
   334c8:	eb02015f 	cmp	x10, x2
   334cc:	54000942 	b.cs	335f4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x284>  // b.hs, b.nlast
   334d0:	d37ef529 	lsl	x9, x9, #2
   334d4:	eb04013f 	cmp	x9, x4
   334d8:	54000842 	b.cs	335e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x270>  // b.hs, b.nlast
   334dc:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   334e0:	8b091071 	add	x17, x3, x9, lsl #4
   334e4:	3d800223 	str	q3, [x17]
   334e8:	b27f012a 	orr	x10, x9, #0x2
   334ec:	eb04015f 	cmp	x10, x4
   334f0:	540006e2 	b.cs	335cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x25c>  // b.hs, b.nlast
   334f4:	3caa7862 	str	q2, [x3, x10, lsl #4]
   334f8:	b2400529 	orr	x9, x9, #0x3
   334fc:	eb04013f 	cmp	x9, x4
   33500:	3d800621 	str	q1, [x17, #16]
   33504:	540005a2 	b.cs	335b8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x248>  // b.hs, b.nlast
   33508:	9100090a 	add	x10, x8, #0x2
   3350c:	9100098c 	add	x12, x12, #0x2
   33510:	3ca97860 	str	q0, [x3, x9, lsl #4]
   33514:	910081ef 	add	x15, x15, #0x20
   33518:	91008210 	add	x16, x16, #0x20
   3351c:	eb0b015f 	cmp	x10, x11
   33520:	54fff4a9 	b.ls	333b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x44>  // b.plast
   33524:	eb0b011f 	cmp	x8, x11
   33528:	540002c2 	b.cs	33580 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x210>  // b.hs, b.nlast
   3352c:	eb080049 	subs	x9, x2, x8
   33530:	540002e3 	b.cc	3358c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x21c>  // b.lo, b.ul, b.last
   33534:	d37ef50a 	lsl	x10, x8, #2
   33538:	eb0a0086 	subs	x6, x4, x10
   3353c:	54000323 	b.cc	335a0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj2_Kb1_EB5_+0x230>  // b.lo, b.ul, b.last
   33540:	8b081028 	add	x8, x1, x8, lsl #4
   33544:	8b0a1065 	add	x5, x3, x10, lsl #4
   33548:	5280004a 	mov	w10, #0x2                   	// #2
   3354c:	d503201f 	nop
   33550:	50ec6fe1 	adr	x1, c34e <GCC_except_table0+0x1892>
   33554:	5280008b 	mov	w11, #0x4                   	// #4
   33558:	a900abff 	stp	xzr, x10, [sp, #8]
   3355c:	f90003eb 	str	x11, [sp]
   33560:	528000c2 	mov	w2, #0x6                   	// #6
   33564:	aa0803e3 	mov	x3, x8
   33568:	aa0903e4 	mov	x4, x9
   3356c:	aa1f03e7 	mov	x7, xzr
   33570:	94003a04 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   33574:	a9427bfd 	ldp	x29, x30, [sp, #32]
   33578:	9100c3ff 	add	sp, sp, #0x30
   3357c:	d65f03c0 	ret
   33580:	a9427bfd 	ldp	x29, x30, [sp, #32]
   33584:	9100c3ff 	add	sp, sp, #0x30
   33588:	d65f03c0 	ret
   3358c:	d503201f 	nop
   33590:	1034ff83 	adr	x3, 9d580 <__frame_dummy_init_array_entry+0xf8>
   33594:	aa0803e0 	mov	x0, x8
   33598:	aa0203e1 	mov	x1, x2
   3359c:	94014d37 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   335a0:	d503201f 	nop
   335a4:	1034fe23 	adr	x3, 9d568 <__frame_dummy_init_array_entry+0xe0>
   335a8:	aa0a03e0 	mov	x0, x10
   335ac:	aa0403e1 	mov	x1, x4
   335b0:	aa0403e2 	mov	x2, x4
   335b4:	94014d31 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   335b8:	d503201f 	nop
   335bc:	10350122 	adr	x2, 9d5e0 <__frame_dummy_init_array_entry+0x158>
   335c0:	aa0903e0 	mov	x0, x9
   335c4:	aa0403e1 	mov	x1, x4
   335c8:	940149bc 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   335cc:	d503201f 	nop
   335d0:	1034ffc2 	adr	x2, 9d5c8 <__frame_dummy_init_array_entry+0x140>
   335d4:	aa0a03e0 	mov	x0, x10
   335d8:	aa0403e1 	mov	x1, x4
   335dc:	940149b7 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   335e0:	d503201f 	nop
   335e4:	1034fe62 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   335e8:	aa0903e0 	mov	x0, x9
   335ec:	aa0403e1 	mov	x1, x4
   335f0:	940149b2 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   335f4:	d503201f 	nop
   335f8:	1034fd08 	adr	x8, 9d598 <__frame_dummy_init_array_entry+0x110>
   335fc:	aa0a03e0 	mov	x0, x10
   33600:	aa0203e1 	mov	x1, x2
   33604:	aa0803e2 	mov	x2, x8
   33608:	940149ac 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000033610 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_>:
   33610:	d10103ff 	sub	sp, sp, #0x40
   33614:	a9027bfd 	stp	x29, x30, [sp, #32]
   33618:	f9001bf3 	str	x19, [sp, #48]
   3361c:	910083fd 	add	x29, sp, #0x20
   33620:	d341fc8c 	lsr	x12, x4, #1
   33624:	f100209f 	cmp	x4, #0x8
   33628:	54000062 	b.cs	33634 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x24>  // b.hs, b.nlast
   3362c:	aa1f03e8 	mov	x8, xzr
   33630:	1400009e 	b	338a8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x298>
   33634:	f9401c08 	ldr	x8, [x0, #56]
   33638:	d341fd0d 	lsr	x13, x8, #1
   3363c:	b4000c0d 	cbz	x13, 337bc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x1ac>
   33640:	aa1f03ee 	mov	x14, xzr
   33644:	f940100f 	ldr	x15, [x0, #32]
   33648:	91008030 	add	x16, x1, #0x20
   3364c:	8b081211 	add	x17, x16, x8, lsl #4
   33650:	5280008b 	mov	w11, #0x4                   	// #4
   33654:	aa1f03e9 	mov	x9, xzr
   33658:	aa0b03e8 	mov	x8, x11
   3365c:	b24001c6 	orr	x6, x14, #0x1
   33660:	b27f01c5 	orr	x5, x14, #0x2
   33664:	b24005d2 	orr	x18, x14, #0x3
   33668:	6f00e400 	movi	v0.2d, #0x0
   3366c:	aa1003e7 	mov	x7, x16
   33670:	aa1103f3 	mov	x19, x17
   33674:	6f00e401 	movi	v1.2d, #0x0
   33678:	6f00e402 	movi	v2.2d, #0x0
   3367c:	6f00e403 	movi	v3.2d, #0x0
   33680:	aa1103ea 	mov	x10, x17
   33684:	aa1003eb 	mov	x11, x16
   33688:	d503201f 	nop
   3368c:	d503201f 	nop
   33690:	fc6979e4 	ldr	d4, [x15, x9, lsl #3]
   33694:	3cde0265 	ldur	q5, [x19, #-32]
   33698:	ad7f9ce6 	ldp	q6, q7, [x7, #-16]
   3369c:	4e65d4c5 	fadd	v5.2d, v6.2d, v5.2d
   336a0:	4fc410a3 	fmla	v3.2d, v5.2d, v4.d[0]
   336a4:	3cdf0d45 	ldr	q5, [x10, #-16]!
   336a8:	4e65d4e5 	fadd	v5.2d, v7.2d, v5.2d
   336ac:	4fc410a2 	fmla	v2.2d, v5.2d, v4.d[0]
   336b0:	3cc10d65 	ldr	q5, [x11, #16]!
   336b4:	ad401e66 	ldp	q6, q7, [x19]
   336b8:	4e66d4a5 	fadd	v5.2d, v5.2d, v6.2d
   336bc:	91000529 	add	x9, x9, #0x1
   336c0:	4fc410a1 	fmla	v1.2d, v5.2d, v4.d[0]
   336c4:	3dc008e5 	ldr	q5, [x7, #32]
   336c8:	4e67d4a5 	fadd	v5.2d, v5.2d, v7.2d
   336cc:	eb0901bf 	cmp	x13, x9
   336d0:	4fc410a0 	fmla	v0.2d, v5.2d, v4.d[0]
   336d4:	aa0b03e7 	mov	x7, x11
   336d8:	aa0a03f3 	mov	x19, x10
   336dc:	54fffda1 	b.ne	33690 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x80>  // b.any
   336e0:	8b0d01c9 	add	x9, x14, x13
   336e4:	eb02013f 	cmp	x9, x2
   336e8:	540013a2 	b.cs	3395c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x34c>  // b.hs, b.nlast
   336ec:	d37ff9cb 	lsl	x11, x14, #1
   336f0:	eb04017f 	cmp	x11, x4
   336f4:	540014e2 	b.cs	33990 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x380>  // b.hs, b.nlast
   336f8:	3ce97824 	ldr	q4, [x1, x9, lsl #4]
   336fc:	3cab7864 	str	q4, [x3, x11, lsl #4]
   33700:	b240016a 	orr	x10, x11, #0x1
   33704:	eb04015f 	cmp	x10, x4
   33708:	540011e2 	b.cs	33944 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x334>  // b.hs, b.nlast
   3370c:	3caa7863 	str	q3, [x3, x10, lsl #4]
   33710:	8b0d00c9 	add	x9, x6, x13
   33714:	eb02013f 	cmp	x9, x2
   33718:	54001222 	b.cs	3395c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x34c>  // b.hs, b.nlast
   3371c:	d37ff8cb 	lsl	x11, x6, #1
   33720:	eb04017f 	cmp	x11, x4
   33724:	54001362 	b.cs	33990 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x380>  // b.hs, b.nlast
   33728:	3ce97823 	ldr	q3, [x1, x9, lsl #4]
   3372c:	3cab7863 	str	q3, [x3, x11, lsl #4]
   33730:	b240016a 	orr	x10, x11, #0x1
   33734:	eb04015f 	cmp	x10, x4
   33738:	54001062 	b.cs	33944 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x334>  // b.hs, b.nlast
   3373c:	3caa7862 	str	q2, [x3, x10, lsl #4]
   33740:	8b0d00a9 	add	x9, x5, x13
   33744:	eb02013f 	cmp	x9, x2
   33748:	540010a2 	b.cs	3395c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x34c>  // b.hs, b.nlast
   3374c:	d37ff8ab 	lsl	x11, x5, #1
   33750:	eb04017f 	cmp	x11, x4
   33754:	540011e2 	b.cs	33990 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x380>  // b.hs, b.nlast
   33758:	3ce97822 	ldr	q2, [x1, x9, lsl #4]
   3375c:	3cab7862 	str	q2, [x3, x11, lsl #4]
   33760:	b240016a 	orr	x10, x11, #0x1
   33764:	eb04015f 	cmp	x10, x4
   33768:	54000ee2 	b.cs	33944 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x334>  // b.hs, b.nlast
   3376c:	3caa7861 	str	q1, [x3, x10, lsl #4]
   33770:	8b0d0249 	add	x9, x18, x13
   33774:	eb02013f 	cmp	x9, x2
   33778:	54000f22 	b.cs	3395c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x34c>  // b.hs, b.nlast
   3377c:	d37ffa4b 	lsl	x11, x18, #1
   33780:	eb04017f 	cmp	x11, x4
   33784:	54001062 	b.cs	33990 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x380>  // b.hs, b.nlast
   33788:	3ce97821 	ldr	q1, [x1, x9, lsl #4]
   3378c:	3cab7861 	str	q1, [x3, x11, lsl #4]
   33790:	b240016a 	orr	x10, x11, #0x1
   33794:	eb04015f 	cmp	x10, x4
   33798:	54000d62 	b.cs	33944 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x334>  // b.hs, b.nlast
   3379c:	9100110b 	add	x11, x8, #0x4
   337a0:	910011ce 	add	x14, x14, #0x4
   337a4:	3caa7860 	str	q0, [x3, x10, lsl #4]
   337a8:	91010231 	add	x17, x17, #0x40
   337ac:	91010210 	add	x16, x16, #0x40
   337b0:	eb0c017f 	cmp	x11, x12
   337b4:	54fff509 	b.ls	33654 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x44>  // b.plast
   337b8:	1400003c 	b	338a8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x298>
   337bc:	aa1f03e9 	mov	x9, xzr
   337c0:	9101006d 	add	x13, x3, #0x40
   337c4:	9100802e 	add	x14, x1, #0x20
   337c8:	5280006a 	mov	w10, #0x3                   	// #3
   337cc:	d503201f 	nop
   337d0:	eb02013f 	cmp	x9, x2
   337d4:	54000c42 	b.cs	3395c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x34c>  // b.hs, b.nlast
   337d8:	d1000d4b 	sub	x11, x10, #0x3
   337dc:	eb04017f 	cmp	x11, x4
   337e0:	54000d82 	b.cs	33990 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x380>  // b.hs, b.nlast
   337e4:	3cde01c0 	ldur	q0, [x14, #-32]
   337e8:	3c9c01a0 	stur	q0, [x13, #-64]
   337ec:	d1000948 	sub	x8, x10, #0x2
   337f0:	eb04011f 	cmp	x8, x4
   337f4:	54000a62 	b.cs	33940 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x330>  // b.hs, b.nlast
   337f8:	a93d7dbf 	stp	xzr, xzr, [x13, #-48]
   337fc:	91000528 	add	x8, x9, #0x1
   33800:	eb02011f 	cmp	x8, x2
   33804:	54000aa2 	b.cs	33958 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x348>  // b.hs, b.nlast
   33808:	d100054b 	sub	x11, x10, #0x1
   3380c:	eb04017f 	cmp	x11, x4
   33810:	54000c02 	b.cs	33990 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x380>  // b.hs, b.nlast
   33814:	3cdf01c0 	ldur	q0, [x14, #-16]
   33818:	3c9e01a0 	stur	q0, [x13, #-32]
   3381c:	eb04015f 	cmp	x10, x4
   33820:	54000922 	b.cs	33944 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x334>  // b.hs, b.nlast
   33824:	a93f7dbf 	stp	xzr, xzr, [x13, #-16]
   33828:	91000928 	add	x8, x9, #0x2
   3382c:	eb02011f 	cmp	x8, x2
   33830:	54000942 	b.cs	33958 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x348>  // b.hs, b.nlast
   33834:	91000548 	add	x8, x10, #0x1
   33838:	eb04011f 	cmp	x8, x4
   3383c:	54000a82 	b.cs	3398c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x37c>  // b.hs, b.nlast
   33840:	3dc001c0 	ldr	q0, [x14]
   33844:	3d8001a0 	str	q0, [x13]
   33848:	91000948 	add	x8, x10, #0x2
   3384c:	eb04011f 	cmp	x8, x4
   33850:	54000782 	b.cs	33940 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x330>  // b.hs, b.nlast
   33854:	a9017dbf 	stp	xzr, xzr, [x13, #16]
   33858:	91000d28 	add	x8, x9, #0x3
   3385c:	eb02011f 	cmp	x8, x2
   33860:	540007c2 	b.cs	33958 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x348>  // b.hs, b.nlast
   33864:	91000d48 	add	x8, x10, #0x3
   33868:	eb04011f 	cmp	x8, x4
   3386c:	54000842 	b.cs	33974 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x364>  // b.hs, b.nlast
   33870:	3dc005c0 	ldr	q0, [x14, #16]
   33874:	3d8009a0 	str	q0, [x13, #32]
   33878:	91001148 	add	x8, x10, #0x4
   3387c:	eb04011f 	cmp	x8, x4
   33880:	54000602 	b.cs	33940 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x330>  // b.hs, b.nlast
   33884:	91001128 	add	x8, x9, #0x4
   33888:	91002129 	add	x9, x9, #0x8
   3388c:	9100214a 	add	x10, x10, #0x8
   33890:	a9037dbf 	stp	xzr, xzr, [x13, #48]
   33894:	910201ad 	add	x13, x13, #0x80
   33898:	910101ce 	add	x14, x14, #0x40
   3389c:	eb0c013f 	cmp	x9, x12
   338a0:	aa0803e9 	mov	x9, x8
   338a4:	54fff969 	b.ls	337d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x1c0>  // b.plast
   338a8:	eb0c011f 	cmp	x8, x12
   338ac:	540002c2 	b.cs	33904 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x2f4>  // b.hs, b.nlast
   338b0:	eb080049 	subs	x9, x2, x8
   338b4:	54000303 	b.cc	33914 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x304>  // b.lo, b.ul, b.last
   338b8:	d37ff90a 	lsl	x10, x8, #1
   338bc:	eb0a0086 	subs	x6, x4, x10
   338c0:	54000343 	b.cc	33928 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb0_EB5_+0x318>  // b.lo, b.ul, b.last
   338c4:	8b081028 	add	x8, x1, x8, lsl #4
   338c8:	8b0a1065 	add	x5, x3, x10, lsl #4
   338cc:	d503201f 	nop
   338d0:	50ec53e1 	adr	x1, c34e <GCC_except_table0+0x1892>
   338d4:	5280004a 	mov	w10, #0x2                   	// #2
   338d8:	a900abff 	stp	xzr, x10, [sp, #8]
   338dc:	f90003ea 	str	x10, [sp]
   338e0:	528000c2 	mov	w2, #0x6                   	// #6
   338e4:	aa0803e3 	mov	x3, x8
   338e8:	aa0903e4 	mov	x4, x9
   338ec:	aa1f03e7 	mov	x7, xzr
   338f0:	94003924 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   338f4:	f9401bf3 	ldr	x19, [sp, #48]
   338f8:	a9427bfd 	ldp	x29, x30, [sp, #32]
   338fc:	910103ff 	add	sp, sp, #0x40
   33900:	d65f03c0 	ret
   33904:	f9401bf3 	ldr	x19, [sp, #48]
   33908:	a9427bfd 	ldp	x29, x30, [sp, #32]
   3390c:	910103ff 	add	sp, sp, #0x40
   33910:	d65f03c0 	ret
   33914:	d503201f 	nop
   33918:	1034e343 	adr	x3, 9d580 <__frame_dummy_init_array_entry+0xf8>
   3391c:	aa0803e0 	mov	x0, x8
   33920:	aa0203e1 	mov	x1, x2
   33924:	94014c55 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33928:	d503201f 	nop
   3392c:	1034e1e3 	adr	x3, 9d568 <__frame_dummy_init_array_entry+0xe0>
   33930:	aa0a03e0 	mov	x0, x10
   33934:	aa0403e1 	mov	x1, x4
   33938:	aa0403e2 	mov	x2, x4
   3393c:	94014c4f 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33940:	aa0803ea 	mov	x10, x8
   33944:	d503201f 	nop
   33948:	1034e402 	adr	x2, 9d5c8 <__frame_dummy_init_array_entry+0x140>
   3394c:	aa0a03e0 	mov	x0, x10
   33950:	aa0403e1 	mov	x1, x4
   33954:	940148d9 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   33958:	aa0803e9 	mov	x9, x8
   3395c:	d503201f 	nop
   33960:	1034e1c8 	adr	x8, 9d598 <__frame_dummy_init_array_entry+0x110>
   33964:	aa0903e0 	mov	x0, x9
   33968:	aa0203e1 	mov	x1, x2
   3396c:	aa0803e2 	mov	x2, x8
   33970:	940148d2 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   33974:	91000d4b 	add	x11, x10, #0x3
   33978:	d503201f 	nop
   3397c:	1034e1a2 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   33980:	aa0b03e0 	mov	x0, x11
   33984:	aa0403e1 	mov	x1, x4
   33988:	940148cc 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3398c:	9100054b 	add	x11, x10, #0x1
   33990:	d503201f 	nop
   33994:	1034e0e2 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   33998:	aa0b03e0 	mov	x0, x11
   3399c:	aa0403e1 	mov	x1, x4
   339a0:	940148c6 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

00000000000339b0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_>:
   339b0:	d100c3ff 	sub	sp, sp, #0x30
   339b4:	a9027bfd 	stp	x29, x30, [sp, #32]
   339b8:	910083fd 	add	x29, sp, #0x20
   339bc:	d342fc8b 	lsr	x11, x4, #2
   339c0:	f100409f 	cmp	x4, #0x10
   339c4:	54000062 	b.cs	339d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x20>  // b.hs, b.nlast
   339c8:	aa1f03e8 	mov	x8, xzr
   339cc:	140000a3 	b	33c58 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x2a8>
   339d0:	aa1f03ec 	mov	x12, xzr
   339d4:	f9401c08 	ldr	x8, [x0, #56]
   339d8:	d341fd0d 	lsr	x13, x8, #1
   339dc:	f9401009 	ldr	x9, [x0, #32]
   339e0:	9100412e 	add	x14, x9, #0x10
   339e4:	9100802f 	add	x15, x1, #0x20
   339e8:	8b0811f0 	add	x16, x15, x8, lsl #4
   339ec:	5280008a 	mov	w10, #0x4                   	// #4
   339f0:	aa0a03e8 	mov	x8, x10
   339f4:	b400078d 	cbz	x13, 33ae4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x134>
   339f8:	aa1f03e9 	mov	x9, xzr
   339fc:	6f00e400 	movi	v0.2d, #0x0
   33a00:	6f00e403 	movi	v3.2d, #0x0
   33a04:	aa0f03e5 	mov	x5, x15
   33a08:	6f00e406 	movi	v6.2d, #0x0
   33a0c:	6f00e411 	movi	v17.2d, #0x0
   33a10:	aa1003e6 	mov	x6, x16
   33a14:	6f00e401 	movi	v1.2d, #0x0
   33a18:	6f00e404 	movi	v4.2d, #0x0
   33a1c:	aa0e03ea 	mov	x10, x14
   33a20:	6f00e407 	movi	v7.2d, #0x0
   33a24:	6f00e412 	movi	v18.2d, #0x0
   33a28:	6f00e402 	movi	v2.2d, #0x0
   33a2c:	6f00e405 	movi	v5.2d, #0x0
   33a30:	aa1003f1 	mov	x17, x16
   33a34:	6f00e410 	movi	v16.2d, #0x0
   33a38:	6f00e413 	movi	v19.2d, #0x0
   33a3c:	aa0f03f2 	mov	x18, x15
   33a40:	3cdf0154 	ldur	q20, [x10, #-16]
   33a44:	ad7fd8b5 	ldp	q21, q22, [x5, #-16]
   33a48:	4fd412b3 	fmla	v19.2d, v21.2d, v20.d[0]
   33a4c:	fc418557 	ldr	d23, [x10], #24
   33a50:	4fd712b1 	fmla	v17.2d, v21.2d, v23.d[0]
   33a54:	3cde00d8 	ldur	q24, [x6, #-32]
   33a58:	4e78d6b5 	fadd	v21.2d, v21.2d, v24.2d
   33a5c:	4fd71313 	fmla	v19.2d, v24.2d, v23.d[0]
   33a60:	91000529 	add	x9, x9, #0x1
   33a64:	4fd41311 	fmla	v17.2d, v24.2d, v20.d[0]
   33a68:	3cdf0e38 	ldr	q24, [x17, #-16]!
   33a6c:	4fd41ab2 	fmla	v18.2d, v21.2d, v20.d[1]
   33a70:	4e78d6d5 	fadd	v21.2d, v22.2d, v24.2d
   33a74:	4fd412d0 	fmla	v16.2d, v22.2d, v20.d[0]
   33a78:	4fd71310 	fmla	v16.2d, v24.2d, v23.d[0]
   33a7c:	4fd712c6 	fmla	v6.2d, v22.2d, v23.d[0]
   33a80:	4fd41306 	fmla	v6.2d, v24.2d, v20.d[0]
   33a84:	4fd41aa7 	fmla	v7.2d, v21.2d, v20.d[1]
   33a88:	3cc10e55 	ldr	q21, [x18, #16]!
   33a8c:	4fd412a5 	fmla	v5.2d, v21.2d, v20.d[0]
   33a90:	4fd712a3 	fmla	v3.2d, v21.2d, v23.d[0]
   33a94:	ad4060d6 	ldp	q22, q24, [x6]
   33a98:	4e76d6b5 	fadd	v21.2d, v21.2d, v22.2d
   33a9c:	4fd712c5 	fmla	v5.2d, v22.2d, v23.d[0]
   33aa0:	4fd412c3 	fmla	v3.2d, v22.2d, v20.d[0]
   33aa4:	4fd41aa4 	fmla	v4.2d, v21.2d, v20.d[1]
   33aa8:	3dc008b5 	ldr	q21, [x5, #32]
   33aac:	4e78d6b6 	fadd	v22.2d, v21.2d, v24.2d
   33ab0:	4fd412a2 	fmla	v2.2d, v21.2d, v20.d[0]
   33ab4:	4fd71302 	fmla	v2.2d, v24.2d, v23.d[0]
   33ab8:	4fd712a0 	fmla	v0.2d, v21.2d, v23.d[0]
   33abc:	4fd41300 	fmla	v0.2d, v24.2d, v20.d[0]
   33ac0:	eb0901bf 	cmp	x13, x9
   33ac4:	aa1203e5 	mov	x5, x18
   33ac8:	aa1103e6 	mov	x6, x17
   33acc:	4fd41ac1 	fmla	v1.2d, v22.2d, v20.d[1]
   33ad0:	54fffb81 	b.ne	33a40 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x90>  // b.any
   33ad4:	8b0d018a 	add	x10, x12, x13
   33ad8:	eb02015f 	cmp	x10, x2
   33adc:	54000223 	b.cc	33b20 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x170>  // b.lo, b.ul, b.last
   33ae0:	14000092 	b	33d28 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x378>
   33ae4:	6f00e400 	movi	v0.2d, #0x0
   33ae8:	6f00e403 	movi	v3.2d, #0x0
   33aec:	6f00e406 	movi	v6.2d, #0x0
   33af0:	6f00e411 	movi	v17.2d, #0x0
   33af4:	6f00e401 	movi	v1.2d, #0x0
   33af8:	6f00e404 	movi	v4.2d, #0x0
   33afc:	6f00e407 	movi	v7.2d, #0x0
   33b00:	6f00e412 	movi	v18.2d, #0x0
   33b04:	6f00e402 	movi	v2.2d, #0x0
   33b08:	6f00e405 	movi	v5.2d, #0x0
   33b0c:	6f00e410 	movi	v16.2d, #0x0
   33b10:	6f00e413 	movi	v19.2d, #0x0
   33b14:	8b0d018a 	add	x10, x12, x13
   33b18:	eb02015f 	cmp	x10, x2
   33b1c:	54001062 	b.cs	33d28 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x378>  // b.hs, b.nlast
   33b20:	d37ef589 	lsl	x9, x12, #2
   33b24:	eb04013f 	cmp	x9, x4
   33b28:	54000f62 	b.cs	33d14 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x364>  // b.hs, b.nlast
   33b2c:	3cea7834 	ldr	q20, [x1, x10, lsl #4]
   33b30:	8b091071 	add	x17, x3, x9, lsl #4
   33b34:	3d800234 	str	q20, [x17]
   33b38:	b27f012a 	orr	x10, x9, #0x2
   33b3c:	eb04015f 	cmp	x10, x4
   33b40:	54000e02 	b.cs	33d00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x350>  // b.hs, b.nlast
   33b44:	3caa7872 	str	q18, [x3, x10, lsl #4]
   33b48:	b2400529 	orr	x9, x9, #0x3
   33b4c:	eb04013f 	cmp	x9, x4
   33b50:	3d800633 	str	q19, [x17, #16]
   33b54:	54000cc2 	b.cs	33cec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x33c>  // b.hs, b.nlast
   33b58:	3ca97871 	str	q17, [x3, x9, lsl #4]
   33b5c:	b2400189 	orr	x9, x12, #0x1
   33b60:	8b0d012a 	add	x10, x9, x13
   33b64:	eb02015f 	cmp	x10, x2
   33b68:	54000e02 	b.cs	33d28 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x378>  // b.hs, b.nlast
   33b6c:	d37ef529 	lsl	x9, x9, #2
   33b70:	eb04013f 	cmp	x9, x4
   33b74:	54000d02 	b.cs	33d14 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x364>  // b.hs, b.nlast
   33b78:	3cea7831 	ldr	q17, [x1, x10, lsl #4]
   33b7c:	8b091071 	add	x17, x3, x9, lsl #4
   33b80:	3d800231 	str	q17, [x17]
   33b84:	b27f012a 	orr	x10, x9, #0x2
   33b88:	eb04015f 	cmp	x10, x4
   33b8c:	54000ba2 	b.cs	33d00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x350>  // b.hs, b.nlast
   33b90:	3caa7867 	str	q7, [x3, x10, lsl #4]
   33b94:	b2400529 	orr	x9, x9, #0x3
   33b98:	eb04013f 	cmp	x9, x4
   33b9c:	3d800630 	str	q16, [x17, #16]
   33ba0:	54000a62 	b.cs	33cec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x33c>  // b.hs, b.nlast
   33ba4:	3ca97866 	str	q6, [x3, x9, lsl #4]
   33ba8:	b27f0189 	orr	x9, x12, #0x2
   33bac:	8b0d012a 	add	x10, x9, x13
   33bb0:	eb02015f 	cmp	x10, x2
   33bb4:	54000ba2 	b.cs	33d28 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x378>  // b.hs, b.nlast
   33bb8:	d37ef529 	lsl	x9, x9, #2
   33bbc:	eb04013f 	cmp	x9, x4
   33bc0:	54000aa2 	b.cs	33d14 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x364>  // b.hs, b.nlast
   33bc4:	3cea7826 	ldr	q6, [x1, x10, lsl #4]
   33bc8:	8b091071 	add	x17, x3, x9, lsl #4
   33bcc:	3d800226 	str	q6, [x17]
   33bd0:	b27f012a 	orr	x10, x9, #0x2
   33bd4:	eb04015f 	cmp	x10, x4
   33bd8:	54000942 	b.cs	33d00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x350>  // b.hs, b.nlast
   33bdc:	3caa7864 	str	q4, [x3, x10, lsl #4]
   33be0:	b2400529 	orr	x9, x9, #0x3
   33be4:	eb04013f 	cmp	x9, x4
   33be8:	3d800625 	str	q5, [x17, #16]
   33bec:	54000802 	b.cs	33cec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x33c>  // b.hs, b.nlast
   33bf0:	3ca97863 	str	q3, [x3, x9, lsl #4]
   33bf4:	b2400589 	orr	x9, x12, #0x3
   33bf8:	8b0d012a 	add	x10, x9, x13
   33bfc:	eb02015f 	cmp	x10, x2
   33c00:	54000942 	b.cs	33d28 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x378>  // b.hs, b.nlast
   33c04:	d37ef529 	lsl	x9, x9, #2
   33c08:	eb04013f 	cmp	x9, x4
   33c0c:	54000842 	b.cs	33d14 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x364>  // b.hs, b.nlast
   33c10:	3cea7823 	ldr	q3, [x1, x10, lsl #4]
   33c14:	8b091071 	add	x17, x3, x9, lsl #4
   33c18:	3d800223 	str	q3, [x17]
   33c1c:	b27f012a 	orr	x10, x9, #0x2
   33c20:	eb04015f 	cmp	x10, x4
   33c24:	540006e2 	b.cs	33d00 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x350>  // b.hs, b.nlast
   33c28:	3caa7861 	str	q1, [x3, x10, lsl #4]
   33c2c:	b2400529 	orr	x9, x9, #0x3
   33c30:	eb04013f 	cmp	x9, x4
   33c34:	3d800622 	str	q2, [x17, #16]
   33c38:	540005a2 	b.cs	33cec <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x33c>  // b.hs, b.nlast
   33c3c:	9100110a 	add	x10, x8, #0x4
   33c40:	9100118c 	add	x12, x12, #0x4
   33c44:	3ca97860 	str	q0, [x3, x9, lsl #4]
   33c48:	91010210 	add	x16, x16, #0x40
   33c4c:	910101ef 	add	x15, x15, #0x40
   33c50:	eb0b015f 	cmp	x10, x11
   33c54:	54ffece9 	b.ls	339f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x40>  // b.plast
   33c58:	eb0b011f 	cmp	x8, x11
   33c5c:	540002c2 	b.cs	33cb4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x304>  // b.hs, b.nlast
   33c60:	eb080049 	subs	x9, x2, x8
   33c64:	540002e3 	b.cc	33cc0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x310>  // b.lo, b.ul, b.last
   33c68:	d37ef50a 	lsl	x10, x8, #2
   33c6c:	eb0a0086 	subs	x6, x4, x10
   33c70:	54000323 	b.cc	33cd4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj4_Kb1_EB5_+0x324>  // b.lo, b.ul, b.last
   33c74:	8b081028 	add	x8, x1, x8, lsl #4
   33c78:	8b0a1065 	add	x5, x3, x10, lsl #4
   33c7c:	5280004a 	mov	w10, #0x2                   	// #2
   33c80:	d503201f 	nop
   33c84:	50ec3641 	adr	x1, c34e <GCC_except_table0+0x1892>
   33c88:	5280008b 	mov	w11, #0x4                   	// #4
   33c8c:	a900abff 	stp	xzr, x10, [sp, #8]
   33c90:	f90003eb 	str	x11, [sp]
   33c94:	528000c2 	mov	w2, #0x6                   	// #6
   33c98:	aa0803e3 	mov	x3, x8
   33c9c:	aa0903e4 	mov	x4, x9
   33ca0:	aa1f03e7 	mov	x7, xzr
   33ca4:	94003837 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   33ca8:	a9427bfd 	ldp	x29, x30, [sp, #32]
   33cac:	9100c3ff 	add	sp, sp, #0x30
   33cb0:	d65f03c0 	ret
   33cb4:	a9427bfd 	ldp	x29, x30, [sp, #32]
   33cb8:	9100c3ff 	add	sp, sp, #0x30
   33cbc:	d65f03c0 	ret
   33cc0:	d503201f 	nop
   33cc4:	1034c5e3 	adr	x3, 9d580 <__frame_dummy_init_array_entry+0xf8>
   33cc8:	aa0803e0 	mov	x0, x8
   33ccc:	aa0203e1 	mov	x1, x2
   33cd0:	94014b6a 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33cd4:	d503201f 	nop
   33cd8:	1034c483 	adr	x3, 9d568 <__frame_dummy_init_array_entry+0xe0>
   33cdc:	aa0a03e0 	mov	x0, x10
   33ce0:	aa0403e1 	mov	x1, x4
   33ce4:	aa0403e2 	mov	x2, x4
   33ce8:	94014b64 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   33cec:	d503201f 	nop
   33cf0:	1034c782 	adr	x2, 9d5e0 <__frame_dummy_init_array_entry+0x158>
   33cf4:	aa0903e0 	mov	x0, x9
   33cf8:	aa0403e1 	mov	x1, x4
   33cfc:	940147ef 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   33d00:	d503201f 	nop
   33d04:	1034c622 	adr	x2, 9d5c8 <__frame_dummy_init_array_entry+0x140>
   33d08:	aa0a03e0 	mov	x0, x10
   33d0c:	aa0403e1 	mov	x1, x4
   33d10:	940147ea 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   33d14:	d503201f 	nop
   33d18:	1034c4c2 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   33d1c:	aa0903e0 	mov	x0, x9
   33d20:	aa0403e1 	mov	x1, x4
   33d24:	940147e5 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   33d28:	d503201f 	nop
   33d2c:	1034c368 	adr	x8, 9d598 <__frame_dummy_init_array_entry+0x110>
   33d30:	aa0a03e0 	mov	x0, x10
   33d34:	aa0203e1 	mov	x1, x2
   33d38:	aa0803e2 	mov	x2, x8
   33d3c:	940147df 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

0000000000033d40 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_>:
   33d40:	d10183ff 	sub	sp, sp, #0x60
   33d44:	a9027bfd 	stp	x29, x30, [sp, #32]
   33d48:	a9035ff8 	stp	x24, x23, [sp, #48]
   33d4c:	a90457f6 	stp	x22, x21, [sp, #64]
   33d50:	a9054ff4 	stp	x20, x19, [sp, #80]
   33d54:	910083fd 	add	x29, sp, #0x20
   33d58:	d341fc8c 	lsr	x12, x4, #1
   33d5c:	f100409f 	cmp	x4, #0x10
   33d60:	54000062 	b.cs	33d6c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x2c>  // b.hs, b.nlast
   33d64:	aa1f03e8 	mov	x8, xzr
   33d68:	14000110 	b	341a8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x468>
   33d6c:	f9401c08 	ldr	x8, [x0, #56]
   33d70:	d341fd0d 	lsr	x13, x8, #1
   33d74:	b400146d 	cbz	x13, 34000 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x2c0>
   33d78:	aa1f03ee 	mov	x14, xzr
   33d7c:	f940100f 	ldr	x15, [x0, #32]
   33d80:	91010030 	add	x16, x1, #0x40
   33d84:	8b081211 	add	x17, x16, x8, lsl #4
   33d88:	5280010b 	mov	w11, #0x8                   	// #8
   33d8c:	528000b2 	mov	w18, #0x5                   	// #5
   33d90:	aa1f03e9 	mov	x9, xzr
   33d94:	aa0b03e8 	mov	x8, x11
   33d98:	6f00e400 	movi	v0.2d, #0x0
   33d9c:	b24001d6 	orr	x22, x14, #0x1
   33da0:	b27f01d5 	orr	x21, x14, #0x2
   33da4:	6f00e401 	movi	v1.2d, #0x0
   33da8:	b24005d4 	orr	x20, x14, #0x3
   33dac:	b27e01d3 	orr	x19, x14, #0x4
   33db0:	6f00e402 	movi	v2.2d, #0x0
   33db4:	aa1201c7 	orr	x7, x14, x18
   33db8:	b27f05c6 	orr	x6, x14, #0x6
   33dbc:	6f00e403 	movi	v3.2d, #0x0
   33dc0:	b24009c5 	orr	x5, x14, #0x7
   33dc4:	aa1003f7 	mov	x23, x16
   33dc8:	6f00e404 	movi	v4.2d, #0x0
   33dcc:	aa1103f8 	mov	x24, x17
   33dd0:	6f00e405 	movi	v5.2d, #0x0
   33dd4:	6f00e406 	movi	v6.2d, #0x0
   33dd8:	6f00e407 	movi	v7.2d, #0x0
   33ddc:	aa1103ea 	mov	x10, x17
   33de0:	aa1003eb 	mov	x11, x16
   33de4:	ad7ec6f0 	ldp	q16, q17, [x23, #-48]
   33de8:	ad7e4f12 	ldp	q18, q19, [x24, #-64]
   33dec:	4e72d610 	fadd	v16.2d, v16.2d, v18.2d
   33df0:	4e73d631 	fadd	v17.2d, v17.2d, v19.2d
   33df4:	3cde0312 	ldur	q18, [x24, #-32]
   33df8:	ad7fd2f3 	ldp	q19, q20, [x23, #-16]
   33dfc:	4e72d672 	fadd	v18.2d, v19.2d, v18.2d
   33e00:	fc6979f3 	ldr	d19, [x15, x9, lsl #3]
   33e04:	4fd31207 	fmla	v7.2d, v16.2d, v19.d[0]
   33e08:	3cdf0d50 	ldr	q16, [x10, #-16]!
   33e0c:	4fd31226 	fmla	v6.2d, v17.2d, v19.d[0]
   33e10:	4e70d690 	fadd	v16.2d, v20.2d, v16.2d
   33e14:	4fd31245 	fmla	v5.2d, v18.2d, v19.d[0]
   33e18:	3cc10d71 	ldr	q17, [x11, #16]!
   33e1c:	4fd31204 	fmla	v4.2d, v16.2d, v19.d[0]
   33e20:	ad404b10 	ldp	q16, q18, [x24]
   33e24:	4e70d630 	fadd	v16.2d, v17.2d, v16.2d
   33e28:	ad4152f1 	ldp	q17, q20, [x23, #32]
   33e2c:	4e72d631 	fadd	v17.2d, v17.2d, v18.2d
   33e30:	4fd31203 	fmla	v3.2d, v16.2d, v19.d[0]
   33e34:	4fd31222 	fmla	v2.2d, v17.2d, v19.d[0]
   33e38:	ad414710 	ldp	q16, q17, [x24, #32]
   33e3c:	4e70d690 	fadd	v16.2d, v20.2d, v16.2d
   33e40:	91000529 	add	x9, x9, #0x1
   33e44:	4fd31201 	fmla	v1.2d, v16.2d, v19.d[0]
   33e48:	3dc012f0 	ldr	q16, [x23, #64]
   33e4c:	4e71d610 	fadd	v16.2d, v16.2d, v17.2d
   33e50:	eb0901bf 	cmp	x13, x9
   33e54:	4fd31200 	fmla	v0.2d, v16.2d, v19.d[0]
   33e58:	aa0b03f7 	mov	x23, x11
   33e5c:	aa0a03f8 	mov	x24, x10
   33e60:	54fffc21 	b.ne	33de4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0xa4>  // b.any
   33e64:	8b0d01c9 	add	x9, x14, x13
   33e68:	eb02013f 	cmp	x9, x2
   33e6c:	54002002 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33e70:	d37ff9cb 	lsl	x11, x14, #1
   33e74:	eb04017f 	cmp	x11, x4
   33e78:	540022c2 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33e7c:	3ce97830 	ldr	q16, [x1, x9, lsl #4]
   33e80:	3cab7870 	str	q16, [x3, x11, lsl #4]
   33e84:	b240016a 	orr	x10, x11, #0x1
   33e88:	eb04015f 	cmp	x10, x4
   33e8c:	54001e42 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33e90:	3caa7867 	str	q7, [x3, x10, lsl #4]
   33e94:	8b0d02c9 	add	x9, x22, x13
   33e98:	eb02013f 	cmp	x9, x2
   33e9c:	54001e82 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33ea0:	d37ffacb 	lsl	x11, x22, #1
   33ea4:	eb04017f 	cmp	x11, x4
   33ea8:	54002142 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33eac:	3ce97827 	ldr	q7, [x1, x9, lsl #4]
   33eb0:	3cab7867 	str	q7, [x3, x11, lsl #4]
   33eb4:	b240016a 	orr	x10, x11, #0x1
   33eb8:	eb04015f 	cmp	x10, x4
   33ebc:	54001cc2 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33ec0:	3caa7866 	str	q6, [x3, x10, lsl #4]
   33ec4:	8b0d02a9 	add	x9, x21, x13
   33ec8:	eb02013f 	cmp	x9, x2
   33ecc:	54001d02 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33ed0:	d37ffaab 	lsl	x11, x21, #1
   33ed4:	eb04017f 	cmp	x11, x4
   33ed8:	54001fc2 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33edc:	3ce97826 	ldr	q6, [x1, x9, lsl #4]
   33ee0:	3cab7866 	str	q6, [x3, x11, lsl #4]
   33ee4:	b240016a 	orr	x10, x11, #0x1
   33ee8:	eb04015f 	cmp	x10, x4
   33eec:	54001b42 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33ef0:	3caa7865 	str	q5, [x3, x10, lsl #4]
   33ef4:	8b0d0289 	add	x9, x20, x13
   33ef8:	eb02013f 	cmp	x9, x2
   33efc:	54001b82 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33f00:	d37ffa8b 	lsl	x11, x20, #1
   33f04:	eb04017f 	cmp	x11, x4
   33f08:	54001e42 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33f0c:	3ce97825 	ldr	q5, [x1, x9, lsl #4]
   33f10:	3cab7865 	str	q5, [x3, x11, lsl #4]
   33f14:	b240016a 	orr	x10, x11, #0x1
   33f18:	eb04015f 	cmp	x10, x4
   33f1c:	540019c2 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33f20:	3caa7864 	str	q4, [x3, x10, lsl #4]
   33f24:	8b0d0269 	add	x9, x19, x13
   33f28:	eb02013f 	cmp	x9, x2
   33f2c:	54001a02 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33f30:	d37ffa6b 	lsl	x11, x19, #1
   33f34:	eb04017f 	cmp	x11, x4
   33f38:	54001cc2 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33f3c:	3ce97824 	ldr	q4, [x1, x9, lsl #4]
   33f40:	3cab7864 	str	q4, [x3, x11, lsl #4]
   33f44:	b240016a 	orr	x10, x11, #0x1
   33f48:	eb04015f 	cmp	x10, x4
   33f4c:	54001842 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33f50:	3caa7863 	str	q3, [x3, x10, lsl #4]
   33f54:	8b0d00e9 	add	x9, x7, x13
   33f58:	eb02013f 	cmp	x9, x2
   33f5c:	54001882 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33f60:	d37ff8eb 	lsl	x11, x7, #1
   33f64:	eb04017f 	cmp	x11, x4
   33f68:	54001b42 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33f6c:	3ce97823 	ldr	q3, [x1, x9, lsl #4]
   33f70:	3cab7863 	str	q3, [x3, x11, lsl #4]
   33f74:	b240016a 	orr	x10, x11, #0x1
   33f78:	eb04015f 	cmp	x10, x4
   33f7c:	540016c2 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33f80:	3caa7862 	str	q2, [x3, x10, lsl #4]
   33f84:	8b0d00c9 	add	x9, x6, x13
   33f88:	eb02013f 	cmp	x9, x2
   33f8c:	54001702 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33f90:	d37ff8cb 	lsl	x11, x6, #1
   33f94:	eb04017f 	cmp	x11, x4
   33f98:	540019c2 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33f9c:	3ce97822 	ldr	q2, [x1, x9, lsl #4]
   33fa0:	3cab7862 	str	q2, [x3, x11, lsl #4]
   33fa4:	b240016a 	orr	x10, x11, #0x1
   33fa8:	eb04015f 	cmp	x10, x4
   33fac:	54001542 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33fb0:	3caa7861 	str	q1, [x3, x10, lsl #4]
   33fb4:	8b0d00a9 	add	x9, x5, x13
   33fb8:	eb02013f 	cmp	x9, x2
   33fbc:	54001582 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   33fc0:	d37ff8ab 	lsl	x11, x5, #1
   33fc4:	eb04017f 	cmp	x11, x4
   33fc8:	54001842 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   33fcc:	3ce97821 	ldr	q1, [x1, x9, lsl #4]
   33fd0:	3cab7861 	str	q1, [x3, x11, lsl #4]
   33fd4:	b240016a 	orr	x10, x11, #0x1
   33fd8:	eb04015f 	cmp	x10, x4
   33fdc:	540013c2 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   33fe0:	9100210b 	add	x11, x8, #0x8
   33fe4:	910021ce 	add	x14, x14, #0x8
   33fe8:	3caa7860 	str	q0, [x3, x10, lsl #4]
   33fec:	91020231 	add	x17, x17, #0x80
   33ff0:	91020210 	add	x16, x16, #0x80
   33ff4:	eb0c017f 	cmp	x11, x12
   33ff8:	54ffecc9 	b.ls	33d90 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x50>  // b.plast
   33ffc:	1400006b 	b	341a8 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x468>
   34000:	aa1f03e9 	mov	x9, xzr
   34004:	9102006d 	add	x13, x3, #0x80
   34008:	9101002e 	add	x14, x1, #0x40
   3400c:	528000ea 	mov	w10, #0x7                   	// #7
   34010:	eb02013f 	cmp	x9, x2
   34014:	540012c2 	b.cs	3426c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x52c>  // b.hs, b.nlast
   34018:	d1001d4b 	sub	x11, x10, #0x7
   3401c:	eb04017f 	cmp	x11, x4
   34020:	54001582 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   34024:	3cdc01c0 	ldur	q0, [x14, #-64]
   34028:	3c9801a0 	stur	q0, [x13, #-128]
   3402c:	d1001948 	sub	x8, x10, #0x6
   34030:	eb04011f 	cmp	x8, x4
   34034:	540010e2 	b.cs	34250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x510>  // b.hs, b.nlast
   34038:	a9397dbf 	stp	xzr, xzr, [x13, #-112]
   3403c:	91000528 	add	x8, x9, #0x1
   34040:	eb02011f 	cmp	x8, x2
   34044:	54001122 	b.cs	34268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x528>  // b.hs, b.nlast
   34048:	d100154b 	sub	x11, x10, #0x5
   3404c:	eb04017f 	cmp	x11, x4
   34050:	54001402 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   34054:	3cdd01c0 	ldur	q0, [x14, #-48]
   34058:	3c9a01a0 	stur	q0, [x13, #-96]
   3405c:	d1001148 	sub	x8, x10, #0x4
   34060:	eb04011f 	cmp	x8, x4
   34064:	54000f62 	b.cs	34250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x510>  // b.hs, b.nlast
   34068:	a93b7dbf 	stp	xzr, xzr, [x13, #-80]
   3406c:	91000928 	add	x8, x9, #0x2
   34070:	eb02011f 	cmp	x8, x2
   34074:	54000fa2 	b.cs	34268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x528>  // b.hs, b.nlast
   34078:	d1000d4b 	sub	x11, x10, #0x3
   3407c:	eb04017f 	cmp	x11, x4
   34080:	54001282 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   34084:	3cde01c0 	ldur	q0, [x14, #-32]
   34088:	3c9c01a0 	stur	q0, [x13, #-64]
   3408c:	d1000948 	sub	x8, x10, #0x2
   34090:	eb04011f 	cmp	x8, x4
   34094:	54000de2 	b.cs	34250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x510>  // b.hs, b.nlast
   34098:	a93d7dbf 	stp	xzr, xzr, [x13, #-48]
   3409c:	91000d28 	add	x8, x9, #0x3
   340a0:	eb02011f 	cmp	x8, x2
   340a4:	54000e22 	b.cs	34268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x528>  // b.hs, b.nlast
   340a8:	d100054b 	sub	x11, x10, #0x1
   340ac:	eb04017f 	cmp	x11, x4
   340b0:	54001102 	b.cs	342d0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x590>  // b.hs, b.nlast
   340b4:	3cdf01c0 	ldur	q0, [x14, #-16]
   340b8:	3c9e01a0 	stur	q0, [x13, #-32]
   340bc:	eb04015f 	cmp	x10, x4
   340c0:	54000ca2 	b.cs	34254 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x514>  // b.hs, b.nlast
   340c4:	a93f7dbf 	stp	xzr, xzr, [x13, #-16]
   340c8:	91001128 	add	x8, x9, #0x4
   340cc:	eb02011f 	cmp	x8, x2
   340d0:	54000cc2 	b.cs	34268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x528>  // b.hs, b.nlast
   340d4:	91000548 	add	x8, x10, #0x1
   340d8:	eb04011f 	cmp	x8, x4
   340dc:	54000e02 	b.cs	3429c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x55c>  // b.hs, b.nlast
   340e0:	3dc001c0 	ldr	q0, [x14]
   340e4:	3d8001a0 	str	q0, [x13]
   340e8:	91000948 	add	x8, x10, #0x2
   340ec:	eb04011f 	cmp	x8, x4
   340f0:	54000b02 	b.cs	34250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x510>  // b.hs, b.nlast
   340f4:	a9017dbf 	stp	xzr, xzr, [x13, #16]
   340f8:	91001528 	add	x8, x9, #0x5
   340fc:	eb02011f 	cmp	x8, x2
   34100:	54000b42 	b.cs	34268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x528>  // b.hs, b.nlast
   34104:	91000d48 	add	x8, x10, #0x3
   34108:	eb04011f 	cmp	x8, x4
   3410c:	54000bc2 	b.cs	34284 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x544>  // b.hs, b.nlast
   34110:	3dc005c0 	ldr	q0, [x14, #16]
   34114:	3d8009a0 	str	q0, [x13, #32]
   34118:	91001148 	add	x8, x10, #0x4
   3411c:	eb04011f 	cmp	x8, x4
   34120:	54000982 	b.cs	34250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x510>  // b.hs, b.nlast
   34124:	a9037dbf 	stp	xzr, xzr, [x13, #48]
   34128:	91001928 	add	x8, x9, #0x6
   3412c:	eb02011f 	cmp	x8, x2
   34130:	540009c2 	b.cs	34268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x528>  // b.hs, b.nlast
   34134:	91001548 	add	x8, x10, #0x5
   34138:	eb04011f 	cmp	x8, x4
   3413c:	54000c82 	b.cs	342cc <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x58c>  // b.hs, b.nlast
   34140:	3dc009c0 	ldr	q0, [x14, #32]
   34144:	3d8011a0 	str	q0, [x13, #64]
   34148:	91001948 	add	x8, x10, #0x6
   3414c:	eb04011f 	cmp	x8, x4
   34150:	54000802 	b.cs	34250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x510>  // b.hs, b.nlast
   34154:	a9057dbf 	stp	xzr, xzr, [x13, #80]
   34158:	91001d28 	add	x8, x9, #0x7
   3415c:	eb02011f 	cmp	x8, x2
   34160:	54000842 	b.cs	34268 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x528>  // b.hs, b.nlast
   34164:	91001d48 	add	x8, x10, #0x7
   34168:	eb04011f 	cmp	x8, x4
   3416c:	54000a42 	b.cs	342b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x574>  // b.hs, b.nlast
   34170:	3dc00dc0 	ldr	q0, [x14, #48]
   34174:	3d8019a0 	str	q0, [x13, #96]
   34178:	91002148 	add	x8, x10, #0x8
   3417c:	eb04011f 	cmp	x8, x4
   34180:	54000682 	b.cs	34250 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x510>  // b.hs, b.nlast
   34184:	91002128 	add	x8, x9, #0x8
   34188:	91004129 	add	x9, x9, #0x10
   3418c:	9100414a 	add	x10, x10, #0x10
   34190:	a9077dbf 	stp	xzr, xzr, [x13, #112]
   34194:	910401ad 	add	x13, x13, #0x100
   34198:	910201ce 	add	x14, x14, #0x80
   3419c:	eb0c013f 	cmp	x9, x12
   341a0:	aa0803e9 	mov	x9, x8
   341a4:	54fff369 	b.ls	34010 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x2d0>  // b.plast
   341a8:	eb0c011f 	cmp	x8, x12
   341ac:	54000302 	b.cs	3420c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x4cc>  // b.hs, b.nlast
   341b0:	eb080049 	subs	x9, x2, x8
   341b4:	54000383 	b.cc	34224 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x4e4>  // b.lo, b.ul, b.last
   341b8:	d37ff90a 	lsl	x10, x8, #1
   341bc:	eb0a0086 	subs	x6, x4, x10
   341c0:	540003c3 	b.cc	34238 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb0_EB5_+0x4f8>  // b.lo, b.ul, b.last
   341c4:	8b081028 	add	x8, x1, x8, lsl #4
   341c8:	8b0a1065 	add	x5, x3, x10, lsl #4
   341cc:	d503201f 	nop
   341d0:	50ec0be1 	adr	x1, c34e <GCC_except_table0+0x1892>
   341d4:	5280004a 	mov	w10, #0x2                   	// #2
   341d8:	a900abff 	stp	xzr, x10, [sp, #8]
   341dc:	f90003ea 	str	x10, [sp]
   341e0:	528000c2 	mov	w2, #0x6                   	// #6
   341e4:	aa0803e3 	mov	x3, x8
   341e8:	aa0903e4 	mov	x4, x9
   341ec:	aa1f03e7 	mov	x7, xzr
   341f0:	940036e4 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   341f4:	a9454ff4 	ldp	x20, x19, [sp, #80]
   341f8:	a94457f6 	ldp	x22, x21, [sp, #64]
   341fc:	a9435ff8 	ldp	x24, x23, [sp, #48]
   34200:	a9427bfd 	ldp	x29, x30, [sp, #32]
   34204:	910183ff 	add	sp, sp, #0x60
   34208:	d65f03c0 	ret
   3420c:	a9454ff4 	ldp	x20, x19, [sp, #80]
   34210:	a94457f6 	ldp	x22, x21, [sp, #64]
   34214:	a9435ff8 	ldp	x24, x23, [sp, #48]
   34218:	a9427bfd 	ldp	x29, x30, [sp, #32]
   3421c:	910183ff 	add	sp, sp, #0x60
   34220:	d65f03c0 	ret
   34224:	d503201f 	nop
   34228:	10349ac3 	adr	x3, 9d580 <__frame_dummy_init_array_entry+0xf8>
   3422c:	aa0803e0 	mov	x0, x8
   34230:	aa0203e1 	mov	x1, x2
   34234:	94014a11 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   34238:	d503201f 	nop
   3423c:	10349963 	adr	x3, 9d568 <__frame_dummy_init_array_entry+0xe0>
   34240:	aa0a03e0 	mov	x0, x10
   34244:	aa0403e1 	mov	x1, x4
   34248:	aa0403e2 	mov	x2, x4
   3424c:	94014a0b 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   34250:	aa0803ea 	mov	x10, x8
   34254:	d503201f 	nop
   34258:	10349b82 	adr	x2, 9d5c8 <__frame_dummy_init_array_entry+0x140>
   3425c:	aa0a03e0 	mov	x0, x10
   34260:	aa0403e1 	mov	x1, x4
   34264:	94014695 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   34268:	aa0803e9 	mov	x9, x8
   3426c:	d503201f 	nop
   34270:	10349948 	adr	x8, 9d598 <__frame_dummy_init_array_entry+0x110>
   34274:	aa0903e0 	mov	x0, x9
   34278:	aa0203e1 	mov	x1, x2
   3427c:	aa0803e2 	mov	x2, x8
   34280:	9401468e 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   34284:	91000d4b 	add	x11, x10, #0x3
   34288:	d503201f 	nop
   3428c:	10349922 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   34290:	aa0b03e0 	mov	x0, x11
   34294:	aa0403e1 	mov	x1, x4
   34298:	94014688 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3429c:	9100054b 	add	x11, x10, #0x1
   342a0:	d503201f 	nop
   342a4:	10349862 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   342a8:	aa0b03e0 	mov	x0, x11
   342ac:	aa0403e1 	mov	x1, x4
   342b0:	94014682 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   342b4:	91001d4b 	add	x11, x10, #0x7
   342b8:	d503201f 	nop
   342bc:	103497a2 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   342c0:	aa0b03e0 	mov	x0, x11
   342c4:	aa0403e1 	mov	x1, x4
   342c8:	9401467c 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   342cc:	9100154b 	add	x11, x10, #0x5
   342d0:	d503201f 	nop
   342d4:	103496e2 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   342d8:	aa0b03e0 	mov	x0, x11
   342dc:	aa0403e1 	mov	x1, x4
   342e0:	94014676 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:

interp-lab:     file format elf64-littleaarch64


Disassembly of section .text:

00000000000342f0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_>:
   342f0:	d101c3ff 	sub	sp, sp, #0x70
   342f4:	fd0013ee 	str	d14, [sp, #32]
   342f8:	6d0333ed 	stp	d13, d12, [sp, #48]
   342fc:	6d042beb 	stp	d11, d10, [sp, #64]
   34300:	6d0523e9 	stp	d9, d8, [sp, #80]
   34304:	a9067bfd 	stp	x29, x30, [sp, #96]
   34308:	910183fd 	add	x29, sp, #0x60
   3430c:	d342fc8b 	lsr	x11, x4, #2
   34310:	f100809f 	cmp	x4, #0x20
   34314:	54000062 	b.cs	34320 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x30>  // b.hs, b.nlast
   34318:	aa1f03e8 	mov	x8, xzr
   3431c:	14000126 	b	347b4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x4c4>
   34320:	aa1f03ec 	mov	x12, xzr
   34324:	f9401c08 	ldr	x8, [x0, #56]
   34328:	d341fd0d 	lsr	x13, x8, #1
   3432c:	f9401009 	ldr	x9, [x0, #32]
   34330:	9100412e 	add	x14, x9, #0x10
   34334:	9101002f 	add	x15, x1, #0x40
   34338:	8b0811f0 	add	x16, x15, x8, lsl #4
   3433c:	5280010a 	mov	w10, #0x8                   	// #8
   34340:	528000b1 	mov	w17, #0x5                   	// #5
   34344:	aa0a03e8 	mov	x8, x10
   34348:	b4000ccd 	cbz	x13, 344e0 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x1f0>
   3434c:	aa1f03e9 	mov	x9, xzr
   34350:	6f00e400 	movi	v0.2d, #0x0
   34354:	6f00e402 	movi	v2.2d, #0x0
   34358:	6f00e405 	movi	v5.2d, #0x0
   3435c:	6f00e410 	movi	v16.2d, #0x0
   34360:	aa0f03e6 	mov	x6, x15
   34364:	6f00e413 	movi	v19.2d, #0x0
   34368:	6f00e416 	movi	v22.2d, #0x0
   3436c:	aa1003e7 	mov	x7, x16
   34370:	6f00e419 	movi	v25.2d, #0x0
   34374:	6f00e41c 	movi	v28.2d, #0x0
   34378:	aa0e03ea 	mov	x10, x14
   3437c:	6f00e401 	movi	v1.2d, #0x0
   34380:	6f00e404 	movi	v4.2d, #0x0
   34384:	6f00e407 	movi	v7.2d, #0x0
   34388:	6f00e412 	movi	v18.2d, #0x0
   3438c:	6f00e415 	movi	v21.2d, #0x0
   34390:	6f00e418 	movi	v24.2d, #0x0
   34394:	6f00e41b 	movi	v27.2d, #0x0
   34398:	6f00e41e 	movi	v30.2d, #0x0
   3439c:	6f00e403 	movi	v3.2d, #0x0
   343a0:	6f00e406 	movi	v6.2d, #0x0
   343a4:	6f00e411 	movi	v17.2d, #0x0
   343a8:	6f00e414 	movi	v20.2d, #0x0
   343ac:	6f00e417 	movi	v23.2d, #0x0
   343b0:	6f00e41a 	movi	v26.2d, #0x0
   343b4:	6f00e41d 	movi	v29.2d, #0x0
   343b8:	aa1003f2 	mov	x18, x16
   343bc:	aa0f03e5 	mov	x5, x15
   343c0:	6f00e41f 	movi	v31.2d, #0x0
   343c4:	ad7eacca 	ldp	q10, q11, [x6, #-48]
   343c8:	ad7e34ec 	ldp	q12, q13, [x7, #-64]
   343cc:	4e6cd54e 	fadd	v14.2d, v10.2d, v12.2d
   343d0:	3cdf0148 	ldur	q8, [x10, #-16]
   343d4:	4fc8115f 	fmla	v31.2d, v10.2d, v8.d[0]
   343d8:	fc418549 	ldr	d9, [x10], #24
   343dc:	4fc9115c 	fmla	v28.2d, v10.2d, v9.d[0]
   343e0:	4fc8117d 	fmla	v29.2d, v11.2d, v8.d[0]
   343e4:	4fc91179 	fmla	v25.2d, v11.2d, v9.d[0]
   343e8:	4e6dd56a 	fadd	v10.2d, v11.2d, v13.2d
   343ec:	4fc9119f 	fmla	v31.2d, v12.2d, v9.d[0]
   343f0:	4fc8119c 	fmla	v28.2d, v12.2d, v8.d[0]
   343f4:	4fc911bd 	fmla	v29.2d, v13.2d, v9.d[0]
   343f8:	4fc811b9 	fmla	v25.2d, v13.2d, v8.d[0]
   343fc:	4fc819de 	fmla	v30.2d, v14.2d, v8.d[1]
   34400:	4fc8195b 	fmla	v27.2d, v10.2d, v8.d[1]
   34404:	3cde00ea 	ldur	q10, [x7, #-32]
   34408:	ad7fb0cb 	ldp	q11, q12, [x6, #-16]
   3440c:	4fc8117a 	fmla	v26.2d, v11.2d, v8.d[0]
   34410:	4fc91176 	fmla	v22.2d, v11.2d, v9.d[0]
   34414:	4e6ad56b 	fadd	v11.2d, v11.2d, v10.2d
   34418:	91000529 	add	x9, x9, #0x1
   3441c:	4fc9115a 	fmla	v26.2d, v10.2d, v9.d[0]
   34420:	4fc81156 	fmla	v22.2d, v10.2d, v8.d[0]
   34424:	4fc81978 	fmla	v24.2d, v11.2d, v8.d[1]
   34428:	3cdf0e4a 	ldr	q10, [x18, #-16]!
   3442c:	4e6ad58b 	fadd	v11.2d, v12.2d, v10.2d
   34430:	4fc81197 	fmla	v23.2d, v12.2d, v8.d[0]
   34434:	4fc91157 	fmla	v23.2d, v10.2d, v9.d[0]
   34438:	4fc91193 	fmla	v19.2d, v12.2d, v9.d[0]
   3443c:	4fc81153 	fmla	v19.2d, v10.2d, v8.d[0]
   34440:	4fc81975 	fmla	v21.2d, v11.2d, v8.d[1]
   34444:	3cc10caa 	ldr	q10, [x5, #16]!
   34448:	4fc81154 	fmla	v20.2d, v10.2d, v8.d[0]
   3444c:	4fc91150 	fmla	v16.2d, v10.2d, v9.d[0]
   34450:	ad4030eb 	ldp	q11, q12, [x7]
   34454:	4e6bd54a 	fadd	v10.2d, v10.2d, v11.2d
   34458:	4fc91174 	fmla	v20.2d, v11.2d, v9.d[0]
   3445c:	4fc81170 	fmla	v16.2d, v11.2d, v8.d[0]
   34460:	4fc81952 	fmla	v18.2d, v10.2d, v8.d[1]
   34464:	ad412cca 	ldp	q10, q11, [x6, #32]
   34468:	4fc81151 	fmla	v17.2d, v10.2d, v8.d[0]
   3446c:	4fc91145 	fmla	v5.2d, v10.2d, v9.d[0]
   34470:	4e6cd54a 	fadd	v10.2d, v10.2d, v12.2d
   34474:	4fc91191 	fmla	v17.2d, v12.2d, v9.d[0]
   34478:	4fc81185 	fmla	v5.2d, v12.2d, v8.d[0]
   3447c:	4fc81947 	fmla	v7.2d, v10.2d, v8.d[1]
   34480:	4fc81166 	fmla	v6.2d, v11.2d, v8.d[0]
   34484:	4fc91162 	fmla	v2.2d, v11.2d, v9.d[0]
   34488:	ad4130ea 	ldp	q10, q12, [x7, #32]
   3448c:	4e6ad56b 	fadd	v11.2d, v11.2d, v10.2d
   34490:	4fc91146 	fmla	v6.2d, v10.2d, v9.d[0]
   34494:	4fc81142 	fmla	v2.2d, v10.2d, v8.d[0]
   34498:	4fc81964 	fmla	v4.2d, v11.2d, v8.d[1]
   3449c:	3dc010ca 	ldr	q10, [x6, #64]
   344a0:	4e6cd54b 	fadd	v11.2d, v10.2d, v12.2d
   344a4:	4fc81143 	fmla	v3.2d, v10.2d, v8.d[0]
   344a8:	4fc91183 	fmla	v3.2d, v12.2d, v9.d[0]
   344ac:	4fc91140 	fmla	v0.2d, v10.2d, v9.d[0]
   344b0:	4fc81180 	fmla	v0.2d, v12.2d, v8.d[0]
   344b4:	eb0901bf 	cmp	x13, x9
   344b8:	aa0503e6 	mov	x6, x5
   344bc:	aa1203e7 	mov	x7, x18
   344c0:	4fc81961 	fmla	v1.2d, v11.2d, v8.d[1]
   344c4:	54fff801 	b.ne	343c4 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0xd4>  // b.any
   344c8:	8b0d018a 	add	x10, x12, x13
   344cc:	eb02015f 	cmp	x10, x2
   344d0:	540003e3 	b.cc	3454c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x25c>  // b.lo, b.ul, b.last
   344d4:	140000df 	b	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>
   344d8:	d503201f 	nop
   344dc:	d503201f 	nop
   344e0:	6f00e400 	movi	v0.2d, #0x0
   344e4:	6f00e402 	movi	v2.2d, #0x0
   344e8:	6f00e405 	movi	v5.2d, #0x0
   344ec:	6f00e410 	movi	v16.2d, #0x0
   344f0:	6f00e413 	movi	v19.2d, #0x0
   344f4:	6f00e416 	movi	v22.2d, #0x0
   344f8:	6f00e419 	movi	v25.2d, #0x0
   344fc:	6f00e41c 	movi	v28.2d, #0x0
   34500:	6f00e401 	movi	v1.2d, #0x0
   34504:	6f00e404 	movi	v4.2d, #0x0
   34508:	6f00e407 	movi	v7.2d, #0x0
   3450c:	6f00e412 	movi	v18.2d, #0x0
   34510:	6f00e415 	movi	v21.2d, #0x0
   34514:	6f00e418 	movi	v24.2d, #0x0
   34518:	6f00e41b 	movi	v27.2d, #0x0
   3451c:	6f00e41e 	movi	v30.2d, #0x0
   34520:	6f00e403 	movi	v3.2d, #0x0
   34524:	6f00e406 	movi	v6.2d, #0x0
   34528:	6f00e411 	movi	v17.2d, #0x0
   3452c:	6f00e414 	movi	v20.2d, #0x0
   34530:	6f00e417 	movi	v23.2d, #0x0
   34534:	6f00e41a 	movi	v26.2d, #0x0
   34538:	6f00e41d 	movi	v29.2d, #0x0
   3453c:	6f00e41f 	movi	v31.2d, #0x0
   34540:	8b0d018a 	add	x10, x12, x13
   34544:	eb02015f 	cmp	x10, x2
   34548:	54001842 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   3454c:	d37ef589 	lsl	x9, x12, #2
   34550:	eb04013f 	cmp	x9, x4
   34554:	540019e2 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   34558:	3cea7828 	ldr	q8, [x1, x10, lsl #4]
   3455c:	8b091072 	add	x18, x3, x9, lsl #4
   34560:	3d800248 	str	q8, [x18]
   34564:	b27f012a 	orr	x10, x9, #0x2
   34568:	eb04015f 	cmp	x10, x4
   3456c:	54001882 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   34570:	3caa787e 	str	q30, [x3, x10, lsl #4]
   34574:	b2400529 	orr	x9, x9, #0x3
   34578:	eb04013f 	cmp	x9, x4
   3457c:	3d80065f 	str	q31, [x18, #16]
   34580:	54001742 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   34584:	3ca9787c 	str	q28, [x3, x9, lsl #4]
   34588:	b2400189 	orr	x9, x12, #0x1
   3458c:	8b0d012a 	add	x10, x9, x13
   34590:	eb02015f 	cmp	x10, x2
   34594:	540015e2 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   34598:	d37ef529 	lsl	x9, x9, #2
   3459c:	eb04013f 	cmp	x9, x4
   345a0:	54001782 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   345a4:	3cea783c 	ldr	q28, [x1, x10, lsl #4]
   345a8:	8b091072 	add	x18, x3, x9, lsl #4
   345ac:	3d80025c 	str	q28, [x18]
   345b0:	b27f012a 	orr	x10, x9, #0x2
   345b4:	eb04015f 	cmp	x10, x4
   345b8:	54001622 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   345bc:	3caa787b 	str	q27, [x3, x10, lsl #4]
   345c0:	b2400529 	orr	x9, x9, #0x3
   345c4:	eb04013f 	cmp	x9, x4
   345c8:	3d80065d 	str	q29, [x18, #16]
   345cc:	540014e2 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   345d0:	3ca97879 	str	q25, [x3, x9, lsl #4]
   345d4:	b27f0189 	orr	x9, x12, #0x2
   345d8:	8b0d012a 	add	x10, x9, x13
   345dc:	eb02015f 	cmp	x10, x2
   345e0:	54001382 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   345e4:	d37ef529 	lsl	x9, x9, #2
   345e8:	eb04013f 	cmp	x9, x4
   345ec:	54001522 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   345f0:	3cea7839 	ldr	q25, [x1, x10, lsl #4]
   345f4:	8b091072 	add	x18, x3, x9, lsl #4
   345f8:	3d800259 	str	q25, [x18]
   345fc:	b27f012a 	orr	x10, x9, #0x2
   34600:	eb04015f 	cmp	x10, x4
   34604:	540013c2 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   34608:	3caa7878 	str	q24, [x3, x10, lsl #4]
   3460c:	b2400529 	orr	x9, x9, #0x3
   34610:	eb04013f 	cmp	x9, x4
   34614:	3d80065a 	str	q26, [x18, #16]
   34618:	54001282 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   3461c:	3ca97876 	str	q22, [x3, x9, lsl #4]
   34620:	b2400589 	orr	x9, x12, #0x3
   34624:	8b0d012a 	add	x10, x9, x13
   34628:	eb02015f 	cmp	x10, x2
   3462c:	54001122 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   34630:	d37ef529 	lsl	x9, x9, #2
   34634:	eb04013f 	cmp	x9, x4
   34638:	540012c2 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   3463c:	3cea7836 	ldr	q22, [x1, x10, lsl #4]
   34640:	8b091072 	add	x18, x3, x9, lsl #4
   34644:	3d800256 	str	q22, [x18]
   34648:	b27f012a 	orr	x10, x9, #0x2
   3464c:	eb04015f 	cmp	x10, x4
   34650:	54001162 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   34654:	3caa7875 	str	q21, [x3, x10, lsl #4]
   34658:	b2400529 	orr	x9, x9, #0x3
   3465c:	eb04013f 	cmp	x9, x4
   34660:	3d800657 	str	q23, [x18, #16]
   34664:	54001022 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   34668:	3ca97873 	str	q19, [x3, x9, lsl #4]
   3466c:	b27e0189 	orr	x9, x12, #0x4
   34670:	8b0d012a 	add	x10, x9, x13
   34674:	eb02015f 	cmp	x10, x2
   34678:	54000ec2 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   3467c:	d37ef529 	lsl	x9, x9, #2
   34680:	eb04013f 	cmp	x9, x4
   34684:	54001062 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   34688:	3cea7833 	ldr	q19, [x1, x10, lsl #4]
   3468c:	8b091072 	add	x18, x3, x9, lsl #4
   34690:	3d800253 	str	q19, [x18]
   34694:	b27f012a 	orr	x10, x9, #0x2
   34698:	eb04015f 	cmp	x10, x4
   3469c:	54000f02 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   346a0:	3caa7872 	str	q18, [x3, x10, lsl #4]
   346a4:	b2400529 	orr	x9, x9, #0x3
   346a8:	eb04013f 	cmp	x9, x4
   346ac:	3d800654 	str	q20, [x18, #16]
   346b0:	54000dc2 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   346b4:	3ca97870 	str	q16, [x3, x9, lsl #4]
   346b8:	aa110189 	orr	x9, x12, x17
   346bc:	8b0d012a 	add	x10, x9, x13
   346c0:	eb02015f 	cmp	x10, x2
   346c4:	54000c62 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   346c8:	d37ef529 	lsl	x9, x9, #2
   346cc:	eb04013f 	cmp	x9, x4
   346d0:	54000e02 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   346d4:	3cea7830 	ldr	q16, [x1, x10, lsl #4]
   346d8:	8b091072 	add	x18, x3, x9, lsl #4
   346dc:	3d800250 	str	q16, [x18]
   346e0:	b27f012a 	orr	x10, x9, #0x2
   346e4:	eb04015f 	cmp	x10, x4
   346e8:	54000ca2 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   346ec:	3caa7867 	str	q7, [x3, x10, lsl #4]
   346f0:	b2400529 	orr	x9, x9, #0x3
   346f4:	eb04013f 	cmp	x9, x4
   346f8:	3d800651 	str	q17, [x18, #16]
   346fc:	54000b62 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   34700:	3ca97865 	str	q5, [x3, x9, lsl #4]
   34704:	b27f0589 	orr	x9, x12, #0x6
   34708:	8b0d012a 	add	x10, x9, x13
   3470c:	eb02015f 	cmp	x10, x2
   34710:	54000a02 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   34714:	d37ef529 	lsl	x9, x9, #2
   34718:	eb04013f 	cmp	x9, x4
   3471c:	54000ba2 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   34720:	3cea7825 	ldr	q5, [x1, x10, lsl #4]
   34724:	8b091072 	add	x18, x3, x9, lsl #4
   34728:	3d800245 	str	q5, [x18]
   3472c:	b27f012a 	orr	x10, x9, #0x2
   34730:	eb04015f 	cmp	x10, x4
   34734:	54000a42 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   34738:	3caa7864 	str	q4, [x3, x10, lsl #4]
   3473c:	b2400529 	orr	x9, x9, #0x3
   34740:	eb04013f 	cmp	x9, x4
   34744:	3d800646 	str	q6, [x18, #16]
   34748:	54000902 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   3474c:	3ca97862 	str	q2, [x3, x9, lsl #4]
   34750:	b2400989 	orr	x9, x12, #0x7
   34754:	8b0d012a 	add	x10, x9, x13
   34758:	eb02015f 	cmp	x10, x2
   3475c:	540007a2 	b.cs	34850 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x560>  // b.hs, b.nlast
   34760:	d37ef529 	lsl	x9, x9, #2
   34764:	eb04013f 	cmp	x9, x4
   34768:	54000942 	b.cs	34890 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x5a0>  // b.hs, b.nlast
   3476c:	3cea7822 	ldr	q2, [x1, x10, lsl #4]
   34770:	8b091072 	add	x18, x3, x9, lsl #4
   34774:	3d800242 	str	q2, [x18]
   34778:	b27f012a 	orr	x10, x9, #0x2
   3477c:	eb04015f 	cmp	x10, x4
   34780:	540007e2 	b.cs	3487c <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x58c>  // b.hs, b.nlast
   34784:	3caa7861 	str	q1, [x3, x10, lsl #4]
   34788:	b2400529 	orr	x9, x9, #0x3
   3478c:	eb04013f 	cmp	x9, x4
   34790:	3d800643 	str	q3, [x18, #16]
   34794:	540006a2 	b.cs	34868 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x578>  // b.hs, b.nlast
   34798:	9100210a 	add	x10, x8, #0x8
   3479c:	9100218c 	add	x12, x12, #0x8
   347a0:	3ca97860 	str	q0, [x3, x9, lsl #4]
   347a4:	91020210 	add	x16, x16, #0x80
   347a8:	910201ef 	add	x15, x15, #0x80
   347ac:	eb0b015f 	cmp	x10, x11
   347b0:	54ffdca9 	b.ls	34344 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x54>  // b.plast
   347b4:	eb0b011f 	cmp	x8, x11
   347b8:	54000282 	b.cs	34808 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x518>  // b.hs, b.nlast
   347bc:	eb080049 	subs	x9, x2, x8
   347c0:	54000323 	b.cc	34824 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x534>  // b.lo, b.ul, b.last
   347c4:	d37ef50a 	lsl	x10, x8, #2
   347c8:	eb0a0086 	subs	x6, x4, x10
   347cc:	54000363 	b.cc	34838 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x548>  // b.lo, b.ul, b.last
   347d0:	8b081028 	add	x8, x1, x8, lsl #4
   347d4:	8b0a1065 	add	x5, x3, x10, lsl #4
   347d8:	5280004a 	mov	w10, #0x2                   	// #2
   347dc:	d503201f 	nop
   347e0:	50ebdb61 	adr	x1, c34e <GCC_except_table0+0x1892>
   347e4:	5280008b 	mov	w11, #0x4                   	// #4
   347e8:	a900abff 	stp	xzr, x10, [sp, #8]
   347ec:	f90003eb 	str	x11, [sp]
   347f0:	528000c2 	mov	w2, #0x6                   	// #6
   347f4:	aa0803e3 	mov	x3, x8
   347f8:	aa0903e4 	mov	x4, x9
   347fc:	aa1f03e7 	mov	x7, xzr
   34800:	94003560 	bl	41d80 <_RNvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB2_4Bank6direct>
   34804:	14000001 	b	34808 <_RINvMNtCs1pgFbSw0nKB_10interp_lab6kernelNtB3_4Bank5wingsKj8_Kb1_EB5_+0x518>
   34808:	a9467bfd 	ldp	x29, x30, [sp, #96]
   3480c:	6d4523e9 	ldp	d9, d8, [sp, #80]
   34810:	6d442beb 	ldp	d11, d10, [sp, #64]
   34814:	6d4333ed 	ldp	d13, d12, [sp, #48]
   34818:	fd4013ee 	ldr	d14, [sp, #32]
   3481c:	9101c3ff 	add	sp, sp, #0x70
   34820:	d65f03c0 	ret
   34824:	d503201f 	nop
   34828:	10346ac3 	adr	x3, 9d580 <__frame_dummy_init_array_entry+0xf8>
   3482c:	aa0803e0 	mov	x0, x8
   34830:	aa0203e1 	mov	x1, x2
   34834:	94014891 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   34838:	d503201f 	nop
   3483c:	10346963 	adr	x3, 9d568 <__frame_dummy_init_array_entry+0xe0>
   34840:	aa0a03e0 	mov	x0, x10
   34844:	aa0403e1 	mov	x1, x4
   34848:	aa0403e2 	mov	x2, x4
   3484c:	9401488b 	bl	86a78 <_RNvNtNtCsk9HyhTm3Iuh_4core5slice5index16slice_index_fail>
   34850:	d503201f 	nop
   34854:	10346a28 	adr	x8, 9d598 <__frame_dummy_init_array_entry+0x110>
   34858:	aa0a03e0 	mov	x0, x10
   3485c:	aa0203e1 	mov	x1, x2
   34860:	aa0803e2 	mov	x2, x8
   34864:	94014515 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   34868:	d503201f 	nop
   3486c:	10346ba2 	adr	x2, 9d5e0 <__frame_dummy_init_array_entry+0x158>
   34870:	aa0903e0 	mov	x0, x9
   34874:	aa0403e1 	mov	x1, x4
   34878:	94014510 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   3487c:	d503201f 	nop
   34880:	10346a42 	adr	x2, 9d5c8 <__frame_dummy_init_array_entry+0x140>
   34884:	aa0a03e0 	mov	x0, x10
   34888:	aa0403e1 	mov	x1, x4
   3488c:	9401450b 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>
   34890:	d503201f 	nop
   34894:	103468e2 	adr	x2, 9d5b0 <__frame_dummy_init_array_entry+0x128>
   34898:	aa0903e0 	mov	x0, x9
   3489c:	aa0403e1 	mov	x1, x4
   348a0:	94014506 	bl	85cb8 <_RNvNtCsk9HyhTm3Iuh_4core9panicking18panic_bounds_check>

Disassembly of section .init:

Disassembly of section .fini:

Disassembly of section .plt:
